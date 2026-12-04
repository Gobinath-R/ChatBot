import json
from datetime import datetime, timezone
from pathlib import Path

from flask import Flask, abort, jsonify, render_template, request

from trust_data import get_trust, list_trusts, portfolio_stats

app = Flask(__name__)
app.static_folder = "static"

REQUESTS_PATH = Path(__file__).resolve().parent / "data" / "trust_requests.jsonl"
EVENTS_PATH = Path(__file__).resolve().parent / "data" / "trust_events.jsonl"


def append_event(event: dict) -> None:
    EVENTS_PATH.parent.mkdir(parents=True, exist_ok=True)
    with EVENTS_PATH.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(event, ensure_ascii=True) + "\n")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/trust")
def trust():
    trusts = list_trusts()
    stats = portfolio_stats(trusts)
    distribution_queue = []
    for item in trusts:
        for dist in item.get("distributions", []):
            if dist.get("status") in {"awaiting_approval", "approved"}:
                distribution_queue.append(
                    {
                        "trust_id": item["id"],
                        "trust_name": item["short_name"],
                        **dist,
                    }
                )
    return render_template(
        "desk.html",
        trusts=trusts,
        stats=stats,
        distribution_queue=distribution_queue,
    )


@app.route("/trust/center")
def trust_center():
    return render_template("trust_center.html")


@app.route("/trust/reference/bay-trust")
def bay_trust_reference():
    return render_template("bay_trust_reference.html")


@app.route("/trust/<trust_id>")
def trust_workspace(trust_id):
    trust = get_trust(trust_id)
    if not trust:
        abort(404)
    return render_template("trust_workspace.html", trust=trust)


@app.route("/trust/<trust_id>/portal")
def trust_portal(trust_id):
    trust = get_trust(trust_id)
    if not trust:
        abort(404)
    return render_template("trust_portal.html", trust=trust)


@app.route("/trust/<trust_id>/distributions/<dist_id>/approve", methods=["POST"])
def approve_distribution(trust_id, dist_id):
    trust = get_trust(trust_id)
    if not trust:
        return jsonify({"error": "Trust not found."}), 404

    target = next((d for d in trust["distributions"] if d["id"] == dist_id), None)
    if not target:
        return jsonify({"error": "Distribution not found."}), 404
    if target.get("status") != "awaiting_approval":
        return jsonify({"error": "Distribution is not awaiting approval."}), 400

    append_event(
        {
            "type": "distribution_approved",
            "trust_id": trust_id,
            "distribution_id": dist_id,
            "amount": target["amount"],
            "beneficiary": target["beneficiary"],
            "at": datetime.now(timezone.utc).isoformat(),
        }
    )
    return jsonify(
        {
            "ok": True,
            "message": f"Approved SGD {target['amount']:,.0f} to {target['beneficiary']} and wrote an audit event.",
        }
    )


@app.route("/trust/<trust_id>/decisions", methods=["POST"])
def log_decision(trust_id):
    trust = get_trust(trust_id)
    if not trust:
        return jsonify({"error": "Trust not found."}), 404

    payload = request.get_json(silent=True) or {}
    title = str(payload.get("title", "")).strip()
    note = str(payload.get("note", "")).strip()
    if not title or not note:
        return jsonify({"error": "Title and note are required."}), 400

    append_event(
        {
            "type": "decision_logged",
            "trust_id": trust_id,
            "title": title,
            "note": note,
            "actor": trust["officer"],
            "at": datetime.now(timezone.utc).isoformat(),
        }
    )
    return jsonify({"ok": True})


@app.route("/trust/<trust_id>/portal/request", methods=["POST"])
def portal_request(trust_id):
    trust = get_trust(trust_id)
    if not trust:
        return jsonify({"error": "Trust not found."}), 404

    payload = request.get_json(silent=True) or {}
    purpose = str(payload.get("purpose", "")).strip()
    notes = str(payload.get("notes", "")).strip()
    try:
        amount = float(payload.get("amount"))
    except (TypeError, ValueError):
        amount = 0

    if not purpose or amount <= 0:
        return jsonify({"error": "Purpose and a valid amount are required."}), 400

    append_event(
        {
            "type": "portal_distribution_request",
            "trust_id": trust_id,
            "purpose": purpose,
            "amount": amount,
            "notes": notes,
            "at": datetime.now(timezone.utc).isoformat(),
        }
    )
    return jsonify(
        {
            "ok": True,
            "message": "Request submitted to the trust officer queue for deed review.",
        }
    )


@app.route("/trust/request", methods=["POST"])
def trust_request():
    payload = request.get_json(silent=True) or {}

    full_name = str(payload.get("full_name", "")).strip()
    email = str(payload.get("email", "")).strip()
    company = str(payload.get("company", "")).strip()
    role = str(payload.get("role", "")).strip()
    documents = payload.get("documents") or []
    intended_use = str(payload.get("intended_use", "")).strip()
    nda_consent = bool(payload.get("nda_consent"))
    privacy_consent = bool(payload.get("privacy_consent"))

    if not full_name or not email or not company or not role:
        return jsonify({"error": "Identity details are incomplete."}), 400
    if "@" not in email or "." not in email.split("@")[-1]:
        return jsonify({"error": "Enter a valid email address."}), 400
    if not isinstance(documents, list) or not documents:
        return jsonify({"error": "Select at least one document."}), 400
    if not intended_use:
        return jsonify({"error": "Intended use is required."}), 400
    if not nda_consent or not privacy_consent:
        return jsonify({"error": "Required consents are missing."}), 400

    record = {
        "received_at": datetime.now(timezone.utc).isoformat(),
        "full_name": full_name,
        "email": email,
        "company": company,
        "role": role,
        "documents": documents,
        "urgency": str(payload.get("urgency", "standard")).strip() or "standard",
        "intended_use": intended_use,
        "nda_consent": nda_consent,
        "privacy_consent": privacy_consent,
        "user_agent": request.headers.get("User-Agent", ""),
    }

    REQUESTS_PATH.parent.mkdir(parents=True, exist_ok=True)
    with REQUESTS_PATH.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(record, ensure_ascii=True) + "\n")

    return jsonify(
        {
            "ok": True,
            "email": email,
            "message": "Request received. We aim to respond within one business day.",
        }
    )


@app.route("/get")
def get_bot_response():
    try:
        from chatbot import chatbot
    except Exception:
        return "Assistant is unavailable in this environment."

    user_text = request.args.get("msg")
    return str(chatbot.get_response(user_text))


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)

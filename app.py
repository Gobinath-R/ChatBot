import json
from datetime import datetime, timezone
from pathlib import Path

from flask import Flask, jsonify, render_template, request

app = Flask(__name__)
app.static_folder = "static"

REQUESTS_PATH = Path(__file__).resolve().parent / "data" / "trust_requests.jsonl"


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/trust")
def trust():
    return render_template("trust.html")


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

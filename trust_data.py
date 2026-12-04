"""Sample trust book for the TONA Trust Desk prototype (Singapore context)."""

from copy import deepcopy

TRUSTS = [
    {
        "id": "tan-family",
        "name": "Tan Family Irrevocable Trust",
        "short_name": "Tan Family",
        "type": "Irrevocable discretionary",
        "jurisdiction": "Singapore",
        "governing_law": "Singapore law",
        "status": "active",
        "compliance_score": 94,
        "officer": "A. Lim",
        "opened": "2019-04-12",
        "next_action": "Annual accounting draft",
        "next_due": "2026-12-15",
        "attention": "on_track",
        "value_sgd": 4280000,
        "currency": "SGD",
        "settlor": "Mei Tan",
        "protector": "Jonathan Wong",
        "beneficiaries": [
            {"name": "Sarah Tan", "role": "Primary beneficiary", "status": "Active"},
            {"name": "Michael Tan", "role": "Primary beneficiary", "status": "Active"},
            {"name": "Issue of Sarah Tan", "role": "Class beneficiary", "status": "Contingent"},
        ],
        "advisors": [
            {"name": "Harbor Wealth Advisory", "role": "Investment advisor"},
            {"name": "Apex Legal LLP", "role": "Counsel"},
        ],
        "assets": [
            {"name": "DBS Trust Cash Account", "class": "Cash", "value": 420000, "custodian": "DBS"},
            {"name": "Global Equity Mandate", "class": "Investments", "value": 2100000, "custodian": "Schroders"},
            {"name": "Orchard Road Unit Trust Interest", "class": "Property interest", "value": 1350000, "custodian": "Internal"},
            {"name": "Great Eastern Policy", "class": "Insurance", "value": 410000, "custodian": "Great Eastern"},
        ],
        "distributions": [
            {
                "id": "dist-tan-01",
                "beneficiary": "Sarah Tan",
                "purpose": "Education support",
                "amount": 25000,
                "requested": "2026-11-28",
                "status": "approved",
            },
            {
                "id": "dist-tan-02",
                "beneficiary": "Michael Tan",
                "purpose": "Medical expenses",
                "amount": 8500,
                "requested": "2026-10-02",
                "status": "paid",
            },
        ],
        "compliance": [
            {"item": "Annual trust accounting", "due": "2026-12-15", "status": "in_progress"},
            {"item": "KYC refresh — settlor", "due": "2027-02-01", "status": "scheduled"},
            {"item": "AML transaction monitoring", "due": "Ongoing", "status": "clear"},
            {"item": "Protector consent log review", "due": "2026-12-20", "status": "scheduled"},
        ],
        "documents": [
            {"name": "Trust Deed (executed)", "kind": "Governing", "updated": "2019-04-12", "access": "restricted"},
            {"name": "Deed of Appointment — Protector", "kind": "Governing", "updated": "2019-04-12", "access": "restricted"},
            {"name": "Q3 Investment Statement", "kind": "Statement", "updated": "2026-10-05", "access": "beneficiary"},
            {"name": "Source of Wealth file", "kind": "Compliance", "updated": "2025-11-18", "access": "internal"},
        ],
        "decisions": [
            {
                "date": "2026-11-30",
                "title": "Approved education distribution to Sarah Tan",
                "actor": "A. Lim",
                "note": "Within deed discretion; dual approval completed.",
            },
            {
                "date": "2026-09-12",
                "title": "Rebalanced equity mandate within IPS band",
                "actor": "Investment committee",
                "note": "Advisor recommendation accepted; protector notified.",
            },
        ],
        "portal": {
            "reported_value": 4280000,
            "notices": [
                {"title": "Q3 statement released", "date": "2026-10-05", "action": "Download"},
                {"title": "Education distribution approved", "date": "2026-11-30", "action": "View"},
            ],
            "open_requests": 0,
        },
    },
    {
        "id": "chen-dynasty",
        "name": "Chen Dynasty Trust",
        "short_name": "Chen Dynasty",
        "type": "Dynasty / reserved powers",
        "jurisdiction": "Singapore",
        "governing_law": "Singapore law",
        "status": "active",
        "compliance_score": 78,
        "officer": "R. Ong",
        "opened": "2021-08-03",
        "next_action": "Distribution SGD 25,000 — dual approval",
        "next_due": "2026-12-05",
        "attention": "approval",
        "value_sgd": 6125000,
        "currency": "SGD",
        "settlor": "Wei Chen",
        "protector": "Priya Nair",
        "beneficiaries": [
            {"name": "Elena Chen", "role": "Primary beneficiary", "status": "Active"},
            {"name": "Lucas Chen", "role": "Primary beneficiary", "status": "Active"},
        ],
        "advisors": [
            {"name": "Sterling Family Office", "role": "Family office"},
            {"name": "Northbridge Counsel", "role": "Counsel"},
        ],
        "assets": [
            {"name": "OCBC Segregated Cash", "class": "Cash", "value": 685000, "custodian": "OCBC"},
            {"name": "Asia Fixed Income Book", "class": "Investments", "value": 2410000, "custodian": "UOBKH"},
            {"name": "Private Equity Sleeve", "class": "Alternatives", "value": 1780000, "custodian": "External"},
            {"name": "Sentosa Holding Co. Shares", "class": "Private company", "value": 1250000, "custodian": "Internal"},
        ],
        "distributions": [
            {
                "id": "dist-chen-01",
                "beneficiary": "Elena Chen",
                "purpose": "Housing support",
                "amount": 25000,
                "requested": "2026-12-01",
                "status": "awaiting_approval",
            },
            {
                "id": "dist-chen-02",
                "beneficiary": "Lucas Chen",
                "purpose": "University fees",
                "amount": 42000,
                "requested": "2026-08-14",
                "status": "paid",
            },
        ],
        "compliance": [
            {"item": "Distribution dual approval", "due": "2026-12-05", "status": "action_needed"},
            {"item": "Source-of-funds confirmation — PE capital call", "due": "2026-12-08", "status": "in_progress"},
            {"item": "Sanctions rescreen — parties", "due": "2026-12-10", "status": "scheduled"},
            {"item": "Annual accounting", "due": "2027-01-31", "status": "scheduled"},
        ],
        "documents": [
            {"name": "Trust Deed + Schedules", "kind": "Governing", "updated": "2021-08-03", "access": "restricted"},
            {"name": "Letter of Wishes", "kind": "Governing", "updated": "2024-03-19", "access": "restricted"},
            {"name": "Housing distribution request pack", "kind": "Workflow", "updated": "2026-12-01", "access": "internal"},
            {"name": "Q3 Portfolio Report", "kind": "Statement", "updated": "2026-10-12", "access": "beneficiary"},
        ],
        "decisions": [
            {
                "date": "2026-12-01",
                "title": "Distribution request lodged — Elena Chen",
                "actor": "R. Ong",
                "note": "Awaiting second approver and protector acknowledgement.",
            }
        ],
        "portal": {
            "reported_value": 6125000,
            "notices": [
                {"title": "Housing distribution under review", "date": "2026-12-01", "action": "View status"},
                {"title": "Q3 portfolio report released", "date": "2026-10-12", "action": "Download"},
                {"title": "Trustee acceptance notice", "date": "2021-08-10", "action": "Acknowledge"},
            ],
            "open_requests": 1,
        },
    },
    {
        "id": "harbor-protector",
        "name": "Harbor Protector Trust",
        "short_name": "Harbor Protector",
        "type": "Reserved powers with protector",
        "jurisdiction": "Singapore",
        "governing_law": "Singapore law",
        "status": "active",
        "compliance_score": 71,
        "officer": "A. Lim",
        "opened": "2020-01-22",
        "next_action": "Source-of-wealth refresh",
        "next_due": "2026-12-04",
        "attention": "action_needed",
        "value_sgd": 2950000,
        "currency": "SGD",
        "settlor": "David Koh",
        "protector": "Isabel Koh",
        "beneficiaries": [
            {"name": "Isabel Koh", "role": "Life beneficiary", "status": "Active"},
            {"name": "Children of David Koh", "role": "Remainder class", "status": "Contingent"},
        ],
        "advisors": [{"name": "Metis Advisory", "role": "Investment advisor"}],
        "assets": [
            {"name": "Trust Operating Cash", "class": "Cash", "value": 310000, "custodian": "Standard Chartered"},
            {"name": "Balanced Mandate", "class": "Investments", "value": 1890000, "custodian": "Fullerton"},
            {"name": "Industrial REIT Units", "class": "Investments", "value": 750000, "custodian": "CDP"},
        ],
        "distributions": [
            {
                "id": "dist-har-01",
                "beneficiary": "Isabel Koh",
                "purpose": "Living expenses (quarterly)",
                "amount": 18000,
                "requested": "2026-11-01",
                "status": "paid",
            }
        ],
        "compliance": [
            {"item": "Source-of-wealth refresh — settlor", "due": "2026-12-04", "status": "action_needed"},
            {"item": "Protector veto register reconciliation", "due": "2026-12-12", "status": "scheduled"},
            {"item": "AML periodic review", "due": "2026-12-18", "status": "in_progress"},
        ],
        "documents": [
            {"name": "Trust Deed", "kind": "Governing", "updated": "2020-01-22", "access": "restricted"},
            {"name": "KYC / SOW pack", "kind": "Compliance", "updated": "2024-12-01", "access": "internal"},
            {"name": "Quarterly living distribution schedule", "kind": "Workflow", "updated": "2026-11-01", "access": "beneficiary"},
        ],
        "decisions": [
            {
                "date": "2026-11-02",
                "title": "Quarterly living distribution released",
                "actor": "A. Lim",
                "note": "Standing schedule under deed; no protector veto.",
            }
        ],
        "portal": {
            "reported_value": 2950000,
            "notices": [
                {"title": "Quarterly distribution paid", "date": "2026-11-02", "action": "View"},
                {"title": "Annual summary letter", "date": "2026-01-20", "action": "Download"},
            ],
            "open_requests": 0,
        },
    },
    {
        "id": "sterling-settlor",
        "name": "Sterling Settlor Trust",
        "short_name": "Sterling Settlor",
        "type": "Revocable settlor-directed",
        "jurisdiction": "Singapore",
        "governing_law": "Singapore law",
        "status": "active",
        "compliance_score": 91,
        "officer": "M. Teo",
        "opened": "2023-05-09",
        "next_action": "Beneficiary notice pack",
        "next_due": "2026-12-09",
        "attention": "in_review",
        "value_sgd": 1875000,
        "currency": "SGD",
        "settlor": "Priya Nair",
        "protector": "—",
        "beneficiaries": [
            {"name": "Arjun Nair", "role": "Primary beneficiary", "status": "Active"},
            {"name": "Ananya Nair", "role": "Primary beneficiary", "status": "Active"},
        ],
        "advisors": [{"name": "Sterling Family Office", "role": "Family office"}],
        "assets": [
            {"name": "Cash Reserve", "class": "Cash", "value": 275000, "custodian": "UOB"},
            {"name": "Core Portfolio", "class": "Investments", "value": 1600000, "custodian": "iFAST"},
        ],
        "distributions": [],
        "compliance": [
            {"item": "Beneficiary notice pack", "due": "2026-12-09", "status": "in_progress"},
            {"item": "Fee invoice Q4", "due": "2026-12-20", "status": "scheduled"},
            {"item": "Ongoing sanctions screening", "due": "Ongoing", "status": "clear"},
        ],
        "documents": [
            {"name": "Revocable Trust Deed", "kind": "Governing", "updated": "2023-05-09", "access": "restricted"},
            {"name": "Draft beneficiary notice pack", "kind": "Workflow", "updated": "2026-12-02", "access": "internal"},
        ],
        "decisions": [
            {
                "date": "2026-12-02",
                "title": "Prepared beneficiary notice pack for review",
                "actor": "M. Teo",
                "note": "Pending counsel review before release.",
            }
        ],
        "portal": {
            "reported_value": 1875000,
            "notices": [
                {"title": "Welcome pack & access guide", "date": "2023-05-15", "action": "Download"},
            ],
            "open_requests": 0,
        },
    },
]


def list_trusts():
    return deepcopy(TRUSTS)


def get_trust(trust_id: str):
    for trust in TRUSTS:
        if trust["id"] == trust_id:
            return deepcopy(trust)
    return None


def portfolio_stats(trusts=None):
    book = trusts if trusts is not None else TRUSTS
    awaiting = 0
    action_needed = 0
    for trust in book:
        if any(d.get("status") == "awaiting_approval" for d in trust.get("distributions", [])):
            awaiting += 1
        if trust.get("attention") == "action_needed":
            action_needed += 1
    avg = round(sum(t["compliance_score"] for t in book) / len(book)) if book else 0
    aum = sum(t["value_sgd"] for t in book)
    return {
        "trust_count": len(book),
        "open_tasks": awaiting + action_needed + 14,
        "awaiting_approval": awaiting,
        "action_needed": action_needed,
        "compliance_avg": avg,
        "aum_sgd": aum,
    }

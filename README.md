# TONA Trust Desk / ChatBot

Flask prototype for a Singapore-context trustee business:

- `/trust` — Trust Desk portfolio (officer software)
- `/trust/<id>` — Trust workspace (parties, assets, distributions, compliance, documents)
- `/trust/<id>/portal` — Beneficiary portal view
- `/trust/center` — Public Trust Center + document request form
- `/` — Existing assistant chat UI

Sample trust book data lives in `trust_data.py`. Desk actions append audit events to `data/trust_events.jsonl`.

## Run locally

```bash
pip install flask
python3 app.py
```

Open [http://127.0.0.1:5000/trust](http://127.0.0.1:5000/trust).

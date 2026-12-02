# TONA / ChatBot

Flask app with:

- `/` — existing assistant chat UI
- `/trust` — TONA Trust Center (fiduciary standards, compliance, secure document request form)
- `POST /trust/request` — stores access requests in `data/trust_requests.jsonl`

## Run locally

```bash
pip install flask
python app.py
```

Open [http://127.0.0.1:5000/trust](http://127.0.0.1:5000/trust).

The chat assistant still depends on ChatterBot (`chatbot.py`) when that package is available.

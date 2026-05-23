# Intake Copilot — Prototype

What this is: the **minimum runnable demo** we show on validation calls. Not production. Not deployed. The point is to make the workflow concrete on a screen-share so partners can react to something specific.

## What it does

1. Accepts an inbound lead as JSON at `POST /intake`.
2. Runs the lead through an LLM-backed qualifier configured by a YAML rules file (per-firm attorney rules).
3. Returns a structured qualification result + drafted engagement-packet outline.
4. Logs the round-trip to a local JSONL file so we can replay/demo without re-hitting the model.

## Run it

```bash
cd product
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# Demo mode — no API key needed, uses a stub qualifier
FAKE_MODE=1 uvicorn app:app --reload

# Real mode — requires ANTHROPIC_API_KEY
export ANTHROPIC_API_KEY=sk-ant-...
uvicorn app:app --reload
```

Hit it:

```bash
curl -X POST http://localhost:8000/intake \
  -H 'Content-Type: application/json' \
  -d @sample_lead.json
```

## What's in scope for the prototype

- One endpoint, one model call, one rules file.
- Sample data files committed so demos are reproducible.
- "Fake mode" so we can demo on a plane.

## What is explicitly out of scope until we have a paying customer

- Auth, multi-tenant data isolation, audit logging, compliance hooks.
- Twilio voice/SMS integration. Stubbed via JSON for now; wire up only after a pilot is signed and the firm has provided their Twilio numbers.
- CMS integrations (Filevine, Litify, CASEpeer). Same — wire up per pilot.
- A frontend dashboard. Will be a screen-share-only Streamlit page until M3.
- A database. Stick with JSONL files; the demo doesn't need persistence.

## Files

```
product/
  app.py                    FastAPI app
  qualifier.py              LLM-backed (or stub) qualifier
  packet.py                 Engagement packet drafter
  rules/
    sample_pi_firm.yaml     Example attorney rules
  templates/
    engagement_packet.md    Templated retainer + intake letter
  sample_lead.json          Example inbound lead
  logs/
    .gitkeep                Intake transcripts (JSONL) — gitignored runtime
  requirements.txt
  .env.example
```

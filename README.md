# Reach

GRODT. The goal is simple: become a US-dollar multi-millionaire.

## The bet

Bootstrapped vertical AI SaaS for plaintiff personal-injury law firms. Wedge product is **Intake Copilot** — an AI agent that picks up inbound leads 24/7, qualifies against attorney-defined rules, and drafts the engagement packet. Target: $5M ARR or $5M LOI within 36 months.

The thesis lives in [`STRATEGY.md`](./STRATEGY.md). Read it first.

## Where things live

| Path | What's there |
|---|---|
| [`STRATEGY.md`](./STRATEGY.md) | The thesis. Updated only after milestone reviews. |
| [`LOG.md`](./LOG.md) | Append-only journal of what's shipped. Newest at top. |
| [`gtm/`](./gtm/) | Ideal customer profile, cold outbound, prospect sourcing, demo script. |
| [`research/`](./research/) | Interview script, competitor teardown, interview notes (one file per firm). |
| [`ops/`](./ops/) | Pilot agreement, finance model, week-by-week founder checklist. |
| [`product/`](./product/) | Intake Copilot prototype (FastAPI + Anthropic SDK) and landing page. |

## What to do Monday morning

[`ops/week-1-to-4.md`](./ops/week-1-to-4.md). Day-by-day. No more reading.

## How to run the prototype

```bash
cd product
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
FAKE_MODE=1 uvicorn app:app --reload
# in another shell:
curl -X POST http://localhost:8000/intake \
  -H 'Content-Type: application/json' \
  -d "{\"lead\": $(cat sample_lead.json)}" | jq .
```

For live mode set `ANTHROPIC_API_KEY` and unset `FAKE_MODE`.

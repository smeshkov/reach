"""Intake Copilot — FastAPI prototype.

Single endpoint, single workflow:
  POST /intake  -> qualification result + drafted engagement packet (markdown)

This is a demo. Not production. See product/README.md.
"""

from __future__ import annotations

import json
import os
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

try:
    from dotenv import load_dotenv  # type: ignore
    load_dotenv()
except ImportError:
    pass

from packet import render_packet
from qualifier import load_rules, qualify

BASE = Path(__file__).resolve().parent
RULES_PATH = BASE / os.getenv("RULES_PATH", "rules/sample_pi_firm.yaml")
TEMPLATE_PATH = BASE / os.getenv("TEMPLATE_PATH", "templates/engagement_packet.md")
LOG_PATH = BASE / os.getenv("LOG_PATH", "logs/intake.jsonl")

app = FastAPI(
    title="Intake Copilot (prototype)",
    description="Demo-only. Qualifies inbound PI leads and drafts an engagement packet.",
    version="0.0.1",
)


class IntakeRequest(BaseModel):
    lead: dict[str, Any]


class IntakeResponse(BaseModel):
    qualification: dict[str, Any]
    engagement_packet_markdown: str | None
    processed_at: str


@app.get("/")
def root() -> dict[str, str]:
    return {
        "service": "intake-copilot",
        "status": "ok",
        "mode": "fake" if os.getenv("FAKE_MODE") == "1" else "live",
        "rules": str(RULES_PATH.name),
    }


@app.post("/intake", response_model=IntakeResponse)
def intake(req: IntakeRequest) -> IntakeResponse:
    lead = req.lead
    if not isinstance(lead, dict) or "claimant" not in lead:
        raise HTTPException(status_code=400, detail="lead must include 'claimant' object")

    try:
        rules = load_rules(str(RULES_PATH))
    except FileNotFoundError:
        raise HTTPException(status_code=500, detail=f"rules file not found at {RULES_PATH}")

    result = qualify(lead, rules)

    packet_md: str | None = None
    if result.decision != "decline":
        try:
            template = TEMPLATE_PATH.read_text()
        except FileNotFoundError:
            raise HTTPException(status_code=500, detail=f"template not found at {TEMPLATE_PATH}")
        packet_md = render_packet(template, lead, result, rules)

    processed_at = datetime.now(timezone.utc).isoformat(timespec="seconds")

    # Append to logs/intake.jsonl for demo replay.
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)
    with LOG_PATH.open("a") as f:
        f.write(
            json.dumps(
                {
                    "processed_at": processed_at,
                    "lead": lead,
                    "qualification": result.to_dict(),
                    "packet_drafted": packet_md is not None,
                }
            )
            + "\n"
        )

    return IntakeResponse(
        qualification=result.to_dict(),
        engagement_packet_markdown=packet_md,
        processed_at=processed_at,
    )


@app.get("/healthz")
def healthz() -> dict[str, str]:
    return {"status": "ok"}

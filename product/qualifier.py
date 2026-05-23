"""LLM-backed (or stub) lead qualifier.

For the prototype this is intentionally minimal:
- One LLM call.
- Structured JSON output enforced by prompt.
- Fake-mode path returns a deterministic result so demos don't depend on the API.

The real production version splits this into: deterministic rule pass (Python),
LLM extraction pass (model), and LLM reasoning pass (model). We don't need that
yet — the prototype just has to be convincing on a screen-share.
"""

from __future__ import annotations

import json
import os
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any

import yaml

try:
    import anthropic  # type: ignore
except ImportError:  # pragma: no cover - optional in fake mode
    anthropic = None  # type: ignore


SYSTEM_PROMPT = """You are an intake-qualification assistant working for a US plaintiff-side personal injury law firm.

You will be given:
1. The firm's qualification rules (YAML).
2. A single inbound lead (JSON).

Your job: evaluate the lead against the firm's rules and return a structured JSON result. Do not return prose. Do not include legal advice. Do not promise outcomes.

Output JSON schema (no markdown fences, no commentary):
{
  "score": <int 0-100>,
  "tier": "A" | "B" | "C" | "D",
  "decision": "accept" | "decline" | "needs_review",
  "disqualifiers_triggered": [<string>, ...],
  "strength_signals": [<string>, ...],
  "concerns": [<string>, ...],
  "attorney_summary": "<2-4 sentence neutral case summary for attorney review>",
  "summary_one_liner": "<one short phrase describing the matter>",
  "recommended_attorney_call_window": "<e.g., 'within 1 hour' | 'same business day'>",
  "liability_assessment": "<brief preliminary view, e.g., 'clear liability — rear-end by commercial vehicle'>"
}

Rules:
- If ANY hard disqualifier triggers, decision = "decline" and tier = "D".
- Be conservative. When in doubt between accept and needs_review, choose needs_review.
- Never recommend communicating with insurance on the firm's behalf — note in 'concerns' if claimant has spoken to an adjuster.
- Respect state-specific notes in the rules file.
"""


@dataclass
class QualificationResult:
    score: int
    tier: str
    decision: str
    disqualifiers_triggered: list[str]
    strength_signals: list[str]
    concerns: list[str]
    attorney_summary: str
    summary_one_liner: str
    recommended_attorney_call_window: str
    liability_assessment: str

    def to_dict(self) -> dict[str, Any]:
        return self.__dict__.copy()


def load_rules(path: str) -> dict[str, Any]:
    with open(path, "r") as f:
        return yaml.safe_load(f)


def qualify(lead: dict[str, Any], rules: dict[str, Any]) -> QualificationResult:
    """Route to fake or real qualifier based on env."""
    if os.getenv("FAKE_MODE") == "1" or anthropic is None:
        return _fake_qualify(lead, rules)
    return _llm_qualify(lead, rules)


def _llm_qualify(lead: dict[str, Any], rules: dict[str, Any]) -> QualificationResult:
    client = anthropic.Anthropic()  # picks up ANTHROPIC_API_KEY
    user_msg = (
        "Firm qualification rules (YAML):\n```yaml\n"
        + yaml.safe_dump(rules)
        + "\n```\n\nInbound lead (JSON):\n```json\n"
        + json.dumps(lead, indent=2)
        + "\n```\n\nReturn the JSON result and nothing else."
    )
    resp = client.messages.create(
        model="claude-sonnet-4-5",
        max_tokens=1024,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": user_msg}],
    )
    text = "".join(b.text for b in resp.content if getattr(b, "type", None) == "text").strip()
    # Strip accidental fences just in case.
    if text.startswith("```"):
        text = text.strip("`")
        if text.lower().startswith("json"):
            text = text[4:].strip()
    data = json.loads(text)
    return QualificationResult(**data)


def _fake_qualify(lead: dict[str, Any], rules: dict[str, Any]) -> QualificationResult:
    """Deterministic stub for demos without an API key.

    Simple heuristic:
    - SOL check (TX is 2 years for PI).
    - State match.
    - Commercial vehicle + police report + treatment within 72hr = strong.
    """
    incident = lead.get("incident", {})
    treatment = lead.get("medical_treatment", {})
    insurance = lead.get("insurance_posture", {})

    disqualifiers: list[str] = []
    score = 30  # baseline
    signals: list[str] = []
    concerns: list[str] = []

    firm_state = rules.get("firm", {}).get("state", "TX")
    if incident.get("state") != firm_state:
        disqualifiers.append(f"incident state {incident.get('state')} != firm state {firm_state}")

    # SOL — 2 years for TX PI; assume rules file is authoritative for the prototype.
    try:
        incident_date = datetime.fromisoformat(incident["date"]).replace(tzinfo=timezone.utc)
        age_days = (datetime.now(timezone.utc) - incident_date).days
        if age_days > 730:
            disqualifiers.append("statute of limitations likely expired (>2yr)")
    except (KeyError, ValueError):
        concerns.append("incident date missing or unparseable")

    if incident.get("commercial_vehicle"):
        score += 20
        signals.append("commercial vehicle involvement")
    if incident.get("police_report"):
        score += 10
        signals.append("police report on file")
    if treatment.get("ER_visit"):
        score += 15
        signals.append("ER visit on day of incident")
    if treatment.get("treatment_ongoing"):
        score += 10
        signals.append("ongoing medical treatment")
    if incident.get("primary_fault") == "other_driver":
        score += 10
        signals.append("other driver primarily at fault")
    if insurance.get("claimant_has_uim"):
        score += 5
        signals.append("UIM coverage present")
    if insurance.get("spoken_to_adjuster"):
        concerns.append("claimant already spoke to insurance adjuster — verify no recorded statement given")

    if lead.get("represented_by_other_counsel"):
        disqualifiers.append("already represented by other counsel")

    score = max(0, min(100, score))

    if disqualifiers:
        tier, decision, window = "D", "decline", "n/a"
    elif score >= 70:
        tier, decision, window = "A", "accept", "within 1 hour"
    elif score >= 40:
        tier, decision, window = "B", "accept", "same business day"
    elif score >= 20:
        tier, decision, window = "C", "needs_review", "within 24 hours"
    else:
        tier, decision, window = "D", "decline", "n/a"

    summary_one = lead.get("narrative", "").split(".")[0][:120] or "PI inquiry"
    attorney_summary = (
        f"Prospective claimant {lead.get('claimant', {}).get('name', '(unnamed)')} reports a "
        f"{incident.get('type', 'PI incident')} on {incident.get('date', '(unknown date)')} in "
        f"{incident.get('city', '(unknown city)')}, {incident.get('state', '?')}. "
        f"{'Commercial-vehicle' if incident.get('commercial_vehicle') else 'Non-commercial'} matter; "
        f"{'police report on file; ' if incident.get('police_report') else ''}"
        f"{'ongoing treatment; ' if treatment.get('treatment_ongoing') else ''}"
        f"preliminary tier {tier}."
    )

    return QualificationResult(
        score=score,
        tier=tier,
        decision=decision,
        disqualifiers_triggered=disqualifiers,
        strength_signals=signals,
        concerns=concerns,
        attorney_summary=attorney_summary,
        summary_one_liner=summary_one,
        recommended_attorney_call_window=window,
        liability_assessment=(
            "Preliminary view: clear liability"
            if incident.get("primary_fault") == "other_driver" and incident.get("police_report")
            else "Liability requires verification"
        ),
    )

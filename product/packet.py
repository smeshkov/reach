"""Engagement-packet drafter.

Fills the markdown template in templates/engagement_packet.md with values from the
lead + qualification result. Minimal templating (str.replace) is fine for a demo —
we don't need Jinja yet.
"""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

from qualifier import QualificationResult


def _bullets(items: list[str], empty: str = "_None._") -> str:
    if not items:
        return empty
    return "\n".join(f"- {x}" for x in items)


def render_packet(
    template: str,
    lead: dict[str, Any],
    result: QualificationResult,
    rules: dict[str, Any],
) -> str:
    claimant = lead.get("claimant", {})
    incident = lead.get("incident", {})
    treatment = lead.get("medical_treatment", {})
    insurance = lead.get("insurance_posture", {})

    fields: dict[str, str] = {
        "claimant_name": claimant.get("name", "(unknown)"),
        "claimant_first_name": claimant.get("name", "there").split(" ")[0],
        "firm_name": rules.get("firm", {}).get("name", "(firm)"),
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "lead_id": str(lead.get("lead_id", "(no id)")),
        "tier": result.tier,
        "score": str(result.score),
        "attorney_summary": result.attorney_summary,
        "incident_date": str(incident.get("date", "(unknown)")),
        "incident_state": str(incident.get("state", "(unknown)")),
        "practice_area": str(incident.get("type", "(unknown)")),
        "injuries": ", ".join(lead.get("injuries_reported", [])) or "(none reported)",
        "medical_treatment": (
            f"ER: {'yes' if treatment.get('ER_visit') else 'no'}; "
            f"follow-up: {treatment.get('follow_up_provider', 'none')}; "
            f"ongoing: {'yes' if treatment.get('treatment_ongoing') else 'no'}"
        ),
        "police_report": "yes" if incident.get("police_report") else "no",
        "insurance_notes": (
            f"adjuster contact: {'yes' if insurance.get('spoken_to_adjuster') else 'no'}; "
            f"recorded statement: {'yes' if insurance.get('given_recorded_statement') else 'no'}; "
            f"UIM: {'yes' if insurance.get('claimant_has_uim') else 'unknown'}"
        ),
        "liability_assessment": result.liability_assessment,
        "strength_signals_bullets": _bullets(result.strength_signals),
        "concerns_bullets": _bullets(result.concerns, "_No concerns flagged._"),
        "summary_one_liner": result.summary_one_liner,
        "paralegal_name": "(paralegal)",
        "recommended_attorney_call_window": result.recommended_attorney_call_window,
        "state_bar_disclosures": rules.get("engagement_packet", {}).get(
            "state_specific_disclosures", ""
        ),
        "bar_disclaimer": rules.get("firm", {}).get("bar_disclaimer", "").strip(),
    }

    out = template
    for key, val in fields.items():
        out = out.replace("{{" + key + "}}", val)
    return out

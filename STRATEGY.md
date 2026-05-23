# Reach — Strategy

**Goal:** USD multi-millionaire ($5M+ net worth).
**Definition of done:** $5M cash + liquid assets, or $5M+ in confirmed enterprise value (acquisition offer, equity round, or trailing 24mo cashflow × 5).
**Time horizon:** 36 months. Re-evaluate at month 12 and month 24.

---

## The honest math

"Make me rich" is not a tactic. It's an outcome. We need a vehicle whose ceiling is $5M+ and whose ramp is realistic for a solo operator with AI leverage.

Eliminating non-starters first:

| Vehicle | Ceiling | Solo-feasible | Verdict |
|---|---|---|---|
| W-2 salary | Capped | Yes | Too slow. Out. |
| Consulting hours | ~$1M/yr ceiling | Yes | Cash cow, not wealth. Side-quest only. |
| Trading own capital | Unbounded but high variance | Yes | Negative expected value without edge. Out. |
| Content/creator | $5M+ but slow | Yes | 3-5 year horizon. Side-quest. |
| Venture-scale startup w/ VC | $50M+ | No — needs team | Out as primary. |
| **Bootstrapped vertical SaaS** | **$5-50M** | **Yes** | **Primary bet.** |
| Acquire SMB and run it | $5-20M | Marginal | Backup if primary stalls 12mo. |

**Primary bet: Bootstrapped vertical AI SaaS, sold productized-service first.**

Why this and not "another SaaS":
- AI tooling has collapsed solo dev productivity → 1-person companies hitting $1M+ ARR is now common, not exotic.
- Vertical (one industry, one workflow) beats horizontal — less competition, higher WTP, faster word-of-mouth.
- Productized service first means revenue in weeks instead of 12 months of pre-revenue building. We learn the workflow by doing it.
- SaaS conversion gives the multiple needed for an exit at $5M+.

---

## The vertical

Criteria for picking the niche (all must be true):
1. **High $ per transaction** in the buyer's business → they tolerate $500-5000/mo software.
2. **Document- or text-heavy workflow** → LLMs have a real edge.
3. **Fragmented buyer market** (no 800-lb gorilla) → solo founder can win deals.
4. **Existing software is bad or absent** → low switching cost from "spreadsheet + email."
5. **Reachable by cold outbound** → no consumer marketing budget needed.

**Committed niche: AI case-intake & document triage for plaintiff-side law firms (personal injury and mass tort).**

Why this niche specifically:
- PI firms run on lead volume; intake done by humans 24/7; each missed call is a $20k+ lost case. WTP is enormous.
- Mass tort firms onboard *thousands* of claimants per matter → per-customer ACV scales naturally.
- Document review (medical records, police reports, discovery) is the most LLM-native task in legal.
- Buyer is the managing partner — 1 person, decisive, writes checks.
- Existing tools (Filevine, Litify, CASEpeer) are CRMs, not AI workflows. We complement, not replace.

Runner-up niches kept in reserve: SMB bookkeeping reconciliation; title/lien search automation; clinical-trial site coordinator workflows. Switch only if the PI bet has not produced a paying pilot by month 4.

---

## Product wedge

Single product, single workflow, single buyer persona. No platform talk.

**Wedge: "Intake Copilot" — an AI agent that handles inbound lead intake (web form + missed call follow-up + SMS) for PI law firms, qualifies the case under attorney-defined rules, and drafts the engagement packet within 5 minutes of first contact.**

- Replaces a $40k/yr intake specialist or a $3/lead outsourced call center.
- Sold at $1,500-3,000/mo per firm. Target ACV: $30k/yr.
- Path to first $1M ARR: ~35 firms. Path to $5M ARR: ~170 firms. There are ~50,000 PI firms in the US.

After wedge lands, expand into: medical-records summarization, demand-letter drafting, settlement-value prediction. Each is a $1-2k/mo add-on.

---

## Milestones (the scoreboard)

| # | Milestone | Target date (months from start) | Definition of done |
|---|---|---|---|
| M1 | Problem validated | +1 | 15 PI managing-partner conversations, written notes, 3 say "I would pay for this" |
| M2 | First paying pilot | +3 | 1 firm paying ≥ $1k/mo, signed order form |
| M3 | $10k MRR | +6 | 5-7 paying customers, churn < 1 in 6 mo |
| M4 | $50k MRR | +12 | ~20 customers, repeatable acquisition channel |
| M5 | $250k MRR ($3M ARR) | +24 | ~100 customers, first hire (sales or eng), gross margin > 70% |
| M6 | Exit-ready | +36 | $5M+ ARR OR signed LOI at $5M+ valuation |

Monthly review of the scoreboard. Miss two consecutive milestones by >50% → trigger pivot review.

---

## What I (Claude) will do in this repo

This is the execution layer. The repo will contain:

1. **`/product`** — the Intake Copilot codebase. Backend agent, integrations (Twilio for SMS/voice, web form embed, email), attorney-facing dashboard.
2. **`/gtm`** — outbound scripts, ICP research, prospect list, demo script, pricing page copy, objection-handling doc.
3. **`/ops`** — finance model, cap table (stays simple — solo founder), contracts (MSA, pilot agreement, DPA template).
4. **`/research`** — interview notes, competitor teardowns, regulatory notes (advertising rules vary by state bar).
5. **`STRATEGY.md`** (this file) — the thesis. Updated only after a milestone review.
6. **`LOG.md`** — append-only journal of what shipped, what was learned, what changed.

The next concrete steps after this doc lands:
- Scaffold `/product` with a working prototype: web form → LLM qualifier → SMS to prospect → drafted engagement packet to attorney.
- Draft `/gtm/icp.md` — ideal customer profile and source lists (state bar directories, Justia, Avvo, Lawyers.com).
- Draft `/gtm/outbound.md` — first 20 cold emails ready to send.

---

## Non-negotiables

- **No vanity work.** Every commit either gets us closer to a paying customer or removes a blocker. Refactors without revenue justification are forbidden until M3.
- **Distribution > product** until M2. If the inbox is empty, build the inbox before building features.
- **Talk to buyers weekly.** No exceptions. Building blind is the #1 failure mode.
- **Concentrate, don't diversify.** No second product, no second vertical, until M4.
- **Ship weekly.** Even if it's just one outbound campaign or one prototype screen.

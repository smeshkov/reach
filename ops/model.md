# Finance Model — 36-Month Path to $5M

A simple, conservative spreadsheet model in narrative form. The point isn't precision (no startup model is right); it's to make the assumptions visible so we know which ones to attack.

## Top-line plan

Bootstrapped. No outside capital unless an unforced strategic round shows up after M4. Founder takes minimal salary for the first 12 months ($60k draw to cover personal runway), market salary from month 13.

## Pricing & ACV assumptions

| Segment | Monthly | Annual ACV |
|---|---|---|
| Pilot | $1,500 | $18,000 |
| Standard small PI firm (5–14 attys) | $2,500 | $30,000 |
| Standard mid PI firm (15–30 attys) | $3,500 | $42,000 |
| Mass-tort campaign add-on | $10–25k | $120–300k |

Blended target ACV at scale: **~$36k**. Conservative.

## Cost assumptions

Per-customer COGS (monthly):
- LLM inference (intake + drafting): ~$80/mo at modest volume (~300 leads/mo). Scales with usage but caps at ~$300/mo for high-volume firms.
- Telephony (Twilio SMS + voice): ~$50/mo blended.
- Email + transactional infra: ~$15/mo.
- Misc cloud (compute, storage, observability): ~$25/mo.
- **Total per-customer COGS: ~$170/mo, ~$300/mo for high-volume.**
- Gross margin at standard pricing: **~88%** (steady-state). This is the SaaS multiple-justifying number.

Fixed monthly burn (founder + tools), pre-hires:
- Founder draw: $5,000/mo (months 1–12), $12,000/mo (months 13+).
- Software stack (Apollo, Hunter, GSuite, Notion, Linear, GitHub, Stripe, AWS, Sentry, etc.): ~$1,500/mo.
- Outbound: ~$500/mo (verification, secondary domains, occasional tools).
- Legal/accounting: ~$500/mo blended.
- **Pre-hire fixed: ~$7,500/mo months 1–12, ~$14,500/mo months 13+.**

## The 36-month track (conservative case)

| Month | Customers | MRR | ARR | Notes |
|---|---:|---:|---:|---|
| 1 | 0 | $0 | $0 | M1: 15 validation calls in flight |
| 3 | 1 (pilot) | $1.5k | $18k | M2 hit |
| 6 | 6 (mix pilot + standard) | $12k | $144k | M3 hit ($10k MRR target) |
| 9 | 12 | $26k | $312k | First mass-tort conversation in pipeline |
| 12 | 22 | $55k | $660k | **M4 hit ($50k MRR target).** Founder switches to market salary. |
| 15 | 35 | $95k | $1.14M | First hire: AE or SDR. |
| 18 | 55 | $155k | $1.86M | First mass-tort customer ($15k/mo). |
| 21 | 75 | $215k | $2.58M | Second hire: full-stack eng. |
| 24 | 95 | $275k | $3.3M | **M5 hit ($3M ARR target).** |
| 27 | 115 | $335k | $4.0M | Second mass-tort. |
| 30 | 135 | $400k | $4.8M | First inbound acquisition interest typically lands here. |
| 33 | 155 | $465k | $5.6M | |
| 36 | 175 | $525k | $6.3M | **M6 hit.** Exit-ready: $5M+ ARR with strong unit economics. |

Driver assumptions:
- Net-new customers per month grows from 1 → 7 over 36 months as outbound + referrals compound.
- Logo churn: 4% annual after first 90 days (PI firms are sticky once switched). Within first 90 days, ~15% pilot-to-paid drop-off baked in.
- Net revenue retention: 110% by month 18 from add-ons (medical-records summarization, demand drafting).

## Cash position

Founder personal runway needed to cover months 1–6 of ~$45k draws plus tooling: **~$50k personal capital** before month-1 if going zero-revenue.

By M3 ($12k MRR), monthly revenue covers fixed burn except founder draw. By M6, the business is profitable on a cash basis.

Total cash burn under the conservative plan, months 1–12: ~$60k (after revenue offset). Bootstrappable without raising.

## Exit math at M6

At month 36, $6.3M ARR, ~88% gross margin, ~30% net margin (after first 2 hires):
- **SaaS comps:** vertical SaaS with PI compliance moat typically trades 5–8× ARR in private M&A as of 2025 comps. Range: **$31M–$50M enterprise value.**
- **Strategic buyer pool:** Filevine, Litify, AffiniPay (CASEpeer owner), Smith.ai, Thomson Reuters, LexisNexis, AffiniPay, larger PI rollups.
- **Conservative exit at $5M ARR (M5):** 3–4× ARR even in a stressed M&A market = **$15–20M.** Founder takes home $10M+ assuming sole ownership, well above the $5M goal.

The math says: hitting M4 ($50k MRR) is the binary outcome that determines whether the goal is achievable. Everything after M4 is execution.

## The downside case

If we miss M4 by 50% (only $25k MRR at month 12) and the trajectory continues at that reduced pace:
- M6 lands at ~$3M ARR, $9–15M exit. Still goal-achieving.
- M4 miss by 90% (still under $10k MRR at month 12) = trigger pivot review. Options: rebuild GTM, pivot to mass-tort-only, or shut down and try a different vertical.

## Sensitivity — the 3 numbers that move everything

If we move only one lever, in priority order:

1. **Net new customers per month at month 12.** Goal: 3–5. Below 2 = the GTM motion isn't working. Above 5 = consider raising prices.
2. **Pilot-to-paid conversion rate.** Goal: ≥ 70%. Below 50% = the product isn't delivering, fix retention before adding marketing.
3. **Blended ACV.** Goal: $30k+. Below $20k = the wedge is too small; need to attach the second product (medical-records summarization) faster.

## What this model ignores (be honest)

- Founder burnout / opportunity cost / personal life. Real, just not in the spreadsheet.
- A category killer entrant in months 1–18. Track via `competitors.md`.
- Macro: AI cost inflation/deflation. We assume LLM unit costs trend down or flat — they have for 3 years; assume that continues.
- State bar regulatory shock around AI in legal. Low probability but high impact. Hedge by being conservative on autonomous outbound (always human-approved during Pilot).

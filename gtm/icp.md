# Ideal Customer Profile — Intake Copilot

## Who we sell to

**Buyer persona:** Managing partner or COO of a plaintiff-side personal injury law firm.

**Firm shape (the sweet spot):**
- **Size:** 5–30 attorneys (sweet spot 8–15). Big enough to feel intake pain. Small enough that the managing partner makes the buying decision and can sign within a week.
- **Practice mix:** ≥ 70% personal injury (auto, slip-and-fall, premises, trucking). Pure PI firms convert best; "we do PI plus a little family law" is acceptable; general practice is not a fit.
- **Lead volume:** 100–1,000 inbound leads per month. Below 100, ROI is hard to argue. Above 1,000, they've usually already built or bought something custom.
- **Marketing spend:** Spending $20k+/month on lead gen (LSAs, paid search, TV, billboards). High lead cost = high pain per missed lead = high WTP.
- **Geo:** US-only, English-only at v1. Concentrate first in TX, FL, GA, CA, NY — top PI advertising markets. Add Spanish for FL/TX/CA in v2.

**Mass-tort firms** (e.g., camp lejeune, hair relaxer, talc, social media MDLs) are a secondary ICP — same intake mechanics, but with 100× the lead volume during a campaign. Land one and ACV jumps to $10–25k/mo. Pursue after we have 3 PI firm references.

## Why they buy (the pain)

In priority order, based on industry surveys and firm-published intake metrics:

1. **Speed-to-lead.** Industry data: contacting a lead within 5 minutes is ~21× more likely to qualify than within 30 minutes. Most firms touch leads in 30+ minutes nights/weekends. Each delayed lead → $20k+ expected case value walks to the next billboard.
2. **24/7 coverage cost.** Either pay a $40–60k/yr intake specialist (and still miss nights), or pay a call-center $3–8/lead with mediocre conversion. Neither is good.
3. **Qualification consistency.** Junior intake staff misqualify cases — both false positives (waste attorney time) and false negatives (lose good cases). Attorney-defined rules applied uniformly = real money.
4. **Engagement-packet turnaround.** From "yes" to signed retainer averages 24–72 hours. Each hour bleeds cases to faster competitors. Auto-generated engagement packet within minutes = direct conversion lift.
5. **Marketing-spend attribution.** Most firms can't answer "what's our CPL by source, segmented by qualified vs. unqualified?" Built-in reporting is a wedge into the CMO conversation.

## Signals a firm is hot

Use these to prioritize the prospect list — top quartile gets cold called, rest get email-only sequence.

- Running Google Ads for `[city] personal injury lawyer` (check Google Ads transparency).
- Active on Local Service Ads (Google Guaranteed badge in search).
- Billboards / TV ads visible on Justia or local press coverage.
- Recent hiring of "intake specialist" or "client services coordinator" in last 90 days (LinkedIn).
- Bad reviews mentioning "no one called me back" / "took forever to respond" (Google reviews, Yelp).
- Firm uses Filevine, Litify, or CASEpeer (visible in job postings, case studies). Means they buy software and have integration capacity.
- Posting AAJ / state PI association content on LinkedIn — actively engaged in the community.

## Disqualifiers (do not pursue at v1)

- Defense firms. Different workflow, different buyer, different sales motion.
- Solo practitioners. Too small to justify $1.5k/mo and slow to make decisions.
- BigLaw / AmLaw 200. Wrong buyer (procurement, IT, infosec gauntlet). Long sales cycle.
- Firms in jurisdictions with restrictive solicitation rules where AI outreach is unsettled (revisit after legal review).
- Firms whose intake is already a major build (e.g., they have a 5-person product team). They will build, not buy.

## Where to find them

In priority order:

1. **State bar lawyer-search directories** (free, structured). Filter by PI practice area, firm size if shown.
2. **Justia and Avvo** — practice-area filters + firm size. Justia exposes phone/email more reliably.
3. **Martindale-Hubbell** — has firm size and managing partner.
4. **Lawyers.com** — public, but limited size filter.
5. **AAJ (American Association for Justice) member directory** — high-quality, plaintiff-side only. Requires a member to access — friction, but a quality filter.
6. **State trial-lawyer associations** (e.g., Texas Trial Lawyers, Florida Justice Association, Consumer Attorneys of California). Member directories are gold.
7. **LinkedIn Sales Navigator** — best for finding the managing partner once the firm is identified. Filter by "Law Practice" industry + firm size + title.
8. **Google Ads transparency center** — reveals firms actively spending on intent traffic. Direct signal of fit.
9. **LegalRank, Best Lawyers, Super Lawyers** — directories of award-winning firms. Strong proxy for "actually winning cases" → has money.

See `gtm/prospects.md` for the sourcing playbook.

## Pricing position (for use in cold outbound and qualification)

- **Pilot:** $1,500/mo for 60 days, all-in. No setup fee during the first 10 pilot customers.
- **Standard:** $2,500/mo for firms < 15 attorneys. $3,500/mo for 15+.
- **Mass tort:** Custom — typically $10–25k/mo based on lead volume.
- **Comparison anchor in pitch:** "About 1/3 the cost of one intake specialist, working 24/7, never has an off day."

## What this ICP rules in/out of the product roadmap

- Phone (voice AI) is required, not optional. ~40% of PI leads are inbound phone calls. Build the SMS/email path first to ship faster; voice in month 3.
- Spanish support is required for full TX/FL/CA TAM. Defer to v2 but call it out in roadmap.
- HIPAA: intake itself rarely touches PHI, but medical-records summarization (post-wedge) will. Build with HIPAA-readiness in mind from day 1; sign BAAs from M3 onward.
- State bar advertising rules vary. The product must let attorneys configure disclaimers per state and review AI-generated outbound text before send (no fully autonomous solicitation).

# Competitive Landscape — PI Intake & Case Management

Last updated: 2026-05-23. Re-validate every 90 days; this market is moving fast.

## How we read the field

Three buckets matter:

1. **Case management systems** that have an intake module bolted on. Big incumbents. Not our direct enemy — usually our integration target.
2. **Outsourced intake / answering services.** The thing the firm is replacing with us. The real competitor.
3. **AI intake / voice-AI startups** going at the same wedge. Fast-moving. Track monthly.

## Bucket 1 — Case management systems (incumbents)

### Filevine
- **What it is:** PI-flavored case management + CRM + docs. Market leader for mid-market PI.
- **Intake module:** Lead Docket (acquired). Form capture, basic routing, reporting. Not AI-native — workflows are rules + human triage.
- **Pricing:** ~$100–300/user/month. Annual contract. Setup fees.
- **Strength:** Workflow depth, deep PI customer base, integrations.
- **Weakness:** Intake is a feature, not a focus. Speed-to-lead is the firm's problem to solve, not the software's. No 24/7 autonomous qualification.
- **Our slot:** Integrate, don't replace. We push qualified leads INTO Filevine via API.

### Litify
- **What it is:** Salesforce-built case management. Aimed at larger PI / mass tort.
- **Intake module:** Intake Cloud — forms, lead scoring, basic automation. Same shape as Filevine — modular, attorney-rules-based.
- **Pricing:** $200–400/user/month + Salesforce license.
- **Weakness:** Salesforce overhead. Heavy. Slow to configure. Real-time conversational AI is not in product.
- **Our slot:** Integrate. Same play.

### CASEpeer (an AffiniPay company)
- **What it is:** Mid-market PI CRM/case mgmt. Owned by AffiniPay (LawPay).
- **Intake:** Forms + status pipeline. Manual qualification.
- **Pricing:** ~$80–125/user/month.
- **Weakness:** Lighter than Filevine; intake is even more rudimentary.
- **Our slot:** Integrate. Possible reseller channel via AffiniPay.

### MyCase, Clio Grow, PracticePanther
- General-practice CMSs with intake forms. Not PI-specialized. Not our buyer. Skip.

## Bucket 2 — Outsourced intake (the thing we replace)

### Smith.ai
- **What it is:** Live human + AI receptionists. Answers calls, qualifies, books appointments. Cross-vertical, with a legal subvertical.
- **Pricing:** ~$3–8/lead handled or ~$240–600/mo+ for small plans.
- **Strength:** Live humans, brand trust, integrations with Clio/Filevine.
- **Weakness:** Generic. Not PI-specialized rules. Per-lead cost punishes growth. Limited drafting / packet generation.
- **Our pitch vs Smith.ai:** "Same 24/7 coverage, PI-specialized qualification rules, flat fee instead of per-lead, plus engagement packet generation."

### Captorra
- **What it is:** PI-specialized intake software + (optional) call center.
- **Strength:** PI-focused. Used by mass tort firms. Decision-tree-based qualification.
- **Weakness:** Decision trees, not LLM reasoning. Configuration is heavy. Pricing is opaque (read: high).
- **Our pitch vs Captorra:** Faster to configure, LLM handles ambiguity, lighter touch on the IT side.

### Alert Communications, Answering Legal, Nexa Legal
- Call-center models. Per-minute or per-lead pricing. Same pitch as Smith.ai applies.

### Generic answering services (Ruby Receptionists, etc.)
- Not PI-specialized. Easy to displace once a firm sees a real demo.

## Bucket 3 — AI-native entrants (the real watch list)

These are the ones to monitor monthly. New entrants are emerging fast as voice-AI quality crosses the usability threshold.

### EvenUp
- **Focus:** AI demand-letter generation for PI. Funded heavily ($235M+ Series D in 2024).
- **Wedge:** Demand letters, not intake. Different workflow.
- **Threat:** Could expand backwards into intake. They already have the buyer relationships.
- **Our move:** Build intake-first credibility, then partner OR be a feature competitor for the buyer's budget.

### Eve (formerly EvenUp Eve — separate product line)
- Demand letters with newer AI. Same shape as EvenUp. Same threat profile.

### Supio
- AI for PI legal — case summarization, demand prep, increasingly intake-adjacent. Well-funded.
- **Threat:** Direct overlap risk. Track closely.

### CaseMark, Lawmatics, Lawcus
- Lawmatics is a legal CRM with growing AI features. Lawcus is a CMS with workflow automation. Both could add real-time AI intake but haven't yet (as of last check). Re-verify quarterly.

### Voice-AI infrastructure startups (Vapi, Bland, Retell)
- Not direct competitors — they sell the platform. Some PI firms are hiring agencies to build on top of these. Risk: a "voice agent agency for law firms" pops up and undercuts. Our moat is the PI-specific qualification logic + engagement-packet drafting + integrations with Filevine/Litify/CASEpeer, not the voice tech itself.

## How we win

The defensible position is **vertical depth + workflow ownership + integrations**, not a model edge.

1. **PI-specific qualification rules library** — pre-built rules for auto, slip-and-fall, premises, trucking, med-mal, mass-tort. Real-world rules attorneys gave us, not made up.
2. **Engagement-packet generator** — state-aware retainer drafting + e-sign workflow. Captorra and Smith.ai don't do this. EvenUp does demand letters but not retainers.
3. **Tight integrations** — push qualified leads into Filevine/Litify/CASEpeer the same hour. CMS vendors won't build this against themselves; we will.
4. **Pricing the disruptor pricing** — flat $1.5–3.5k/mo, no per-lead. Smith.ai and Alert charge per lead; per-lead pricing punishes firms that scale and is the #1 thing partners complain about.
5. **The wedge is 24/7 coverage.** That's a feature humans physically can't deliver. CMSs won't replace humans. We do.

## Anti-moats (things that won't save us)

- Model quality. Frontier models commoditize. Anything we build "because GPT-X is good at this" will be cloned in 6 months.
- Generic "AI" branding. Every legal-tech startup is screaming AI in 2026. We win by being painfully specific about the workflow.
- Cool demos. Demos sell, customers don't churn. Retention is the moat. Build to retain.

## Watchlist (re-check monthly)

- EvenUp roadmap (do they enter intake?)
- Supio product surface (are they at intake yet?)
- Filevine / Litify AI features (when they ship native intake AI, our integration story has to be ironclad)
- Y Combinator and SaaStr launches with "AI for law firms" in the headline
- AAJ + state-trial-lawyer association exhibit halls (look at the booth list — it predicts the noisy competitors 6–9 months out)

## Decision criteria for "should we keep going on this market"

If at any monthly review, **two or more** of these are true, pause and reconsider:

- A well-funded entrant ships materially better PI intake AI with deeper integrations than us.
- Filevine or Litify ships native real-time intake AI as an included feature.
- Buyer feedback consistently says price ceiling is < $750/mo (kills unit economics).
- We can't get to 5 paid pilots after 100 cold calls + 30 booked interviews.

Otherwise: keep cooking.

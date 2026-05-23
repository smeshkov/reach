# Prospect Sourcing Playbook

Goal: a clean list of **200 target firms** with managing partner name + email + LinkedIn URL, in 5 working days. Then 500 by end of week 3.

## Output format

Single Google Sheet (or CSV in `/gtm/prospects.csv`) with one row per firm. Columns:

| Column | Source | Notes |
|---|---|---|
| firm_name | directory | Canonical name |
| state | directory | TX/FL/GA/CA/NY first |
| city | directory | |
| attorney_count | LinkedIn / directory | Sweet spot 5–30 |
| pi_focus_pct | website / Justia | Skip if < 70% |
| managing_partner_name | LinkedIn / about page | |
| managing_partner_email | hunter.io / apollo / direct | Verify before sending |
| managing_partner_linkedin | LinkedIn search | |
| firm_phone | website | For phone touch later |
| firm_website | directory | |
| hot_signal | research | E.g. "Google Ads active", "Hiring intake specialist 90d", "$10M+ verdict 2026" |
| personalized_line | research | Hand-written, one sentence, true |
| sequence_status | tracker | Not sent / E1 / E2 / L1 / E3 / Replied / Booked / Closed |
| outcome | post-call | Pilot / No / Nurture / Disqual |

## Five-day build plan for the first 200

### Day 1 — TX + FL (target 60 firms)

1. **Texas Trial Lawyers Association member directory.** Filter by PI. Scrape firm names + cities. (~30 min, ~2,000 results — sort by city, pick top metros.)
2. **Florida Justice Association member directory.** Same.
3. Cross-reference against Google Ads transparency for `[city] personal injury lawyer` — keep firms running active ads. This is your "actively spending money" filter.
4. Drop into the spreadsheet. Skip any firm that's clearly < 5 attorneys (visible from "Our Team" page).

### Day 2 — CA + NY + GA (target 60 firms)

1. **Consumer Attorneys of California** member directory.
2. **New York State Trial Lawyers Association** directory.
3. **Georgia Trial Lawyers Association** directory.
4. Same Google Ads cross-reference.

### Day 3 — Top-of-mind firms (target 40 firms)

1. **Super Lawyers** PI rising stars + top 100 lists per state. These firms self-identify as ambitious — and as winning. They have money.
2. **Best Lawyers in America** PI list.
3. **Local biz journals' "law firms to watch" lists** — TX Lawbook, Daily Business Review (FL), Daily Journal (CA).

### Day 4 — Enrich managing-partner contact info (target: 80% coverage of 160 firms)

For each firm, find the managing partner:
1. Firm "About" / "Leadership" page — usually lists them.
2. LinkedIn company page → "People" → filter by title "Managing Partner" / "Founding Partner" / "Owner."
3. Get email via Hunter.io, Apollo, or NeverBounce. Verify before using.
4. Capture LinkedIn URL.

Cost: Apollo trial or Hunter starter plan is enough for the first 500. Budget ~$100/mo.

### Day 5 — Hand-write personalized lines (target: 200 firms ready to send)

For each firm, spend 60–90 seconds finding one specific, true thing to put in the personalized line. Sources in priority order:
- Recent verdict / settlement (their press page, AAJ news, local press)
- Recent hire or office opening (LinkedIn)
- Podcast appearance or speaking gig (Google + LinkedIn)
- A specific case in the news where they're listed as counsel
- A bar association role or award

If after 90 seconds you can't find a personalized line, mark the firm "skip — repeat next quarter" and move on. **Do not** fall back to generic openers. They tank reply rates and torch the channel.

## Tools

- **Browser:** Chrome + Clearbit Connect (or Hunter.io extension) for one-click email lookup.
- **Apollo.io** ($49/mo): single best B2B list + contact tool. Trial covers M1.
- **LinkedIn Sales Navigator** ($99/mo): worth it once we're above 200/day prospecting velocity. Defer to month 2.
- **Anymailfinder / NeverBounce / Million Verifier:** email verification. Bounced sends destroy deliverability — verify every address before E1.

## Hot-signal sources (prioritize firms with 2+)

- Google Ads transparency: actively running ads for `[city] personal injury lawyer`.
- Local Service Ads: green "Google Guaranteed" badge.
- LinkedIn: hiring "Intake Specialist" / "Client Services Coordinator" / "Case Manager" in the last 90 days.
- Has a billboard / TV ad (visible from press, social, Reddit).
- Multi-office firm — usually means they're scaling and feeling growing pains.
- Uses Filevine / Litify / CASEpeer (visible in job postings) → buys software.

## Cadence after the first 200

- Refill the funnel weekly: add 100 new firms each Monday.
- Track sequence_status religiously — the spreadsheet is the operating system.
- Weekly review: reply rate, booking rate, top objections. See `outbound.md` for thresholds.

## Anti-patterns (do not do these)

- Buying a 50,000-row "personal injury lawyers" list from a sketchy data broker. Bounce rates will kill your sending domain. Outbound deliverability is the most valuable asset on the team — don't blow it up for volume.
- Sending the same email to 200 firms without the personalized line. We addressed this in `outbound.md`. Repeating because it's the #1 failure mode.
- Automating LinkedIn connection requests. You will get restricted. Buyers notice. Do these manually.
- Spraying multiple states with the same email when state bar rules / firm culture differ. Segment if it matters.

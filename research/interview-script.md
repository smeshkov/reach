# Customer Interview Script v1

For the 15 M1 validation calls with PI managing partners.

## Hard rules (Mom Test)

1. **Talk about their life, not your idea.** No "would you" / "imagine if" / "do you think." Only "what" / "how" / "when did you last."
2. **Ask about specific past events.** "Walk me through the last lead you lost" beats "do you lose a lot of leads."
3. **Compliments and validation are noise.** "That sounds amazing" tells us nothing. Ignore them. Press for behaviors and dollars.
4. **Don't pitch in the first 25 minutes.** If they ask what we're building, say "an AI intake agent — but tell me how you handle this today first."
5. **Anchor every painful answer to a dollar amount or a hire.** "How much does that cost you" / "what would you have done with that person's time."

## Logistics

- 30 min booked, target 25 min of interview + 5 of buffer.
- Recording: ask permission, frame as "so I can listen back instead of typing." About 70% say yes. If no, take notes manually — do not record covertly.
- One person interviewing, full attention. No screen-share until they ask.
- Notes captured in `/research/interviews/{{firm-slug}}.md` (one file per interview).

## The script

### Open (2 min)

"Thanks for the time. Quick frame: I'm not going to pitch you. I'm talking to ~15 managing partners of PI firms about how intake works at their shop, because I'd rather build the right thing than build something nobody needs. Most useful thing you can do is tell me what's actually true at {{Firm}} today, including the boring parts. Cool if I ask questions for ~25 minutes?"

### Section A — The current intake workflow (8 min)

A1. Walk me through what happens from the moment a new lead hits your firm — say, a Google Ads click that fills out the contact form — until the case is either signed or dead.

A2. Who's involved in that flow? How many FTEs, what roles, what shifts?

A3. What does it look like at 11pm on a Saturday?

A4. Last week, how many net-new inbound leads came in? About what % converted to signed retainers?

A5. When you compare your conversion rate today vs. two years ago — up, down, flat? Why?

### Section B — The pain (6 min)

B1. Tell me about the last lead you lost that you wish you'd signed. What happened?

B2. If I asked your intake team what frustrates them most, what do they say?

B3. What's the cost — in $ or hours or cases — of the gap between "lead arrives" and "first human touch"?

B4. How do you currently know whether a lead got qualified correctly? What happens when an intake person miscategorizes?

B5. What have you tried to fix this? What worked, what didn't?

### Section C — Money (5 min)

C1. Ballpark monthly spend on intake — salaries, call center, software, anything that exists to convert a lead to a signed case.

C2. What's your average case value (or your gross fee per signed retainer)?

C3. What's your CPL — cost per lead — and roughly what does a signed case cost you in lead spend?

C4. If a service guaranteed a 10% lift in lead-to-retainer conversion, what would that be worth to you per year? (Force the math out loud.)

### Section D — The closing question (3 min)

D1. If you woke up tomorrow and intake was a solved problem at {{Firm}} — what would you spend your time on instead?

D2. Who else at {{Firm}} or in your network is the right person for me to learn from?

D3. Would you be open to looking at what I'm building when there's a prototype to look at? (Yes here ≠ commit. Just a permission slip for follow-up.)

### Only if they push — pitch the thing (3 min)

"Briefly: an AI agent that picks up your web form / missed call / SMS within 60 seconds 24/7, qualifies the case against rules you define (jurisdiction, statute, injury type, liability indicators), and drafts the engagement packet for your team to send. Lives alongside Filevine/Litify/whatever you use — doesn't replace it. Pilot pricing is $1.5k/mo, 60 days. What's your gut?"

Note: capture exactly what they say, including dollar reactions. "$1.5k is nothing" and "$1.5k is steep" both contain real information.

## Scoring rubric (post-call, in the interview file)

Mark each as Yes / No / Unknown. Three or more Yes = hot prospect.

- [ ] Acknowledged a specific lost-lead story with a $ cost
- [ ] Has tried/considered a fix before (signal of pain + budget)
- [ ] Quantified intake spend ≥ $30k/year
- [ ] Said something equivalent to "I'd pay for that"
- [ ] Volunteered intro to peer firm
- [ ] Opened the door to seeing a prototype

## What "M1 done" looks like

15 interviews logged, notes synthesized into `/research/findings.md` with:
- Top 3 articulated pains, ranked by frequency × dollar magnitude.
- Top 3 disqualifiers / "no thanks" reasons.
- Pricing reaction distribution.
- Names of 3+ firms who said "I would pay for this when it exists."
- The wedge we *should* build first, which may not be the wedge in `STRATEGY.md`. If the data says pivot, we pivot. The strategy doc is a hypothesis, not a contract.

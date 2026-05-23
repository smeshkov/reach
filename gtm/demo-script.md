# Validation-Call Script — The 25-Minute Version

Used **after** a managing partner accepts the meeting from the cold outbound sequence. Separate from `research/interview-script.md` — that one is pure listening. This one earns the right to show the prototype in the last 8 minutes, only if the conversation has earned it.

## Pre-call (5 min before)

- [ ] Open the firm's website, LinkedIn, recent press in tabs. Have one specific thing ready to reference in the open.
- [ ] Have `product/sample_lead.json` ready and `uvicorn app:app --reload` already running locally with `FAKE_MODE=1`.
- [ ] Have the firm's likely state's rules file open in case they want to see it.
- [ ] Phone on silent, second monitor off, one Chrome window only. Look professional.

## The structure

| Minutes | Section | Goal |
|---|---|---|
| 0–2 | Open | Lower their guard. Repeat the frame: "I'm here to learn." |
| 2–10 | Discovery | Listen 80%. Anchor pain in $ and stories. |
| 10–18 | Articulate the problem back to them | Make them feel heard. Test our hypothesis. |
| 18–24 | Show the prototype | Concrete, fast, no slide deck. |
| 24–28 | Define the next step | If hot: pilot agreement send. If lukewarm: targeted follow-up. If cold: thank and close honestly. |

## Section 1 — Open (0–2 min)

> "Hey {{First}}, thanks for the time. Before we start: I'm not going to pitch you for 25 minutes. I want to learn how intake actually works at {{Firm}} today, and somewhere in the last 5 minutes I'll show you what I've built so you can react to something specific. Cool?"

Then ask one specific thing from your research:

> "I saw {{specific recent thing}}. Are you mostly auto + premises, or has the practice mix moved?"

This earns trust and starts them talking.

## Section 2 — Discovery (2–10 min)

Use the questions from `research/interview-script.md` sections A–C. Adapt to what they say. **The goal is to hear them say a number out loud** — leads/month, $ per case, intake spend. Numbers in their voice unlock everything downstream.

Listen specifically for:
- A specific lost-lead story (anchors emotion)
- A dollar figure for current intake spend
- A frustration with their existing tool / process
- Anyone they've considered hiring

If they ask "so what are you building?" before 10 minutes: deflect once.

> "I'll show you in a bit — but I want to make sure I understand your current setup first so I'm not pitching you something you already have."

## Section 3 — Mirror & test the hypothesis (10–18 min)

Say back to them what you heard, including the numbers.

> "OK so let me play it back. You're doing ~{{X}} leads/month, ~{{Y}}% convert to retainer, you've got {{N}} intake people covering 9–6 and after-hours rolls to {{thing}}, and the thing that bugs you most is {{specific pain}}. About right?"

Wait. Let them correct or expand. Then test the hypothesis:

> "If something existed that picked up the lead within 60 seconds, qualified it against your rules consistently, and dropped a drafted engagement packet into your team's queue — same flat fee whether the lead is at noon or midnight — what's that worth to you?"

**Don't sell**. Listen to the number they say. If they say "nothing because [reason]," that's the most valuable piece of feedback in the call. Capture it word for word.

## Section 4 — Show the prototype (18–24 min)

Only if the conversation has earned it. If they were cold in section 2, skip this and go straight to the close.

Share screen. Run this exact sequence:

1. Open `sample_lead.json` in the editor. 15 seconds.
   > "Here's a lead — Maria Sanchez, rear-ended by a FedEx truck on I-35, ER visit, ongoing chiropractor. This shape look familiar?"
2. `curl -X POST http://localhost:8000/intake -H 'Content-Type: application/json' -d @sample_lead.json | jq .` — show it returning structured JSON.
3. Highlight the key fields:
   - Score: 100, Tier: A
   - Signals: commercial vehicle, police report, ER same day, UIM coverage
   - Concerns: already spoke to insurance adjuster — verify no recorded statement
   - Recommended attorney call window: within 1 hour
4. Pull up the drafted engagement packet in a markdown viewer.
   > "Two minutes after this lead came in, this is what's sitting in your team's inbox to review and send. Retainer, HIPAA auth, intake summary, first-call script. They review, hit send, lead becomes signed retainer."
5. Show `rules/sample_pi_firm.yaml`. Just for 30 seconds.
   > "These rules — disqualifiers, boosters, routing tiers — are what your team would give us in week 1 of the pilot. Yours, not ours."

Total demo: 5–6 minutes. Don't drag it.

## Section 5 — Close (24–28 min)

Three possible exits. Read the room.

### Exit A — Hot ("when can we start")

> "Here's the deal: $1,500/month for a 60-day pilot. I'll send you a short two-page agreement today, we get on a 60-minute setup call this week, and you have leads flowing into the system within 10 business days. Want me to send it?"

If yes: send `ops/pilot-agreement.md` (filled in) within 30 minutes of hanging up. Don't sleep on it.

### Exit B — Lukewarm ("interesting, send me more info")

> "Happy to. To make the follow-up useful — what specifically would you want to see? Pilot terms, case study from a comparable firm, integration details with {{their CMS}}, security/DPA? Tell me which one and I'll send only that within 24 hours."

The point is to extract the **real** objection. "Send me more info" is almost always one of: I want to think about it / I need to check with my partner / I'm not actually the decision-maker / I don't believe the pricing yet.

### Exit C — Cold ("not a fit right now")

> "Got it — appreciate the honesty. One question that helps me build the right thing: what would have to be true for this to be a fit? Or is there a different problem at {{Firm}} that's bigger than intake right now?"

Take the answer seriously. Update `research/findings.md`. Thank them and end the call on time. Burning 5 extra minutes when they're already out doesn't change the outcome; ending crisply preserves the relationship and a future at-bat.

---

## Top 10 objections and the responses

Order matters — these are roughly the frequency you'll see them.

### 1. "We're already with Filevine / Litify / CASEpeer."

> "Reach doesn't replace them — it plugs into them. The qualified lead + drafted packet lands in your existing CMS. CMS handles the matter; we handle the first 5 minutes of the lead's life, which is where most CMSs are weak."

### 2. "How does it compare to Smith.ai?"

> "Smith.ai is great for general law — they're cross-vertical with live humans. We're PI-only with rules your attorneys define, flat-fee instead of per-lead, and we draft the engagement packet, not just answer the call. Most firms that use Smith.ai for after-hours coverage are paying $1,500–3,000/month for it anyway — same price, more output, PI-specific."

### 3. "My intake team won't trust an AI to qualify cases."

> "They shouldn't, on day one. The pilot starts with attorney-approval-before-send on every outbound. Your team reviews every draft. We earn trust month by month. Most pilot firms move to attorney-approval-on-decline-only by month 2."

### 4. "What about state bar advertising rules?"

> "Every outbound communication is reviewable by your attorneys before send during the pilot, and rules differ by state — we ship per-state disclaimer templates and your team configures any custom language. We're not a solicitation service; we're qualifying inbound leads who already raised their hand."

### 5. "$1,500 is too expensive / too cheap."

If too expensive: "It's about 1/3 of one intake specialist's loaded cost, working 24/7. If we save you one signed retainer per month that you would have lost to a slow response, we've paid for ourselves several times over. Want me to walk through the math with your CPL?"

If too cheap (rare but happens): "It's the pilot price for the first 10 firms — we're trading pricing flexibility for design partners. Standard pricing is $2,500–3,500. Want to start at standard pricing and lock in a longer term?"

### 6. "How does the AI hallucinate / what if it sends something wrong?"

> "Every outbound is attorney-reviewed before send during the pilot. The model doesn't make decisions on case acceptance — it scores against your rules. When in doubt the system flags 'needs review' and routes to a human. We'd rather miss a signal than fabricate one."

### 7. "What integrations do you have?"

> "Direct API push to Filevine, Litify, and CASEpeer for new matters. Email + Slack for everyone else. If your CMS is in our roadmap and not done yet, we'll have it ready within 30 days for pilot firms — that's a commitment, not a maybe."

(Note: be honest. If we don't have a real integration done, say "we have the integration design done; first pilot firm using {{their CMS}} unlocks us building it on a 2-week sprint." Don't lie about shipped features.)

### 8. "Can it handle Spanish?"

> "Not at launch — v2 has Spanish on the roadmap, end of {{quarter}}. If you've got significant Spanish-speaking lead volume, let's talk about whether you're a pilot-now-Spanish-later firm or a wait-for-Spanish firm. Honest answer."

### 9. "What about data security / HIPAA?"

> "Intake itself rarely involves PHI, so HIPAA is generally not in scope for the wedge. When we expand into medical-records summarization, we sign a BAA. For now we'll execute your standard DPA, data stays in US-region cloud, and we don't train models on your data."

### 10. "Send me a demo / send me a deck."

> "Happy to. The demo is ~5 minutes and works best live so I can show your rules in action — when's good this week? If you want one thing async, I'll send you a 2-minute Loom of the intake-to-packet flow plus the pilot agreement. Which works better?"

Always push to live. Loom is the fallback.

---

## After every call — within 1 hour

1. Add notes to `research/interviews/{{firm-slug}}.md` using the template at the bottom of `research/interview-script.md`.
2. Score the rubric.
3. Send the agreed follow-up. If you said "I'll send the agreement today," send it today.
4. Update the prospect sheet status: Booked → Done, with outcome (Hot / Lukewarm / Cold).
5. Look at the top objection. If it's the same one you've heard 3+ times, update this doc.

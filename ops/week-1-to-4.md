# The First 4 Weeks — Founder Action Checklist

The plan in `STRATEGY.md` is a hypothesis. This doc is what you do Monday morning.

**Rule:** No more reading. No more re-reading the strategy. No more "let me polish the deck." The only output that matters in weeks 1–4 is **booked validation calls + recorded conversations**.

Time budget: 6–8 productive hours/day. Anything beyond that is theater.

---

## Week 1 — Stand up the channel

### Day 1 (Mon)
- [ ] Buy outbound domain (e.g., `getreach.io`, `reachintake.com`). $12.
- [ ] Set up Google Workspace on that domain. Configure SPF/DKIM/DMARC.
- [ ] Stand up the landing page (`product/landing/index.html`) on Netlify/Vercel/Cloudflare Pages. 30 minutes.
- [ ] Open Apollo or Hunter trial.
- [ ] Open Stripe account. No products yet — just the entity.

### Day 2 (Tue)
- [ ] Start the TX + FL list per `gtm/prospects.md` Day 1 instructions. Target 60 rows by EOD.
- [ ] Read `gtm/outbound.md` once more. Print the templates.

### Day 3 (Wed)
- [ ] Finish CA + NY + GA — get to 120 rows.
- [ ] Begin enriching managing-partner contacts for the top 30 firms.

### Day 4 (Thu)
- [ ] Reach 200 firms in the spreadsheet.
- [ ] Hand-write personalized lines for the first 25 firms. Quality over volume.

### Day 5 (Fri)
- [ ] Send 25 E1 cold emails. Manually. From the new domain. Mid-morning Friday is actually fine for legal — managing partners often read on weekends.
- [ ] Update `LOG.md` with what shipped this week.
- [ ] Schedule the Saturday morning 90-min review of week-1 metrics (open rate, reply rate, any objections in the first few replies).

**Week 1 success criteria:** Domain warm, landing page live, list at 200, 25 personalized cold emails sent.

---

## Week 2 — Volume up, conversations begin

### Day 8 (Mon)
- [ ] Check inboxes. Reply to any inbound within 1 hour during business hours.
- [ ] Send 30 more E1s.
- [ ] Send E2 follow-ups to the first 25 sent on Day 5.

### Day 9 (Tue)
- [ ] 30 more E1s.
- [ ] LinkedIn connect with all 25 from Day 5 (L1 message per `outbound.md`).
- [ ] If any meeting booked, prep using `research/interview-script.md`.

### Day 10 (Wed)
- [ ] 30 more E1s. Refill the spreadsheet — should be at 250+ by now.
- [ ] First validation call: run the script verbatim. Record. Post notes to `research/interviews/{{slug}}.md`.

### Day 11 (Thu)
- [ ] 30 more E1s.
- [ ] Run any booked calls.
- [ ] Mid-week pulse on metrics: if open < 30%, the subject line/from-name is off — fix before sending more.

### Day 12 (Fri)
- [ ] 30 more E1s.
- [ ] E3 breakup sequence to the first 25 (Day 5 originals).
- [ ] Update `LOG.md`.

**Week 2 success criteria:** 150 cold emails sent cumulative. 3–5 validation calls booked. First call completed and notes filed.

---

## Week 3 — Pattern-find, refine, scale

### Day 15 (Mon)
- [ ] Read all interview notes from week 2. Pull the 3 most-cited pains. Adjust E1's personalized hook to lead with the most cited one.
- [ ] Continue 30 E1s/day.

### Day 16–19
- [ ] Continue 30 E1s/day. Run E2 and L1 follow-ups on rolling cadence.
- [ ] Run booked validation calls (target: 4–6 this week).
- [ ] After every call, scoring rubric per `research/interview-script.md`.

### Day 19 (Fri)
- [ ] Halfway-point retro:
  - Reply rate, booking rate, call-to-pilot-interest rate.
  - Top objections (write them down, add to `gtm/demo-script.md`).
  - Is anyone saying "I'd buy this today"? Note the firm.
  - Decide: continue, refine the message, or pivot the wedge.

**Week 3 success criteria:** 8–10 validation calls completed total. First hot-interest firm identified.

---

## Week 4 — Convert one pilot

The whole goal of weeks 1–3 was to set up this conversation. By end of week 4, we want **one signed pilot agreement** for $1.5k/mo.

### Day 22 (Mon)
- [ ] Identify the top 2 hot-interest firms from interviews. Re-engage with a tailored next-step email.
  > "When we talked, you mentioned [specific pain]. I've put together a 60-day pilot focused exactly on that. Want to look at the agreement and see if it makes sense?"
- [ ] Continue 30 E1s/day to refill the funnel for May.

### Day 23 (Tue)
- [ ] Send `ops/pilot-agreement.md` (filled in) to hot prospect #1.
- [ ] Schedule a 45-min "pilot kickoff" call with them.

### Day 24 (Wed)
- [ ] Run the kickoff with hot prospect #1. Walk through the prototype live (`uvicorn app:app --reload` + sample lead).
- [ ] Same outreach to hot prospect #2.

### Day 25 (Thu)
- [ ] Negotiate per `pilot-agreement.md` playbook table. Be ready to drop the first month, not the unit price.
- [ ] Send revised agreement + DocuSign link.

### Day 26 (Fri)
- [ ] Close. Get a signature. Take a screenshot. **This is M2 from `STRATEGY.md` hitting at week 4 instead of month 3 — that's the upside case.**
- [ ] Even if not closed, capture exactly what they said. The objection that loses week 4 is the objection you need to engineer around in week 5.
- [ ] Update `LOG.md` with the week 4 outcome. Honest.

**Week 4 success criteria:** ≥ 1 signed pilot (best case), OR a documented "we want it but [X]" from at least 2 firms (good case), OR a clear pivot signal from the data (acceptable case — pivot is fine if the data demands it).

---

## What to NOT do during weeks 1–4

- Build more product. The prototype is enough. Anything you build before talking to 15 partners is guessing.
- Hire anyone.
- Set up corporate infrastructure beyond the bare minimum (LLC, basic accounting, bank account).
- Tweet/post about "what we're building." Stealth is fine. Talking publicly hurts more than it helps at this stage.
- Pitch investors. Nothing to pitch.
- Refactor the codebase.
- Re-design the landing page. It works as-is.

## Daily rhythm

Best schedule for solo founder doing both build and GTM:

- **08:00–10:00:** Outbound (lists, personalization, sending).
- **10:00–13:00:** Calls + interview follow-ups. (Most partners take morning calls.)
- **13:00–14:00:** Lunch. Walk. Don't skip this. Burnout is the silent killer of week-12 founders.
- **14:00–16:00:** Inbox + admin + LinkedIn touches.
- **16:00–18:00:** Build (only what unblocks a current sales conversation). Or interview analysis.
- **18:00–end:** Off. Touch grass. Sleep 8 hours.

## When to escalate / pivot

If at end of week 4, **all** of these are true, pause for a long weekend and re-think:
- Reply rate < 2% across 150+ emails.
- Booking rate < 20% of replies.
- Zero "I'd pay for this" signals across 10 interviews.

That's not a fail — that's data. Likely fix: wrong vertical (move down the runner-up list in `STRATEGY.md`), wrong wedge (intake is the right pain but wrong delivery — e.g., they want voice not SMS), or wrong buyer (try office managers / COOs not managing partners).

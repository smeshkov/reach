# Cold Outbound Sequence v1

Target: Managing partner of a 5–30 attorney plaintiff PI firm. See `icp.md`.
Goal of every touch: book a 15-minute validation call. Not "demo." Not "discovery." A validation call. We are explicit that we want to learn, not sell.

Cadence: 4 touches over 11 business days. Stop after touch 4 unless they reply.

| Day | Channel | Touch |
|---|---|---|
| 0 | Email | E1 (initial cold) |
| 3 | Email | E2 (specific value, short) |
| 7 | LinkedIn | L1 (connection request + note) |
| 11 | Email | E3 (breakup) |

Personalization is mandatory. Each email must contain one true, specific thing about the firm (a recent verdict, a named billboard, a podcast appearance, a recent hire). If we can't write that line, the prospect is not researched enough to email.

---

## E1 — Initial cold email

**Subject:** intake at {{Firm}} after hours

Hi {{First}},

I'm building an AI intake agent for plaintiff PI firms — answers the web form / missed call / SMS within 5 minutes, qualifies the case against your rules, drafts the engagement packet for your team to send.

I'm not pitching it yet. Before I build the wrong thing I want to talk to ~15 managing partners about how intake actually works at their shop today. {{Personalized line — e.g., "Saw your $4.2M verdict in the Sanchez trucking case — congrats."}}

Worth 15 minutes next week? Happy to share what I'm hearing from other firms in return.

— {{Sender}}
{{Phone}}

**Length target: under 90 words. No deck. No calendar link in E1 — make them reply.**

---

## E2 — Day 3 follow-up

**Subject:** re: intake at {{Firm}} after hours

Quick follow-up. One concrete thing I keep hearing from firms your size:

"Lead comes in Saturday at 11pm. Service replies Monday at 9am. By then they've already signed with whoever's bus we drove past."

Is that the shape of the problem at {{Firm}}, or is your weekend coverage solved? Either way, would value the 15 minutes.

— {{Sender}}

**Length target: 50–60 words.**

---

## L1 — LinkedIn connection request (day 7)

**Note (300 char max):**

{{First}} — emailed you last week about how PI firms handle after-hours intake. Building something in that space and trying to learn from managing partners before I build the wrong thing. Happy to connect either way — your {{specific recent post / verdict / podcast}} caught my eye.

---

## E3 — Day 11 breakup

**Subject:** closing the loop

{{First}} — last note from me. I'm wrapping up validation interviews this month and wanted to give you one more shot at the 15 minutes.

If after-hours intake / qualification consistency / engagement-packet turnaround aren't pain points at {{Firm}}, I'll take you off the list. If they are — even a 10-min call helps me build the right thing.

Either reply is useful.

— {{Sender}}

**Length target: under 70 words. The phrase "either reply is useful" outperforms guilt or scarcity.**

---

## What we send AFTER they say yes

A 3-sentence confirmation email:
1. Suggest two specific 30-min slots (we ask for 15, give them 30 so they don't feel boxed).
2. Promise no slide deck — just questions and a 5-minute screen share if there's time.
3. Calendar invite with a Google Meet link and a one-line agenda.

---

## What we send if they ghost the call

E4 (no-show): "Saw we missed each other — I block out 9am or 4pm Tuesdays/Thursdays for these. Want me to pencil one in?"

Two no-shows = remove from list. Time is the only finite resource.

---

## Volume targets to hit M1 (15 validation calls)

Assumed conversion (industry benchmarks for cold B2B in legal):
- Open rate: 45%
- Reply rate to E1+E2 combined: 6%
- Call-booking rate from reply: 50%

Math: 15 calls / 0.06 / 0.5 = **500 prospects in the sequence.**

To send 500 personalized cold emails in 6 weeks with each E1 carrying a real personalized line, plan ~2–3 hrs/day of prospecting + outreach for 4 weeks. Do not skip personalization to fake the volume — the moment generic emails leak in, deliverability tanks and the whole channel dies.

---

## Compliance notes

- US CAN-SPAM: include physical address in footer + valid unsubscribe link. Add to template before first send.
- State bar advertising rules: cold outreach to lawyers about software is **not** legal advertising and is not covered by state bar solicitation rules. Safe.
- Email deliverability: warm the domain 2–3 weeks before sending volume. Use a secondary domain (e.g., reachintake.com) for outbound, not the primary brand domain. SPF/DKIM/DMARC configured before first send.

---

## Sending stack (recommended, not required)

- Domain: secondary (e.g., `getreach.io`, `reachintake.com`) — protects primary brand from deliverability hits.
- Email: Google Workspace, single sender. Do not blast from a tool until volume justifies it.
- CRM lite: Instantly.ai, Smartlead, or even a spreadsheet. Track sent / replied / booked / outcome.
- Calendar: Google Calendar + a single booking link kept in reserve for E2 onward.
- LinkedIn: do connections manually. Automated LinkedIn outreach gets accounts restricted, and the buyer notices.

---

## Iteration cadence

After every 50 sent: pull reply rate, booked-call rate, and the most common objection. If E1 reply rate is < 3% after 100 sent, rewrite the subject and personalized line. If reply rate is fine but booking rate < 30%, the call CTA needs work. Do not change everything at once.

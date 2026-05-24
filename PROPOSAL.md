# Reach — Working Proposal (DRAFT, pending Sergey's review)

Status: pre-validation, pre-code. This is Claude's best-guess synthesis after
one interview turn (Fiji trip data) + competitive recon. Treat every line as
a claim Sergey can strike through or rewrite.

---

## 1. Goal (unchanged)

Become a USD multi-millionaire via a software product. Trading $500 AUD is
not a viable path — math: ~3000x return needed; even sustained 20%/yr =
~44 years. Software business at $50k–200k MRR sells for $1.8M–$12M in 5–7
years. We commit to the software path.

## 2. Problem statement (Sergey's actual workflow, verified)

A photographer-YouTuber returning from an 8-day trip has:

- 586 RAW photos + 35 video clips (mirrorless body)
- 4 drone photos + 7 drone videos
- 15 phone clips
- 12 GoPro clips
- = ~659 files across 4 devices

Time to ship one 20-min YouTube video from this material: **~75 hours.**

| Phase                 | Hours        | Share   |
|-----------------------|--------------|---------|
| Ingest                | ~3           | 4%      |
| Photo cull            | ~9           | 12%     |
| Photo editing         | ~15          | 20%     |
| **Video assembly**    | **~48**      | **64%** |

The bleed is unambiguously the cold start in DaVinci Resolve: opening 69
clips, watching each one in real time, cutting fluff, sequencing.
Sergey's magic-wand answer: *"go through the initial set of videos from
multiple shooting devices, pick the good ones, line them up, cut the fluff."*

## 3. Product hypothesis

**AutoCut for travel/landscape photographer-YouTubers** — a Wails desktop
app that ingests mixed-device video footage and outputs a trimmed,
sequenced DaVinci Resolve timeline (FCPXML) ready for creative editing.

### Why not generalist AutoCut?

The space is crowded as of mid-2026: AutoCut.com, Eddie AI (NAB 2026),
Cutback Selects, Gling, FireCut, Descript, Adobe AI-Link. All are
transcript-/speech-first — built for talking-head, podcast, vlog-to-camera.
**None handle non-speech B-roll well.** None integrate the photographer's
photo workflow. Aftershoot owns photographer post-production ($8.8B images
processed in 2025) but their 2026 roadmap has no video.

### The wedge

"Visual-first auto rough cut for travel/landscape photographer-YouTubers,
with eventual photo+video unification." Positioning vs Aftershoot: "the
video companion." Eventual partnership/acquisition target.

## 4. MVP scope (v1.0)

**In:**
- Folder ingest of mixed video (Sony RAW, drone, GoPro, phone)
- Per-clip scene detection (PySceneDetect-equivalent via ffmpeg)
- Per-shot quality scoring: blur, exposure, stability, composition
- Fluff detection: dead air at clip start/end, severe shake, lens
  obstruction (smudge/fog), accidental recordings (under 2s, all black)
- Chronological grouping by EXIF timestamp + GPS clusters
- Export: FCPXML to DaVinci Resolve (native import, simpler than .drp)

**Out (deferred to v1.1+):**
- Photo integration
- Semantic search ("find the sunset shot")
- Best-take selection across multiple takes
- Audio analysis / speech segments
- Multi-cam sync
- Color matching
- Music sync

## 5. Tech stack

- **Shell:** Wails (Go + React/TS) — matches Sergey's stack, native Mac
  binary, no Electron.
- **Backend (Go):** orchestrates ffmpeg for decode + frames + scene cuts,
  manages SQLite project DB, writes FCPXML.
- **Vision model:** macOS-native Vision framework for v1.0 (free, fast,
  on-device); evaluate ONNX-bundled SigLIP for cross-platform later.
- **Distribution v1.0:** Mac-only direct download, signed + notarized,
  Stripe checkout. Windows in v1.1.

## 6. Pricing & monetization

- **$29 USD / month** or **$290 / year** (subscription, not perpetual).
- 7-day free trial, no credit card.
- Launch-week lifetime deal at $499 to seed first 50 users.
- Rationale: positioned premium-niche; Aftershoot $20–30/mo, AutoCut $10–25;
  saving 30+ hrs per project at $30/hr value-of-time = ~$900/project, so
  $29/mo is a no-brainer for an active creator doing ≥2 trips/year.

## 7. Path to $30k MRR (Reach's target)

- $29 ARPU × 1,035 paid subs = $30k MRR.
- TAM (travel/landscape photographer-YouTubers globally): ~100–300k.
- Need 0.5–1% conversion of TAM. Plausible if positioned correctly.

### Distribution

1. Sergey's own YouTube channel — build-in-public series ("I built this
   for my own Fiji-style trips").
2. Reddit: r/videography, r/photography, r/youtubers, r/dji.
3. Photographer Discord/Slack communities.
4. Aftershoot user overlap — eventual integration or co-marketing.
5. YouTube creator partnerships once we have 100+ paying users.

Target CAC: <$50.

## 8. Timeline

- **Month 1–3:** MVP build, Sergey is the only user, iterate on own trips.
- **Month 4:** Closed beta with 10 photographer-YouTubers from Sergey's
  network.
- **Month 5–6:** Public launch on Product Hunt + r/videography. Target
  50 paying subs ($1.5k MRR).
- **Month 7–12:** Content marketing + community presence. Target 200 subs
  ($6k MRR) by end of Year 1.
- **Year 2:** Add v1.1 features (photo integration, best-take). Target
  $15k MRR.
- **Year 3:** $30k MRR.
- **Year 5–7:** $50–100k MRR steady, or exit at $1.5–6M.

## 9. Kill criteria (when to abandon)

- Eddie AI or Gling ships travel-B-roll-specific features within 6 months.
- After Sergey + 5 photographer friends use the MVP, <3 of 6 say "I would
  pay $29/mo for this."
- After 6 months public, paying conversion from trial <2%.
- CAC consistently >$100.

## 10. Sergey's commitments required

- 15 hrs/week minimum (2 weeknights + 1 weekend day).
- One 4-week full-time sprint in the next 3 months to bootstrap the MVP
  core (compresses 6 months of nights/weekends into 4 weeks).
- Public commitment to building-in-public via YouTube channel.
- Willingness to be the avatar / face of the product.

## 11. Open questions still needing Sergey's input

(From the interview, blocking next design decisions:)

1. **Niche confirmed?** Travel/landscape photographer-YouTubers, or different vertical?
2. **15 hrs/week realistic?** Plus 4-week full-time sprint feasibility.
3. **Public avatar?** Comfortable being the face.
4. **Fluff definition:** what specifically to auto-trim from Fiji clips.
5. **Best-take criteria:** how Sergey picks between 3 takes of same shot
   (sharper / better light / more motion / best audio / composition).
6. **Mac-only v1?** Or does Windows-first/cross-platform matter for TAM.
7. **Build-in-public vs stealth?** Affects when we start the YouTube series.

---

## Decision needed from Sergey

Reply with one of:

- "yes all" — Claude drafts a 1-page tech-spec next, then a 4-week sprint plan.
- "yes except section X — change to Y"
- "no, the niche is wrong" — restart from problem statement.
- "pause" — stop generating, wait for explicit ping.

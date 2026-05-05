---
name: lp-launch-announcement
description: |
  Draft launch announcement copy for a Learn Prompting product, course, specialization, or event across one or more channels. Handles email, LinkedIn, Twitter/X, and Discord. Every channel uses the same base message (captured once) so the announcement stays consistent while each asset fits its channel's voice.
  TRIGGERS: "launch announcement," "announce the [course/specialization/product]," "draft the launch [email/post/thread]," "course launch copy," "announcement for [channel]," "first post for [channel]" in the context of a new product/course going live.
  Drafts one channel at a time. Does NOT batch-produce all channels in a single response.
---

# Launch Announcement — Learn Prompting

This skill drafts launch announcement assets one channel at a time, all sharing the same base message. Use it when a new Learn Prompting course, specialization, product, or event is going live and needs coordinated first-post copy across channels.

## What this skill is for

- Course / specialization launches (e.g., AI Studio Specialization, Prompt Hacking Fundamentals)
- Product launches (e.g., new Plus tier feature, new certification)
- Major event announcements (e.g., "going live with Logan on Friday")
- The **first** post of a multi-week campaign on each channel

## What this skill is NOT for

- Follow-up or mid-campaign posts (those belong in a broader content-calendar skill)
- Newsletters that are primarily editorial/news coverage (use a newsletter-specific skill)
- Long-form landing page copy (use a landing page skill)
- Drafting copy variants A/B for pricing positioning (handle variants at copy-writing time inside this skill if the brief calls for it)

---

## Step 1: Load references

Read `lp-brand-foundation/SKILL.md`, then load these files:

- `lp-brand-foundation/references/lp-voice-core.md` (always — note especially the Authority Stamp and Cross-Asset Awareness rules)
- `lp-brand-foundation/references/lp-anti-patterns.md` (always)
- `lp-brand-foundation/references/lp-about-company.md` (for accurate credibility signals, instructor bios, institutional proof)

Channel-specific voice files are loaded **only when that channel is being drafted** in Step 3. Never load all channel voice files upfront.

If the brief targets a specific ICP, also load:
- `lp-brand-foundation/references/lp-icp.md`

### Adjacent-content check (required)

Before drafting any channel, confirm with the user what has already been published about this launch in the last 2 to 4 weeks. At minimum: the most recent newsletter, any related blog post, any related promo email, and any pinned social post. Identify which beats have already been covered (stories, anecdotes, data points, moments, project names, pricing hints).

**The launch copy must not re-tell any of those beats.** Engaged subscribers will have seen them, and a launch email that re-narrates last week's newsletter reads as lazy. Rotate to a different angle per the Cross-Asset Awareness rule in `lp-voice-core.md`: a credibility-stamp framing instead of a narrative one, a different ICP lens, a zoomed-in craft detail the recap glossed over, or a new hook entirely.

If the user can't immediately name what's been sent, pause the draft and ask them to paste or link the prior assets. Skipping this check is the most common way launches end up repetitive.

---

## Step 2: Capture the launch brief (once per launch)

The launch brief is the **single source of truth** for every channel asset. Capture it once, then reuse it for every channel. If any field is missing, ask the user before drafting.

Required fields:

1. **Product name** — the exact name as it should appear in copy (e.g., "Build Real Apps in Google AI Studio")
2. **One-line positioning** — what it is, in one sentence
3. **CTA URL** — the destination link for the primary CTA
4. **Launch date** — when the first posts go live
5. **Key proof points** — 3 to 6 concrete specifics the reader should walk away with. For courses, this usually means: project list, key techniques or features, duration/format
6. **Instructor / spokesperson** — full name, title, one-line credibility (e.g., "Chandler Kilpatrick, Head of Education & Content, taught hundreds of thousands of people generative AI")
7. **Credibility signals** — named partnerships, institutional proof, research credentials. For each signal, mark **light** (mention briefly) or **heavy** (lead with it).
8. **Target ICP(s)** — Tech Practitioner, Business Leader, Both, or other. This shifts the tone dial per `lp-voice-core.md`.
9. **CTA type** — Purchase / Newsletter signup / Event RSVP / other
10. **Copy guardrails** — anything the copy must AVOID. Common guardrails:
    - No price mention
    - No comparison to other products (e.g., Plus subscription)
    - No urgency or cohort-style framing
    - No specific framing that depends on an unresolved business decision
    - "Variant-agnostic" means the same copy must work regardless of downstream positioning decisions
11. **Adjacent content already sent** — paste or link every asset the same audience has already seen about this launch in the last 2 to 4 weeks (newsletter recap, blog post, promo email, pinned social post). For each one, note the specific beats it covered (stories, moments, data points, project names) so those beats can be avoided in the launch copy. This is the implementation of the Cross-Asset Awareness rule in `lp-voice-core.md`. If nothing has been sent yet, write "None." Do not leave this field blank.
12. **Visual asset** — link or path to a GIF, screenshot, or short video of the finished product in action. Required for any channel asset that's primarily visual (Twitter, LinkedIn, Discord). If no visual exists yet, the brief is incomplete: pause drafting and ask the user to produce one (a full-screen capture of the live product, not a cramped sidebar view) before continuing. Static-text launches without a visual underperform on these channels.

Optional fields:
- **Channel order** — if the user wants a specific sequence (otherwise default: Email → LinkedIn → Twitter/X → Discord)
- **Hashtags** — required or not (default: follow channel voice file)
- **Prior assets** — links to prior campaign copy if any exists, for reference

If the user is running the skill mid-campaign (where some channels are already drafted), they should paste the existing brief rather than rebuild it. Store the brief in the conversation so every channel references the same version.

---

## Step 3: Draft one channel at a time

**Do not draft all channels in a single response.** The user picks the channel, the skill loads that channel's voice file, drafts, iterates, and then asks which channel is next.

For each channel:

1. **Ask which channel to draft next.** Offer the remaining channels from the brief. If no order was specified, suggest starting with Email (highest intent) or Twitter/X (highest volume / lowest cost to iterate).

2. **Load the channel's voice file:**
   - Email → `lp-brand-foundation/references/lp-voice-email.md`
   - LinkedIn → `lp-brand-foundation/references/lp-voice-linkedin.md`
   - Twitter/X → `lp-brand-foundation/references/lp-voice-twitter.md`
   - Discord → `lp-brand-foundation/references/lp-voice-discord.md`

3. **Draft the asset** following the channel's content-type arc:
   - **Email:** use the "Course Launch / Enrollment" sub-segment in `lp-voice-email.md`. "Hey there," opening, one clear CTA on its own line, "Happy Learning!" sign-off, subject line names a specific AI product or tool.
   - **LinkedIn:** use the "LinkedIn Post (Event / Announcement)" arc. First 3 lines must hook before the "see more" cut (~210 chars). 1,000-1,500 char optimal. No hashtags (per `lp-voice-linkedin.md`).
   - **Twitter/X:** use the "Product Launch" content type arc. Thread 5-10 tweets. Each tweet ≤280 chars and self-contained. Tag relevant people (e.g., `@OfficialLoganK`) when the credibility signal calls for it. No hashtags inside threads.
   - **Discord:** use the "Announcements and Updates" pattern. 2-4 sentences max for the core announcement. Link to the full resource. Encourage genuine discussion (e.g., "drop a screenshot in #share-your-work") — not engagement theater.

4. **Apply the base message consistently.** Every channel must hit: product name, positioning, proof points, instructor, credibility signals (at the weight specified in the brief), and CTA URL. Only the voice, length, and format change across channels.

5. **Respect the guardrails.** Before finalizing, re-read the draft against every guardrail in the brief. Flag any unavoidable conflicts back to the user instead of silently ignoring them.

6. **Run the anti-patterns check** (Step 4 below) before presenting the draft.

7. **Present the draft** with a compact "what was applied" summary: channel voice rules followed, guardrails respected, hook length (for LinkedIn), tweet count and char counts (for Twitter), subject line (for Email).

8. **Iterate if the user requests changes.** Apply the change to that channel only. The base message doesn't shift. If the user's change would conflict with the base message across other channels, flag it.

9. **Ask which channel is next** when the user approves the current draft.

---

## Step 4: Anti-patterns and voice QA (mandatory gate)

This step is a HARD GATE. Drafts MUST NOT be presented to the user until they pass a full audit. The audit is output in chat as a structured section of the response, not held in internal reasoning.

### How the gate works

1. Run the full audit against the categories below.
2. Output the audit before the draft, in a section titled "QA audit."
3. Any FAIL: revise the draft, re-run the FULL audit (fixes can introduce new issues), output the new audit.
4. The draft is presented only when every check is PASS.

A draft known to fail any check must never reach the user. "I noticed a small issue, you can fix it" hand-offs are forbidden. Fix it, re-audit, then present.

### Required audit format

One line per category, marked PASS or FAIL, with the specific evidence that was checked. A line that says only "PASS" without evidence does not count as audited.

Example output:

> **Banned verbs (delve, leverage, harness, unlock, etc.):** PASS. Full body scanned, none present.
> **Em-dashes:** PASS. Zero present.
> **Rule-of-Three / staccato sentence clustering:** FAIL. "The ferns sway. The canopy shifts. You're back in the moment." Three consecutive short sentences with matching rhythm. Will revise.

### Audit categories (every category required, in this order)

**From `lp-anti-patterns.md` (audit every section in the file):**
- Banned verbs
- Banned adjectives
- Banned nouns
- Banned adverbs and transitions
- Filler phrases
- Opening cliches
- Empty intensifiers
- Formulaic constructions (the big ones, including "X isn't just Y, it's Z," "Not only X but also Y," "Whether X or Y," "On one hand... on the other," "It's not about X, it's about Y")
- Fake authority claims
- Soft authority quantifiers (without citation)
- Weak conclusions
- AI-specific tells
- Hedging clusters (including "actually," "just," "maybe" as flagged in the lp-voice-core.md Revision Checklist)
- Em-dashes (zero tolerance, including in meta-commentary inside this file)
- Rule-of-Three overuse (triple-staccato sentence clusters, triple adjectives, three-point structures in every paragraph)
- Signposting overdose
- Learn Prompting-specific anti-patterns ("democratizing AI," "empowering," "future-proof your career," "stay ahead of the curve," etc.)

**From `lp-voice-core.md` Revision Checklist:**
- Active voice (any passive voice flagged with the actor identified)
- Concrete specifics over abstractions (named models, numbers, techniques, people)
- Reader as protagonist
- Frame paid as deeper, never as unlocked
- Authority stamp (titles inline) where names transfer authority
- The ultimate test: "Would this sound the same if any other AI education company wrote it?"

**Channel-specific (load the channel's voice file and audit its rules):**
- Email: `lp-voice-email.md` (Hey there opening, Happy Learning sign-off, subject names a specific AI product, preview text 60-90 chars and complements rather than restates the subject, no full-sentence hyperlinks, one raw URL maximum on its own line, secondary links as hyperlinked text on their own line, CTA text 1-2 words)
- LinkedIn: `lp-voice-linkedin.md` (hook under 210 chars, no hashtags, body 1,000-1,500 chars)
- Twitter/X: `lp-voice-twitter.md` (each tweet ≤280 chars, tag list correct, no hashtags inside threads)
- Discord: `lp-voice-discord.md` (2-4 sentence core, genuine discussion prompt, share-your-work rules)

**Cross-asset awareness (from `lp-voice-core.md`):**
- Adjacent assets the same audience has seen in the last 2-4 weeks have been confirmed (or the user paused for confirmation).
- No re-told beats from those prior assets (stories, anecdotes, data points, moments, project names).
- A different angle, ICP lens, or framing is used per the rotation rules.

**Visual asset (for visual channels: Twitter, LinkedIn, Discord):**
- A finished-product GIF, screenshot, or video is referenced or attached. Static-text launches without a visual underperform on these channels.

### Failure handling

If any check fails:

1. Revise the draft to fix the failure.
2. Re-run the FULL audit. Fixes can introduce new failures (e.g., rewording to remove a banned verb may introduce a banned adjective). Partial re-runs are not allowed.
3. Output the new audit.
4. Repeat until every check is PASS.

Only then proceed to the automated detector gate below.

### Automated detector gate (final, mandatory)

Once the manual audit above is fully PASS, run the shared `ai-writing-detector` skill against the draft as the final automated check. The manual audit covers voice and content; the detector covers regex-level pattern coverage that's easy to miss in human reading.

1. Invoke the `ai-writing-detector` skill on the current draft.
2. The detector auto-resolves to `lp-anti-patterns.md`, `lp-voice-core.md`, and the channel voice file from the cwd.
3. Apply every confirmed flag directly to the draft.
4. Re-run the detector. Repeat until the report is **100% clean** (no confirmed flags; borderline items resolved or explicitly justified).
5. Only after the detector is clean, present the cleaned final draft to the user. Do not show the detector report unless asked.

If the `ai-writing-detector` skill is not available, stop and tell the user — do not skip the gate or improvise a substitute.

### What this gate prevents

- Banned words or phrases shipping in copy because they were missed in scanning.
- The user being asked to do QA work that should have happened before presentation.
- Rule drift between the reference files and what lands in drafts.

---

## Step 5: Deliver

When all requested channels are approved:

1. **Save the working file** to `output/YYYY-MM-DD-[product-slug]-launch-announcements.md`. Use the launch date, not the drafting date. Include all channel drafts, the full brief, and a timestamp.

2. **Offer to update Notion tasks.** If the user has skeleton tasks in the Learn Prompting Task Tracker that correspond to these channels, offer to populate the approved copy into those tasks' content bodies via the Notion MCP. Do not auto-update without explicit confirmation.

3. **Flag any reference file gaps** you noticed during the run. Common gaps:
   - Missing instructor bio in `lp-about-company.md`
   - Outdated product info (e.g., wrong project count, wrong URL)
   - Missing social handles for people you had to reference
   Ask whether the user wants you to update the reference files — do not auto-edit reference files during a drafting run.

---

## Launch Brief Template (copy into conversation when starting a run)

```
PRODUCT NAME:
ONE-LINE POSITIONING:
CTA URL:
LAUNCH DATE:

KEY PROOF POINTS:
-
-
-

INSTRUCTOR / SPOKESPERSON:
  Name:
  Title:
  One-line credibility:

CREDIBILITY SIGNALS:
  -  [signal]  (light / heavy)

TARGET ICP(s):

CTA TYPE: (Purchase / Newsletter / Event RSVP / other)

COPY GUARDRAILS (what to AVOID):
-
-
-

ADJACENT CONTENT ALREADY SENT (last 2-4 weeks, same audience):
  - [asset name / link]: [specific beats covered — stories, moments, data points, project names to avoid re-telling]
  - [asset name / link]: [beats]
  (Write "None" if nothing has been sent yet. Do not leave blank.)

VISUAL ASSET (GIF / screenshot / video of the finished product):
  - [link or path]
  (Required for Twitter, LinkedIn, Discord. Use a full-screen capture, not a cramped sidebar view. If none exists, pause drafting until one is produced.)

CHANNEL ORDER: (optional, default Email → LinkedIn → Twitter/X → Discord)

HASHTAGS: (required / optional / none)

PRIOR ASSETS: (optional)
```

---

## Notes

- The reason this skill is channel-by-channel instead of batched is that iteration happens per channel. Batching produces drafts the user then has to revise in parallel, which is slower than iterating one at a time. Single-channel runs also let the user catch a voice issue early and apply the fix to later channels.
- If the user asks for all channels in one shot anyway, honor the request but flag that the quality is lower than sequential drafting and offer to refine any that miss.
- This skill does not handle copy variants (A/B) for pricing positioning. If the brief says "variant-agnostic," write copy that works without that decision. If the brief says "needs variant A and B," draft both versions of the same channel asset in sequence (A first, then B, as two separate runs through Step 3).

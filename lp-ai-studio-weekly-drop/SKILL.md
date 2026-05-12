---
name: lp-ai-studio-weekly-drop
description: |
  Draft the weekly multi-channel announcement for two new project builds added to the Build Real Apps in Google AI Studio specialization. Produces email, LinkedIn, Twitter/X, and Discord drafts in sequence (one channel at a time), each gated by the canonical manual QA audit AND the ai-writing-detector skill. Stage 3+ momentum framing per `lp-voice-core.md` (course-is-growing, not relaunch). Default behavior: once all four channels are approved, drafts auto-save to `output/YYYY-MM-DD-ai-studio-weekly-drop.md`. Opt-out by saying "don't save" or "chat only" during the run.
  TRIGGERS: "weekly drop", "weekly project drop", "weekly project announcement", "two new projects this week", "this week's projects", "Monday drop", "weekly AI Studio update", "weekly Google AI Studio announcement", "announce the new projects", "announce this week's builds", "drop the new builds", "new project announcement for Google AI Studio", "AI Studio weekly".
  Drafts one channel at a time. Does NOT batch-produce all four in a single response.
---

# AI Studio Weekly Drop (Learn Prompting)

This skill drafts the recurring multi-channel announcement for two new project builds shipped to the Build Real Apps in Google AI Studio specialization each week. Drafts stay in chat by default. Saving to the `output/` folder requires explicit user confirmation at the end.

## What this skill is for

- Weekly announcements of two new project builds added to the live AI Studio specialization
- Stage 3+ "what's new this week" momentum framing per `lp-voice-core.md` Audience-Stage Framing
- Coordinated drops across email, LinkedIn, Twitter/X, and Discord (Chandler's first-person voice)

## What this skill is NOT for

- New course launches (use `lp-launch-announcement`)
- Single-channel ad-hoc posts (load the relevant voice file and draft directly)
- Long-form landing page copy
- Editorial newsletters (use a newsletter-specific skill if one exists)

---

## Step 1: Load references

Read `lp-brand-foundation/SKILL.md`, then load:

- `lp-brand-foundation/references/lp-voice-core.md` (always; note especially the Magical-Outcome Open, Authority Stamp, Cross-Asset Awareness, and Audience-Stage Framing rules)
- `lp-brand-foundation/references/lp-anti-patterns.md` (always; required for the QA gate in Step 4)
- `lp-brand-foundation/references/lp-about-company.md` (for instructor bios and institutional facts)

Channel-specific voice files load only when that channel is being drafted in Step 3. Never preload all four channel files.

### Adjacent-content check (required before drafting any channel)

Use the agent's working context first. Do not force the user to re-enumerate what they already shared.

**Default behavior:**

1. If recent assets exist in the current chat session (e.g., earlier in this conversation), use them as the working context for Cross-Asset Awareness. Do not ask the user to re-list them.
2. If `output/` contains files dated within the prior 2 to 4 weeks (e.g., `output/YYYY-MM-DD-ai-studio-weekly-drop.md`), read the most recent one to extract the prior week's hook angles, anecdotes, demo examples, and project names. Use that as the working context.
3. Only if neither (1) nor (2) provides usable context: ask the user to confirm the **last week's set of assets only**. A single short summary is enough (e.g., "Last week was Photo Animator and News Briefing App with the Harry Potter hook on email and Twitter, the Veo-first-model hook on LinkedIn, and Chandler's I-tested-it anecdote on Discord."). Do not require a full audit of every asset.

For whatever context is available, identify the specific beats used: hook angle, anecdote, demo example, project name, framing. The current week's drop must rotate to a different angle per `lp-voice-core.md` Cross-Asset Awareness rule, especially for LinkedIn and Discord (where the audience is most likely to spot repetition).

Skipping this check is the most common way weekly drops feel repetitive. But forcing the user to enumerate context the agent already has wastes the user's time and is its own anti-pattern.

---

## Step 2: Capture the weekly drop brief

The brief is the single source of truth for all four channels. Capture it once, then reuse it for every channel. If any required field is missing, ask before drafting.

Required fields:

1. **Project 1 name** (exact name as it should appear in copy, e.g., "AI Photo Animator")
2. **Project 1 magical outcome** (the wonder the reader can now create, framed as an outcome the reader can imagine immediately, not a feature description)
3. **Project 1 mechanism** (what AI capability powers it, what the reader inputs and outputs)
4. **Project 1 demo example** (a concrete scenario tied to the visual asset; e.g., "make the leaves in the background move on a forest hike photo")
5. **Project 2 name**
6. **Project 2 magical outcome**
7. **Project 2 mechanism**
8. **Project 2 demo example**
9. **Visual asset** (GIF or screenshot of the lead project's finished output). Required for email, Twitter, and LinkedIn. If absent, pause drafting until one is produced. A full-screen capture, not a cramped sidebar view.
10. **Adjacent content already sent** (last 2 to 4 weeks; same audiences). For each prior asset, note the specific beats covered so they can be avoided.
11. **CTA URL** (default: the AI Studio specialization course URL, https://learnprompting.org/specializations/google-ai-studio)
12. **Cadence framing override** (default copy: "We add new projects to the course regularly, each covering a different part of Google AI Studio. The course keeps growing." If the user wants different phrasing this week, capture it here.)
13. **Pricing line** (default: variant-agnostic Stage 3+ soft FOMO. If the user wants no pricing or a harder pricing pressure, capture that here.)

Optional fields:
- **Channel order override** (default: Email, then LinkedIn, then Twitter/X, then Discord)
- **Confirmation that this is the launch / availability announcement** (vs. a different content type that mistakenly triggered this skill)

---

## Step 2.5: Propose magical-opening directions

Before drafting the email, propose 5 to 10 magical-opening anchors tailored to Project 1's outcome. Each anchor is a different cultural or experiential reference that could carry the wonder. The user picks one (or asks for more, or specifies their own) before drafting begins.

Why this step exists: the Magical-Outcome Open lives or dies on the cultural reference. The wrong reference flattens the entire asset. Proposing options upfront surfaces the strongest match before any drafting effort is spent.

### Format

For each anchor, write one line in this shape:

> **Anchor (1 to 3 words)**: one-sentence framing of the magical claim, in the voice the email would actually use.

Each framing must be specific enough that the user can imagine the full hook from that one line. Generic gestures ("evokes wonder") do not count.

### Example (for Project 1 = AI Photo Animator powered by Veo)

> **Harry Potter**: "Harry Potter moving photos are real."
> **Living portraits**: "Portraits that look back at you."
> **The Pensieve**: "Memories you can step back into. Pull any photo."
> **Home movies**: "The home-movie effect, from a single still."
> **Time-lapse**: "Five seconds of motion from a frozen second."
> **Kid mode**: "The 'make it move' button kids have been asking for since the iPad."
> **The moment after**: "What happened in the second after the shutter clicked."
> **Old photos, alive**: "Every photo in the family album, just slightly alive."
> **Replay**: "The hike with your favorite person, on rewind."
> **Ghibli**: "Studio-Ghibli wind, on any landscape you've shot."

### Scope of the chosen anchor

The picked anchor drives the **email** hook and the **Twitter** main-tweet hook (Twitter inherits the email's magical opener for visual-channel consistency). It does NOT drive the LinkedIn or Discord hooks; those rotate to different angles per Cross-Asset Awareness.

### User's possible responses

- **"Pick option N"**: proceed to Step 3a using that anchor.
- **"None of these, try something more X"**: regenerate 5 to 10 new options in the requested direction.
- **"Combine X and Y"**: blend the two and confirm the resulting hook before drafting.
- **"Just draft, you pick"**: pick the strongest anchor for the brief's audience and visual asset, name the choice in the QA notes, proceed.

Do not begin drafting Step 3a until the anchor is confirmed.

---

## Step 3: Draft channels in sequence

Order is fixed unless the user explicitly overrides it: **Email, then LinkedIn, then Twitter/X, then Discord**.

Do NOT draft multiple channels in one response. The user reviews each, requests revisions, then approves before the skill moves to the next channel. Single-channel iteration produces higher-quality drafts than parallel batching.

### 3a. Email

1. Load `lp-brand-foundation/references/lp-voice-email.md`.
2. Apply the Magical-Outcome Open per `lp-voice-core.md`. Lead with the wonder of Project 1's outcome before naming the feature. The hook should pass the test: a non-technical reader feels "oh, that's cool" from the first line alone.
3. Use Stage 3+ "what's new this week" framing, not relaunch language. Past launches referenced in passing only.
4. Body structure:
   - "Hey there," opening
   - Magical-outcome hook for Project 1 (one sentence), followed by the concrete demo anchored on the visual asset
   - Brief reveal of Project 1 with **bold** product name
   - Project 2 with magical-outcome framing (softer if less visually evocative)
   - "Both are live in the course now." with a secondary CTA ("See them") on its own line as hyperlinked text. Different format than the primary CTA below, per `lp-voice-email.md`.
   - Course context line (existing projects, Foundations and Tools & Features modules)
   - Cadence framing line ("We add new projects to the course regularly, each covering a different part of Google AI Studio. The course keeps growing.")
   - Instructor authority stamp: "Chandler Kilpatrick, Head of Education & Content at Learn Prompting, vibe codes through every project alongside you." Title inline per `lp-voice-core.md` Authority Stamp rule.
   - Soft pricing line for fence-sitters (early bird vs. post-launch), only if pricing is in the brief
   - Primary CTA on its own line: "Start building:" + raw URL
   - "Happy Learning!" sign-off + "- Learn Prompting Team"
5. Subject line: name a specific AI product or recognizable cultural reference (MrBeast-style, not news-headline). Drives 35%+ opens per `lp-voice-email.md` benchmarks.
6. Preview text: 60 to 90 chars. Complements the subject without restating it. Adds a different beat (e.g., introduces the second project or the timing).
7. Run Step 4 QA gate (manual audit + ai-writing-detector).
8. Present to user. Iterate as needed. Move to LinkedIn only after explicit approval.

### 3b. LinkedIn

1. Load `lp-brand-foundation/references/lp-voice-linkedin.md`.
2. Use a Tech-Practitioner-leaning contrarian or research-led hook. This is a different angle from the email's magical-outcome opening, per Cross-Asset Awareness. The hook bridges to Business Leaders by extending the technical claim into a strategic implication.
3. Hook must fit in the first ~210 characters (visible above the "see more" cut).
4. Body structure:
   - Bold contrarian or research-led hook (1 to 2 sentences, ~180 chars max)
   - Course context with "two new project builds" named, instructor inline with full title (Chandler Kilpatrick, Head of Education & Content at Learn Prompting)
   - Two bullet points (one per project) with concrete examples and specific demo prompts
   - Strategic frame paragraph (what becomes possible when teams use AI as a building block, or equivalent Business Leader frame)
   - Cadence framing line
   - "Link in comments." as the secondary CTA pattern
5. Tag the company that's directly relevant to the claim (e.g., Google DeepMind for Veo content), never the generic parent. Tag sparingly per `lp-voice-linkedin.md`. Skip tagging individuals who appeared in the prior LP post.
6. No hashtags.
7. Char count 1,000 to 1,500 optimal, 2,500 max.
8. First comment carries the URL: "Full course: [URL]"
9. Run Step 4 QA gate.
10. Present, iterate, approve, move to Twitter/X.

### 3c. Twitter / X

1. Load `lp-brand-foundation/references/lp-voice-twitter.md`.
2. Default format: single long-form tweet plus one reply with the link. The reply pattern keeps clicks on X (the algorithm penalizes link posts that send users away).
3. The Magical-Outcome Open from email can carry to Twitter; partial audience overlap doesn't violate Cross-Asset Awareness across separate channels. If the prior week's tweet used the same opening style, rotate.
4. Tag relevant accounts (e.g., @GoogleDeepMind for Veo) within the first ~280 chars so the tag is visible above the show-more cut and the notification fires.
5. Main tweet structure:
   - Magical-outcome hook + product / Veo callout with @-tag
   - One sentence introducing the two new project builds with instructor inline (Chandler Kilpatrick, Head of Education & Content at Learn Prompting)
   - Two bullet points (one per project) with the specific demo example
   - "Both live in the course now." with a downward arrow emoji pointing to the reply tweet
6. Reply tweet: brand emoji (e.g., astronaut) + raw link.
7. Attach the visual asset (forest-hike GIF or equivalent) to the main tweet, not the reply.
8. No hashtags inside threads.
9. Run Step 4 QA gate.
10. Present, iterate, approve, move to Discord.

### 3d. Discord (Chandler's first-person voice)

1. Load `lp-brand-foundation/references/lp-voice-discord.md`.
2. **First person.** Discord is an explicit exception to the third-person brand voice rule. "Just dropped...", "I tried...", "I shipped..." All read as Chandler posting personally, not the LP brand account.
3. Use a peer-to-peer "I tested it" anecdote rather than a scroll-stop hook. Discord readers already opted in; the hook signals "this is relevant to you specifically."
4. Body structure:
   - Direct first-person announcement (e.g., "Just dropped two new builds in the AI Studio specialization.")
   - **Bold** Project 1 name + colon + concrete description + Chandler's "I tried" personal anecdote anchored on the demo
   - **Bold** Project 2 name + colon + concrete description
   - "Both live now." + cadence framing line
   - Course URL on its own line
   - Genuine discussion prompt directing to a specific channel (e.g., #i-built-this), expressing real curiosity in what the reader will build. Not engagement theater (no "What do you think?" generic prompts).
5. Use Discord-native formatting: **bold** for emphasis, `inline code` for technique and model names (e.g., `Veo`, `Google Search grounding`, `Google AI Studio`).
6. Lean into the playful Discord register. Community-native vocabulary like "unhinged" works here in a way it would not in email.
7. Personal anecdotes for Chandler must be plausible (he vibe-codes through every project as part of his job) but should NOT fabricate specific relationships, named friends, or unverifiable details. State what the tool did. Let Chandler personalize at posting time if he wants to add a specific reaction.
8. Run Step 4 QA gate.
9. Present, iterate, approve. Proceed to Step 5.

---

## Step 4: QA gate (mandatory, runs per channel before presenting)

This is a HARD GATE. No draft is presented to the user until both checks PASS.

### 4a. Manual audit

Apply the canonical QA gate from `lp-launch-announcement/SKILL.md` Step 4. Output the audit in chat as a structured section titled "QA audit," before the draft. Mark each category PASS or FAIL with the specific evidence checked. A line that says only "PASS" without evidence does not count as audited.

The audit covers:
- Every section in `lp-anti-patterns.md` (banned verbs, adjectives, nouns, adverbs, opening cliches, formulaic constructions, fake authority, weak conclusions, AI tells, hedging clusters, em-dashes, Rule-of-Three overuse, signposting, LP-specific anti-patterns)
- The Revision Checklist in `lp-voice-core.md` (active voice, concrete specifics, reader-as-protagonist, frame-paid-as-deeper, authority stamp, the ultimate test)
- The channel-specific rules in the relevant `lp-voice-[channel].md` file
- Cross-asset awareness (no re-told beats, different angle from prior assets)
- Visual asset attached or referenced (for visual channels)

If any category FAILS, revise the draft and re-run the FULL manual audit. Partial re-runs are not allowed. Fixes can introduce new failures.

### 4b. AI-writing-detector skill

Once the manual audit is fully PASS, invoke the `ai-writing-detector` skill on the draft. The detector is a second-pass automated check that catches AI-pattern fingerprints the manual audit may miss.

If the `ai-writing-detector` skill is not installed or available, stop and tell the user the detector must be installed before this skill can finish. Do not skip the gate or substitute another check. Per `CLAUDE.md`:

> "If a skill invokes `ai-writing-detector` and Claude Code reports the skill is not available, stop and tell the user the detector must be installed before the current skill can finish. Do not skip the gate or improvise a substitute."

### 4c. Failure handling

If the detector flags any issues:
1. Revise the draft to address each flag.
2. Re-run the FULL manual audit (4a). Fixes can introduce new manual-audit failures.
3. Re-run the detector (4b).
4. Repeat until both audits are clean.

Only when both 4a and 4b are clean does the draft get presented to the user.

---

## Step 5: Deliver

When all four channels are approved by the user:

1. **Default behavior: auto-save.** Save all four channel drafts to `output/YYYY-MM-DD-ai-studio-weekly-drop.md`. Use the launch / send date, not the drafting date. Save automatically without prompting. Include the brief, the magical-opening anchor chosen, the four channel drafts, the QA audit summaries (manual + detector), and a timestamp.
2. **Opt-out trigger:** if the user says "don't save," "skip the save," "chat only," or equivalent at any point during the run, skip the save and confirm the drafts will not persist.
3. **Save location:** root-level `output/` folder only. Use the file naming convention from `CLAUDE.md` Output Storage.
4. **Filename collision:** if a file with the same date already exists, append a suffix (e.g., `output/YYYY-MM-DD-ai-studio-weekly-drop-v2.md`) rather than overwriting. Flag the duplicate to the user so they can decide whether to consolidate.
5. **Confirmation message:** after saving, post the file path so the user has a one-click link.

Flag any reference file gaps noticed during the run:
- Missing instructor bio details in `lp-about-company.md`
- Outdated product info (project count, course URL, project names)
- Missing visual assets for either project
- Cadence claim drift (if the team is no longer shipping two per week, flag for the cadence-line update)

Ask whether the user wants the references updated. Do not auto-edit reference files during a drafting run.

---

## Weekly Drop Brief Template (paste into chat when starting a run)

```
PROJECT 1:
  Name:
  Magical outcome:
  Mechanism:
  Demo example:

PROJECT 2:
  Name:
  Magical outcome:
  Mechanism:
  Demo example:

VISUAL ASSET (GIF or screenshot of the lead project's finished output):
  - [link or path]
  (Required for email, Twitter, LinkedIn. If none exists, pause until one is produced.)

ADJACENT CONTENT ALREADY SENT (last 2 to 4 weeks, same audience):
  - [asset name / link]: [specific beats covered so they can be avoided]
  - [asset name / link]: [beats]
  (Write "None" if nothing has been sent yet. Do not leave blank.)

CTA URL: (default: https://learnprompting.org/specializations/google-ai-studio)

CADENCE FRAMING OVERRIDE: (optional; default copy applies if blank)

PRICING LINE: (optional; "skip" to omit, default Stage 3+ soft FOMO if blank)

CHANNEL ORDER OVERRIDE: (optional; default: Email, LinkedIn, Twitter/X, Discord)

CONFIRMATION:
  This is the launch / availability announcement for the two projects above. (yes / no)
```

---

## Notes

- This skill is channel-by-channel rather than batched because iteration happens per channel. Single-channel runs let the user catch a voice issue early and apply the fix to later channels. Batching produces drafts the user then has to revise in parallel, which is slower than iterating one at a time.
- This skill's Stage 3+ momentum framing is the explicit alternative to `lp-launch-announcement`'s Stage 0-2 launch framing. If the user's request is for a NEW course launch (not a weekly drop on a live course), route to `lp-launch-announcement` instead.
- The Magical-Outcome Open works best when the lead project has a visually evocative outcome (something a non-technical reader can imagine immediately, like Veo animating a still photo). If neither of the two projects in a given week has a strong magical outcome, fall back to a "what's new this week" direct opener and flag the missed opportunity in the QA notes so the team can pair the next pair of projects with a strong visual concept.
- The cadence framing line ("We add new projects to the course regularly...") is part of the Stage 3+ value frame. By design it does NOT name a strict pace ("two per week") to avoid public commitment risk if the cadence slips. If the team wants to commit publicly to a pace, capture that decision in the brief and update this skill.
- "Regularly" is the canonical cadence word for this skill. Avoid "every week" or "twice a week" unless the user explicitly overrides in the brief.
- Personal anecdotes in Chandler's Discord voice must be plausible but cannot fabricate specific named relationships. State what the tool did. Let Chandler add his own reaction at post time.

# CLAUDE.md — Learn Prompting Marketing Operations

Standing instructions for Claude Code working in this repository.

---

## What This Repo Is

The operating system for Learn Prompting marketing. It contains skills for content creation, and will expand to include research, analytics, reporting, and other marketing functions as they are built.

Each skill folder has a `SKILL.md` that defines a complete workflow. The `lp-brand-foundation/` folder holds shared reference files that skills load selectively. Skills are the workflows. References are the knowledge. This file governs how Claude Code navigates between them.

---

## How to Handle Any Request

1. **Match the request to a skill.** Read the `description` field in each skill's YAML frontmatter. The trigger phrases are there. If multiple skills could apply, pick the most specific one.

2. **If a skill matches:** Read that skill's `SKILL.md` in full. Follow its steps exactly, in order. The skill specifies which reference files to load. Load only those files. Nothing more.

3. **If no skill matches:** Do not improvise a workflow. Tell the user: "No skill currently covers this task. I can help you draft one, or I can proceed with general knowledge and the brand-foundation references." Let them decide.

4. **If a skill references a file that doesn't exist** (e.g., `lp-voice-twitter.md`): Inform the user before drafting. Proceed with `lp-voice-core.md` only for that channel.

---

## Prerequisite: `ai-writing-detector` Skill

Content-producing skills in this repo invoke the `ai-writing-detector` skill by name as their final automated quality gate, in addition to the manual audit described in the next section. The skill is vendored into this repo at `ai-writing-detector/` and must be installed to Claude Code's skill registry before any content skill can complete its workflow.

**Install (one-time, per teammate).** From this repo's root:

```bash
mkdir -p ~/.claude/skills
ln -s "$(pwd)/ai-writing-detector" ~/.claude/skills/ai-writing-detector
```

Use a symlink (not a copy) so updates from `git pull` are picked up automatically. Verify with `ls ~/.claude/skills/`.

**This is a synced mirror.** The canonical copy lives in `atrium-growth-skills`. Do not edit the detector here directly; edit it in the canonical repo and run `scripts/sync-detector.sh` from there to propagate.

If a skill invokes `ai-writing-detector` and Claude Code reports the skill is not available, stop and tell the user the detector must be installed before the current skill can finish — do not skip the gate or improvise a substitute.

Both LP content workflows (`lp-launch-announcement`, `lp-community-outreach`) currently invoke the detector. Any future LP skill that produces publishable content MUST bake the gate into its SKILL.md as the final step alongside the manual audit below.

---

## Quality Gate for All Content Creation

Every content-producing request must end with an explicit anti-patterns and voice audit, output as a structured section of the response. This applies to skill-driven workflows, ad-hoc rewrites, and any Claude-generated text intended for use outside the conversation.

The audit must:

1. Cover every section in `lp-brand-foundation/references/lp-anti-patterns.md` (banned verbs, adjectives, nouns, adverbs, opening cliches, formulaic constructions, fake authority, weak conclusions, AI tells, hedging clusters, em-dashes, Rule-of-Three, signposting, Learn Prompting-specific anti-patterns).
2. Cover the Revision Checklist in `lp-brand-foundation/references/lp-voice-core.md` (active voice, concrete specifics, reader-as-protagonist, frame-paid-as-deeper, authority stamp, the ultimate test).
3. Cover the channel-specific rules in the relevant `lp-voice-[channel].md` file.
4. Mark each category PASS or FAIL with the specific evidence that was checked. A line that says only "PASS" without evidence does not count as audited.
5. Be visible in the response, not silent reasoning.

If any check fails, the draft is not presented. Fix the failure, re-run the FULL audit (fixes can introduce new issues), output the new audit. The draft is presented only when every check passes. "I noticed a small issue, you can fix it" hand-offs are forbidden. Claude fixes it, re-audits, then presents.

The canonical audit format and full category list lives in `lp-launch-announcement/SKILL.md` Step 4. Every existing and future content skill must adopt the same gate as its final step before presenting. Ad-hoc content requests with no skill match still run the same gate against the brand-foundation references.

---

## Reference Loading Rules

The skill files are authoritative on what to load. But these principles always apply:

- **Never load the entire `references/` folder.** Every file costs tokens. Load only what the skill's Step 1 names.
- **Never load a file speculatively.** If the workflow doesn't call for it, don't read it.
- **The `lp-brand-foundation/SKILL.md` is an index, not a workflow.** Read it only to confirm which files exist or to find the right file for a new task. Never execute it as a workflow.
- **Each reference file is the single source of truth for its domain.** Anti-patterns rules live in `lp-anti-patterns.md` and nowhere else. Voice rules live in the voice files and nowhere else. Do not maintain parallel rules in this CLAUDE.md.

---

## Content Voice

All Learn Prompting content uses the brand voice: third-person educational authority, research-backed, accessible. There is no personal/first-person voice in use. All content is published under the Learn Prompting brand.

The specific rules for the brand voice live in the voice files (`lp-voice-core.md`, `lp-voice-linkedin.md`, etc.) and in the workflow SKILL.md. This CLAUDE.md does not repeat them. Consult the files.

---

## Working With Source Content

- When the user provides a URL, fetch and read it before drafting. Do not ask them to summarize it.
- Do not supplement source content with web searches unless the user explicitly asks.
- Do not invent specifics (stats, names, quotes) not present in the source material. If a detail would strengthen the output but isn't available, note the gap.
- Distinguish platform-level metrics from product-specific metrics. A company's total revenue, user count, or volume cannot be attributed to a single product or feature unless the source explicitly confirms it. When in doubt, frame the stat as belonging to the company and note the product's relationship to it.
- When a post uses external stats, partner claims, or specific numbers, verify each claim against its named source before drafting. Flag any unverifiable claims to the user before proceeding. Do not embed a claim in a draft and expect it to be caught in review.

---

## Updating Reference Files

Edits to `lp-brand-foundation/references/` take effect for all future runs of every skill. Handle with care:

1. **Find the narrowest file.** A new banned word goes in `lp-anti-patterns.md`. A tone rule goes in the relevant voice file. A company fact goes in `lp-about-company.md`. Never put a rule in two places.
2. **Edit precisely.** Change only what needs changing. Do not rewrite surrounding content.
3. **Scan for contradictions.** Before saving, check whether the edit conflicts with rules in other files. Flag any contradictions to the user.
4. **Update `README.md`** if the edit adds or removes a reference file — keep the architecture tree current.
5. **Commit with a message** that describes the specific rule added or changed, not a generic "updated file."

---

## Adding New Skills

As the marketing operation grows, new skills will be added for tasks like research, analytics, reporting, and strategy. Every new skill follows the same pattern:

1. Create `lp-[skill-name]/SKILL.md`
2. Step 1 of the SKILL.md reads `lp-brand-foundation/SKILL.md` and names the specific reference files to load
3. Workflow-specific references (if any) live inside the skill's own `references/` folder, not in brand-foundation
4. Add the skill's trigger phrases to the YAML frontmatter so future requests route correctly
5. Update the architecture tree in `README.md` to include the new skill folder and its description
6. **If the skill produces publishable content** (posts, emails, articles, blurbs — anything read by a human outside this system), bake the manual audit gate (see "Quality Gate for All Content Creation" above) AND the `ai-writing-detector` gate directly into the workflow as its final steps: run the manual audit, then run the detector, revise, re-run until both score 100% pass. Voice guides win on conflicts — note any override in the output. Skills meant purely for internal strategy or analysis do not need these steps. The gates must live in the SKILL.md itself so the skill works when distributed standalone — do not rely on this file to carry the rule.

---

## Output Storage

All skill outputs are saved to the root-level `output/` folder, a single flat directory. The file name distinguishes what produced it: `YYYY-MM-DD-descriptive-slug.md` where the slug indicates the skill and topic (e.g., `2026-04-05-prompt-hacking-linkedin.md`, `2026-04-10-course-launch-announcement.md`).

By default, `output/` is git-ignored. Outputs are local working files, not version-controlled skill infrastructure. Each skill's SKILL.md specifies when and how to save here.

**Exception: weekly-drop consolidated records are git-tracked.** Files matching the pattern `output/*-ai-studio-weekly-drop.md` (and versioned variants like `*-ai-studio-weekly-drop-v2.md`) are excluded from `.gitignore` and committed to the repo. This gives the team one shared canonical record of each Monday's multi-channel announcement, regardless of which teammate ran the skill. New skills that should be similarly tracked must explicitly declare the exception in `.gitignore` and update this section.

---

## What NOT to Do

- Do not run `lp-brand-foundation` as a workflow
- Do not load reference files the current skill doesn't call for
- Do not duplicate rules from reference files into this CLAUDE.md
- Do not produce multiple variations unless the skill spec explicitly calls for them
- Do not use any word on the banned list in `lp-anti-patterns.md`, including in meta-commentary
- Do not save output files anywhere other than the `output/` folder — skill and reference folders are for reusable infrastructure only

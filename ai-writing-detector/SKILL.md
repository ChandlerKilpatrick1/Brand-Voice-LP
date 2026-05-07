---
name: ai-writing-detector
description: |
  Detect AI-generated writing patterns in any text. Client-agnostic: works with any client's anti-patterns file.
  Use this skill when the user asks to check text for AI slop, audit writing for AI tells, run an anti-pattern scan, review content for AI fingerprints, evaluate whether something reads as human-written, or clean up AI-sounding writing.
  Triggers include: "check for AI patterns", "does this sound like AI", "AI slop check", "anti-pattern scan", "audit this post", "clean up AI tells", "is this human-written", or any request to detect, flag, or fix AI writing patterns.
  Also use when the user uploads a blog post, article, or social media draft and asks for a writing quality review focused on authenticity.
---

# AI Writing Detector

Analyze text for AI-generated writing patterns. This skill is client-agnostic: it works with any client's anti-patterns file.

## Step 1: Determine Which Brand to Check Against

The detector needs the active brand's anti-patterns file (always) and voice-core file (when checking voice deviations alongside AI tells). Resolve the brand in this order — do not ask the user unless every check below fails.

### 1a. Auto-detect from path

Look at the current working directory or the path of the file being checked. Match the closest ancestor against the workspace pattern:

| Ancestor folder | Brand | Foundation path |
|---|---|---|
| `atrium-growth-skills/` | atrium | `atrium-growth-skills/atrium-brand-foundation/references/` |
| `learnprompting-growth-skills/` | lp | `learnprompting-growth-skills/lp-brand-foundation/references/` |
| `leveluplabs-growth-skills/` | lul | `leveluplabs-growth-skills/lul-brand-foundation/references/` |
| `uniswap-growth-skills/` | uni | `uniswap-growth-skills/uni-brand-foundation/references/` |

If the path lives inside `<brand>-growth-skills/`, use that brand's foundation. No question to the user.

### 1b. Auto-detect from explicit invocation

If the calling workflow skill names the brand explicitly (e.g., `lp-launch-announcement` invokes the detector), use that prefix.

### 1c. Fall back to asking

If 1a and 1b both fail (e.g., user pastes raw text in a chat with no path context), ask:
> "Which brand should I check against? (atrium / lp / lul / uni / generic)"

If the user picks `generic` or no brand foundations are reachable, use this skill's own `references/base-anti-patterns.md`.

### Files to load once the brand is resolved

- `<brand>-anti-patterns.md` — required for every run. Source of truth for the regex pass.
- `<brand>-voice-core.md` — required when the calling workflow asks for a voice check (the LUL/Uniswap pattern). Skip if only AI-tells are requested.
- `<brand>-voice-<channel>.md` — load when the channel is identifiable (LinkedIn post → `<brand>-voice-linkedin.md`, tweet → `<brand>-voice-twitter.md`, etc.).

The anti-patterns file is the source of truth for the regex pass. The script checks 100% of the patterns in whatever file is loaded.

## Step 2: Load References and Script

- The anti-patterns file determined in Step 1
- The voice files determined in Step 1 (if applicable)
- This skill's `scripts/detect_antipatterns.py` (the detection engine)

If the anti-patterns file has been updated since the script was last modified, the script may need updating to match. Flag this if detected.

## Step 3: Prepare the Input Text

The user will provide text in one of these ways:
- Pasted directly into the chat
- Uploaded as a file (.md, .txt, .html, .docx)
- Referenced from a URL or past conversation

Extract the raw text content. If it's a .docx file, use the docx skill to extract text first. If it's markdown, preserve the markdown since heading structure matters for some checks.

Save the text to `/home/claude/input_text.txt` for the script to consume.

## Step 4: Run the Detection Script

```bash
cd /home/claude && python3 [path-to-skill]/scripts/detect_antipatterns.py /home/claude/input_text.txt
```

The script outputs:
- A categorized report to stdout
- A JSON file at `/home/claude/full_results.json` with all match data

## Step 5: QA the Results

This is the most important step. The automated scan WILL produce false positives. Review every flagged item and classify it:

**True positive:** The pattern genuinely appears as described by the anti-patterns file. Example: "leverage" used as a verb, or a heading structured as "X: The Y You Need to Know."

**False positive (remove):** The regex matched something that doesn't violate the pattern. Common false positives:
- Markdown horizontal rules (`---`) matching the em-dash check
- Company name lists matching "triple adjective" patterns
- The word "third" as a noun matching "First/Second/Third" signposting
- A single Oxford comma not qualifying as "religious" use
- Quoted speech from a real person matching a banned phrase

**Borderline (flag but soften):** Technically real but contextually justified.

## Step 6: Generate the Report

Structure the final report as markdown:

```
# AI Slop Anti-Pattern Eval Report

**Client:** [client name or "general"]
**Anti-patterns file used:** [filename]
**Text analyzed:** [title or description]
**Anti-patterns checked:** [number] individual patterns across all categories
**Methodology:** Automated regex + word-boundary detection, followed by manual QA

---

## Overall Score
[Table: total checked, confirmed flags, borderline, false positives removed, corrected flag rate]

## Confirmed Flags
[Each flag with: what it is, where it appears, the exact text, why it's a flag, suggested rewrite]

## Borderline Items
[Flags that are technically real but context-dependent]

## False Positives Caught in QA
[Table: what was initially flagged and why it was removed]

## Category Breakdown
[Table showing every category with checked/flagged counts]

## Strong Human-Writing Signals
[Positive indicators: contraction count, personal pronouns, specificity, fragments, etc.]

## Recommendations
[Numbered list of specific changes, prioritized by impact]
```

## Step 7: Suggest Specific Changes

For every confirmed flag, provide:
1. The current text (verbatim)
2. A rewritten version that removes the anti-pattern
3. A one-line explanation of why the change works

Keep rewrites minimal. Change only what's needed. Don't rewrite the user's voice.

## Step 8 (Optional): Implement Changes

If the user asks to implement fixes, apply them using str_replace, then re-run the script to confirm all flags are resolved.

## Important Guidance

- Err toward false-positive removal, not over-flagging
- The anti-patterns list is about patterns, not individual words in isolation. "Landscape" is banned metaphorically, not for describing actual terrain.
- Structural checks require statistical thinking. One Oxford comma is not "religious use."
- The positive signals section matters as much as the flags
- Never rewrite the author's voice. Suggested changes should sound like the author.

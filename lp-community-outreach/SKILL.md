---
name: lp-community-outreach
description: |
  Plan and draft external-community outreach campaigns for a Learn Prompting product, course, specialization, or event. Covers discovery of candidate communities (Reddit, Discord, Telegram, Slack, niche forums), assessment of cultural norms and self-promotion rules, prioritization into tiers, and drafting of community-specific outreach assets one community at a time.
  TRIGGERS: "community outreach," "community research," "off-platform promotion," "external channel campaign," "where should we promote [product]," "find subreddits/discords/slack groups for," "campaign plan outside our own channels," "community-driven growth for [launch]."
  This skill is for EXTERNAL communities — communities Learn Prompting does not own. Owned channels (LP email list, LP LinkedIn, LP Twitter, LP Discord) are handled by lp-launch-announcement. Do not duplicate owned-channel drafts here.
---

# Community Outreach — Learn Prompting

This skill produces a campaign plan for promoting a Learn Prompting product in external communities, then drafts the specific outreach posts or comments for the approved communities one at a time.

## What this skill is for

- Course / specialization launches that need reach beyond the LP owned channels
- Time-bound enrollment pushes (e.g., "2 weeks to hit X enrollments")
- Finding and assessing subreddits, Discord servers, Telegram groups, Slack communities, and niche forums relevant to a given product topic
- Drafting outreach assets that respect each community's cultural norms (value-first vs. announcement-friendly vs. AMA-only, etc.)

## What this skill is NOT for

- Owned-channel launch copy (use `lp-launch-announcement`)
- Paid acquisition or ad buys (LP is currently pre-paid-acquisition per `lp-business-context.md`)
- Ongoing community management or moderator relationships (separate workflow)
- Influencer outreach where the primary unit is 1:1 DM negotiation (separate workflow)
- Press or podcast pitching (separate workflow)

---

## Step 1: Load references

Read `lp-brand-foundation/SKILL.md`, then load these files:

- `lp-brand-foundation/references/lp-voice-core.md` (always)
- `lp-brand-foundation/references/lp-anti-patterns.md` (always)
- `lp-brand-foundation/references/lp-about-company.md` (for credibility signals, instructor bios, accurate product facts)
- `lp-brand-foundation/references/lp-icp.md` (to match candidate communities to ICP)
- `lp-brand-foundation/references/lp-business-context.md` (strategic context — helps weigh "impress a partner" goals against pure enrollment goals, and flags pricing/positioning constraints like the Plus vs. Specialization separation)

Platform-specific voice files (e.g., `lp-voice-discord.md`) are loaded **only if an external community on that platform is in the final shortlist AND the outreach involves drafting a channel-native post**. Do not load speculatively.

If any file in the list is missing, flag it to the user and proceed with what exists.

---

## Step 2: Capture the outreach brief (once per campaign)

The outreach brief is the single source of truth. Capture it once, then reference it through every step. Ask before drafting if any required field is missing.

Required fields:

1. **Product name** — exact name as it should appear in copy
2. **Product URL** — destination link
3. **One-line positioning** — what it is, who it's for
4. **Campaign window** — start date, end date. This defines what "Tier 1" feasibility means (a community that takes 3 weeks of karma-building is not Tier 1 for a 2-week campaign)
5. **Primary goal + KPI** — e.g., "200 enrollments," "1,000 landing-page visits from non-owned channels," "qualified mentions in 3 Google-adjacent communities." Be specific.
6. **Secondary goal (if any)** — e.g., "impress Logan / Amar at Google," "build relationships with mods for future launches." This often outweighs raw enrollment volume and should be named explicitly, not inferred.
7. **Target ICP(s)** — Tech Practitioner, Business Leader, Security Professional, or other. Pulls from `lp-icp.md`.
8. **Warm connections and named people** — anyone who can post for us, tag us, quote-tweet, vouch, or make intros (e.g., "Chandler has Google insider access," "Logan at Google may quote-tweet"). Mark each as: confirmed / probable / ask needed.
9. **Assets already available** — existing content that can be repurposed as the outreach hook (project demos, blog posts, screenshots, tweets, newsletters). Outreach posts that link to a meaty artifact convert better than bare course links.
10. **Guardrails** — anything the campaign must AVOID. Common:
    - No spammy cross-posting of identical copy across subreddits
    - No posting where community rules ban self-promo (account-level risk)
    - No impersonation (e.g., a marketer posting as a student)
    - No undisclosed affiliation where disclosure is required (FTC / community rule)
    - No pricing mentions if the brief is variant-agnostic
    - No reliance on a partner quote-tweet unless confirmed
11. **Posting identity** — which account posts in which community. Options: LP brand account, a named individual (Chandler, Sander, Fady, etc.) posting with disclosure, a partner posting on our behalf. Community norms vary; a brand account gets banned from r/LocalLLaMA, a named builder does not.
12. **Adjacent outreach already done** — any posts, comments, or mentions already placed in external communities about this product in the last 4 to 8 weeks. Prevents the campaign from re-hitting the same community twice with similar copy.

Optional fields:
- **Budget** — most LP community outreach is zero-cost, but if any paid placements (mod partnerships, newsletter mentions) are available, note here
- **Success metrics per community** — if the user wants tracked UTMs or per-community click goals

Store the brief in the conversation. Every subsequent step references it.

---

## Step 3: Research and shortlist communities

Before recommending any community, do real research. Do not list communities from memory alone — sizes, activity, and rules change, and a dead subreddit or a banned-our-brand Discord is worse than no recommendation.

For each platform category below, produce a candidate list using WebSearch / WebFetch. Cover at minimum:

- **Reddit** — subreddits where the ICP asks questions the product answers. Include both broad (e.g., r/ArtificialIntelligence) and intent-based (e.g., r/GoogleAIStudio if it exists, r/LocalLLaMA for technical builders). Intent-based beats broad.
- **Discord** — AI developer servers, tool-specific servers (e.g., the official product's server if one exists), community-run AI builder servers
- **Telegram** — AI-focused channels and groups, particularly in regions where Telegram is the dominant channel
- **Slack** — paid and free AI / developer / vertical communities. Many require membership approval.
- **Niche forums and aggregators** — Hacker News (Show HN / Launch HN), Indie Hackers, Product Hunt communities, DEV.to, specialized forums in the product's domain

For each candidate community, capture:

| Field | What to record |
|-------|---------------|
| Name | Community name |
| URL | Direct link |
| Size | Members / subscribers / active users |
| Activity | Rough posting cadence ("dozens of posts/day" vs. "a few posts/week" vs. "dormant") |
| Self-promo rule | Banned / restricted / tolerated / welcomed. Cite the rule source (sidebar, pinned post, mod statement). Never guess — if unknown, mark as "needs verification" |
| Fit with ICP | High / Medium / Low, with one-line rationale |
| Fit with product topic | High / Medium / Low, with one-line rationale |
| Feasibility in campaign window | Tier 1 (actionable now) / Tier 2 (needs a warm-up week or relationship) / Tier 3 (multi-week / relationship-first) |
| Recommended approach | Announcement post / value-first contribution / AMA / partner-relayed / Show HN / link in replies to intent posts / mod outreach first / other |
| Posting identity | LP brand / named individual / partner. Match to the identities captured in Step 2. |
| Risk | Ban risk, karma risk, reputation risk, partner-relationship risk. Be specific. |

Then group the candidates into three tiers:

- **Tier 1 — Execute this campaign.** High fit, feasible within the campaign window, approach is low-risk and matches community norms.
- **Tier 2 — Execute only if Tier 1 slots fill quickly OR warm-up work is already in flight.** Higher-friction but worthwhile.
- **Tier 3 — Backlog.** Good for future campaigns, not this one. Worth naming so the user knows why they were considered and deprioritized.

Present the tiered shortlist to the user. Do NOT start drafting any outreach copy yet. Ask the user to confirm or adjust the Tier 1 list before proceeding to Step 5.

---

## Step 4: Design the campaign plan

Once the user has approved the Tier 1 shortlist, produce a compact campaign plan:

1. **Sequence across the campaign window** — which community gets posted in on which day/week. Space posts to avoid burning an asset. Front-load high-leverage communities early so there's time to iterate.
2. **Map each community to an asset** — which repurposed or net-new piece of content anchors the outreach (a demo video, a project walkthrough blog post, a screenshot thread, an open GitHub repo, etc.)
3. **Identify blockers** — anything that has to be resolved before a post can go live (e.g., "need Logan's confirmation on quote-tweet," "Chandler needs to post from his account," "needs a fresh screenshot"). Assign owners.
4. **Define success metrics per community** — tracked click goal, upvote/comment goal, or "qualitative — a mod response" goal. Not every community gets a numeric KPI; be honest about which ones are reach plays and which are relationship plays.
5. **Name the risks** — ban risk, brand-perception risk, partner-relationship risk. For each risk, note the mitigation.
6. **Name what is explicitly out of scope** — the Tier 2 and Tier 3 communities, plus any approach the user ruled out. This prevents scope creep mid-campaign.

Present the plan to the user. Iterate until the user approves the sequence.

---

## Step 5: Draft outreach assets one community at a time

**Do not draft all community posts in a single response.** The user picks which approved Tier 1 community to draft for next, the skill adapts to that community's culture, drafts, iterates, then asks which is next.

For each community:

1. **Ask which community to draft for next.** Offer the remaining Tier 1 communities from the plan.

2. **Load any platform voice file that applies.** For external Discord or Telegram posts, load `lp-voice-discord.md` if the format aligns. For Reddit, HN, Indie Hackers, etc., there is currently no platform voice file — use the community-culture guidance in this skill plus the principles in `lp-voice-core.md`.

3. **Respect the posting identity.** If the posting identity is a named individual (e.g., Chandler), the copy uses first-person and personal framing — this is one of the rare places LP content leaves the third-person brand voice, because most external communities reject brand-account posts. Always disclose the LP affiliation where relevant. If the posting identity is the LP brand account, stay in the third-person educational-authority voice.

4. **Match the community's cultural norm.** Rough patterns:
   - **Value-first communities (most subreddits, most Discord servers, HN):** lead with the artifact or finding. The product link comes last, as context. If the first line reads like marketing, rewrite it. "I built X and here's what broke" beats "Excited to announce X."
   - **Announcement-friendly communities (product-specific Discord announcement channels, Show HN, Product Hunt):** a clear, concrete announcement with a screenshot or demo works. Still no hype language, still concrete specifics.
   - **Intent-reply communities (subreddits where a specific question was asked):** reply to the question directly, solve the user's problem, then mention the fuller resource as a follow-up only if it adds value. Never drop a link without a substantive answer first.
   - **AMA / walkthrough formats:** thread or long-form that teaches something real. The course link is a footnote.

5. **Apply the base message consistently.** Every community's post should still reflect the product's positioning and proof points. Only the framing, length, and format change.

6. **Respect the guardrails.** Re-read against every guardrail in the brief before finalizing. Flag unavoidable conflicts back to the user.

7. **Run the anti-patterns check** (Step 6) before presenting.

8. **Present the draft** with a compact "what was applied" summary: community norm interpreted, posting identity used, disclosure approach, length, link placement, risk callouts.

9. **Iterate on feedback.** Apply changes to that community's draft only. If a change would shift the base message in a way that affects other communities, flag it and resolve at the plan level before propagating.

10. **Ask which community is next** once the current draft is approved.

---

## Step 6: Anti-patterns and cultural-fit QA

Before presenting any draft, run this checklist:

- **No marketing-language tells in value-first communities.** "Excited to announce," "check out our new course," "unlock," "game-changer." External communities sniff these out instantly and downvote or remove.
- **Concrete specifics over abstractions.** Named projects, named models, named techniques, named numbers. A post that could describe any course does not belong in any community.
- **Disclosure.** If LP affiliation is relevant, it is disclosed. No stealth marketing. FTC and community rules both demand this.
- **Link placement matches community norm.** Value-first communities: link at the bottom or in the first comment. Announcement-friendly: link can be in the body. Intent-reply: link only if genuinely helpful.
- **Posting-identity consistency.** If a named individual is posting, the voice is first-person. If the LP brand is posting, the voice is third-person per `lp-voice-core.md`.
- **Community-rule compliance.** Cross-check against the self-promo rule captured in Step 3 for this specific community. If the rule says "self-promo only in the Saturday self-promo thread," the draft must target that thread, not a top-level post.
- **The ultimate test:** would this post survive the community's harshest commenter? If the most skeptical member would flag it as marketing, rewrite.

If any check fails, revise before presenting.

### Final QA gate: ai-writing-detector

After the cultural-fit checklist passes, run the shared `ai-writing-detector` skill as the final QA gate. This is **mandatory** for every drafted asset before it is presented to the user.

1. Invoke the `ai-writing-detector` skill on the current draft.
2. The detector auto-resolves to `lp-anti-patterns.md` and `lp-voice-core.md` from the cwd. Confirm in the report.
3. Apply every confirmed flag directly to the draft.
4. Re-run the detector. Repeat until the report is **100% clean** (no confirmed flags remaining; borderline items resolved or explicitly justified).
5. Only present the cleaned final draft to the user. Do not show intermediate detector reports unless asked.

If the `ai-writing-detector` skill is not available, stop and tell the user — do not skip the gate or improvise a substitute.

---

## Step 7: Deliver

When the plan and all Tier 1 outreach drafts are approved:

1. **Save the working file** to `output/YYYY-MM-DD-[product-slug]-community-outreach.md`. Use the campaign start date, not the drafting date. Include:
   - The full brief
   - The tiered community shortlist (Tier 1, 2, 3) with all research fields
   - The sequenced campaign plan with owners and blockers
   - Every approved outreach draft
   - Per-community posting identity, approach, and disclosure notes
   - Risks and mitigations

2. **Offer a tracking shortlist.** Suggest tracked UTMs per community (format: `?utm_source=[community]&utm_medium=community&utm_campaign=[product-slug]`) so post-campaign analysis is possible. Do not generate these unless the user says yes — the user may have a different UTM convention.

3. **Flag any reference file gaps** noticed during the run. Common gaps for this skill:
   - Missing platform voice file (e.g., `lp-voice-reddit.md`, `lp-voice-hackernews.md`) — if the campaign leans heavily on one platform, a dedicated voice file would compound value across future runs
   - Missing community-culture reference (e.g., a catalog of community rules for frequently-targeted communities so this step isn't re-researched from scratch every campaign)
   - Missing instructor/individual bios for posting identities that keep coming up
   Ask whether the user wants updates made; do not auto-edit reference files during a drafting run.

---

## Outreach Brief Template (copy into conversation when starting a run)

```
PRODUCT NAME:
PRODUCT URL:
ONE-LINE POSITIONING:
CAMPAIGN WINDOW: [start] → [end]

PRIMARY GOAL + KPI:
SECONDARY GOAL (if any):

TARGET ICP(s):

WARM CONNECTIONS / NAMED PEOPLE:
  - [name, role, what they can do, confirmed / probable / ask needed]

ASSETS ALREADY AVAILABLE:
  -

GUARDRAILS (what to AVOID):
-
-

POSTING IDENTITY OPTIONS:
  - [account / person, communities it fits, disclosure approach]

ADJACENT OUTREACH ALREADY DONE (last 4-8 weeks):
  - [community, date, what was posted, by whom]
  (Write "None" if nothing has been done yet. Do not leave blank.)

BUDGET: (optional, default $0)
SUCCESS METRICS PER COMMUNITY: (optional)
```

---

## Notes

- Community outreach is relationship work as much as copy work. A plan that names blockers, owners, and risks is more valuable than a plan that just lists communities. Bias the output toward decisions the user can action on Monday morning.
- Never commit to posting in a community whose rules are not verified. A single banned brand account burns the channel for every future campaign.
- The "impress a partner" secondary goal (e.g., Google's Logan / Amar) often reshapes the Tier 1 list — a community Google engineers read matters more than a community with higher raw reach. When a secondary goal is named, weight the shortlist accordingly.
- If the user asks for all community drafts in one shot, honor the request but flag that sequential drafting produces better cultural fit and offer to refine any weak drafts one at a time.

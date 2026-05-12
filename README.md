# Learn Prompting — Growth Skills

This repository is the single source of truth for all Learn Prompting growth marketing skills used with Claude (Chat, Code, and Co-work).

## How It Works

Skills are structured instructions that tell Claude how to create on-brand content. Each skill folder contains a `SKILL.md` file (the workflow) and optionally references shared brand files.

## Repository Structure

```
learnprompting-growth-skills/
├── README.md
├── CLAUDE.md
├── .gitignore
├── output/                        ← All skill outputs, flat. Git-ignored except *-ai-studio-weekly-drop.md (shared canonical record)
│
├── lp-launch-announcement/        ← Launch announcement workflow (channel-by-channel)
│   └── SKILL.md                   ← Drafts first-post launch copy for email, LinkedIn, Twitter/X, Discord
│
├── lp-ai-studio-weekly-drop/      ← Weekly Stage-3+ momentum announcement workflow
│   └── SKILL.md                   ← Drafts the recurring weekly drop for two new AI Studio project builds across email, LinkedIn, Twitter/X, Discord
│
├── lp-community-outreach/         ← External-community campaign workflow
│   └── SKILL.md                   ← Researches, shortlists, and drafts outreach for Reddit, Discord, Telegram, Slack, HN, etc.
│
└── lp-brand-foundation/           ← Shared brand reference library (never run directly)
    ├── SKILL.md                   ← Index: tells workflows which files to load
    └── references/
        ├── lp-voice-core.md           ← Universal brand voice rules, pillars, tone spectrum, revision checklist
        ├── lp-voice-linkedin.md       ← LinkedIn-specific voice rules, content type arcs, ICP bridging
        ├── lp-voice-twitter.md        ← X/Twitter-specific voice rules, thread format, product launch arcs
        ├── lp-voice-email.md          ← Email-specific voice rules, sub-segments, Beehiiv insights
        ├── lp-voice-newsletter.md     ← Newsletter structure, format, upsell, and process standards
        ├── lp-voice-discord.md        ← Discord community voice rules, announcements, responses
        ├── lp-voice-landing-page.md   ← Landing page / website copy rules
        ├── lp-anti-patterns.md        ← Banned words, AI tells, structural flags
        ├── lp-about-company.md        ← Company background and positioning
        ├── lp-icp.md                  ← 3 validated ICPs + subscriber enrichment data
        ├── lp-analytics-benchmarks.md ← Performance metrics, subscriber demographics, email data
        ├── lp-brand-kit.md            ← Visual identity: colors, fonts, logo usage
        ├── lp-business-context.md     ← Business challenges, revenue model, growth strategy context
        └── lp-real-examples.md        ← Annotated real LP marketing assets (emails, social posts) showing voice rules in working form
```

## Skill Descriptions (for Claude Chat Projects)

- **lp-launch-announcement** — Drafts launch announcement copy for a new Learn Prompting course, specialization, product, or event across email, LinkedIn, Twitter/X, and Discord. Captures a shared base message once, then drafts one channel at a time so every asset fits its channel's voice while the core message stays consistent. Use for first-post launch copy, not mid-campaign follow-ups.

- **lp-ai-studio-weekly-drop**. Drafts the recurring weekly multi-channel announcement for two new project builds shipped to the Build Real Apps in Google AI Studio specialization. Stage 3+ momentum framing (course-is-growing, not relaunch). Channel order: email, then LinkedIn, then Twitter/X, then Discord (Chandler's first-person voice). Each channel passes a hard QA gate (manual anti-patterns audit + ai-writing-detector skill) before being shown. Default output is in-chat drafts; saving to `output/` requires explicit user confirmation.

- **lp-community-outreach** — Plans and drafts external-community outreach campaigns (Reddit, Discord, Telegram, Slack, HN, Indie Hackers, niche forums). Researches candidate communities, assesses their self-promo rules and cultural norms, tiers them by fit and feasibility, and drafts community-specific posts one community at a time. Use when a launch needs reach beyond LP's owned channels. Not for owned-channel copy.

See CLAUDE.md for how to add new skills.

## How to Update Skills

When feedback is received on content produced by these skills:

1. Identify which reference file needs updating (usually `lp-anti-patterns.md`, a template file, or a voice file)
2. Make the edit (via Claude Code, GitHub web editor, or locally)
3. Commit with a clear message describing the change
4. Push to main (or open a pull request for review)

All future content runs will automatically use the updated rules.

## Naming Convention

All files use the `lp-` prefix to prevent conflicts when managing multiple clients or brands.

---
name: lp-brand-foundation
description: |
  Shared brand references for all Learn Prompting (LP) content workflows. This is NOT a workflow. It is a reference library.
  Other skills load specific files from this skill's references/ folder. Never trigger this skill directly.
  If a workflow skill says "load lp-brand-foundation," read this SKILL.md to find the right files, then load only the ones that workflow needs.
  TRIGGERS: Do not trigger directly. Referenced by lp- prefixed workflow skills.
---

# Brand Foundation — Learn Prompting (LP)

This skill holds all shared brand references for Learn Prompting. It produces nothing on its own. Workflow skills reference specific files from here.

## Available References

| File | What it covers | Load when the workflow... |
|------|---------------|--------------------------|
| `references/lp-voice-core.md` | Universal brand voice: pillars, signature moves, tone spectrum, sentence preferences, revision checklist, examples | Always load this for any LP content |
| `references/lp-voice-linkedin.md` | LinkedIn-specific rules: formatting, hook optimization, content type arcs, ICP bridging, character counts | Creates LinkedIn posts |
| `references/lp-voice-twitter.md` | X/Twitter-specific rules: thread format, product launch arcs, research threads, practitioner-first tone | Creates X/Twitter posts or threads |
| `references/lp-voice-email.md` | Email-specific rules: link placement, CTA structure, sub-segments (newsletter, transactional, launch, conversion), deliverability | Creates emails |
| `references/lp-voice-newsletter.md` | Newsletter-specific rules: content type arc, structure, header images, upsell sections, process standards, Beehiiv performance insights | Creates or reviews newsletters |
| `references/lp-voice-discord.md` | Discord community rules: announcements, community responses, conversational tone, formatting | Creates Discord announcements or community responses |
| `references/lp-voice-landing-page.md` | Landing page and website copy rules: headline patterns, section structure, CTA conventions, proof layering, course page architecture | Creates or updates website/landing page copy |
| `references/lp-anti-patterns.md` | Banned words, phrases, structural patterns, AI tells. Single source of truth for all LP content. | Always load this for any LP content |
| `references/lp-about-company.md` | Company background, positioning, key people, products, what we do and don't say | Needs accurate company context or positioning |
| `references/lp-icp.md` | Three validated ICPs (Tech Practitioner, Business Leader, Security Professional) with subscriber data, triggers, behaviors, barriers, and content guidance | Needs to target a specific audience segment |
| `references/lp-analytics-benchmarks.md` | Performance metrics, subscriber demographics, Beehiiv email data, traffic sources. Operational metrics. | Needs performance context, benchmarks, or strategy data. Most content workflows do NOT need this. |
| `references/lp-brand-kit.md` | Visual brand identity: logo, color palette, typography, imagery rules, layout patterns, asset specs by channel | Creates or briefs any visual/designed asset (graphics, decks, PDFs, email headers, event banners) |
| `references/lp-business-context.md` | Active business challenges, revenue model status, pricing tensions, growth channel exploration. Strategic context, not content rules. | Needs strategic context for campaign planning, positioning, or growth strategy. NOT for standard content creation. |
| `references/lp-real-examples.md` | Annotated real LP marketing assets (emails, social posts) showing the voice rules in working form, with notes on what to avoid replicating verbatim for Cross-Asset Awareness. | Needs a concrete reference for how a voice rule looks in practice, or wants to verify how a recent comparable asset was framed before drafting. |

## Files not yet created (add when ready)

- `references/lp-voice-youtube.md` — YouTube channel rules (add when video content strategy is defined)
- `references/lp-linkedin-templates.md` — LinkedIn post templates by type (add when brand posting patterns are documented)
- `references/lp-voice-blog.md` — Blog-specific voice and structure rules (add when blog patterns are documented)
- `references/lp-voice-docs.md` — Documentation/course content voice rules (add when writing guide is formalized)

## How workflow skills reference this

Every LP workflow SKILL.md should start with:

```
## Step 1: Load references
Read lp-brand-foundation/SKILL.md, then load these specific files:
- lp-brand-foundation/references/lp-voice-core.md
- lp-brand-foundation/references/lp-anti-patterns.md
- lp-brand-foundation/references/lp-voice-linkedin.md
```

Only load the files that workflow actually needs. Never load the entire references/ folder.

## Naming Convention

All Learn Prompting files use the `lp-` prefix. This prevents confusion when managing multiple clients via Claude Code. The prefix appears on:
- Skill folder names: `lp-brand-foundation/`
- Reference file names: `lp-voice-core.md`, `lp-anti-patterns.md`
- SKILL.md is never prefixed (it's always SKILL.md by convention)

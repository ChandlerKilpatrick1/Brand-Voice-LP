# Learn Prompting — Ideal Customer Profiles

Use this file when writing any content that needs to resonate with a specific audience segment. Every hook, value prop, and CTA should map to one or more ICPs. If you write something that speaks to everyone equally, it probably speaks to no one specifically.

**Data source:** Subscriber enrichment analysis of the early 2025 cohort (2,518 total subscribers, 1,419 enriched records). ICPs validated during live team discussion. The security audience was excluded by design (separate list at HackAPrompt.com). See the gaps section at the bottom.

---

## ICP 1: The Tech Practitioner

### Who they are
Software engineers, developers, and tech leads. This is the single largest identifiable function in the subscriber data (227 of 853 classifiable titles). Strong India-US presence: US subscribers in this group skew senior leadership, India subscribers skew IC and mid-level. They work across company sizes but enterprise (1,000+ employees) is slightly over-indexed at 44% of the subscriber base. Companies like Salesforce, IBM, Cognizant, TCS, Google, Microsoft, and Amazon appear in the data.

### The trigger (why now)
Their team is building AI-powered features or integrating AI tools into existing products. They can write code, but prompt engineering as a discipline is new to them. The gap between "make an API call" and "get reliable, consistent results from a model" is larger than expected. They need a systematic understanding of prompting techniques, not scattered blog posts.

### What they are doing before they find us
Reading model provider documentation (OpenAI, Anthropic, Google). Browsing GitHub repos for examples. Following AI practitioners on Twitter. They've built a basic prototype but the outputs are inconsistent. They want structured knowledge and a reference taxonomy they can share with their team.

### What success looks like for them
Understanding the full taxonomy of prompting techniques and when to use each one. Building AI features that produce reliable, consistent results. Having a reference their entire team uses so everyone speaks the same language. Being able to evaluate when to use RAG vs. fine-tuning vs. agents for a given use case.

### What almost stops them
They question whether an education platform can teach them something they can't learn from documentation and GitHub. They need to see technical depth (The Prompt Report, the 200+ techniques taxonomy) before they'll take it seriously.

### How to speak to them
Lead with technical precision. Reference specific techniques by name (chain-of-thought, few-shot, self-consistency). Point to The Prompt Report as the most comprehensive survey of prompting techniques. Emphasize the research-backed taxonomy and the gap between knowing API syntax and knowing which technique to use.

### Demo ideas that resonate
- Vibe coding a personal website
- Building an app that connects to outside databases
- Creating a real-time collaboration tool

### Content they engage with
- Technique deep-dives with code examples and benchmark comparisons
- "When to use X vs Y" decision frameworks
- Papers and research findings with practical implications
- RAG, agents, and eval content with production considerations
- The Prompt Report findings broken into actionable insights

---

## ICP 2: The Business Leader & Entrepreneur

### Who they are
Founders, CEOs, and directors. 34% of titled subscribers are in this decision-maker tier (290 of 816 with known seniority), which is unusually high for a hands-on skills newsletter. This reflects early-adopter founder behavior: learning to use AI tools directly before delegating. They carry the highest willingness-to-pay signal in the data and are the natural gateway to team/enterprise subscriptions.

### The trigger (why now)
They're making strategic bets on AI and want to evaluate the space firsthand before committing budget or headcount. Some are building AI into their own products. Others need to understand AI well enough to hire, manage, and evaluate technical teams working on it. The pressure is strategic: they need to move fast but can't afford to invest in the wrong direction.

### What they are doing before they find us
Reading AI newsletters (high-level, strategic framing). Attending conferences and webinars. Experimenting with ChatGPT or Claude personally. They may have tried building something small and hit the limits of trial-and-error prompting. They can explain AI at a high level but can't credibly evaluate technical approaches or vendors.

### What success looks like for them
Understanding AI well enough to make informed strategic decisions. Being able to evaluate AI vendors, technical proposals, and product roadmaps with real comprehension. For the builders among them: shipping a working AI-powered tool or internal product without hiring a full engineering team.

### What almost stops them
They don't think they need a "course." They're used to learning from newsletters, conversations, and on-the-job experimentation. The word "engineering" in "prompt engineering" may signal something too technical. They need to see that the platform meets them at their level while going deeper than what they can get from high-level AI content.

### How to speak to them
Lead with the strategic gap: "You're making AI decisions. How much of that is guessing?" Frame prompt engineering as a strategic literacy, not a technical skill. Emphasize the breadth of the course catalog (beginner to advanced) and the enterprise tier as a way to upskill their entire team. The institutional proof (Google, Microsoft, OpenAI, Meta use it internally) is the strongest signal for this ICP.

### Demo ideas that resonate
- Vibe coding a personal task manager
- Building a custom client-facing dashboard or landing page
- Spinning up an internal tool they've never had the budget to build

### Content they engage with
- Strategic framing of AI trends with specific, actionable implications
- "Here's what your competitors are doing with AI" competitive intelligence
- ROI-focused content: what teams can do after training that they couldn't before
- Product feature announcements: new integrations, admin tools, enterprise features
- Thought leadership content that demonstrates the depth behind the platform
- Before-and-after demos showing non-technical users building real tools

---

## ICP 3: The Security Professional (HackAPrompt Audience)

### Who they are
Security researchers, red teamers, penetration testers, and AI safety professionals. This is a separate audience, not a subset of the general Learn Prompting subscriber base. Fady confirmed during the live discussion that the security audience lives in its own list at HackAPrompt.com and is approximately 40,000 people. This validates the bifurcation of audiences: the HackAPrompt audience was excluded from the subscriber analysis by design.

### The trigger (why now)
Their organization is deploying AI-powered features and nobody has tested them for prompt injection vulnerabilities. Or they're a security researcher looking for structured training in AI-specific attack vectors. The NIST citation and government attention to prompt security has elevated this from niche concern to professional requirement.

### What they are doing before they find us
Reading academic papers on adversarial prompting. Following AI safety researchers on Twitter. Participating in CTF competitions. They may have experimented with jailbreaking models but want a systematic understanding of attack and defense techniques.

### What success looks like for them
Being able to systematically identify and exploit prompt injection vulnerabilities. Understanding the taxonomy of prompt hacking techniques. Having credentials (from the AI Red-Teaming Masterclass) that validate their AI security expertise. Contributing to the field through HackAPrompt competitions.

### What almost stops them
They question whether an education platform has the technical depth for security work. They need to see HackAPrompt's research credentials, the NIST citation, and the involvement of frontier AI labs before taking it seriously.

### How to speak to them
Lead with HackAPrompt and the NIST citation. Name specific attack categories. Reference the frontier lab partnerships. Position the security courses as practitioner-built, not academic surveys. Emphasize that this is the only structured curriculum covering prompt hacking at this depth.

### Content they engage with
- Prompt injection case studies and novel attack vectors
- HackAPrompt competition results and insights
- AI safety policy and regulation updates
- Technical breakdowns of jailbreak techniques and defenses
- NIST and government AI security developments

### Marketing note
Because this audience lives on a separate list, marketing to them should be treated as a distinct motion. Content, email campaigns, and CTAs targeting the security ICP should route through HackAPrompt channels, not the main Learn Prompting newsletter. Cross-pollination is fine (security content in the main newsletter) but acquisition and nurture for this ICP happen in a different funnel.

---

## Who We Are NOT For

Include this so content creators do not accidentally write for these audiences:

**The person who wants AI to do everything for them.** Learn Prompting teaches how to communicate with AI effectively, not how to automate your job away. The platform assumes the learner wants to become more capable, not more passive.

**The deep learning researcher.** The platform covers prompting techniques, not model training, architecture design, or ML theory. A researcher looking for transformer internals content won't find it here.

**Enterprise buyers who need custom model training or deployment.** Learn Prompting is an education platform, not an AI engineering consultancy. They don't build custom models or deploy production systems for clients.

---

## Subscriber Data Highlights (Early 2025 Cohort)

Key data points from the enrichment analysis to reference when needed:

- **Geographic split:** 38% North America, 62% international. US (479), India (155), UK (92), Canada (54), Brazil (52).
- **US concentration:** California (78), New York (47), Texas (27) account for 32% of US subscribers.
- **Industry:** Tech & Software (32%), Finance & Banking (10%), Education (10%), Marketing & Media (6%), Consulting (5%).
- **Seniority:** C-Suite/Founder (36% of known titles), Manager (24%), IC Technical (22%), IC Business (11%), Director/VP (5%).
- **Company landscape:** 998 unique companies across 1,101 enriched records (near 1:1 ratio). Enterprise (1,000+ employees) at 44%. Salesforce (14), IBM (5), Accenture (5), TCS (5) are most represented.
- **Acquisition:** Growth is driven by individual discovery, not employer clusters. No dominant referral network.

### Untapped segments (from strategic analysis)
- **Product managers (24):** Underrepresented relative to their population. They spec AI features and own roadmaps.
- **Directors/VPs (42):** Thin layer between founders and ICs. Content targeting this group could unlock a new growth surface.
- **Education vertical (106):** #3 industry, nearly matching Finance. Teachers, professors, and e-learning professionals use AI distinctly. Dedicated content could reinforce retention and drive referrals.
- **India (155):** #2 country with IT services (TCS, Cognizant) already engaged. Significant untapped depth remains.

---

## How to Use ICPs in Content

**For LinkedIn posts:** Every hook should make one ICP stop scrolling because they feel seen. If a hook could apply to anyone interested in AI, it's too broad.

**For emails/newsletters:** The hook should name a tension or situation that maps to one or more ICP triggers. The value prop should connect to what success looks like for them. Remember: subject lines with a named AI product + news hook get the highest opens (35%+).

**For objection handling:** Each ICP has a "what almost stops them" section. Content that addresses these barriers directly (with proof, not reassurance) converts hesitant prospects.

**For funnel mapping:**
- TOFU: Technique breakdowns, research findings, "here's what you're doing wrong" content
- MOFU: Course-specific value, before-and-after examples, institutional proof points
- BOFU: Certification value, enterprise features, direct enrollment CTAs

**Content that bridges both top ICPs:** The subscriber data shows Founders/Execs (230) and Engineers (227) are nearly tied. Content that pairs strategic framing with technical depth serves both simultaneously. Avoid going so deep technically that you lose the exec, or so high-level that engineers find no value.

---

## Gaps in This File

<!-- These need validation through data and interviews: -->

- Which ICP discovers through which channel (organic search vs. Discord vs. LinkedIn vs. institutional)
- Pricing sensitivity by ICP: how they justify cost, whether employers pay
- Competitor comparison: which alternatives each ICP evaluates alongside Learn Prompting
- Course completion rates by ICP segment
- Post-course outcomes: job changes, team improvements, certifications earned
- Enterprise buyer decision criteria: what specifically tips the vendor selection
- Whether the security ICP's 40K list is large enough to warrant dedicated marketing investment beyond what already exists
- Re-enrichment pass results: ~200 subscribers with LinkedIn URLs but no company/title data
- Product manager and Director/VP acquisition strategy validation

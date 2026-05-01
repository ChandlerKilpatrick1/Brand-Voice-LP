# Email — Channel-Specific Rules (Learn Prompting)

Load lp-voice-core.md first. These rules layer on top of the core voice for email content only.

For newsletter-specific rules (structure, images, upsell sections), see `lp-voice-newsletter.md`. This file covers general email conventions that apply to all email types: transactional, promotional, course launch, event, and newsletter.

---

## Shared Principles Across All Email Types

- "Hey there," is the standard opening for all emails
- Never end on a sales line. Always close with "Happy Learning!" or a personal sign-off ("Chandler & the Learn Prompting team")
- **Subject lines must name a specific AI product or tool.** This drives 35%+ opens. The product name belongs in the subject, not the preview text — never rely on the preview to carry the named product.
- **Every email must include preview text.** The preview text is the second hook after the subject line. Write it as a complement to the subject, not a restatement. Aim for 60-90 characters. It should add specificity, context, or curiosity the subject line couldn't fit.
- One clear CTA per email. Links on their own line, never hyperlinked as full sentences
- First-person "we" is allowed here (exception to the third-person rule on social channels)

---

## Subject Lines

- **Compelling over informational. Think MrBeast thumbnail, not news headline.** A subject line earns the open — it should create curiosity or name a specific, surprising moment, not just announce what's inside. A named moment is the hook; the launch is the payoff. **The ideal subject combines both** — a specific moment AND the named product, e.g., "Ammaar turned Logan into a song in Google AI Studio." A moment alone (no product) forces the preview text to do work the subject should be doing.
- NEVER use the word "free" in subject lines. It hurts domain reputation and deliverability.
- **The product name goes in the subject line, not the preview text.** Subject lines that name a specific AI product, tool, or recognizable person get 35%+ open rates; subjects with no brand name at all drop to 15%. Work a recognizable name (ChatGPT, Claude, Gemini, Google AI Studio, Logan Kilpatrick, etc.) into the subject itself. The preview text complements with a different beat — not the product name.
- Lead with what the reader gets or what they missed, not what you're doing. "Prompt Hacking Fundamentals is live" beats "You won't believe what hackers can do with prompts," but a specific moment from a live session beats both.
- For course launches: a named moment from a live event, a surprising result, or "[Course Name] is live" as a fallback when no moment exists.
- For newsletters: lead with the most interesting finding or topic, ideally naming a specific AI product.

## Preview Text

- **Every email has preview text.** It renders next to the subject line in most inboxes and is the second hook. Never let it default to the first sentence of the body.
- Write the preview text to complement the subject, not repeat it. If the subject names a person or a moment, the preview text adds the where, the tool, or the stakes.
- Keep it 60-90 characters. Longer gets truncated on mobile.
- Example pairing (product in subject, different beat in preview):
  - Subject: Ammaar turned Logan into a song in Google AI Studio
  - Preview: One prompt. Live on the Learn Prompting stream.

## Link Placement

- Limit the total number of links to protect email deliverability. Only include links that are essential; remove any that readers can easily find themselves (e.g., a link to a publicly available API page).
- One raw URL maximum per email: the primary CTA / course or event link, displayed on its own line
- Secondary links must be embedded as hyperlinked text, never shown as raw URLs
- No links placed inline within prose paragraphs. Every link sits on a dedicated line.
- **Never hyperlink a full sentence.** This is the #1 "scam detector" signal for readers. It looks unprofessional and untrustworthy. Hyperlink 1-2 words only.
- A CTA link can appear both inline (as hyperlinked text) and as a standalone URL or button, but avoid repeating the same format twice.

## Paragraph Rules

- No bullet points inside paragraph text. Paragraphs are prose only.
- Bullets are reserved for coverage list sections (what the course/event covers)
- Keep paragraphs tight: 2 to 4 sentences each
- Keep copy concise. Cut sentences where possible; aim to reduce each description by at least one sentence. Readers should be able to scan quickly.

## CTA Conventions

- CTA text should be 1-2 words maximum: action-oriented and direct (e.g., "Learn More", "Preorder Now")
- Use buttons, not inline hyperlinks, for primary CTAs. Buttons are more visually distinct and feel more legitimate.
- Use multiple CTAs strategically when selling:
  - A "Learn More" button early in the section, linking to the landing page
  - A "Preorder Now" button at the bottom, linking directly to the checkout page
  - Rationale: readers who are already compelled shouldn't have to navigate through the landing page first. A direct checkout link captures strong purchase intent.
- No "we'd love to have you" filler
- For free content: emphasize free access without being salesy about it
- **"Preorder" is one word** (not "Pre-order"). Use consistently in copy and button labels.

## Sign-off

- Standard sign-off: "Happy Learning! - Learn Prompting Team"
- This creates a consistent, human feel and avoids ending on a transactional note
- **Never end an email on a sales line.** The last sentence of the email body should never be a purchase prompt (e.g., "Preorder before then and lock in $100"). Always follow the final CTA with the warm sign-off.

---

## Email Sub-Segments

### a. Newsletter Subscribers (Weekly Product/News Content)

**Tone:** Warm, tutorial-like, editorial. The reader is a regular who expects to learn something and hear what the team thinks.

**Example:**

> **Subject:** Google Just Unveiled AI-Generated Worlds
>
> Hey there,
>
> Back in August 2025, Google shocked the AI world with their new research model that could turn simple images into incredibly interactive worlds.
>
> Now that future is here.
>
> [product walkthrough with screenshots]
>
> My Thoughts: [editorial opinion, 2-3 sentences]
>
> Happy Learning!

### b. Transactional / Follow-Up (Event Recordings, Resource Delivery)

**Tone:** Extremely direct. One purpose, stated immediately, with the link.

**Example:**

> **Subject:** Here's the recording from today's live workshop
>
> Hey there,
>
> Today's Google AI Studio workshop with Logan and Ammaar is now available to watch!
>
> Watch the recording: [link]
>
> Thanks for helping to kick off our new livestream series!
>
> Chandler & the Learn Prompting team

### c. Course Launch / Enrollment

**Tone:** Entertaining and fun first, practical second. Lead with an opener that matches Learn Prompting's education authority: a classroom framing, a thought experiment, a curious specific detail, or a direct course reveal with clear stakes. The reader should feel like a lesson is starting, which makes the "Happy Learning!" sign-off feel earned rather than tacked on. Save the pure practical framing ("save 10 hours a week", "automate this workflow") for paid-conversion emails, trial nudges, and re-engagement. Frame the paid offering as going deeper or going structured, never as unlocking what was held back.

**Opener variety is a hard rule.** The example below opens with "The only coding language required is English." Do NOT treat this as a template to copy. The next course launch email should start a different way. Rotate across: a direct course reveal, a thought experiment with a different framing, a single surprising user outcome, a specific detail from how the course was built, a contrarian observation about how most people learn the tool. Every launch should read like its own lesson, not a recycled formula.

**Body structure for course launch emails:**

1. Opener (varies per launch; matches the education-brand warmth and feeds into the "Happy Learning!" sign-off)
2. Brief hinge sentence that sets up the course reveal
3. Course reveal: what it is, what you do, what you walk away with
4. Authority stamp if there's a credible person or team to cite, named with their title inline so the credential carries to readers outside the relevant social bubble (see the authority-stamp rule in `lp-voice-core.md`)
5. Three-bullet "what you'll walk away with" list: outcome, execution, craft
6. Instructor line: name, title, one credibility signal
7. CTA on its own line
8. "Happy Learning!" sign-off

**Example:**

> **Subject:** The Google AI Studio course is live. Ammaar turned Logan into a song.
> **Preview:** Your turn. Go build something weird.
>
> Hey there,
>
> The only coding language required is English. So what would you build? A shared trip planner where three friends argue over which city to hit first. A multiplayer drawing game that exposes which of your friends actually can't draw. A bedtime story that illustrates itself as you write. A language tutor that calls you out when your accent slips. Anything counts. Pick one.
>
> Hold onto that idea.
>
> **Build Real Apps with Google AI Studio** is live today. It's a hands-on walkthrough of vibe coding from blank prompt to deployed URL. You follow along with the exact prompts, you watch the app appear in the live preview, and you end with a working app you can send to people. No coding background needed.
>
> Last week, Logan Kilpatrick, who leads AI Studio at Google DeepMind, and Ammaar Reshi, who leads product and design for it, joined us on the Learn Prompting stream to build apps live in the tool they helped build. This course is the hands-on path to doing the same thing yourself.
>
> Here's what you'll walk away with:
>
> - **A working app at the end of every lesson**, deployed and ready to share, not a half-finished tutorial you close and forget.
> - **Copy-paste prompts for every step**, so you're never guessing what to type or why it worked.
> - **The judgment calls a livestream skips**: when to let the model pick features, what to do when the preview breaks (it will), and how to publish so other people can actually use what you built.
>
> It's taught by Chandler Kilpatrick, Head of Education & Content at Learn Prompting, who has taught hundreds of thousands of people how to use generative AI.
>
> Start building:
> [course URL]
>
> Happy Learning!

**Note on partnership claims:** Do not claim a course was "built with" or "built alongside" an external team (Google AI Studio team, OpenAI, etc.) unless that partnership is formally confirmed. Reference public events (livestreams, workshops) as facts, which is social proof without overclaiming. When naming people from those events, use their titles inline per the authority-stamp rule in `lp-voice-core.md`.

### d. Trial-to-Paid Conversion / Re-Engagement

**Tone:** Direct + Warm. Acknowledge what they've already done. Name the specific value they'd lose or gain. No urgency theater.

**Example:**

> **Subject:** Your trial ends tomorrow
>
> Hey there,
>
> Your Learn Prompting Plus trial wraps up tomorrow.
>
> In the past 3 days you had access to [X courses] and [Y modules]. If any of that was useful, staying on means you keep it all plus everything we ship next.
>
> If not, no hard feelings. The free content isn't going anywhere.
>
> Stay on Plus
>
> Chandler & the Learn Prompting team

---

## Content Type Arc (Transactional / Follow-Up)

1. "Hey there," opening
2. One clear purpose stated in 1-2 sentences
3. Link or resource on its own line
4. Brief forward-looking note if relevant ("We'll be reaching out later this week with...")
5. Personal sign-off: "Chandler & the Learn Prompting team"

---

## Tone Notes

- Warmer and more direct than LinkedIn (the reader opted in to receive this)
- No "I hope this email finds you well" or similar filler openers
- Open with context or a hook, never a greeting
- Educational tone: the email should teach something, even if its primary purpose is promotion
- Welcome new learners warmly: "If you're new to generative AI, you're in the right place"
- **Entertaining use cases over purely practical ones for brand/launch content.** For top-of-funnel and course launches, lead with fun: a weird output, a live moment, a ridiculous experiment. The value being sold on this kind of email is *experimentation and learning* — the feeling of "I want to go try that right now." Save the pure practical framing ("save 10 hours a week", "automate this workflow") for paid-conversion emails, trial nudges, and re-engagement. Different jobs, different tones.

## Copywriting Rules

- **Headlines should be transformation/outcome-oriented, not question-based.** Never frame a headline as "Do you want to...?" This invites hesitation. Use direct, action-oriented language.
  - No: "Want to build what they showed you?"
  - Yes: "Watch, Build, Ship"
- **"Tease, don't tell" drives clicks.** High opens and high clicks are often opposites. If the email tells the full story, nobody clicks through. Give enough to create interest, then send them to the content.
- **Tweet/X links are the #1 click magnet.** People click tweets more than official blog posts, especially for visual AI content. Use tweet embeds or links when available.
- **Price framing should emphasize discount magnitude.** A $50 discount doesn't feel meaningful; $100-$150 does. Make savings feel significant visually (crossed-out original price, bold discount amount).

## What to Avoid in Email

- "I hope this email finds you well" or any greeting filler
- The word "free" in subject lines (hurts deliverability)
- Hyperlinked full sentences (triggers scam detectors)
- Ending on a purchase prompt without a warm sign-off after it

## Segmentation Rules

- **Event promos to the full list get terrible opens (17-18%) but great CTR.** Send event promotions only to engaged segments, not the full list.
- Be aware that 88% of new subscribers came from Thinkific API and didn't opt into the newsletter. They are likely dragging down engagement metrics. Segment accordingly.

## Deliverability

- Monitor bounce rates. Normal is ~0.8%. Anything above 5% is a red flag.
- Limit total link count per email to protect deliverability.
- Avoid formatting patterns that trigger spam filters: all-caps subject lines, excessive exclamation marks, too many images.

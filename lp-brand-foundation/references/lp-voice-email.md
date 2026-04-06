# Email — Channel-Specific Rules (Learn Prompting)

Load lp-voice-core.md first. These rules layer on top of the core voice for email content only.

For newsletter-specific rules (structure, images, upsell sections), see `lp-voice-newsletter.md`. This file covers general email conventions that apply to all email types: transactional, promotional, course launch, event, and newsletter.

---

## Subject Lines

- Clear and specific, not clever for cleverness's sake
- NEVER use the word "free" in subject lines. It hurts domain reputation and deliverability.
- **Named AI product + news hook = highest opens.** Subject lines that name a specific AI product or tool get 35%+ open rates. The worst performer had no brand name at all (15% opens). Always include a recognizable name (ChatGPT, Claude, Gemini, Cursor, etc.) when relevant.
- Lead with what the reader gets: "Prompt Hacking Fundamentals is live" over "You won't believe what hackers can do with prompts"
- For course launches: "[New] Course Name" or "Course Name is live"
- For newsletters: lead with the most interesting finding or topic, ideally naming a specific AI product

## Link Placement

- Limit the total number of links to protect email deliverability. Only include links that are essential; remove any that readers can easily find themselves (e.g., a link to a publicly available API page).
- One raw URL maximum per email: the primary CTA / course or event link, displayed on its own line
- Secondary links must be embedded as hyperlinked text, never shown as raw URLs
- No links placed inline within prose paragraphs. Every link sits on a dedicated line.
- **Never hyperlink a full sentence.** This is the #1 "scam detector" signal for readers. It looks unprofessional and untrustworthy. Hyperlink 1-2 words only.
- Do not repeat the same CTA link twice in the same email. One instance per link is sufficient.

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

- Standard sign-off: "Happy Learning! — Learn Prompting Team"
- This creates a consistent, human feel and avoids ending on a transactional note
- **Never end an email on a sales line.** The last sentence of the email body should never be a purchase prompt (e.g., "Preorder before then and lock in $100"). Always follow the final CTA with the warm sign-off.

## Tone Notes

- Warmer and more direct than LinkedIn (the reader opted in to receive this)
- No "I hope this email finds you well" or similar filler openers
- Open with context or a hook, never a greeting
- Educational tone: the email should teach something, even if its primary purpose is promotion
- Welcome new learners warmly: "If you're new to generative AI, you're in the right place"

## Copywriting Rules

- **Headlines should be transformation/outcome-oriented, not question-based.** Never frame a headline as "Do you want to...?" This invites hesitation. Use direct, action-oriented language.
  - No: "Want to build what they showed you?"
  - Yes: "Watch, Build, Ship"
- **"Tease, don't tell" drives clicks.** High opens and high clicks are often opposites. If the email tells the full story, nobody clicks through. Give enough to create interest, then send them to the content.
- **Tweet/X links are the #1 click magnet.** People click tweets more than official blog posts, especially for visual AI content. Use tweet embeds or links when available.
- **Price framing should emphasize discount magnitude.** A $50 discount doesn't feel meaningful; $100-$150 does. Make savings feel significant visually (crossed-out original price, bold discount amount).

## Segmentation Rules

- **Event promos to the full list get terrible opens (17-18%) but great CTR.** Send event promotions only to engaged segments, not the full list.
- Be aware that 88% of new subscribers came from Thinkific API and didn't opt into the newsletter. They are likely dragging down engagement metrics. Segment accordingly.

## Deliverability

- Monitor bounce rates. Normal is ~0.8%. Anything above 5% is a red flag.
- Limit total link count per email to protect deliverability.
- Avoid formatting patterns that trigger spam filters: all-caps subject lines, excessive exclamation marks, too many images.

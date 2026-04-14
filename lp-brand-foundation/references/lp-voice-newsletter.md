# Newsletter — Channel-Specific Rules (Learn Prompting)

Load lp-voice-core.md and lp-voice-email.md first. These rules layer on top of both for newsletter content specifically. Newsletters are sent via Beehiiv email and also published as blog posts on learnprompting.org.

**Source:** Feedback from Esme and team review sessions. These are production standards, not suggestions.

---

## Content Type Arc

Every newsletter follows this structure:

1. "Hey there," greeting + header image
2. Product or news hook: what happened and why it matters, in two sentences
3. Walkthrough with screenshots and embedded tweets (what it is, how to use it)
4. "My Thoughts" editorial section (opinion clearly separated from reporting)
5. CTA or course mention if relevant (never the final element)
6. Warm sign-off: "Happy Learning!" or personal name ("Chandler")

---

## Structure & Format

### Header Image
- **Always include a header image at the top of every newsletter.** This is non-negotiable.
- The header image should naturally tease the content of that week's email, reducing the need for lengthy intro copy.

### Images
- **Max 2-3 images per newsletter.** More than that dilutes the upsell and distracts from the core message.
- Low-fidelity screenshots (e.g., from a livestream) look unprofessional at large sizes. Keep images small to improve perceived fidelity.
- Spread images out across the email so they're not back-to-back. Alternate between copy and visuals.

### Visual Breaks
- Separate distinct sections with a clear visual break. Use a background color change, line break, or other visual separator to distinguish the event recap from the upsell section.
- A long, plain white block of text with no visual differentiation looks like one undifferentiated wall of content.

### Heading Hierarchy
- H1 for main section headers
- H2 for sub-sections
- Apply brand color to section headers for visual consistency

### Spacing
- Remove excess padding and spacing between sections. Too much whitespace makes the email feel bloated and harder to scan.

---

## CTAs & Links

All general email CTA rules from `lp-voice-email.md` apply. Additional newsletter-specific rules:

- **Never hyperlink a full sentence.** This is the #1 "scam detector" signal. Hyperlink 1-2 words only.
- CTA text should be 1-2 words maximum: action-oriented and direct (e.g., "Learn More", "Preorder Now")
- Use buttons, not inline hyperlinks, for primary CTAs
- Use multiple CTAs strategically in upsell sections:
  - A "Learn More" button early → links to the landing page
  - A "Preorder Now" button at the bottom → links directly to the Stripe checkout page
  - Rationale: readers who are already compelled shouldn't have to navigate through the landing page. A direct checkout link captures strong purchase intent.
- A CTA link can appear both inline (as hyperlinked text) and as a standalone URL or button, but avoid repeating the same format twice.
- Limit the total number of links to protect deliverability. Only include links that are essential; remove any that readers can easily find themselves.

---

## Copywriting & Tone

### Headlines
- **Transformation/outcome-oriented, not question-based.** Never frame a headline as "Do you want to...?" This invites hesitation.
  - No: "Want to build what they showed you?"
  - Yes: "Watch, Build, Ship"

### Copy Length
- Keep copy concise. Cut sentences where possible. Aim to reduce each project/feature description by at least one sentence. Readers should be able to scan quickly.

### Sales Copy
- **Never end a newsletter on a sales line.** The last sentence should never be a purchase prompt (e.g., "Preorder before then and lock in $100"). Always follow the final CTA with a warm, human sign-off.
- Upsell sections are new to the Learn Prompting newsletter. Previously, newsletters were purely informational (event recaps, model releases). The promotional format needs to be handled carefully to avoid feeling "scammy."

### Price Framing
- Emphasize discount magnitude. A $50 discount doesn't feel meaningful; $100-$150 does.
- Make savings feel significant visually: crossed-out original price, bold discount amount.
- "Preorder" is one word (not "Pre-order"). Use consistently throughout copy and button labels.

### Closing
- **Always include a consistent warm closing** at the end of every newsletter:
  - Format: "Happy Learning! — Learn Prompting Team" (or the author's name)
  - This creates a consistent, human feel and avoids ending on a transactional note.

### AI Pattern Avoidance
All rules from `lp-anti-patterns.md` apply, plus these newsletter-specific tells to watch for:
- Leading spaces before words (e.g., a space before a name)
- Em dashes used as stylistic flourishes
- Redundant phrasing (e.g., "copy paste prompts" alongside "prompt library" — remove one)
- Overly formal or stiff sentence structures that feel machine-generated

---

## Performance Insights (From Beehiiv Data)

These data points should inform newsletter content decisions:

- **Subject lines with a named AI product + news hook get 35%+ opens.** The worst performer had no brand name at all (15% opens). Always name a specific product or tool in the subject line when possible.
- **"Tease, don't tell" drives CTR.** High opens and high clicks are often opposites. If the newsletter tells the full story, nobody clicks. Give enough to create interest, then send them to the content.
- **Tweet/X links are the #1 click magnet.** People click tweets more than official blog posts, especially for visual AI content.
- **Event promos to the full list get 17-18% opens but great CTR.** Send event promotions only to engaged segments.
- **88% of new subscribers came from Thinkific API** and didn't opt into the newsletter. They are likely dragging down engagement. Segment accordingly.
- **Normal bounce rate is ~0.8%.** Anything significantly above that (e.g., 9.49% on March 19) is a deliverability red flag requiring investigation.

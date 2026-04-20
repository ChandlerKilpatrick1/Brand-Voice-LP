# Learn Prompting — Brand Kit Guide

Use this file when creating any visual or designed asset: social media graphics, slide decks, PDFs, email headers, event banners, or any content where visual brand consistency matters. Also use as a reference when briefing designers, reviewing creative work, or providing brand guidance to partners.

**Source:** Patterns observed from learnprompting.org (homepage, courses page, about page, documentation). Visual observations noted where possible and flagged where they need confirmation from design source files.

---

## Logo

- **Primary logo:** "Learn Prompting" wordmark with astronaut mascot
- **Mascot:** An astronaut character is a recurring visual motif across the site. Used in hero sections, documentation, and course materials.
- **Usage:** Appears in site navigation and as a brand identifier across pages.

<!-- TODO: Add logo files (SVG, PNG) in light and dark versions. Confirm minimum size, clear space rules. Define when to use wordmark only vs. wordmark + mascot. -->

---

## Color Palette

The brand is built around a green called **Gossamer** (`#069871`), paired with a custom near-black and the Tailwind gray scale. Green is the primary accent: it appears on the homepage as backgrounds, text, and borders, and is defined in the codebase as a full color family with alt, hover, and light variants.

**Source:** Extracted from the compiled Tailwind CSS at `learnprompting.org/_next/static/css/972e50907c0edeb0.css` plus visual audit of the homepage, April 2026.

### Primary Brand Color — Gossamer Green Family

| Token | Hex | Usage |
|---|---|---|
| **Gossamer** (primary) | `#069871` | Primary brand accent — backgrounds, text, borders, gradient starts |
| Gossamer-alt | `#07A27E` | Brighter alternate, typically paired with the base in gradients |
| Gossamer-hover | `#04785A` | Darker hover/active state for interactive elements |
| Gossamer-light | `#4CC9A6` | Lighter tint for soft backgrounds and gradient endpoints |

**Rule:** Gossamer is the brand's signature hue. Any new asset that calls for an accent color should use Gossamer (or a variant from the family above) rather than introducing a new color. Gradients from Gossamer to Gossamer-alt or Gossamer-light are an established pattern in the codebase.

### Supporting Neutrals

| Token | Hex | Usage |
|---|---|---|
| Primary dark | `#13141D` | Dark button/card backgrounds, wordmark, primary text on light surfaces |
| Primary dark hover | `#212433` | Dark button hover state |
| White | `#FFFFFF` | Main light-mode background, text on dark/green buttons |
| Black | `#000000` | Primary text on some light-mode surfaces |

### Neutral / Gray Scale (Tailwind)

| Token | Hex | Usage |
|---|---|---|
| Gray-100 | `#F3F4F6` | Section backgrounds, subtle fills |
| Gray-200 | `#E5E7EB` | Borders, dividers, hairlines |
| Gray-400 | `#9CA3AF` | Muted / tertiary text |
| Gray-500 | `#6B7280` | Footer text, metadata, secondary copy |
| Gray-700 | `#374151` | Dark-mode borders |
| Gray-800 | `#1F2937` | Dark-mode background |

### Difficulty-Level Indicators

The documentation and courses use emoji-based difficulty badges, rendered by the platform emoji font rather than as CSS color swatches:

- 🟢 Beginner
- 🔵 Intermediate
- 🔷 Advanced
- 💎 Expert

These are functional, not decorative, and should appear consistently whenever difficulty levels are referenced. Because they are emoji, they have no standalone hex codes on the live site. If a bespoke SVG version is ever needed (e.g. for print or custom graphics), the hex values are a separate design decision that must be approved by the design team before use.

<!-- TODO: Still needed from design source files:
- Gradient stops, if any are used in hero sections or marketing assets
- Confirmed custom hex for any brand color not pulled from Tailwind defaults
- Bespoke difficulty badge hex codes if SVG versions are ever produced
-->

---

## Typography

**Primary font:** Clean, modern sans-serif. Consistent with contemporary tech education platforms.

**Headline treatment:**
- Large, bold headlines
- Sentence case (not title case, not all-caps) for main headlines
- Headlines are short: 3 to 8 words

**Body text:**
- Regular weight
- Short blocks: 1 to 3 sentences per text block on the website
- Clean line spacing for readability

<!-- TODO: Confirm exact font family, weights, and sizes from design source files. -->

---

## Imagery

### Astronaut Mascot

The astronaut is Learn Prompting's signature visual element. It appears:
- In the site hero sections
- Throughout documentation
- On course materials
- As a brand identifier in social media contexts

**Rule:** The astronaut motif should be used consistently across visual materials. Any new illustrations should feel like they belong in the same universe as the existing mascot.

### Photography

**Team photos:** Used on the about page for founder and team member profiles.

**Rule:** Prefer authentic photography over stock images. If stock is necessary, avoid generic corporate settings.

### Course/Documentation Visuals

- Clean, diagram-style illustrations for explaining concepts
- Code examples with syntax highlighting
- Before-and-after prompt comparisons as visual elements
- Difficulty badges (emoji-based) alongside content

---

## Layout Patterns

### Hero Sections

- Bold headline with supporting tagline
- Primary CTA button
- Key stats or social proof numbers
- Astronaut mascot visual

### Course Cards

- Course title
- Brief description
- Difficulty level indicator
- "NEW" badge where applicable
- Consistent card sizing across the catalog

### Documentation Pages

- Left-side navigation tree
- Clear heading hierarchy
- Inline code formatting
- Tip/warning/note boxes for callouts
- Cross-links to related content
- Difficulty badge at the top of each lesson

---

## Brand Elements

### The Astronaut Motif

The astronaut represents exploration and discovery in AI. It's friendly, approachable, and suggests that learning AI is an adventure, not a chore.

**Rule:** The astronaut should always appear approachable and positive. Never in a distressed, lost, or struggling pose. The metaphor is exploration, not survival.

### The Research Credential

"Powered by Our Award-Winning Research" is a recurring brand element. When displaying this visually:
- Include the specific credential: "The Prompt Report: 1,500+ papers, 200+ techniques"
- Name the collaborating institutions: OpenAI, Microsoft, Google, Princeton, Stanford
- Use institutional logos in monochrome if displayed alongside

### Difficulty System

The 🟢 🔵 🔷 💎 difficulty progression is a distinctive brand convention. It should appear consistently across all educational content, in course listings, documentation, and any content that references difficulty levels.

---

## Tone of Visual Design

The overall visual identity communicates:

- **Research credibility** — clean, structured layouts; institutional partner logos
- **Accessibility** — Gossamer green as a warm, non-corporate accent; friendly mascot; clear difficulty progression
- **Modern and technical** — dark themes, syntax highlighting, clean sans-serif typography
- **Scale and authority** — large numbers prominently displayed, institutional proof

The site does NOT look like: a children's education platform, an enterprise SaaS product, a developer documentation site (though docs borrow some conventions), or a startup landing page.

---

## Asset Specifications by Channel

### LinkedIn Post Graphics (if used)

- Recommended size: 1200 x 627px (link preview) or 1080 x 1080px (square image post)
- Use brand colors consistent with website
- Include logo/wordmark
- Keep text minimal: headline + one supporting line maximum
- Include the astronaut mascot when appropriate

### Email Headers

- Width: 600px (standard email width)
- Brand colors with logo
- Keep image height under 200px
- Clean, recognizable Learn Prompting branding

### Social Media

- Profile image: Astronaut mascot or Learn Prompting logo
- Banner images: Consistent with website hero section style
- Course promotion graphics: Include course name, difficulty badge, and CTA

---

## Gaps in This File

<!-- These require access to design source files or the design team: -->

- Font family name and weight specifications
- Logo files in SVG and PNG formats (light and dark versions)
- Minimum logo size and clear space rules
- Astronaut mascot asset files and usage guidelines
- Icon set (if a consistent icon library is used)
- Animation/motion guidelines
- Favicon and app icon specifications
- Open Graph / social share image template
- Presentation slide template
- Email template design specs

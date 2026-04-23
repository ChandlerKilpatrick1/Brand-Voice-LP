# Learn Prompting, Brand Kit Guide

Use this file when creating any visual or designed asset: social media graphics, slide decks, PDFs, email headers, event banners, or any content where visual brand consistency matters. Also use as a reference when briefing designers, reviewing creative work, or providing brand guidance to partners.

**Source:** Homepage HTML and compiled Tailwind CSS at `learnprompting.org/_next/static/css/972e50907c0edeb0.css` (and associated chunks), April 2026 audit. Hex codes, Tailwind tokens, and `font-family` declarations below are extracted directly from the live site.

---

## 1. Visual Theme & Atmosphere

Learn Prompting's identity reads as research-backed education: a clean, light-first canvas anchored on a single distinctive green, Gossamer (`#069871`), paired with the Tailwind gray scale and an astronaut mascot that communicates friendly exploration rather than corporate authority. The site can render in both light and dark modes (Tailwind's `bg-gray-100` through `bg-gray-900` scale is fully utilized), but the editorial impression is of a documentation-first learning platform: legible, structured, and confident enough to put "Powered by Our Award-Winning Research" above the fold.

The typography anchor is Be Vietnam Pro, a geometric sans with slightly humanist proportions that reads clean at every size without feeling cold. Where most AI-education brands chase futuristic gradients, Learn Prompting chooses Gossamer green: a slightly-desaturated tech-green that's warm enough to feel approachable and saturated enough to anchor brand recall. The astronaut mascot and emoji-based difficulty badges (🟢🔵🔷💎) are the only decorative elements in an otherwise utility-first visual system.

**Key Characteristics:**
- Single brand green (Gossamer `#069871`) as the dominant chromatic, used for CTAs, highlights, and full Gossamer family (alt, hover, light)
- Be Vietnam Pro as the exclusive typeface family across headlines, body, and UI
- Light-mode and dark-mode both canonical, site renders cleanly in both, with Gossamer as the constant accent
- Astronaut mascot as a signature character, always friendly, never distressed or lost
- Emoji-based difficulty progression (🟢 Beginner → 🔵 Intermediate → 🔷 Advanced → 💎 Expert) as a functional brand convention
- Research credential prominently framed: "The Prompt Report: 1,500+ papers, 200+ techniques" with OpenAI / Microsoft / Google / Princeton / Stanford co-author credits
- Documentation-style layouts (left-side nav tree, heading hierarchy, callout boxes) even in marketing sections
- Rounded-md (6 px) as the dominant radius, more utilitarian than LUL's large rounds, more friendly than sharp corners

---

## 2. Logo & Wordmark

- **Primary logo:** "Learn Prompting" wordmark paired with the astronaut mascot
- **Variants:**
  - Wordmark only (navigation, text contexts)
  - Wordmark + astronaut (hero, marketing materials, social)
  - Astronaut-only (profile avatars, favicons)
- **Clear space:** <!-- TODO: confirm minimum clear space rule from design source -->
- **Minimum size:** <!-- TODO: confirm minimum legible size for each variant -->
- **Usage rules:** The astronaut is the brand's signature visual element. Use the wordmark + astronaut lockup in hero sections and social; use the wordmark alone in running text and compact nav bars.

<!-- TODO: Add logo files (SVG, PNG) in light and dark versions. Confirm clear space rules, minimum sizes, and when to use wordmark only vs. wordmark + mascot. Define astronaut-only asset rules. -->

---

## 3. Color Palette & Roles

Tokens below are extracted from compiled Tailwind CSS and explicit `bg-[#...]` / `text-[#...]` arbitrary-color classes observed on the live site. The Gossamer family is defined as a full brand-color family in the codebase (primary, alt, hover, light).

### Primary Brand, Gossamer Green Family
| Token | Hex | Role |
|---|---|---|
| **Gossamer** (primary) | `#069871` | Primary brand accent, CTA backgrounds, highlighted text, borders, gradient starts |
| Gossamer Alt | `#07A27E` | Brighter alternate, gradient pairings with base Gossamer |
| Gossamer Hover | `#04785A` | Darker hover/active state for interactive elements |
| Gossamer Light | `#4CC9A6` | Lighter tint for soft backgrounds, gradient endpoints |

### Surface & Background
| Token | Hex | Role |
|---|---|---|
| White | `#ffffff` | Primary light-mode background, text on dark/green buttons |
| Gray 50 | `#F9FAFB` | Subtle light section fill |
| Gray 100 | `#F3F4F6` | Light section background, subtle fills |
| Primary Dark | `#13141D` | Dark-mode page background, dark button/card backgrounds, wordmark on light |
| Dark 800 | `#1F2937` | Dark-mode elevated surface (Tailwind gray-800) |
| Dark Hover | `#212433` | Dark button/card hover state |
| Near Black Alt | `#2a2a2a` | Alternate dark surface for nested components |
| Gray 900 | `#111827` | Primary dark text on light, darkest page surface |
| Black | `#000000` | Rare, reserved for maximum-contrast moments |

### Neutrals & Text
| Token | Hex | Role |
|---|---|---|
| Gray 200 | `#E5E7EB` | Borders, dividers, hairlines on light surfaces |
| Gray 300 | `#D1D5DB` | Secondary borders, disabled states |
| Gray 400 | `#9CA3AF` | Muted / tertiary text |
| Gray 500 | `#6B7280` | Footer text, metadata, secondary copy |
| Gray 600 | `#4B5563` | Body text on light mode |
| Gray 700 | `#374151` | Dark-mode borders, secondary dark text |
| Gray 800 | `#1F2937` | Dark-mode surface |

### Semantic & Accent
| Token | Hex | Role |
|---|---|---|
| Info / Link Blue | `#2563eb` | Link text, informational callouts |
| Warning Yellow | Tailwind `yellow-400` / `yellow-50`/`yellow-800`/`yellow-900` | Warning/tip callouts in docs |
| Error / Danger | Tailwind `red-800` | Error-state text |

### Difficulty-Level Indicators (Functional Brand Convention)
Rendered as emoji by the platform font, no standalone hex codes on the live site.
- 🟢 Beginner
- 🔵 Intermediate
- 🔷 Advanced
- 💎 Expert

**Rule:** These appear consistently wherever difficulty is referenced. Because they are emoji, they inherit rendering from the reader's OS. If a bespoke SVG version is ever produced for print or custom graphics, the hex values are a separate design decision that must be approved by the design team before use.

### Gradient System
- **Brand gradients** pair Gossamer with Gossamer Alt or Gossamer Light for hero highlights: `linear-gradient(Gossamer → Gossamer Alt)` or `linear-gradient(Gossamer → Gossamer Light)`.
- **No multi-hue gradients**, the palette stays within the Gossamer family.

---

## 4. Typography

### Font Family
- **All text:** `Be Vietnam Pro` (declared via `--font-be-vietnam-pro` and `--font-family-be-vietnam-pro` CSS variables)
- **Code / Mono:** `ui-monospace` system stack (Consolas, Monaco, Menlo fallbacks, no custom mono)
- **Fallback:** `-apple-system` → system sans-serif

### Hierarchy

Sizes below are inferred from observed usage and Tailwind defaults. Weights are the Tailwind utility classes observed on the live site.

| Role | Font | Size (approx) | Weight | Line Height | Notes |
|------|------|---------------|--------|-------------|-------|
| Display / Hero | Be Vietnam Pro | 48–60 px | 700 (bold) | 1.1 | Sentence case, 3–8 words |
| Section heading (H2) | Be Vietnam Pro | 32–40 px | 600–700 | 1.2 | Anchors major sections |
| Sub-heading (H3) | Be Vietnam Pro | 24–28 px | 600 | 1.25 | Feature titles, course card headlines |
| Sub-heading (H4) | Be Vietnam Pro | 20–22 px | 500–600 | 1.3 | Module names, nested headings |
| Body Large | Be Vietnam Pro | 18 px | 400 | 1.6 | Intro paragraphs, lesson body |
| Body Standard | Be Vietnam Pro | 16 px | 400 | 1.5 | Standard body, documentation |
| Body Small | Be Vietnam Pro | 14 px | 400 | 1.5 | Metadata, captions, footnotes |
| Caption / Label | Be Vietnam Pro | 12 px | 500 | 1.4 | Badges, small labels, difficulty text |
| Code | ui-monospace | 14–16 px | 400 | 1.5 | Inline code and code blocks |

### Principles
- **One typeface family.** Be Vietnam Pro handles everything except code. Never introduce a display or serif face.
- **Sentence case headlines.** 3–8 words max for H1/H2.
- **Relaxed body line-height.** Documentation-style pages use 1.5–1.6 leading for readability across long lessons.
- **Weight does hierarchy.** The brand uses the full 300–800 weight range, let weight (not size alone) carry emphasis.
- **Monospace for code only.** Never use monospace for headlines or decorative text.

---

## 5. Imagery & Illustration

### Photography Style
Authentic team photos on the About page for founder and team profiles. Headshots are consistent in crop and lighting, real people, not stock.

**Rule:** Prefer authentic photography over stock. If stock is necessary, avoid generic corporate "diverse people at laptops" scenes.

### Illustration Style
The astronaut mascot is the defining illustration. It appears:
- In hero sections
- Throughout documentation
- On course materials
- As a brand identifier across social

The astronaut style is friendly, cartoon-adjacent, and suggests exploration and discovery. Always approachable and positive, never distressed, lost, or struggling. The metaphor is exploration, not survival.

**Rule:** New illustrations must feel like they belong in the same universe as the astronaut. If a concept can't be expressed with the astronaut or in its style, use a clean diagram instead.

### Iconography
Documentation-style diagram illustrations for explaining concepts. Clean, minimal, educational, not decorative. Course/docs visuals include:
- Before-and-after prompt comparisons as visual elements
- Syntax-highlighted code examples
- Step-by-step numbered diagrams for techniques

### Visual Motifs
- **The astronaut** as a recurring brand character
- **The difficulty-progression system** (🟢 🔵 🔷 💎) as a functional wayfinding element
- **Research credential framing**, "Powered by Our Award-Winning Research" always accompanied by the specific credential ("The Prompt Report: 1,500+ papers, 200+ techniques") and institutional co-authors (OpenAI, Microsoft, Google, Princeton, Stanford)
- **Stats-as-proof**, large numbers displayed prominently (user count, course count, language count)

### Partner / Third-Party Logo Treatment
Institutional partner logos (OpenAI, Microsoft, Google, Princeton, Stanford) appear in monochrome when placed on brand assets. Use their current wordmarks or monograms, do not invent or stylize them.

---

## 6. Layout & Spacing

### Spacing Scale
Tailwind default scale (4 px base). Observed dominant values: 8, 16, 24, 32, 48, 64, 96 px. Documentation pages use tighter vertical rhythm; marketing/hero sections use more generous padding (64–96 px).

### Grid & Container
- Max content width: approximately 1280 px, centered
- Hero: centered content with astronaut visual alongside
- Course cards: responsive grid (3 columns desktop → 2 tablet → 1 mobile)
- Documentation: left-side nav tree + content + optional right-side table of contents

### Whitespace Philosophy
Documentation-editorial. The site balances information density (docs can get long) with marketing whitespace (hero and CTA sections breathe). Body line-height (1.5–1.6) carries most of the rhythm.

### Border Radius Scale
| Class | px | Usage |
|---|---|---|
| `rounded-md` | 6 | Dominant, buttons, cards, inputs, most UI |
| `rounded-lg` | 8 | Medium cards, feature blocks |
| `rounded-xl` | 12 | Larger cards, hero containers |
| `rounded-2xl` | 16 | Featured containers, hero visuals |
| `rounded-full` | 9999 | Tag pills, avatars, difficulty badges |

**Rule:** Default to `rounded-md` (6 px), it's the site's dominant radius (17 observed occurrences). Step up to `rounded-lg` or `rounded-xl` only for featured / hero content.

---

## 7. Component Patterns

### CTA Buttons
- **Primary (Gossamer):** Background `#069871`, text `#ffffff`, radius 6 px (`rounded-md`), padding 8–12 px vertical × 16–24 px horizontal. Hover: `#04785A`.
- **Secondary outline:** Background transparent, 1 px border Gray 300 (`#D1D5DB`), text Gray 900 (`#111827`), radius 6 px.
- **Dark variant:** Background `#13141D`, text `#ffffff`, radius 6 px. Hover: `#212433`.

### Cards & Containers
- Background: `#ffffff` on light mode, `#1F2937` (Gray 800) or `#13141D` (Primary Dark) on dark mode
- Border: 1 px Gray 200 (`#E5E7EB`) on light, 1 px Gray 700 (`#374151`) on dark
- Radius: `rounded-md` (6 px) default, `rounded-lg` for featured
- Shadow: subtle (Tailwind `shadow-sm` or `shadow`), never heavy drop shadows
- Padding: 16–24 px internal

### Section Treatments
- **Light + dark alternation.** Unlike Atrium or LUL, Learn Prompting uses both light (`#ffffff`, Gray 50) and dark (`#13141D`, Gray 800) section backgrounds, alternating for rhythm.
- **Documentation sidebar + content.** The docs layout is its own pattern: left nav tree, centered content, optional right TOC.
- **Stats-as-proof bands.** Research credentials, user counts, and institutional logos in a horizontal band.

### Badges & Labels
- **Difficulty badges** (🟢 🔵 🔷 💎) at the top of every lesson and on course cards
- **"NEW" badge** on newly added courses, pill shape, Gossamer background, white text
- **Tip / Warning / Note callout boxes** in documentation, colored-bg boxes (yellow-50, green-50 styles) with border-left accent

### Shadow / Depth System
| Level | Treatment | Use |
|---|---|---|
| Flat | No shadow | Inline text, default body |
| Hairline | 1 px Gray 200 border | Standard cards |
| Soft | `shadow-sm` (Tailwind) | Elevated cards |
| Medium | `shadow` (Tailwind) | Featured callouts, modals |

---

## 8. Do's and Don'ts

### Do
- Use Gossamer (`#069871`) as the single brand chromatic color, every accent, CTA, and highlight is Gossamer or a Gossamer-family variant
- Use Be Vietnam Pro for every text element, the whole typography system
- Include the 🟢 🔵 🔷 💎 difficulty system wherever difficulty is referenced (courses, docs, marketing)
- Include the astronaut in hero sections and social graphics
- Frame research credentials with specificity: "The Prompt Report: 1,500+ papers, 200+ techniques" + named co-author institutions
- Use `rounded-md` (6 px) as the default radius
- Support both light and dark modes as canonical, Gossamer works on both
- Keep hero headlines to 3–8 words, sentence case
- Use documentation-style callout boxes (tip / warning / note) for in-content guidance
- Cite the specific credentials (OpenAI, Microsoft, Google, Princeton, Stanford) when using the research credential frame

### Don't
- Don't introduce new chromatic colors outside the Gossamer family, no blue accents, no purple, no orange
- Don't show the astronaut in a distressed, lost, or struggling pose, the metaphor is exploration, not survival
- Don't mix flat cartoon illustration styles with the astronaut, new illustrations must match its universe
- Don't use sharp corners (< 4 px radius) on buttons or cards, rounded-md is the floor
- Don't use heavy drop shadows, depth is hairline-border + subtle shadow
- Don't use title case or all-caps for headlines, sentence case only
- Don't use monospace outside of code blocks
- Don't use stock photography of generic office / "diverse people at laptops" scenes
- Don't display the difficulty progression with custom colors without design approval, emoji rendering is the canonical form
- Don't omit the institutional co-authors when citing the research credential, the specificity is what makes it credible

---

## 9. Asset Specifications by Channel

### LinkedIn Post Graphics
- Sizes: 1200 x 627 px (link preview), 1080 x 1080 px (square)
- Background: `#ffffff` (light) or `#13141D` (dark), choose to match campaign context
- Headline: Be Vietnam Pro 700 at ~40 px, Gray 900 on light / white on dark
- Accent: Gossamer (`#069871`) for one highlighted word or CTA pill
- Logo: "Learn Prompting" wordmark + astronaut top-left or top-center
- Include difficulty badge if promoting a specific course tier

### Email Headers
- Width: 600 px
- Max height: 200 px
- Background: `#ffffff` (light default) or `#13141D` (dark variant)
- Logo: wordmark + astronaut top-left or top-center, max 48 px tall
- Headline optional, Be Vietnam Pro 600 at 24 px
- Minimal decoration, deliverability over visual richness

### Event / Webinar Banners
- Platform-specific dimensions (Maven, Luma, LinkedIn Live)
- Background: dark (`#13141D`) is preferred for event promotion
- Required: event title, speaker photo, date/time, Learn Prompting logo + astronaut
- Partner / institutional logos in monochrome (white on dark, Gray 900 on light)
- Accent: Gossamer (`#069871`) for date/time or CTA pill

### Slide Decks
- Support both light and dark modes, choose per audience
- Light mode: `#ffffff` background, Gray 900 text, Gossamer accent
- Dark mode: `#13141D` background, white text, Gossamer accent
- Title slides: Be Vietnam Pro 700 at 56–64 px, astronaut on right side
- Content slides: Be Vietnam Pro 600 32 px titles, 400 18 px body
- Use difficulty badges on lesson/content slides where applicable

### Open Graph / Social Share Images
- 1200 x 630 px
- Background: `#ffffff` default, `#13141D` for dark variant
- Wordmark + astronaut left side, headline right side in Be Vietnam Pro 700 at 48 px
- Gossamer accent for one highlighted word

### Course / Lesson Thumbnails
- Required: course title, difficulty badge, one supporting visual
- Background: can vary, allow the astronaut or diagram illustration to anchor the composition
- Gossamer as the only chromatic accent

---

## 10. Agent Prompt Guide

### Quick Color Reference
- Brand CTA: "Gossamer (`#069871`)"
- Brand CTA Hover: "Gossamer Hover (`#04785A`)"
- Light Background: "White (`#ffffff`)"
- Dark Background: "Primary Dark (`#13141D`)"
- Primary Text Light: "Gray 900 (`#111827`)"
- Primary Text Dark: "White (`#ffffff`)"
- Secondary Text: "Gray 500 (`#6B7280`)"
- Border Light: "Gray 200 (`#E5E7EB`)"

### Example Component Prompts
- "Create a LinkedIn link preview at 1200 x 627 on White (`#ffffff`). Place the Learn Prompting wordmark + astronaut top-left. Add a headline in Be Vietnam Pro 700 at 40 px in Gray 900 (`#111827`). Highlight one word in Gossamer (`#069871`). Optional: include the 🟢/🔵/🔷/💎 difficulty badge if promoting a specific course tier."
- "Design a dark-mode slide title on Primary Dark (`#13141D`) with Be Vietnam Pro 700 at 56 px in white. Use Gossamer (`#069871`) for one accent word. Place the astronaut illustration on the right side."
- "Build a course card on White with `rounded-md` (6 px) radius and a 1 px Gray 200 border. Title in Be Vietnam Pro 600 at 20 px Gray 900, description in Be Vietnam Pro 400 at 14 px Gray 500. Add a difficulty badge (🟢 Beginner) at the top-right."
- "Create an event banner on Primary Dark. Speaker photo in circular crop. Title in Be Vietnam Pro 700 at 48 px white. Date in Gossamer Be Vietnam Pro 500 at 18 px. Learn Prompting wordmark + astronaut top-left."
- "Design a research credential band: horizontal strip on White background, 'Powered by Our Award-Winning Research' in Be Vietnam Pro 600 at 18 px Gray 900, subtitle 'The Prompt Report: 1,500+ papers, 200+ techniques' in Gray 600. Below: OpenAI, Microsoft, Google, Princeton, Stanford logos in monochrome Gray 900."

### Iteration Guide
1. Reference token names explicitly, "use Gray 500 (`#6B7280`)" not "use gray"
2. Always specify which mode, "on White (`#ffffff`)" or "on Primary Dark (`#13141D`)"
3. Name Be Vietnam Pro explicitly at every step, don't say "sans-serif"
4. Default to `rounded-md` (6 px) radius unless the context genuinely warrants larger rounding
5. If you're tempted to introduce a non-Gossamer accent, stop, only Gossamer-family variants are allowed
6. Include the difficulty badge whenever a course or lesson is referenced
7. When citing the research credential, always include at least one specific number AND at least one co-author institution, specificity is the frame

---

## 11. Gaps in This File

<!-- These require access to design source files or the design team: -->

- Logo files in SVG and PNG formats (wordmark-only, wordmark + astronaut, astronaut-only)
- Minimum logo size and clear space rules
- Astronaut mascot asset files, pose library, and usage guidelines (approved vs. disallowed poses)
- Exact Be Vietnam Pro weight-to-size mappings (currently inferred from observed usage)
- Icon set reference (if a consistent icon library is used in docs)
- Bespoke SVG versions of the difficulty badges, if produced for print
- Animation / motion guidelines
- Favicon and app icon specifications
- Open Graph / social share image template
- Presentation deck template (Keynote, Google Slides, Figma)
- Email template design file
- Course thumbnail template

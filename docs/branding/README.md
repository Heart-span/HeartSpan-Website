# HeartSpan — brand direction and logo concepts

> **Update, December 2026:** The aperture heart is now the website logo. Its vector masters, PNG exports and the site's favicon and social images are in [`logo/`](logo/README.md). The interlocking-heart hand logo used briefly before it is archived in [`archive/hand-logo/`](archive/hand-logo/README.md). The concept notes below are kept as history.

**Status: exploratory design references, not approved artwork.** These concepts were generated in November 2026 and retained to inform the whole site's visual language. The website remains a service for children, teenagers and adults; do not change the practice name, service scope or subtitle based on the artwork alone.

## Concept A — heart with ECG motif

![Concept A: five-digit hand with ECG heart](concept-ecg.webp)

Full size: [concept-ecg-full.png](concept-ecg-full.png)

A direct cardiac diagnostics cue. The ECG treatment is more specialty-specific and risks feeling like a stock medical motif; explore simplification.

## Concept B — interlocking heart

![Concept B: five-digit hand with interlocking heart](concept-interlocking-heart.webp)

Full size: [concept-interlocking-heart-full.png](concept-interlocking-heart-full.png)

Two curved forms creating an open heart. A broader care and connection metaphor, suitable for both adults and children. This is a promising direction to explore, not a selected winner.

The `.webp` files are compressed previews; the `-full.png` files are the original generated images (2172 × 724). Neither is a vector master or production-ready artwork: use the full-size PNGs as the reference when redrawing a final mark in vector.

## Site-wide direction

- Preserve the central idea: a visibly open span between thumb and index finger, with a stylised heart nestled inside. Keep all five digits anatomically legible; avoid literal handprint textures and generic medical clip art.
- Brand personality: premium, calm, welcoming, clinically credible across the lifespan. Relate visually to the Australian Paediatric Specialists hand-inspired identity without copying its mark or full rainbow.
- Proposed colour roles (exploratory, not approved): deep ink navy (#102B50) for headings and strong text; crimson (#AE123D) for restrained accents and primary actions; teal (#147D8D) for supporting accents; warm coral (#E65E47) for selective warmth. Use white and warm off-white (#F8F7F5) for surfaces. Keep orange/purple gradients largely within the mark; avoid rainbow sections and gradient body text. Verify WCAG AA contrast before adopting any combination.
- Typography: clean humanist or geometric sans-serif, legible at small sizes. Use spacious layouts, clear hierarchy, generous margins and restrained rounded corners. Avoid a childish visual language, especially on adult services pages.
- Apply a single coherent design system to header, footer, navigation, buttons, cards, service pages, team profiles, referral information and mobile layouts. Use existing CSS variables in `src/styles/global.css`; do not scatter one-off brand colours through components.
- The chosen mark now has SVG masters and light and dark variants in `logo/`. Still to do before publication: a monochrome variant, and a review of distinctiveness and brand/name approval.

## Implementation entry points

- `src/styles/global.css`: existing brand tokens.
- `src/components/Header.astro`: header logo (`public/brand/heartspan-logo.svg`).
- `public/favicon.svg`, `public/favicon.ico`: favicon, rendered from `logo/svg/heartspan-icon.svg` (aperture heart).
- `src/layouts/BaseLayout.astro`: shared shell.

References belong under `docs/branding/`, outside Astro's published assets. Do not import these previews into the production site. The next design iteration may explore the colour system and page styling independently of the final mark; preserve content, accessibility, SEO and health-advertising safeguards.

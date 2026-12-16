# Archived: hand logo masters and exports

> Replaced in December 2026 by the aperture heart in [`../../logo/`](../../logo/README.md). Kept for reference; the site no longer uses these files, so the "Where the site uses them" table below is out of date.

The interlocking-heart hand mark with the "HeartSpan" wordmark, chosen as the website logo in December 2026.

## Masters

The SVG files in `svg/` are the master artwork. Every PNG, favicon and social image in this repo is rendered from them.

| File | Use |
|---|---|
| `svg/heartspan-logo.svg` | Horizontal logo for white or light backgrounds |
| `svg/heartspan-logo-dark-bg.svg` | Horizontal logo for dark backgrounds ("Heart" white, "Span" #FF5C78) |
| `svg/heartspan-stacked.svg`, `svg/heartspan-stacked-dark-bg.svg` | Hand above the wordmark, for square spaces |
| `svg/heartspan-icon.svg` | Hand mark only |
| `svg/heartspan-wordmark.svg`, `svg/heartspan-wordmark-dark-bg.svg` | Wordmark only |
| `png/` | Transparent PNG exports of each variant at two sizes |
| `web/og-image.svg` | Source for `public/og-image.png` (1200 × 630 link preview) |
| `heartspan-logo-original-artwork.png` | The original raster artwork the vectors were traced from |

The vectors were traced from the original artwork. Outlines are smooth curves and the hand's colour blends are standard linear gradients, so the files stay editable in Illustrator, Affinity, Figma and Inkscape. Text is converted to outlines, so no font is needed.

Close-up differences from the original artwork:
- The soft glows in the palm are rebuilt as gradient bands, so very large prints show gentle band edges.
- The small pink highlight where the two heart halves meet is simplified.

For commercial print, have the printer check the file. They may need CMYK values.

## Where the site uses them

| Site file | From |
|---|---|
| `public/brand/heartspan-logo.svg` | Header logo (`src/components/Header.astro`) |
| `public/brand/heartspan-logo-dark-bg.svg` | Available for dark surfaces such as the footer |
| `public/favicon.svg`, `public/favicon.ico` | Browser tab icon (`src/layouts/BaseLayout.astro`) |
| `public/apple-touch-icon.png` | iPhone/iPad home screen |
| `public/icon-192.png`, `public/icon-512.png`, `public/icon-maskable-512.png`, `public/site.webmanifest` | Android and installed-app icons |
| `public/og-image.png` | Social link previews (`src/components/SEO.astro`) |
| `public/logo.png` | schema.org clinic logo (`src/components/SEO.astro`) |

## Logo colours

| Role | Hex |
|---|---|
| "Heart" navy | #002956 |
| "Span" crimson | #A80432 |
| "Span" on dark backgrounds | #FF5C78 |
| Spectrum from the hand (used on the og-image strip) | #20A8A0, #1E78C8, #283C96, #78328C, #C8285A, #F06446, #FAA528 |

The logo navy and crimson are slightly different from the site's CSS tokens (`--brand-navy` #102B50, `--brand-crimson` #AE123D in `src/styles/global.css`). Keep the logo artwork as it is. Whether to align the CSS tokens to the logo is a separate design decision.

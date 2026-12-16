# Heartspan logo: aperture heart

The aperture heart (a heart built from aperture blades) with the "Heartspan" wordmark, chosen as the website logo in December 2026. It replaces the hand logo, which is kept in [`../archive/hand-logo/`](../archive/hand-logo/README.md).

`heartspan-aperture-artwork-variants.jpg` is the original artwork the vectors were traced from. The suite uses two of its variants:
- **Stacked** (variant 66, "Solid Scarlet, Bold Type"): heart above a bold black wordmark.
- **Horizontal** (variant 68): heart beside a medium-weight dark grey wordmark. The site header uses this one.

## Masters (`svg/`)

Every PNG, favicon and social image in this repo is rendered from these.

| File | Use |
|---|---|
| `heartspan-logo-horizontal.svg` | Header and most web use, on white or light backgrounds |
| `heartspan-logo-horizontal-dark-bg.svg` | Dark backgrounds: scarlet heart, white text |
| `heartspan-logo-horizontal-white.svg` | All white, for scarlet or photo backgrounds |
| `heartspan-logo-stacked.svg` | Square spaces, social profiles, signage, print |
| `heartspan-logo-stacked-dark-bg.svg`, `heartspan-logo-stacked-white.svg` | Stacked versions of the above |
| `heartspan-icon.svg`, `heartspan-icon-white.svg` | Heart only |
| `heartspan-wordmark-bold.svg`, `heartspan-wordmark-medium.svg` | Text only |

`png/` holds transparent PNG exports of each variant. `web/og-image.svg` is the source for `public/og-image.png`.

The heart and wordmarks were traced from the artwork and converted to outlines, so no font is needed. The typeface could not be matched to a free font. If the original font is identified, the wordmark can be reset in it for perfectly crisp letter edges at very large sizes.

## Where the site uses them

| Site file | From |
|---|---|
| `public/brand/heartspan-logo.svg` | Header logo (`src/components/Header.astro`), horizontal |
| `public/brand/heartspan-logo-dark-bg.svg` | Available for dark surfaces such as the footer |
| `public/brand/heartspan-logo-stacked.svg` | Available for square layouts |
| `public/favicon.svg`, `public/favicon.ico` | Browser tab icon |
| `public/apple-touch-icon.png` | iPhone and iPad home screen |
| `public/icon-192.png`, `public/icon-512.png`, `public/icon-maskable-512.png`, `public/site.webmanifest` | Android and installed-app icons |
| `public/og-image.png` | Social link previews |
| `public/logo.png` | schema.org clinic logo |

## Colours

| Role | Hex |
|---|---|
| Heart scarlet | #B21435 |
| Stacked wordmark | #000000 |
| Horizontal wordmark | #44474E |
| Text on dark backgrounds | #FFFFFF |

The heart scarlet is close to the site's `--brand-crimson` token (#AE123D in `src/styles/global.css`).

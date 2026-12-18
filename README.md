# HeartSpan website

Static website for HeartSpan, a Gold Coast cardiology service for children, teenagers and adults. Built with [Astro](https://astro.build); the output is plain HTML/CSS and can be hosted anywhere.

## Quick start

Requires Node 22.23 or later (see `.nvmrc`).

```sh
npm install
npm run dev      # local dev server at http://localhost:4321
npm run build    # type-check, then build to ./dist
npm run preview  # serve the built site
```

## Where things live

| What | Where |
| --- | --- |
| Domain, phone, fax, email, address, hours, ABN, secure messaging ID | `src/config/site.ts` (`SITE`) |
| Main menu, footer service and information links | `src/config/site.ts` (`NAV`, `SERVICES`, `INFO_LINKS`) |
| Page copy (one file per page) | `src/pages/*.astro` |
| Team profiles (one file per person) | `src/content/team/*.md` |
| Colours and fonts (interim branding) | `src/styles/global.css` (`:root` variables) |
| Page shell (head, header, footer) | `src/layouts/BaseLayout.astro`, `src/components/` |
| SEO meta tags and schema.org structured data | `src/components/SEO.astro` + each page's `schema` |

### Contact details

Fill in `SITE.contact` and `SITE.abn` in `src/config/site.ts`. Until a detail is filled in, it shows on the site as a highlighted placeholder (e.g. **[Phone]**), so nothing goes live missing without being obvious. Filled-in phone numbers and emails become tap-to-call and mailto links, and are added to the clinic's structured data for Google.

### Editing copy

Each page is an `.astro` file in `src/pages/`. The file name is the URL: `echocardiography.astro` → `/echocardiography`. The part between the `---` lines at the top holds the page's structured data; below that is the page title, the meta description and then the page content as ordinary HTML.

Where a contact detail appears in copy, use the component instead of typing it, so it stays in sync:

```astro
Call us on <Detail field="phone" /> to book.
```

### Team profiles

Profiles show on the About page under "Our team" (grouped into cardiologists, other specialists, cardiac scientists, sonographers, nursing, medical team and practice team), and each person gets their own page at `/team/<name>`. Until anyone is added, the About page shows a "coming soon" line.

To add someone:

1. Copy `src/content/team/_TEMPLATE.md` to e.g. `src/content/team/jane-smith.md` (the file name becomes the web address).
2. Fill in the details at the top and write the bio underneath.
3. Optional photo: put it in `src/assets/team/` (square works best) and set `photo:` to `../../assets/team/jane-smith.jpg`. Photos are resized and optimised automatically; without one, the person's initials are shown.

Set `draft: true` to hide a profile without deleting it.

### Branding

See [the HeartSpan brand direction and logo concepts](docs/branding/README.md) for site-wide design inspiration. These are exploratory references, not approved production logos.

The site's colours and type follow that brand direction: navy (`#102B50`) for text and the footer, crimson (`#AE123D`) for buttons and accents, a deeper teal (`#0F6B79`) for links, coral (`#E65E47`) for small decorative touches only, and warm off-white (`#F8F7F5`) for alternate sections. The typeface is Plus Jakarta Sans, self-hosted via `@fontsource-variable/plus-jakarta-sans` (no Google Fonts request).

All brand values are CSS variables at the top of `src/styles/global.css`, with their contrast ratios noted there; components only use the semantic tokens (`--ink`, `--accent`, `--link`, ...). The logo is the interlocking-heart HeartSpan mark (without the "Cardiac Diagnostics" line). Files:

- `src/assets/brand/heartspan-logo.png`: transparent master used in the header (resized and converted to WebP at build time)
- `public/logo.png`: logo referenced in structured data for Google
- `public/og-image.png`: 1200 × 630 image shown when a page is shared on social media or in messages
- `public/favicon.ico`, `icon-192.png`, `icon-512.png`, `apple-touch-icon.png`: browser and home-screen icons made from the hand mark

These are made from the generated artwork, which only exists as a raster image. A vector (SVG) redraw is still worth doing before print or signage.

## SEO

- `sitemap-index.xml` generated on each build
- `robots.txt` pointing to the sitemap
- Canonical URL, meta description and Open Graph tags on every page
- schema.org structured data: `MedicalClinic`, `MedicalWebPage` and breadcrumbs, with a `lastReviewed` date per page
- Clean URLs with no trailing slash (`/echocardiography`)
- The 404 page is `noindex`; every other page is indexable

**Before launch:** confirm the domain in `SITE.url`, then submit `https://<domain>/sitemap-index.xml` in Google Search Console.

### Health advertising rules

Copy on this site counts as advertising a regulated health service under the Health Practitioner Regulation National Law: no patient testimonials, no claims that create unreasonable expectations of benefit, and no misleading comparisons. See [Ahpra's advertising guidance](https://www.ahpra.gov.au/Resources/Advertising-hub.aspx) before publishing new copy.

## Deployment

The build output in `dist/` is fully static. It is served by Cloudflare Workers (static assets only, no adapter), connected to this repository:

- Merging into `main` builds and deploys to https://heartspan.com.au. Changes to `main` must go through a pull request.
- Each pull request gets a Cloudflare preview build, linked in a comment on the pull request.
- Build command: `npm run build`. Deploy command: `npx wrangler deploy`.
- `wrangler.jsonc` tells Cloudflare to serve `dist/` as-is, with `404.html` for unknown pages and clean URLs without `.html`. Keep this file: without it, Wrangler tries to auto-configure the project and adds an Astro adapter the site doesn't need, which breaks the build.
- `www.heartspan.com.au` redirects to `heartspan.com.au` through a Cloudflare redirect rule. The `workers.dev` address is disabled.

# Heart SPAN website

Static marketing site for Heart SPAN, a cardiology service for children and adults. Built with [Astro](https://astro.build); the output is plain HTML/CSS and can be hosted anywhere.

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
| Site name, domain, phone, email, address, hours | `src/config/site.ts` |
| Navigation links | `src/config/site.ts` (`NAV`) |
| Service pages (one Markdown file each) | `src/content/services/*.md` |
| Colours, fonts, spacing (branding) | `src/styles/global.css` (`:root` tokens) |
| Page shell (head, header, footer) | `src/layouts/BaseLayout.astro` |
| SEO meta tags + schema.org structured data | `src/components/SEO.astro` |
| Standalone pages | `src/pages/*.astro` |

### Editing copy

- **Services:** edit or add a Markdown file in `src/content/services/`. The file name becomes the URL (`echocardiography.md` → `/services/echocardiography`). Frontmatter fields:
  - `title`: page heading
  - `summary`: short description for cards and Google results (max 170 characters)
  - `audience`: `paediatric`, `adult` or `all-ages`
  - `order`: sort order on the services list
  - `draft: true`: hides the page without deleting it
- **Contact details:** fill in `SITE.contact` in `src/config/site.ts`. Empty fields are hidden automatically, both on the page and in the structured data.

### Branding

Branding is still to come. Every colour and font is a CSS variable in `src/styles/global.css`, so a new palette or typeface is a change in one place. The heart in the header and `public/favicon.svg` are placeholders.

## SEO

Built in from the start:

- `sitemap-index.xml` generated on each build (`@astrojs/sitemap`)
- `robots.txt` pointing to the sitemap
- Canonical URL, meta description and Open Graph tags on every page
- `MedicalClinic` structured data site-wide; `MedicalWebPage` and breadcrumbs on service pages
- Clean URLs with no trailing slash (`/services/echocardiography`)

**Before launch:** set the real domain in `SITE.url`, then submit `https://<domain>/sitemap-index.xml` in Google Search Console.

### Health advertising rules

Copy on this site counts as advertising a regulated health service under the Health Practitioner Regulation National Law. In short: no patient testimonials, no claims that create unreasonable expectations of benefit, and no misleading comparisons. See [Ahpra's advertising guidance](https://www.ahpra.gov.au/Resources/Advertising-hub.aspx) before publishing new copy.

## Deployment

The build output in `dist/` is fully static. For Cloudflare Pages (or Vercel or Netlify), connect this repo and use:

- Build command: `npm run build`
- Output directory: `dist`
- Environment variable: `NODE_VERSION=22`

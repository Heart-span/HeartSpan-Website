# Deployment and launch controls

## Temporary GitHub Pages review site (not production)

Expected URL: https://heart-span.github.io/HeartSpan-Website/

GitHub Settings > Pages > Source: GitHub Actions. No custom domain. Enforce HTTPS.
The workflow `.github/workflows/github-preview.yml` checks the review build on PRs and
deploys only from main (or a manual main run). It uses a separate Astro config
(`astro.preview.config.ts`) and `dist-preview/`. The normal production build
(`npm run build`, `dist/`) is unchanged. The preview preparation script rewrites
root-relative navigation and assets, adds noindex,nofollow on every HTML page
(the development banner was removed at the owner's request on 15 Dec 2026), removes preview sitemap/canonical/structured
data, and fails on missing local targets or insecure HTTP links. Do not add a
custom domain to GitHub Pages. Noindex is not access control: this is a public
review site. Never include patient data, secrets or confidential business details.

After each deployment check the Actions result, HTTPS, navigation, images and
the robots meta tag on representative deployed pages. Do not submit the preview
to search engines. Do not block crawlers from reading the noindex directive.

## Permanent deployment — launch blocked until approved by the owners

Use the independent Heart Span Cloudflare account and the organisation-owned
GitHub repository. VentraIP remains registrar. The production hostname is heartspan.com.au (see checklist). Preserve existing mail and
other DNS records before changing nameservers. No production deployment with
placeholder clinical or contact details. For any temporary Cloudflare review
deployment enforce access control or noindex separately before exposing it.

### Mandatory handover checklist

- [x] Confirm canonical production hostname, URL format and clinical/contact details.
      Decided 15 Dec 2026: canonical `https://heartspan.com.au` (no www; www redirects to it),
      clean URLs without trailing slash. Contact details: Australian Paediatric Specialists
      rooms and reception (APS agreed). ABN to be added when issued; it's hidden until then.
- [ ] Preserve existing DNS including MX, SPF, DKIM, DMARC; plan DNSSEC transition.
- [ ] Connect Cloudflare to GitHub; use normal Astro build, Node 22 (22.23+),
      output dist. Do NOT use the GitHub preview config or dist-preview.
- [ ] Confirm SSL certificates on both hostnames; HTTPS redirects, Full (strict)
      where applicable, no mixed content. Defer HSTS until stable.
- [ ] Verify each alternate URL redirects to its canonical equivalent, retaining paths
      and queries; verify status codes including real 404s.
- [ ] Validate canonical URLs, sitemap, robots, structured data and links against
      the agreed permanent hostname. Confirm no preview base path or preview metadata.
- [ ] Disable GitHub Pages in repository Settings > Pages (unpublish site).
- [ ] Remove .github/workflows/github-preview.yml, astro.preview.config.ts,
      scripts/prepare_github_preview.py and the temporary README section; update
      this document to record the completed transition. Confirm old preview is offline.
- [ ] Restrict or redirect the Cloudflare pages.dev hostname appropriately.
- [ ] Explicit owner approval before production indexing; verify no unintended noindex.
- [ ] Verify Google Search Console domain property, submit production sitemap and
      inspect representative URLs. Monitor crawl and indexing issues.

This file is a shared operational checklist, not evidence that production is
configured. Do not change VentraIP or DNS until the owners approve the launch plan.

# HeartSpan — instructions for Claude and other coding agents

Read this file and `README.md` before changing the website. This is the **HeartSpan website**, owned by the `Heart-span` GitHub organisation, not any other business or repository.

## Start here

- Production: https://heartspan.com.au
- Repository: https://github.com/Heart-span/HeartSpan-Website
- Default / production branch: `main`
- Stack: Astro 7, TypeScript, static HTML/CSS, Node 22.23+ (see `.nvmrc`).
- Local commands: `npm install`, `npm run dev`, `npm run build`, `npm run preview`.
- Hosting: Cloudflare Workers static assets; GitHub changes to `main` trigger deployment. See `wrangler.jsonc` and README. **Do not assume Cloudflare Pages**.
- Build: `npm run build`; deployment: `npx wrangler deploy` via the configured integration. Do not run a manual production deployment unless specifically authorised.

## Editing map

| Task | Source |
| --- | --- |
| Page content | `src/pages/*.astro` |
| Contact details, opening hours, links, canonical domain | `src/config/site.ts` |
| Staff bios | `src/content/team/*.md` (start from `_TEMPLATE.md`) |
| Staff images | `src/assets/team/` |
| Colours and layout | `src/styles/global.css`, `src/components/` |
| Logo and brand references | `src/assets/brand/`, `public/`, `docs/branding/README.md` |
| SEO metadata | `src/components/SEO.astro` and individual page schema |
| Sitemap | `astro.config.ts` |
| Hosting | `wrangler.jsonc` |

The README explains the conventions in more detail. Read the actual source before proposing edits; this document is orientation, not a substitute for inspection.

## Critical: controlled-launch search indexing

**Only the homepage is intended to be indexed by search engines.** All other pages must retain their `noindex` robots meta tag, and the generated sitemap must include only the homepage. This was deliberately implemented in PR #22 (December 2026).

- `src/components/SEO.astro` applies `noindex` to non-homepage paths.
- `astro.config.ts` filters the sitemap to `/`.
- Keep internal pages publicly reachable and crawlable so search engines can see `noindex`; do not block them with `robots.txt`.
- Do **not** expand indexing, alter canonicals, change domains, or change sitemap/robots behaviour without explicit approval from the HeartSpan site owners.
- New pages should inherit `noindex` by default.

## Safe collaboration workflow

1. Clarify the requested content change if clinical, business, or factual details are missing. Never invent clinician credentials, services, fees, Medicare eligibility, booking details, addresses, or availability.
2. Inspect relevant existing files and follow the current patterns.
3. Work on a focused feature branch based on the latest `main`. Never push directly to `main`.
4. Keep changes minimal and reversible. Preserve layout, branding, accessibility, mobile responsiveness, internal links and SEO.
5. Run `npm run build` and fix failures. If you cannot run it, say so explicitly; do not claim it passed.
6. Open a pull request with a plain-English summary, changed pages, test results and any content requiring clinical sign-off.
7. Ask for human approval before merging. Do not merge, publish, deploy, or change DNS/Cloudflare configuration without explicit authorisation.
8. After an authorised merge, check the resulting deployment and affected live pages when access permits; report what was and was not verified.
9. For superseded branches, mark them safe to delete only after verifying the replacement merged and no unique unmerged work remains. Never delete `main` or active/research/archive branches.

## Clinical and privacy safeguards

This is an Australian healthcare website. Public clinical claims and service descriptions need review by an appropriate HeartSpan clinician or authorised owner before publication. Follow applicable Ahpra advertising requirements; avoid testimonials, unsupported outcomes, exaggerated benefits, and unverified rebate claims.

Never add identifiable patient data, medical records, referrals, credentials, API tokens, or private contact information to the repository, pull requests, screenshots, or AI prompts. Do not send emails, contact patients/referrers, or change live operational systems without explicit permission.

## Helping Alexa

When Alexa asks for a change, explain what you found and the smallest safe approach in plain English. You can inspect the repository, answer setup questions, edit content and prepare pull requests once her GitHub/Claude connection is authorised. GitHub access alone does not grant Cloudflare administration or the ability to verify its deployment status.

If something is not documented or cannot be confirmed, ask rather than guessing. The current repository and recent merged pull requests are the source of truth, not an earlier chat.

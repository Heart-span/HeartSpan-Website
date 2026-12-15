# Forms and patient information sheets

Printable A4 PDFs served from `public/downloads/` and listed on `/forms` (`src/pages/forms.astro`).

## Source

The master designs are the **HeartSpan Holter sheets** canvas in Claude (Design artifact). A copy of
each artboard's source is kept in `holter-source/` so the PDFs can be rebuilt without it.

| Code | Sheet | PDF | Source artboards |
|---|---|---|---|
| HS-HOL-01 | Holter information, parents and carers (2 pp) | `heartspan-holter-info-children.pdf` | `Main`, `Children-2` |
| HS-HOL-02 | Holter information, adolescents and adults (2 pp) | `heartspan-holter-info-adults.pdf` | `Adults-1`, `Adults-2` |
| HS-HOL-03 | Activity and symptom diary (2 pp) | `heartspan-holter-diary.pdf` | `Diary-1`, `Diary-2` |
| HS-HOL-04 | Your monitoring details (clinic completes) | `heartspan-holter-monitoring-details.pdf` | `Details` |
| HS-HOL-05 | Consent for Holter monitoring | `heartspan-holter-consent.pdf` | `Consent` |

The staff fitting and return checklist (HS-HOL-06) is staff-only, so it isn't published on the site or kept in this public repository; get it from the canvas.

All sheets are **Draft v0.1 (Dec 2026)**. The consent form must be reviewed against HeartSpan's
consent policy and by the medical indemnity insurer before clinical use. Bump the version in each
footer when a sheet is approved or changed.

## Rebuilding the PDFs

1. Update the artboards in `holter-source/` (or copy the latest from the canvas).
2. Run `scripts/render_forms.py` (usage in its docstring). It uses the site's own font and the logo
   masters in `docs/branding/logo/svg/`.
3. Delete the `.html` and `.png` previews it writes, check the PDFs, and update file sizes in
   `src/pages/forms.astro`.

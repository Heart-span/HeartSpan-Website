"""Render the HeartSpan Holter canvas artboards to print-ready A4 PDFs.

Usage (from the repo root, after npm ci and pip install playwright):
  python3 scripts/render_forms.py docs/forms/holter-source public/downloads \
    node_modules/@fontsource-variable/plus-jakarta-sans/files \
    docs/branding/logo/svg/heartspan-logo.svg docs/branding/logo/svg/heartspan-icon.svg

Also writes an .html and .png preview of each sheet beside the PDFs; delete those
before committing. Prints each page's content bottom against its footer top so
overflow is easy to spot.
"""
import os
import re
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

proj, out, fonts, logo, icon = (Path(a) for a in sys.argv[1:6])
out.mkdir(parents=True, exist_ok=True)

SHEETS = {
    "heartspan-holter-info-children.pdf": ("HeartSpan Holter information for parents and carers", ["Main", "Children-2"]),
    "heartspan-holter-info-adults.pdf": ("HeartSpan Holter information for adolescents and adults", ["Adults-1", "Adults-2"]),
    "heartspan-holter-diary.pdf": ("HeartSpan Holter activity and symptom diary", ["Diary-1", "Diary-2"]),
    "heartspan-holter-monitoring-details.pdf": ("HeartSpan Holter monitoring details", ["Details"]),
    "heartspan-holter-consent.pdf": ("HeartSpan consent for Holter monitoring", ["Consent"]),
    "heartspan-holter-staff-checklist.pdf": ("HeartSpan Holter fitting and return checklist", ["Staff"]),
}
BLOBS = {
    "/_blob/a7f5e7ec487d1eeefa9b5c4e209fdbaa": logo.as_uri(),
    "/_blob/915e7564aa87c66f18e0295376e3938b": icon.as_uri(),
}


def artboard(name):
    src = (proj / f"{name}.dc.html").read_text()
    styles = re.search(r"<style>(.*?)</style>", src, re.S).group(1)
    body = src.split("</helmet>", 1)[1].split("</x-dc>", 1)[0]
    for k, v in BLOBS.items():
        body = body.replace(k, v)
    return styles, body


def page_html(title, names):
    styles, bodies = set(), []
    for n in names:
        s, b = artboard(n)
        styles.add(s)
        bodies.append(f'<section class="pg">{b}</section>')
    face = "".join(
        f"@font-face{{font-family:'Plus Jakarta Sans';font-style:{st};font-weight:200 800;"
        f"src:url('{(fonts / f'plus-jakarta-sans-latin-wght-{st}.woff2').as_uri()}') format('woff2')}}"
        for st in ("normal", "italic")
    )
    return (
        f"<!doctype html><html lang='en'><head><meta charset='utf-8'><title>{title}</title><style>{face}"
        "@page{size:794px 1123px;margin:0}html,body{margin:0}.pg{width:794px;height:1123px;overflow:hidden;break-after:page}"
        ".pg:last-child{break-after:auto}" + "".join(styles) + "</style></head><body>" + "".join(bodies) + "</body></html>"
    )


with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=os.environ.get("CHROME_PATH") or None)
    page = browser.new_page(viewport={"width": 794, "height": 1123})
    for fname, (title, names) in SHEETS.items():
        html = out / (fname[:-4] + ".html")
        html.write_text(page_html(title, names))
        page.goto(html.as_uri())
        page.evaluate("document.fonts.ready")
        page.wait_for_timeout(300)
        # report any page whose content runs past its frame
        over = page.evaluate(
            """() => [...document.querySelectorAll('.pg')].map((pg, i) => {
                 const root = pg.firstElementChild; let max = 0;
                 root.querySelectorAll('*').forEach(e => { const r = e.getBoundingClientRect(); const t = pg.getBoundingClientRect();
                   if (r.height) max = Math.max(max, r.bottom - t.top); });
                 const kids = [...root.children]; const foot = kids[kids.length - 1]; const body = kids[kids.length - 2];
                 return {page: i + 1, maxBottom: Math.round(max),
                         bodyBottom: Math.round(body.getBoundingClientRect().bottom - pg.getBoundingClientRect().top),
                         footTop: Math.round(foot.getBoundingClientRect().top - pg.getBoundingClientRect().top)};
               })"""
        )
        print(fname, over)
        page.pdf(path=str(out / fname), width="794px", height="1123px", print_background=True,
                 margin={"top": "0", "right": "0", "bottom": "0", "left": "0"})
        for i in range(len(names)):
            page.screenshot(path=str(out / f"{fname[:-4]}-p{i+1}.png"), clip={"x": 0, "y": 1123 * i, "width": 794, "height": 1123}, full_page=True)
    browser.close()

#!/usr/bin/env python3
"""Prepare and validate the public, non-indexable GitHub Pages review artifact."""
from pathlib import Path
import re
import shutil
from html.parser import HTMLParser
from urllib.parse import urljoin, urlsplit, unquote

ROOT = Path("dist-preview")
BASE = "/HeartSpan-Website"
ORIGIN = "https://heart-span.github.io"
BANNER = ('<aside role="note" style="background:#fff3cd;color:#513c00;'
          'padding:10px 16px;text-align:center;font-size:14px">'
          'Development preview only — not a live clinical service. '
          'Contact and referral details are not operational.</aside>')
ATTR = re.compile(r'''(?<![\w-])(href|src|poster|action|srcset)=(["'])(.*?)\2''', re.I)
META = re.compile(r'<meta\b[^>]*>', re.I)
LINK = re.compile(r'<link\b[^>]*>', re.I)
SCHEMA = re.compile(r'<script\b(?=[^>]*\btype=["\']application/ld\+json["\'])[^>]*>.*?</script\s*>', re.I | re.S)
ROBOTS = re.compile(r'\bname=["\'](?:robots|googlebot|bingbot)["\']', re.I)
CANONICAL = re.compile(r'\brel=["\'](?:canonical|sitemap)["\']', re.I)
OG_URL = re.compile(r'\bproperty=["\']og:url["\']', re.I)


def target_path(url):
    """Resolve a local preview path to its artifact file, or fail closed."""
    path = unquote(urlsplit(url).path)
    if not (path == BASE or path.startswith(BASE + "/")):
        raise ValueError(f"Escapes preview base: {url}")
    relative = path[len(BASE):].lstrip("/")
    candidate = ROOT / relative
    if not candidate.resolve().is_relative_to(ROOT.resolve()):
        raise ValueError(f"Escapes artifact: {url}")
    if candidate.is_dir():
        candidate = candidate / "index.html"
    if not candidate.is_file():
        raise ValueError(f"Missing preview target: {url}")
    return candidate


def rewrite(url):
    if not url.startswith("/") or url.startswith("//"):
        return url
    if url != BASE and not url.startswith(BASE + "/"):
        url = BASE + url
    path = urlsplit(url).path
    if (ROOT / unquote(path[len(BASE):].lstrip("/"))).is_dir() and not path.endswith("/"):
        url = path + "/" + url[len(path):]
    return url


def rewrite_srcset(value):
    if value.startswith("data:"):
        return value
    items = []
    for item in value.split(","):
        parts = item.strip().split()
        if parts:
            parts[0] = rewrite(parts[0])
            items.append(" ".join(parts))
    return ", ".join(items)


def replace_attr(match):
    name, quote, value = match.groups()
    value = rewrite_srcset(value) if name.lower() == "srcset" else rewrite(value)
    return f"{name}={quote}{value}{quote}"


class CheckHTML(HTMLParser):
    def __init__(self, page):
        super().__init__()
        self.page = page
        self.noindex = False
        self.errors = []
        relative = page.relative_to(ROOT).as_posix()
        if relative.endswith("index.html"):
            relative = relative[:-len("index.html")]
        self.url = ORIGIN + BASE + "/" + relative

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "meta" and attrs.get("name", "").lower() == "robots":
            self.noindex |= "noindex" in attrs.get("content", "").lower().split(",")
        for name in ("href", "src", "poster", "action", "srcset"):
            value = attrs.get(name)
            if not value:
                continue
            values = [value]
            if name == "srcset" and not value.startswith("data:"):
                values = [s.strip().split()[0] for s in value.split(",") if s.strip()]
            for link in values:
                if link.startswith(("#", "data:", "mailto:", "tel:", "sms:")):
                    continue
                absolute = urljoin(self.url, link)
                parsed = urlsplit(absolute)
                if parsed.scheme == "http":
                    self.errors.append(f"Insecure URL: {link}")
                elif parsed.netloc == "heart-span.github.io":
                    try:
                        target_path(absolute)
                    except ValueError as exc:
                        self.errors.append(str(exc))


def main():
    if not (ROOT / "index.html").is_file():
        raise SystemExit("Preview build missing homepage")
    # GitHub Pages expects a root-level 404.html.
    if not (ROOT / "404.html").exists() and (ROOT / "404/index.html").exists():
        (ROOT / "404.html").write_bytes((ROOT / "404/index.html").read_bytes())
    for file in ROOT.glob("sitemap*.xml"):
        file.unlink()
    # Allow crawling so search engines can see the HTML noindex. Project-level
    # robots.txt is not authoritative for the shared github.io origin.
    (ROOT / "robots.txt").write_text("User-agent: *\nAllow: /\n", encoding="utf-8")
    (ROOT / ".nojekyll").touch()
    # Temporary brand review: display the unmodified interlocking-heart concept
    # in the homepage hero only. Never copy exploratory artwork to dist/.
    logo = ROOT / "brand-review" / "interlocking-heart.png"
    logo.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile("docs/branding/concept-interlocking-heart-full.png", logo)
    logo_markup = (
        '<figure style="width:100%;max-width:560px;margin:0 0 28px;'
        'padding:clamp(8px,2vw,18px);background:#fff;border-radius:12px">'
        '<img src="/brand-review/interlocking-heart.png" '
        'alt="HeartSpan Cardiac Diagnostics — hand and interlocking heart logo concept" '
        'width="2172" height="724" style="display:block;width:100%;height:auto">'
        '</figure>'
    )
    pages = sorted(ROOT.rglob("*.html"))
    for page in pages:
        html = page.read_text(encoding="utf-8")
        html = SCHEMA.sub("", html)
        html = META.sub(lambda m: "" if ROBOTS.search(m[0]) or OG_URL.search(m[0]) else m[0], html)
        html = LINK.sub(lambda m: "" if CANONICAL.search(m[0]) else m[0], html)
        html, count = re.subn(r"<head\b[^>]*>", lambda m: m[0] + '<meta name="robots" content="noindex,nofollow">', html, count=1, flags=re.I)
        if count != 1:
            raise SystemExit(f"No head in {page}")
        html, count = re.subn(r"<body\b[^>]*>", lambda m: m[0] + BANNER, html, count=1, flags=re.I)
        if count != 1:
            raise SystemExit(f"No body in {page}")
        if page == ROOT / "index.html":
            html, count = re.subn(
                r'<section\b[^>]*\bclass=["\'][^"\']*\bhero\b[^"\']*["\'][^>]*>',
                lambda m: m[0] + logo_markup, html, count=1, flags=re.I,
            )
            if count != 1:
                raise SystemExit("Homepage hero not found for temporary logo review")
        html = ATTR.sub(replace_attr, html)
        page.write_text(html, encoding="utf-8")
    errors = []
    for page in pages:
        checker = CheckHTML(page)
        checker.feed(page.read_text(encoding="utf-8"))
        if not checker.noindex:
            checker.errors.append("Missing noindex")
        errors.extend(f"{page}: {error}" for error in checker.errors)
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Validated {len(pages)} preview HTML pages, noindex and local links.")


if __name__ == "__main__":
    main()

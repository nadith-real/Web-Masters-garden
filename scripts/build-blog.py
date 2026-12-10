#!/usr/bin/env python3
"""
Build the static blog from content/blog/*.md into public/blog/.

Why this exists: the main app is a hash-routed SPA bundled into a single HTML
file, so it cannot serve /blog/<slug>. Meta ads point at those URLs, so they
need to be real, crawlable documents. This script emits them as plain HTML at
build time — no framework, no client-side JS, no extra dependencies.

Output
  public/blog/<slug>/index.html   9 posts, with meta + JSON-LD
  public/blog/index.html          journal index
  public/sitemap.xml              home + journal + 9 posts
  public/robots.txt               regenerated with the sitemap line
"""

from __future__ import annotations

import html
import json
import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "content" / "blog"
OUT = ROOT / "public" / "blog"
SITE = "https://webmasters.garden"
PHONE = "+94 70 100 9029"
PHONE_HREF = "tel:+94701009029"
WA = "https://wa.me/94701009029"
EMAIL = "hello@webmasters.garden"
PROMO_ENDS = "31 December 2026"
BUILT = date.today().isoformat()

# ---------------------------------------------------------------- frontmatter


def parse_front(text: str) -> tuple[dict, str]:
    m = re.match(r"^---\n(.*?)\n---\n(?:\n)?", text, re.S)
    if not m:
        return {}, text
    data, body = {}, text[m.end():]
    key = None
    for raw in m.group(1).splitlines():
        if re.match(r"^\s+-\s", raw) and key:            # list item
            data[key].append(raw.split("-", 1)[1].strip().strip('"'))
        elif ":" in raw:
            key, val = raw.split(":", 1)
            key, val = key.strip(), val.strip()
            data[key] = val.strip('"') if val else []
    return data, body


# ---------------------------------------------------------------- inline md


def inline(s: str) -> str:
    s = html.escape(s, quote=False)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*([^*\n]+)\*(?![\w*])", r"<em>\1</em>", s)
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', s)
    return s


# ---------------------------------------------------------------- block md


def render(body: str) -> str:
    lines = body.split("\n")
    out: list[str] = []
    i = 0
    while i < len(lines):
        line = lines[i].rstrip()

        if not line.strip():
            i += 1
            continue

        if re.fullmatch(r"-{3,}", line.strip()):
            out.append("<hr />")
            i += 1
            continue

        m = re.match(r"^(#{1,4})\s+(.*)$", line)
        if m:
            lvl = len(m.group(1))
            txt = inline(m.group(2))
            out.append(f"<h{lvl}>{txt}</h{lvl}>")
            i += 1
            continue

        if re.match(r"^\d+\.\s", line):
            items = []
            while i < len(lines) and re.match(r"^\d+\.\s", lines[i]):
                items.append(inline(re.sub(r"^\d+\.\s+", "", lines[i].rstrip())))
                i += 1
            out.append("<ol>" + "".join(f"<li>{x}</li>" for x in items) + "</ol>")
            continue

        if re.match(r"^[-*]\s", line):
            items = []
            while i < len(lines) and re.match(r"^[-*]\s", lines[i]):
                items.append(inline(re.sub(r"^[-*]\s+", "", lines[i].rstrip())))
                i += 1
            out.append("<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>")
            continue

        para = []
        while i < len(lines) and lines[i].strip() and not re.match(r"^(#{1,4}\s|[-*]\s|\d+\.\s|-{3,}$)", lines[i].strip()):
            para.append(lines[i].strip())
            i += 1
        text = " ".join(para)
        cls = ' class="note"' if text.startswith("*") and text.endswith("*") else ""
        out.append(f"<p{cls}>{inline(text)}</p>")
    return "\n".join(out)


# ---------------------------------------------------------------- template

CSS = """
:root{--paper:#f5f0e4;--cream:#fbf8f0;--forest:#12271d;--forest2:#1b3a2b;--moss:#2f6b4a;
--sage:#a9c3a1;--mint:#d6e5cf;--marigold:#f2b441;--clay:#d9714b;--ink:#1d2a22}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--paper);color:var(--ink);
font:400 17px/1.72 Inter,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;
-webkit-font-smoothing:antialiased}
a{color:var(--moss);text-decoration-thickness:1px;text-underline-offset:3px}
.wrap{max-width:44rem;margin:0 auto;padding:0 24px}
header.site{border-bottom:1px solid rgba(18,39,29,.1);background:rgba(245,240,228,.9);
backdrop-filter:blur(8px);position:sticky;top:0;z-index:10}
header.site .wrap{display:flex;align-items:center;justify-content:space-between;gap:16px;
max-width:64rem;padding:14px 24px}
.brand{display:flex;align-items:center;gap:10px;text-decoration:none;color:var(--forest);
font-weight:600;letter-spacing:-.02em}
.brand svg{width:26px;height:26px;flex:none}
.brand span i{font-style:normal;color:var(--clay)}
nav a{margin-left:18px;font-size:14px;color:rgba(18,39,29,.72);text-decoration:none}
nav a:hover{color:var(--forest)}
main{padding:56px 0 24px}
.eyebrow{font-size:11px;font-weight:600;letter-spacing:.2em;text-transform:uppercase;
color:var(--clay);margin:0 0 14px}
h1{font-family:Fraunces,Georgia,serif;font-weight:500;font-size:clamp(2.1rem,5.2vw,3.4rem);
line-height:1.02;letter-spacing:-.02em;color:var(--forest);margin:0 0 18px}
h2{font-family:Fraunces,Georgia,serif;font-weight:500;font-size:clamp(1.5rem,3.4vw,2.1rem);
line-height:1.15;color:var(--forest);margin:44px 0 14px}
h3{font-family:Fraunces,Georgia,serif;font-weight:600;font-size:1.22rem;color:var(--forest);
margin:30px 0 10px}
p{margin:0 0 18px}
ul,ol{margin:0 0 20px;padding-left:22px}
li{margin:0 0 9px}
hr{border:0;border-top:1px solid rgba(18,39,29,.12);margin:38px 0}
strong{color:var(--forest);font-weight:600}
code{font-size:.92em;background:var(--cream);padding:1px 5px;border-radius:5px}
.lede{font-size:1.16rem;color:rgba(29,42,34,.78)}
.post-meta{display:flex;flex-wrap:wrap;gap:8px 16px;font-size:13px;color:rgba(18,39,29,.55);
margin:0 0 30px;padding-bottom:26px;border-bottom:1px solid rgba(18,39,29,.1)}
.tag{background:var(--mint);color:var(--forest);border-radius:999px;padding:3px 11px;font-size:11px;
letter-spacing:.08em;text-transform:uppercase;font-weight:600}
figure.hero{margin:0 0 34px}
figure.hero img{width:100%;height:auto;border-radius:20px;display:block;
box-shadow:0 24px 48px -30px rgba(18,39,29,.6)}
p.note{font-size:14px;color:rgba(29,42,34,.6);font-style:italic}
.cta{margin:52px 0 8px;border-radius:24px;background:var(--forest);color:var(--paper);
padding:32px;position:relative;overflow:hidden}
.cta:before{content:"";position:absolute;right:-60px;top:-60px;width:220px;height:220px;
border-radius:50%;background:rgba(47,107,74,.5);filter:blur(50px)}
.cta h2{color:var(--paper);margin:0 0 10px;font-size:1.6rem;position:relative}
.cta p{position:relative;color:rgba(245,240,228,.78);font-size:.97rem;margin:0 0 20px}
.cta .btns{display:flex;flex-wrap:wrap;gap:10px;position:relative}
.btn{display:inline-flex;align-items:center;gap:8px;border-radius:999px;padding:12px 22px;
font-weight:600;font-size:15px;text-decoration:none;transition:.2s}
.btn.primary{background:var(--marigold);color:var(--forest)}
.btn.primary:hover{background:var(--paper)}
.btn.ghost{color:var(--paper);box-shadow:inset 0 0 0 1px rgba(245,240,228,.35)}
.btn.ghost:hover{background:rgba(245,240,228,.1)}
footer.site{margin-top:56px;background:var(--forest);color:rgba(245,240,228,.7);
padding:40px 0;font-size:14px}
footer.site .wrap{max-width:64rem;display:flex;flex-wrap:wrap;gap:18px;
align-items:center;justify-content:space-between}
footer.site a{color:var(--paper);text-decoration:none}
footer.site a:hover{color:var(--marigold)}
.posts{list-style:none;padding:0;margin:34px 0 0}
.posts li{border-top:1px solid rgba(18,39,29,.12);padding:24px 0}
.posts a{text-decoration:none;color:var(--forest)}
.posts h2{font-size:1.35rem;margin:0 0 6px;line-height:1.2}
.posts p{margin:0;color:rgba(29,42,34,.62);font-size:15px}
.posts .k{font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:var(--clay);
font-weight:600;margin-bottom:8px;display:block}
@media (max-width:600px){nav a:first-child{display:none}.cta{padding:26px}}
"""

LOGO = ('<svg viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="8" fill="#12271d"/>'
        '<path d="M16 26.5c0-5.2-.2-9.3 0-16" stroke="#f2b441" stroke-width="1.2" fill="none" opacity=".55" stroke-linecap="round"/>'
        '<path d="M16 5.5c5.4 4.6 6.3 14.2.1 19.5-6.2-5.3-5.4-14.9-.1-19.5Z" fill="#f2b441"/></svg>')


def page(title: str, desc: str, canonical: str, og: str, body: str, ld: str = "") -> str:
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Webmasters Garden">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{og}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#f5f0e4">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,300..700;1,9..144,300..700&family=Inter:wght@300;400;500;600&display=swap" rel="stylesheet">
<style>{CSS}</style>
{ld}
</head>
<body>
<header class="site"><div class="wrap">
  <a class="brand" href="/">{LOGO}<span>webmasters<i>.garden</i></span></a>
  <nav><a href="/blog/">Journal</a><a href="/#contact">Get a quote</a></nav>
</div></header>
<main class="wrap">
{body}
</main>
<footer class="site"><div class="wrap">
  <p style="margin:0">Webmasters Garden · Sri Lanka · <a href="mailto:{EMAIL}">{EMAIL}</a> · <a href="{PHONE_HREF}">{PHONE}</a></p>
  <p style="margin:0"><a href="/blog/">Journal</a> · <a href="/">Studio</a></p>
</div></footer>
</body>
</html>
"""


def cta_block() -> str:
    return f"""<aside class="cta">
  <h2>Free project quote — 60% off until {PROMO_ENDS}</h2>
  <p>Tell us what you're building. We'll come back with a scope, a fixed price with the discount
  itemised, and a timeline. No obligation, and we'll tell you if you don't need us yet.</p>
  <div class="btns">
    <a class="btn primary" href="{WA}?text=Hi%20Webmasters%20Garden%2C%20I%20read%20your%20journal%20and%20I%27d%20like%20a%20quote.">WhatsApp us</a>
    <a class="btn ghost" href="{PHONE_HREF}">{PHONE}</a>
    <a class="btn ghost" href="mailto:{EMAIL}?subject=Project%20quote">Email a brief</a>
  </div>
</aside>"""


def main() -> None:
    posts = []
    for md in sorted(SRC.glob("0[1-9]-*.md")):
        fm, body = parse_front(md.read_text())
        slug = fm["slug"].strip("/").split("/")[-1]
        content_html = render(body)

        # pull the H1 out of the body so it does not appear twice
        m = re.match(r"\s*<h1>(.*?)</h1>\s*", content_html)
        h1 = m.group(1) if m else fm.get("title", slug)
        if m:
            content_html = content_html[m.end():]

        schema_file = SRC / "schema" / f"{slug}.json"
        faq = json.loads(schema_file.read_text()) if schema_file.exists() else None

        graph = {
            "@context": "https://schema.org",
            "@graph": [
                {
                    "@type": "BlogPosting",
                    "headline": fm.get("seo_title", h1),
                    "description": fm.get("meta_description", ""),
                    "image": fm.get("og_image", ""),
                    "datePublished": fm.get("published", BUILT),
                    "dateModified": fm.get("updated", BUILT),
                    "author": {"@type": "Organization", "name": "Webmasters Garden"},
                    "publisher": {"@type": "Organization", "name": "Webmasters Garden"},
                    "mainEntityOfPage": fm["canonical"],
                }
            ],
        }
        if faq:
            graph["@graph"].append(faq)

        body_html = f"""<article>
<p class="eyebrow">{html.escape(fm.get("category", "Journal"))}</p>
<h1>{h1}</h1>
<div class="post-meta">
  <span class="tag">{html.escape(fm.get("category", ""))}</span>
  <span>{fm.get("read_time", "6 min read")}</span>
  <span>Updated {fm.get("updated", BUILT)}</span>
</div>
<figure class="hero"><img src="/ads/{fm.get("ad_source", "").replace(".png", ".jpg")}" alt="{html.escape(fm.get("ad_headline", ""))}" width="1200" height="1200" loading="eager"></figure>
{content_html}
{cta_block()}
<p class="note" style="margin-top:26px"><a href="/blog/">← All journal entries</a></p>
</article>"""

        out_dir = OUT / slug
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "index.html").write_text(
            page(
                f'{fm.get("seo_title", h1)} · Webmasters Garden',
                fm.get("meta_description", ""),
                fm["canonical"],
                fm.get("og_image", "").replace(".png", ".jpg"),
                body_html,
                f'<script type="application/ld+json">{json.dumps(graph, ensure_ascii=False)}</script>',
            )
        )
        posts.append((slug, fm, h1))

    # ---------------- journal index
    items = "".join(
        f"""<li><a href="/blog/{slug}/"><span class="k">{html.escape(fm.get("category", ""))}
        · {fm.get("read_time", "6 min")}</span><h2>{fm.get("seo_title", h1)}</h2>
        <p>{html.escape(fm.get("meta_description", ""))}</p></a></li>"""
        for slug, fm, h1 in posts
    )
    index_body = f"""<article>
<p class="eyebrow">The journal</p>
<h1>Stories from the garden</h1>
<p class="lede">What actually goes wrong with a business website — and what to do about it, in plain
language. Written for the people who run the hotels, restaurants, pubs and small companies we build
for, not for other agencies.</p>
<p class="note">Every story here describes a scenario assembled from patterns we see, not a named
client case study. When we publish a real one, it will carry the client's name and their own numbers.</p>
<ul class="posts">{items}</ul>
{cta_block()}
</article>"""
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "index.html").write_text(
        page(
            "Journal · Webmasters Garden",
            "Practical stories about hotel booking paths, restaurant visibility, and websites that "
            "convert — from Webmasters Garden.",
            f"{SITE}/blog/",
            f"{SITE}/ads/post-08-webmasters-brand-offer.jpg",
            index_body,
        )
    )

    # ---------------- sitemap + robots
    urls = [("", "1.0"), ("blog/", "0.9")] + [(f"blog/{s}/", "0.8") for s, _, _ in posts]
    sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for path, prio in urls:
        sitemap += (
            f"  <url><loc>{SITE}/{path}</loc><lastmod>{BUILT}</lastmod>"
            f"<changefreq>monthly</changefreq><priority>{prio}</priority></url>\n"
        )
    sitemap += "</urlset>\n"
    (ROOT / "public" / "sitemap.xml").write_text(sitemap)

    (ROOT / "public" / "robots.txt").write_text(
        "User-agent: *\nAllow: /\n\nSitemap: https://webmasters.garden/sitemap.xml\n"
    )

    print(f"built {len(posts)} posts + journal index + sitemap")


if __name__ == "__main__":
    main()

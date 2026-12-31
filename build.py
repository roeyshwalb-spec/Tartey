#!/usr/bin/env python3
"""Build the Tarti Mashma static site into dist/.

No dependencies. Each riddle is one JSON file in content/riddles/ with:
slug, title, riddle, answer, explanation, hints[], category, difficulty, date.
Run: python3 build.py
"""
import html
import json
import shutil
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"
# Public address of the site. Change this one line when a custom domain is added;
# canonical URLs, Open Graph, sitemap and WhatsApp share links follow it.
SITE_URL = "https://tartey.roeyshwalb.workers.dev"
SITE_NAME = "תרתי משמע"
TAGLINE = "חידות בעברית שבהן לכל מילה יש שתי משמעויות"


def esc(s):
    return html.escape(str(s), quote=True)


def load_riddles():
    riddles = []
    for path in sorted((ROOT / "content" / "riddles").glob("*.json")):
        r = json.loads(path.read_text(encoding="utf-8"))
        for field in ("slug", "title", "riddle", "answer", "category", "difficulty", "date"):
            if not r.get(field):
                raise SystemExit(f"{path.name}: missing field {field}")
        r.setdefault("hints", [])
        r.setdefault("explanation", "")
        riddles.append(r)
    riddles.sort(key=lambda r: r["date"], reverse=True)
    slugs = [r["slug"] for r in riddles]
    if len(slugs) != len(set(slugs)):
        raise SystemExit("duplicate riddle slug")
    return riddles


def page(title, description, path, body):
    url = SITE_URL + path
    return f"""<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{esc(url)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{esc(SITE_NAME)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{esc(url)}">
<meta property="og:locale" content="he_IL">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Assistant:wght@700;800&family=Heebo:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css">
</head>
<body>
<header class="top"><div class="wrap">
<a class="brand" href="/">🎈 {esc(SITE_NAME)}</a>
<p class="tagline">{esc(TAGLINE)}</p>
<nav class="main">
<a href="/">כל החידות</a>
<a href="/categories/">קטגוריות</a>
<a href="/about/">אודות</a>
</nav>
</div></header>
<main class="wrap">
{body}
</main>
<footer>{esc(SITE_NAME)} · חידות תרתי משמע בעברית</footer>
<script src="/assets/app.js"></script>
</body>
</html>
"""


def card(r):
    text = esc(r["title"] + " " + r["riddle"] + " " + r["category"])
    return f"""<article class="card" data-card data-category="{esc(r['category'])}" data-difficulty="{esc(r['difficulty'])}" data-text="{text}">
<div><span class="badge">{esc(r['category'])}</span><span class="badge diff">{esc(r['difficulty'])}</span></div>
<h3><a href="/hidot/{esc(r['slug'])}/">{esc(r['title'])}</a></h3>
<p class="riddle-text">{esc(r['riddle'])}</p>
<a class="btn ghost" href="/hidot/{esc(r['slug'])}/">לרמזים ולתשובה</a>
</article>"""


def write(path, content):
    target = DIST / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")


def main():
    riddles = load_riddles()
    categories = sorted({r["category"] for r in riddles})
    difficulties = ["קל", "בינוני", "קשה"]
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()
    shutil.copytree(ROOT / "assets", DIST / "assets")

    # Home: daily riddle, random, search/filter, grid.
    cat_options = "".join(f'<option value="{esc(c)}">{esc(c)}</option>' for c in categories)
    diff_options = "".join(f'<option value="{d}">{d}</option>' for d in difficulties)
    home_body = f"""<section class="card daily" id="daily-riddle"><p class="muted">טוען את החידה היומית…</p></section>
<div class="actions"><button id="random-riddle" type="button">🎲 חידה אקראית</button></div>
<h2>כל החידות</h2>
<div class="controls">
<input id="search" type="search" placeholder="חיפוש חידה…" aria-label="חיפוש חידה">
<select id="filter-category" aria-label="סינון לפי קטגוריה"><option value="">כל הקטגוריות</option>{cat_options}</select>
<select id="filter-difficulty" aria-label="סינון לפי רמת קושי"><option value="">כל הרמות</option>{diff_options}</select>
</div>
<div class="grid">{''.join(card(r) for r in riddles)}</div>
<p id="no-results" class="muted" style="display:none">לא נמצאו חידות שמתאימות לחיפוש.</p>"""
    write("index.html", page(f"{SITE_NAME} — חידות בעברית", TAGLINE + ". חידה יומית, רמזים ותשובות מוסתרות.", "/", home_body))

    # One page per riddle.
    for r in riddles:
        hints = "".join(
            f'<div class="actions"><button type="button" data-reveal="hint-{i}">רמז {i + 1}</button></div>'
            f'<div class="hint" id="hint-{i}">💡 {esc(h)}</div>'
            for i, h in enumerate(r["hints"])
        )
        share_text = urllib.parse.quote(f"חידת תרתי משמע: {r['riddle']}\n{SITE_URL}/hidot/{r['slug']}/")
        body = f"""<article class="card">
<div><span class="badge">{esc(r['category'])}</span><span class="badge diff">{esc(r['difficulty'])}</span></div>
<h1>{esc(r['title'])}</h1>
<p class="riddle-text">{esc(r['riddle'])}</p>
{hints}
<div class="actions"><button type="button" data-reveal="answer">הצג תשובה</button></div>
<div class="answer" id="answer"><strong>התשובה: {esc(r['answer'])}</strong>
<p>{esc(r['explanation'])}</p></div>
<div class="actions">
<a class="btn whatsapp" href="https://wa.me/?text={share_text}" target="_blank" rel="noopener">שיתוף בוואטסאפ</a>
<a class="btn ghost" href="/">לעוד חידות</a>
</div>
</article>"""
        desc = f"חידת תרתי משמע: {r['riddle']} רמזים ותשובה מוסתרת."
        write(f"hidot/{r['slug']}/index.html", page(f"{r['title']} — {SITE_NAME}", desc, f"/hidot/{r['slug']}/", body))

    # Categories index + one page per category.
    cat_links = "".join(
        f'<article class="card"><h3><a href="/categories/{urllib.parse.quote(c)}/">{esc(c)}</a></h3>'
        f'<p class="muted">{sum(1 for r in riddles if r["category"] == c)} חידות</p></article>'
        for c in categories
    )
    write("categories/index.html", page(f"קטגוריות — {SITE_NAME}", "חידות תרתי משמע לפי קטגוריה.", "/categories/",
                                         f"<h1>קטגוריות</h1><div class=\"grid\">{cat_links}</div>"))
    for c in categories:
        items = "".join(card(r) for r in riddles if r["category"] == c)
        write(f"categories/{c}/index.html",
              page(f"חידות {c} — {SITE_NAME}", f"חידות תרתי משמע בקטגוריית {c}.",
                   f"/categories/{urllib.parse.quote(c)}/",
                   f"<h1>חידות: {esc(c)}</h1><div class=\"grid\">{items}</div>"))

    # About.
    about = """<article class="card"><h1>אודות</h1>
<p>״תרתי משמע״ הוא אתר חידות בעברית שבהן התשובה מסתתרת במשמעות השנייה של מילה מוכרת.
בכל חידה אפשר לקבל רמזים בהדרגה, ורק כשמוכנים — לחשוף את התשובה.</p>
<p>החידות הראשונות באתר הן דוגמאות להתחלה, והאוסף יגדל בהדרגה.</p></article>"""
    write("about/index.html", page(f"אודות — {SITE_NAME}", "על אתר חידות תרתי משמע.", "/about/", about))

    # Data for daily/random, sitemap, robots (indexing allowed).
    write("data.json", json.dumps(
        [{"slug": r["slug"], "title": r["title"], "riddle": r["riddle"]} for r in riddles],
        ensure_ascii=False))
    urls = ["/", "/categories/", "/about/"] + [f"/hidot/{r['slug']}/" for r in riddles] + \
           [f"/categories/{urllib.parse.quote(c)}/" for c in categories]
    sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
              "".join(f"<url><loc>{SITE_URL}{u}</loc></url>\n" for u in urls) + "</urlset>\n"
    write("sitemap.xml", sitemap)
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n")
    print(f"built {len(riddles)} riddles, {len(categories)} categories -> {DIST}")


if __name__ == "__main__":
    main()

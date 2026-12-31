#!/usr/bin/env python3
"""Build the Tarti Mashma static site into dist/.

No dependencies. Each riddle is one JSON file in content/riddles/ with:
slug, title, riddle, answer, explanation, hints[], category, difficulty, date.
Run: python3 build.py
"""
import base64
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
TAGLINE = "משחק חידות תרתי משמע בציורים — איזה ביטוי מסתתר בציור?"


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


def load_picture_riddles():
    path = ROOT / "content" / "picture-riddles.json"
    riddles = json.loads(path.read_text(encoding="utf-8"))
    for r in riddles:
        for field in ("slug", "image", "phrase", "difficulty", "hints", "explanation"):
            if not r.get(field):
                raise SystemExit(f"picture riddle {r.get('slug')}: missing {field}")
        if not (ROOT / (r["image"].lstrip("/") + ".b64")).exists():
            raise SystemExit(f"picture riddle {r['slug']}: missing image {r['image']}")
    slugs = [r["slug"] for r in riddles]
    if len(slugs) != len(set(slugs)):
        raise SystemExit("duplicate picture riddle slug")
    return riddles


def game_body(picture_riddles, start_slug=None):
    data = json.dumps(picture_riddles, ensure_ascii=False).replace("</", "<\\/")
    start = f' data-start="{esc(start_slug)}"' if start_slug else ""
    return (f'<section id="game"{start}></section>'
            f'<script type="application/json" id="game-data">{data}</script>'
            '<p class="muted" style="text-align:center">בחרו רמת קושי, הסתכלו בציור, '
            'והשלימו את הביטוי בתיבות האותיות. תשובה נכונה מזכה בנקודות לפי הרמה: '
            'קל 10, בינוני 20, קשה 30. רמז מוריד מהזכייה בחידה.</p>')



def page(title, description, path, body, extra_scripts=""):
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
<a href="/">🎨 משחק הציורים</a>
<a href="/text/">חידות טקסט</a>
<a href="/categories/">קטגוריות</a>
<a href="/about/">אודות</a>
</nav>
</div></header>
<main class="wrap">
{body}
</main>
<footer>{esc(SITE_NAME)} · חידות תרתי משמע בעברית</footer>
<script src="/assets/app.js"></script>
{extra_scripts}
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
    picture_riddles = load_picture_riddles()
    categories = sorted({r["category"] for r in riddles})
    difficulties = ["קל", "בינוני", "קשה"]
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()
    shutil.copytree(ROOT / "assets", DIST / "assets")
    # Images are stored as base64 text (GitHub push is text-only); decode to real files.
    for b64 in (DIST / "assets" / "img").glob("*.b64"):
        target = b64.with_suffix("")
        target.write_bytes(base64.b64decode(b64.read_text(encoding="utf-8")))
        b64.unlink()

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
    write("index.html", page(f"{SITE_NAME} — משחק חידות בציורים", TAGLINE + " בחרו רמת קושי, צברו נקודות ופתרו ביטויים מתוך ציורים.", "/", game_body(picture_riddles, "hasurim-al-hagderot"), '<script src="/assets/game.js"></script>'))
    write("text/index.html", page(f"חידות טקסט — {SITE_NAME}", "חידות תרתי משמע בטקסט: חידה יומית, רמזים ותשובות מוסתרות.", "/text/", "<h1>חידות טקסט</h1>" + home_body))
    # One game page per picture riddle (shareable, starts on that riddle).
    for r in picture_riddles:
        write(f"tziyur/{r['slug']}/index.html", page(
            f"חידת ציור ({r['difficulty']}) — {SITE_NAME}",
            "איזה ביטוי עברי מסתתר בציור? חידת תרתי משמע בציור, עם רמזים ונקודות לפי רמת קושי.",
            f"/tziyur/{r['slug']}/", game_body(picture_riddles, r["slug"]),
            '<script src="/assets/game.js"></script>'))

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
<a class="btn ghost" href="/text/">לעוד חידות טקסט</a>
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
<p>״תרתי משמע״ הוא משחק חידות היגיון בציורים: בכל חידה ציור שמרמז על ביטוי עברי מוכר
במשחק מילים, ותיבות אותיות להשלמת הביטוי. בוחרים רמת קושי, צוברים נקודות על תשובה נכונה
(קל 10, בינוני 20, קשה 30), ורמז מוריד מהזכייה בחידה.</p>
<p>לצד המשחק יש גם מדור <a href="/text/">חידות טקסט</a> עם רמזים ותשובות מוסתרות.
האוסף יגדל בהדרגה.</p></article>"""
    write("about/index.html", page(f"אודות — {SITE_NAME}", "על אתר חידות תרתי משמע.", "/about/", about))

    # Data for daily/random, sitemap, robots (indexing allowed).
    write("data.json", json.dumps(
        [{"slug": r["slug"], "title": r["title"], "riddle": r["riddle"]} for r in riddles],
        ensure_ascii=False))
    urls = ["/", "/text/", "/categories/", "/about/"] + [f"/tziyur/{r['slug']}/" for r in picture_riddles] + [f"/hidot/{r['slug']}/" for r in riddles] + \
           [f"/categories/{urllib.parse.quote(c)}/" for c in categories]
    sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
              "".join(f"<url><loc>{SITE_URL}{u}</loc></url>\n" for u in urls) + "</urlset>\n"
    write("sitemap.xml", sitemap)
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n")
    print(f"built game with {len(picture_riddles)} picture riddles, {len(riddles)} text riddles, {len(categories)} categories -> {DIST}")


if __name__ == "__main__":
    main()

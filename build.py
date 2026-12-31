#!/usr/bin/env python3
"""Build the Tarti Mashma picture-riddle game into dist/.

No dependencies. Riddles live in content/picture-riddles.json; each entry:
slug, phrase, difficulty (קל/בינוני/קשה), hints[], explanation, image.
Images are stored as base64 text next to the site path (e.g.
assets/img/<name>.jpg.b64) because GitHub pushes here are text-only;
the build decodes only the images the riddles actually reference.
Run: python3 build.py
"""
import base64
import html
import json
import shutil
from pathlib import Path


ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"
# Public address of the site. Change this one line when a custom domain is added;
# canonical URLs, Open Graph, sitemap and WhatsApp share links follow it.
SITE_URL = "https://tartey.roeyshwalb.workers.dev"
SITE_NAME = "תרתי משמע"
TAGLINE = "חידות תרתי משמע בציורים — איזה ביטוי מסתתר בציור?"


def esc(s):
    return html.escape(str(s), quote=True)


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
    if not riddles:
        raise SystemExit("no picture riddles")
    return riddles


def game_body(picture_riddles, start_slug=None):
    data = json.dumps(picture_riddles, ensure_ascii=False).replace("</", "<\\/")
    start = f' data-start="{esc(start_slug)}"' if start_slug else ""
    first = next((r for r in picture_riddles if r["slug"] == start_slug), picture_riddles[0])
    # Static fallback inside #game: the riddle picture is visible immediately,
    # even before/without JavaScript; game.js replaces it with the full game.
    fallback = (f'<article class="card game-card"><div class="scene">'
                f'<img src="{esc(first["image"])}" alt="ציור חידה"></div>'
                f'<p class="game-question">איזה ביטוי מסתתר בציור?</p></article>')
    return (f'<section id="game"{start}>{fallback}</section>'
            f'<script type="application/json" id="game-data">{data}</script>'
            '<p class="muted" style="text-align:center">הסתכלו בציור והשלימו את הביטוי '
            'בתיבות האותיות. תשובה נכונה מזכה בנקודות לפי רמת הקושי: '
            'קל 10, בינוני 20, קשה 30. רמז מוריד מהזכייה בחידה.</p>')


def page(title, description, path, body, extra_scripts="", og_image=None):
    url = SITE_URL + path
    og = f'\n<meta property="og:image" content="{esc(SITE_URL + og_image)}">' if og_image else ""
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
<meta property="og:url" content="{esc(url)}">{og}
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
<a href="/">🎨 המשחק</a>
<a href="/about/">אודות</a>
</nav>
</div></header>
<main class="wrap">
{body}
</main>
<footer>{esc(SITE_NAME)} · חידות תרתי משמע בציורים</footer>
{extra_scripts}
</body>
</html>
"""


def write(path, content):
    target = DIST / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")


def main():
    picture_riddles = load_picture_riddles()
    if DIST.exists():
        shutil.rmtree(DIST)
    (DIST / "assets" / "img").mkdir(parents=True)
    # Copy only what the site uses, so removed content never reaches dist/.
    for name in ("style.css", "game.js"):
        shutil.copyfile(ROOT / "assets" / name, DIST / "assets" / name)
    for r in picture_riddles:
        rel = r["image"].lstrip("/")
        b64 = (ROOT / (rel + ".b64")).read_text(encoding="utf-8")
        target = DIST / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(base64.b64decode(b64))

    first = picture_riddles[0]
    write("index.html", page(
        f"{SITE_NAME} — משחק חידות בציורים",
        TAGLINE + " השלימו את הביטוי בתיבות האותיות וצברו נקודות.",
        "/", game_body(picture_riddles, first["slug"]),
        '<script src="/assets/game.js"></script>', og_image=first["image"]))

    # One shareable game page per riddle, starting on that riddle.
    for r in picture_riddles:
        write(f"tziyur/{r['slug']}/index.html", page(
            f"חידת ציור ({r['difficulty']}) — {SITE_NAME}",
            "איזה ביטוי עברי מסתתר בציור? חידת תרתי משמע בציור, עם רמזים ונקודות לפי רמת קושי.",
            f"/tziyur/{r['slug']}/", game_body(picture_riddles, r["slug"]),
            '<script src="/assets/game.js"></script>', og_image=r["image"]))

    about = """<article class="card"><h1>אודות</h1>
<p>״תרתי משמע״ הוא משחק חידות היגיון בציורים: בכל חידה ציור שמרמז על ביטוי עברי מוכר
במשחק מילים — שני מובנים שמובילים לאותו ביטוי. מתחת לציור תיבות אותיות להשלמת הביטוי,
רמזים, ונקודות על תשובה נכונה לפי רמת הקושי (קל 10, בינוני 20, קשה 30).
רמז מוריד מהזכייה בחידה.</p>
<p>האוסף יגדל בהדרגה.</p></article>"""
    write("about/index.html", page(f"אודות — {SITE_NAME}", "על אתר חידות תרתי משמע בציורים.", "/about/", about))

    urls = ["/", "/about/"] + [f"/tziyur/{r['slug']}/" for r in picture_riddles]
    sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
              "".join(f"<url><loc>{SITE_URL}{u}</loc></url>\n" for u in urls) + "</urlset>\n"
    write("sitemap.xml", sitemap)
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n")
    print(f"built game with {len(picture_riddles)} picture riddle(s) -> {DIST}")


if __name__ == "__main__":
    main()

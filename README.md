# תרתי משמע — משחק חידות בציורים

משחק חידות היגיון בציורים בעברית (RTL, מובייל קודם), בלי שרת ובלי תלויות.
בכל חידה ציור SVG שמרמז על ביטוי עברי, ותיבות אותיות להשלמת הביטוי.
בוחרים רמת קושי וצוברים נקודות: קל 10, בינוני 20, קשה 30; רמז מוריד מהזכייה.
הניקוד והרצף נשמרים בדפדפן. לצד המשחק מדור חידות טקסט (`/text/`).
האתר נבנה ל־`dist/` ומוגש מ־Cloudflare Workers.

## איך מוסיפים חידת ציור

מוסיפים רשומה ל־`content/picture-riddles.json` (slug, scene, phrase,
difficulty, hints, explanation) וציור SVG חדש ב־`scenes.py` תחת אותו שם scene.
לכל חידה נוצר גם עמוד שיתוף: `/tziyur/<slug>/`.

## איך מוסיפים חידת טקסט

יוצרים קובץ חדש ב־`content/riddles/`, למשל `09-new.json`:

```json
{"slug": "my-riddle", "title": "כותרת", "riddle": "נוסח החידה?",
 "answer": "התשובה", "explanation": "למה זו התשובה",
 "hints": ["רמז ראשון", "רמז שני"], "category": "מילים",
 "difficulty": "קל", "date": "2027-01-01"}
```

ה־`slug` קובע את הכתובת: `/hidot/my-riddle/`. החידות הקיימות הן דוגמאות
מקוריות להתחלה — אפשר לערוך או להחליף אותן.

## בנייה מקומית

```bash
python3 build.py
python3 -m http.server -d dist 8000   # http://localhost:8000
```

## פרסום (Cloudflare Workers)

1. מחברים את הריפו ב־Cloudflare: Workers & Pages ← Create ← Import a repository.
2. Build command: `python3 build.py`
3. Deploy command: `npx wrangler deploy`
4. הכתובת תהיה `https://tartey.roeyshwalb.workers.dev/`
   (אם השם/הכתובת שונים, מעדכנים את `SITE_URL` בראש `build.py`).

## צעדים הבאים

- דומיין משלך (למשל `tarti-mashma.co.il`) + עדכון `SITE_URL` ב־`build.py`.
- רישום ב־Google Search Console והגשת `sitemap.xml`.
- מילוי 20–30 חידות לפני הפצה, וקצב קבוע של חידה יומית/שבועית.

<!-- game v1: 12 picture riddles -->

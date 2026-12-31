# תרתי משמע — משחק חידות בציורים

משחק חידות היגיון בציורים בעברית (RTL, מובייל קודם), בלי שרת ובלי תלויות.
בכל חידה ציור שמרמז על ביטוי עברי במשחק מילים — שני מובנים שמובילים
לאותו ביטוי — ומתחתיו תיבות אותיות להשלמת הביטוי.
נקודות לפי רמת קושי: קל 10, בינוני 20, קשה 30; רמז מוריד מהזכייה.
הניקוד והרצף נשמרים בדפדפן. האתר נבנה ל־`dist/` ומוגש מ־Cloudflare Workers
בכתובת https://tartey.roeyshwalb.workers.dev/

כרגע באתר חידה אחת: ״הסורים על הגדרות״, עם התמונה המקורית.
כשיתווספו חידות, בחירת רמת הקושי תופיע אוטומטית.

## איך מוסיפים חידה

1. שומרים את התמונה כטקסט base64 ב־`assets/img/<slug>.jpg.b64`
   (הדחיפה לגיטהאב כאן היא טקסט בלבד; הבנייה מפענחת לקובץ תמונה אמיתי):

   ```bash
   base64 -w0 my-picture.jpg > assets/img/my-riddle.jpg.b64
   ```

2. מוסיפים רשומה ל־`content/picture-riddles.json`:

   ```json
   {
     "slug": "my-riddle",
     "phrase": "הביטוי המלא",
     "difficulty": "קל",
     "hints": ["רמז ראשון", "רמז שני"],
     "explanation": "שני המובנים שמובילים לביטוי",
     "image": "/assets/img/my-riddle.jpg"
   }
   ```

   `difficulty` היא אחת מ־`קל` / `בינוני` / `קשה`.
   החידה הראשונה ברשימה היא חידת הפתיחה בעמוד הבית.
   לכל חידה נוצר גם עמוד שיתוף: `/tziyur/<slug>/`.

3. בונים ובודקים מקומית, ואז דוחפים לגיטהאב.

## בנייה מקומית

```bash
python3 build.py
python3 -m http.server -d dist 8000   # http://localhost:8000
```

## פרסום (Cloudflare Workers)

הריפו מחובר ב־Cloudflare: Workers & Pages ← tartey.
Build command: `python3 build.py`, Deploy command: `npx wrangler deploy`.
אם בנייה לא הופעלה אוטומטית אחרי דחיפה: Deployments ← Retry build.

## צעדים הבאים

- הוספת חידות נוספות.
- דומיין משלך + עדכון `SITE_URL` בראש `build.py`.
- רישום ב־Google Search Console והגשת `sitemap.xml`.

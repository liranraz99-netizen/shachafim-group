# קבוצת שחפים – אתר תאגידי

אתר סטטי בעברית (RTL), מתארח ב־GitHub Pages.

## בנייה מחדש
כל העמודים נוצרים מהסקריפט `tools/build.py`:

```
python3 tools/build.py
```

## מעבר לדומיין קבוע
הכתובת הבסיסית (canonical, sitemap, robots) מוגדרת במשתנה `BASE`, או בשורת הפקודה:

```
SITE_BASE="https://shachafim.group/" python3 tools/build.py
```

אחר כך מוסיפים קובץ `CNAME` עם הדומיין ומגדירים אותו ב־Settings › Pages. אותו הדבר אם מחברים את sheco.co.il.

## מצב טרום השקה
כברירת מחדל האתר חסום לסריקה: meta robots noindex בכל העמודים ו־Disallow: / ב־robots.txt. כדי לפתוח לסריקה: `NOINDEX=0 python3 tools/build.py`.

#!/usr/bin/env python3
"""Generates the static site. To move to the final domain, change BASE and rerun."""
import os, sys, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from svg import LOGO, HERO, SECTION, CORRIDOR, icon

BASE = os.environ.get("SITE_BASE", "https://shachafim.group/")
# Pre-launch: keep search engines out. Set NOINDEX=0 to allow indexing.
NOINDEX = os.environ.get("NOINDEX", "1") != "0"
ROBOTS_META = '<meta name="robots" content="noindex, nofollow, noarchive">\n' if NOINDEX else ""
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TODAY = "2026-12-13"
EMAIL_CEO = "m.erez@sheco.co.il"
EMAIL_LIRAN = "L.RAZ@sheco.co.il"
PIC = '''<picture><source srcset="assets/shefa-chaim-logo.webp" type="image/webp"><img class="{cls}" src="assets/shefa-chaim-logo.png" width="600" height="231" alt="הלוגו של שפע חיים קיימות אנרגיה וסביבה בע״מ" loading="lazy" decoding="async"></picture>'''

NAV = [
    ("index.html", "בית"),
    ("project.html", "המיזם"),
    ("services.html", "תחומי פעילות"),
    ("method.html", "שיטת העבודה"),
    ("management.html", "ההנהלה"),
    ("developers.html", "יזמים ובעלי זכויות"),
    ("contact.html", "צור קשר"),
]

CSP = ("default-src 'self'; img-src 'self' data:; style-src 'self'; script-src 'self'; "
       "font-src 'self'; connect-src 'none'; object-src 'none'; base-uri 'self'; form-action 'self' mailto:")

def mail(addr):
    return f'<a href="mailto:{addr}" class="ltr">{addr}</a>'

def page(fname, title, desc, body, crumbs=True):
    canon = BASE + ("" if fname == "index.html" else fname)
    nav = "\n".join(
        f'<li><a href="{f}"{" aria-current=\"page\"" if f == fname else ""}>{t}</a></li>' for f, t in NAV)
    full_title = "קבוצת שחפים" if fname == "index.html" else f"{title} | קבוצת שחפים"
    html = f'''<!doctype html>
<html lang="he" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="referrer" content="strict-origin-when-cross-origin">
{ROBOTS_META}<title>{full_title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website">
<meta property="og:locale" content="he_IL">
<meta property="og:title" content="{full_title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canon}">
<meta name="theme-color" content="#0e2747">
<link rel="preload" href="assets/fonts/heebo-he.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/site.css">
<script src="assets/site.js" defer></script>
<link rel="icon" href="favicon.ico" sizes="48x48"><link rel="icon" href="favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="apple-touch-icon.png"><link rel="manifest" href="site.webmanifest"></head>
<body>
<a class="skip" href="#main">דילוג לתוכן הראשי</a>
<header class="site-header">
<div class="wrap header-in">
<a class="brand" href="index.html" aria-label="קבוצת שחפים, לעמוד הבית">{LOGO}<span><span class="brand-name">קבוצת שחפים</span><span class="brand-tag">שפע חיים • פיתוח ויזמות מתחדשת</span></span></a>
<button class="nav-toggle" type="button" aria-expanded="false" aria-controls="main-nav">תפריט</button>
<nav id="main-nav" class="main-nav" aria-label="ניווט ראשי"><ul>
{nav}
</ul></nav>
</div>
</header>
<main id="main" tabindex="-1">
{body}
</main>
<footer class="site-footer">
<div class="wrap">
<div class="foot-grid">
<div>
<div class="foot-brand">{LOGO}<b>קבוצת שחפים</b></div>
<p>ייזום, תכנון וביצוע של מגה־פרויקטים להטמנת קווי מתח עליון וליצירת חיים איכותיים במרחב העירוני.</p>
<div class="foot-entity">{PIC.format(cls="entity-logo")}<p>קבוצת שחפים פועלת במסגרת שפע חיים קיימות אנרגיה וסביבה בע״מ</p></div>
</div>
<div><h2>ניווט</h2><ul>{"".join(f'<li><a href="{f}">{t}</a></li>' for f, t in NAV[:4])}</ul></div>
<div><h2>עוד באתר</h2><ul>{"".join(f'<li><a href="{f}">{t}</a></li>' for f, t in NAV[4:])}</ul></div>
<div><h2>יצירת קשר</h2><ul>
<li>{mail(EMAIL_CEO)}</li>
<li>{mail(EMAIL_LIRAN)}</li>
<li>מגדלי TOU (תאומי רובינשטיין), יצחק שדה 4, קומה 17, תל אביב-יפו 6777520</li>
</ul></div>
</div>
<div class="legal">
<span>© 2026 קבוצת שחפים. כל הזכויות שמורות.</span>
<span><a href="accessibility.html">הצהרת נגישות</a> · <a href="privacy.html">מדיניות פרטיות</a></span>
</div>
</div>
</footer>
</body>
</html>
'''
    with open(os.path.join(OUT, fname), "w", encoding="utf-8") as f:
        f.write(html)

def phero(title, lead, eyebrow):
    return f'''<section class="page-hero on-dark"><div class="wrap">
<p class="crumbs"><a href="index.html">בית</a> / <span aria-current="page">{title}</span></p>
<span class="eyebrow">{eyebrow}</span>
<h1>{title}</h1>
<p>{lead}</p>
</div></section>'''

CTA = f'''<section><div class="wrap"><div class="cta on-dark">
<div><h2>רוצים לבדוק איך המיזם נוגע במתחם שלכם?</h2>
<p>ספרו לנו על הקרקע, על התוכנית ועל החסם. נחזור אליכם לשיחת היכרות.</p></div>
<a class="btn btn-gold" href="contact.html">לפנייה אלינו</a>
</div></div></section>'''

DOMAINS = [
    ("people", "פיתוח מרחב עירוני", "רחובות, שדרות ומרחב ציבורי שנבנים מחדש במקום שבו תשתית ישנה חסמה את העיר."),
    ("tower", "הטמנת תשתיות חשמל", "העברת קווי מתח עליון אל מתחת לקרקע, בתיאום עם גופי התשתית והרגולציה."),
    ("city", "התחדשות עירונית", "שחרור מתחמים שתקועים בגלל מגבלות בנייה, כדי שאפשר יהיה לתכנן ולבנות בהם."),
    ("leaf", "קיימות ואנרגיה נקייה", "תכנון שמביא בחשבון את הסביבה, את איכות החיים ואת מערכת האנרגיה של המחר."),
]

TRACKS = [
    ("map", "מיפוי", "קרקעות, מגבלות, תוכניות ופרויקטים לאורך הציר, מקצה לקצה."),
    ("handshake", "הסכמות", "עבודה מול הרשויות, גופי התשתית, הרכבת ומשרדי הממשלה."),
    ("scale", "כלכלה", "מודל שקוף לחלוקת עלויות ותועלות ולזיהוי מקורות המימון."),
    ("doc", "סטטוטוריקה", "התוואי, ההליכים התכנוניים לפי תמ״א 10 וההיתרים הנדרשים."),
    ("coins", "מימון", "מנגנון משולב של יזמים, רשויות, ממשלה וגוף פיננסי."),
    ("build", "ביצוע", "מכרז, פיקוח, עבודות ההטמנה ומיגון התוואי."),
]

ROAD = [
    ("שלב א", "בסיס להחלטה", "מיפוי מלא, בחינת חלופות, אומדן מעודכן ומסגרת לשיתוף פעולה בין הגופים."),
    ("שלב ב", "הסדרה ומימון", "הסכמות בין הרשויות והגופים, תכנון סטטוטורי ומנגנון מוסכם לחלוקת העלויות."),
    ("שלב ג", "מכרז וביצוע", "תכנון מפורט, התקשרויות, ביצוע בשלבים ובקרה ברמה המטרופולינית."),
]

DEV_STEPS = [
    ("מסירת פרטי המתחם", "גוש וחלקה, הזכויות הקיימות, התוכנית החלה, הסטטוס והחסמים שמעכבים את הקידום."),
    ("בדיקה מקצועית", "אנחנו בוחנים את הקשר בין המתחם לתוואי וממפים את ההשפעה התכנונית והכלכלית."),
    ("הצגת מתווה השתתפות", "מגדירים יחד את השירות, את מנגנון העלויות, את אבני הדרך ואת הבקרה."),
    ("התקשרות והצטרפות", "הסכם מוסכם, כללי דיווח ושיתוף מידע, ותנאים ברורים לכל התחייבות."),
    ("ליווי ועדכון שוטף", "כתובת אחת לתיאום, מעקב אחר ההחלטות ודיווח קבוע על ההתקדמות."),
]

def steps(items):
    return '<ol class="steps">' + "".join(
        f'<li><span class="badge" aria-hidden="true">{i}</span><div><h3><span class="sr-only">שלב {i}: </span>{t}</h3><p>{d}</p></div></li>'
        for i, (t, d) in enumerate(items, 1)) + '</ol>'

def tracks_html():
    return '<div class="tracks">' + "".join(
        f'<div class="card">{icon(ic)}<span class="num">מסלול {i:02d}</span><h3>{t}</h3><p>{d}</p></div>'
        for i, (ic, t, d) in enumerate(TRACKS, 1)) + '</div>'

def road_html():
    return '<div class="road">' + "".join(
        f'<div class="card"><span class="num">{s}</span><h3>{t}</h3><p>{d}</p></div>' for s, t, d in ROAD) + '</div>'

STATS = '''<div class="stats">
<div class="stat"><b>כ־10 ק״מ</b><span>אורך התוואי לאורך כביש 20, לפי הערכה ראשונית</span></div>
<div class="stat"><b>ריבוי מעגלים</b><span>כמה מעגלי מתח עליון שעוברים באותו מסדרון</span></div>
<div class="stat"><b>כ־1.5 מיליון מ״ר</b><span>שטח קרקע שמושפע ממסדרונות הבטיחות</span></div>
</div>
<p class="note">הנתונים ראשוניים וטעונים אימות בתכנון הנדסי מפורט. השטח המושפע אינו בהכרח זכויות בנייה זמינות.</p>'''

# ---------- pages ----------
home = f'''<section class="hero on-dark"><div class="wrap">
<div>
<span class="eyebrow">קבוצת שחפים · שפע חיים</span>
<h1>מורידים את קווי המתח אל מתחת לאדמה, ומחזירים לעיר את המרחב</h1>
<hr class="gold-rule">
<p class="lead">אנחנו יוזמים, מתכננים ומובילים לביצוע מגה־פרויקטים להטמנת קווי מתח עליון, כדי לפתוח את הדרך לפיתוח, להתחדשות עירונית ולחיים טובים יותר בלב הערים.</p>
<div class="btns"><a class="btn btn-gold" href="project.html">על מיזם איילון דרום</a><a class="btn btn-ghost" href="contact.html">יצירת קשר</a></div>
</div>
<div>{HERO}</div>
</div></section>

<section><div class="wrap">
<div class="sec-head"><span class="eyebrow">תחומי הפעילות</span><h2>ארבעה תחומים, מטרה אחת</h2><p>תשתית אחת שעוברת במקום הלא נכון יכולה לעצור שכונה שלמה. אנחנו עובדים על כל השכבות שצריך להזיז כדי שזה ישתנה.</p></div>
<div class="grid g4">{"".join(f'<div class="card">{icon(ic)}<h3>{t}</h3><p>{d}</p></div>' for ic, t, d in DOMAINS)}</div>
</div></section>

<section class="band on-dark"><div class="wrap">
<div class="split">
<div>
<span class="eyebrow">המיזם המוביל</span>
<h2>הטמנת קווי 161 ק״ו לאורך איילון דרום</h2>
<p>קווי המתח העיליים שעוברים לצד כביש 20 יוצרים רצועה ארוכה של מגבלות בטיחות, תכנון ופיתוח. הם חוצים ארבע רשויות: תל אביב־יפו, חולון, בת ים וראשון לציון.</p>
<p>הטמנה מרוכזת, שמנוהלת כמהלך אחד ולא כטלאים מקומיים, יכולה להפוך את המסדרון הזה מחסם לתשתית צמיחה משותפת.</p>
<div class="btns"><a class="btn btn-gold" href="project.html">לפרטי המיזם</a></div>
</div>
<div>{CORRIDOR}</div>
</div>
</div></section>

<section><div class="wrap">
<div class="sec-head"><span class="eyebrow">במספרים</span><h2>היקף המסדרון</h2></div>
{STATS}
</div></section>

<section class="alt"><div class="wrap">
<div class="sec-head"><span class="eyebrow">שיטת העבודה</span><h2>מהלך אחד, שישה מסלולי עבודה</h2><p>כל המסלולים מתקדמים תחת ניהול מרכזי אחד, עם לוח זמנים משותף, החלטות מתועדות וממשקים ברורים.</p></div>
{tracks_html()}
<div class="btns"><a class="btn btn-navy" href="method.html">לשיטת העבודה המלאה</a></div>
</div></section>
{CTA}'''
page("index.html", "בית", "קבוצת שחפים: ייזום, תכנון וביצוע של מגה־פרויקטים להטמנת קווי מתח עליון, ובראשם מיזם איילון דרום.", home)

project = phero("המיזם: איילון דרום", "הטמנת קווי המתח העליון (161 ק״ו) לאורך איילון דרום, במסדרון שעובר בתל אביב־יפו, בחולון, בבת ים ובראשון לציון.", "המיזם המוביל") + f'''
<section><div class="wrap split">
<div>
<h2>תשתית אחת שחוסמת רצף עירוני</h2>
<p>לאורך כביש 20 עוברים קווי מתח עליון על גבי עמודים. סביבם נקבעו מסדרונות בטיחות, ובתוכם מוגבלים התכנון והבנייה. כך נוצרה לאורך עשרות שנים רצועה רחבה שבה תוכניות לא מתקדמות, מתחמי התחדשות נתקעים והעיר נקטעת.</p>
<p>הטמנה של קטע קצר בתוך עיר אחת לא פותרת את הבעיה. הקווים ממשיכים מעבר לגבול המוניציפלי, ואיתם גם המגבלות. לכן אנחנו מקדמים את המיזם כרצף אחד, מתחילתו ועד סופו.</p>
</div>
<figure class="figure">{CORRIDOR}<figcaption>ארבע רשויות, מסדרון תשתית אחד. תרשים להמחשה בלבד.</figcaption></figure>
</div></section>

<section class="alt"><div class="wrap">
<div class="sec-head"><h2>נתוני בסיס</h2><p>אלה נתונים ראשוניים, וכולם ייבדקו מחדש בתכנון הנדסי מפורט.</p></div>
{STATS}
</div></section>

<section><div class="wrap">
<div class="sec-head"><h2>מה משתנה בשטח</h2><p>היום עמודי המתח ורצועת המגבלות נמצאים בלב רקמה עירונית ותיקה. אחרי ההטמנה הכבלים עוברים מתחת לקרקע, ואפשר לתכנן שדרה ירוקה ובנייה קרובה יותר לדופן הדרך.</p></div>
<figure class="figure">{SECTION}<figcaption>חתך סכמטי, לא בקנה מידה. התצורה הסופית תיקבע בתכנון ההנדסי.</figcaption></figure>
</div></section>

<section class="alt"><div class="wrap">
<div class="sec-head"><h2>הערך נוצר בכמה מערכות במקביל</h2></div>
<div class="grid g4">
<div class="card">{icon("city")}<h3>תכנון ופיתוח</h3><p>צמצום מגבלות הבנייה, קידום תוכניות שנתקעו ופתיחת אפשרויות להתחדשות עירונית.</p></div>
<div class="card">{icon("leaf")}<h3>סביבה ומרחב</h3><p>פחות מפגע חזותי, יותר מרחב ציבורי פתוח, וחיבור טוב יותר בין השכונות משני צידי הציר.</p></div>
<div class="card">{icon("map")}<h3>תחבורה ותשתיות</h3><p>הסדרת הממשקים עם מסילות הרכבת, עם מערכות ההסעה ההמונית ועם מתחמי התחבורה לאורך הציר.</p></div>
<div class="card">{icon("tower")}<h3>חוסן תשתיתי</h3><p>בחינת התרומה של ההטמנה להגנה על תשתית קריטית ולרציפות אספקת החשמל בשעת חירום.</p></div>
</div>
</div></section>

<section><div class="wrap">
<div class="sec-head"><h2>הרבה בעלי עניין, כתובת אחת</h2><p>במסדרון פועלים גופי תשתית, רשויות תכנון, ארבע רשויות מקומיות, יזמים ובעלי זכויות, גורמי מימון ותושבים. כשאין גוף שמתכלל את כולם, כל אחד מתקדם בקצב שלו ולפי האינטרס שלו. אנחנו מציעים להיות מרכז הניהול: ייזום, תכלול, הסדרה, מימון והובלה לביצוע.</p></div>
<p class="disclaimer">המידע בעמוד זה כללי ואינדיקטיבי. הוא אינו הצעה לציבור, ואינו ייעוץ משפטי, ייעוץ מס או ייעוץ השקעות. כל הנתונים ההנדסיים, התכנוניים והכלכליים טעונים בדיקה ואימות.</p>
</div></section>
{CTA}'''
page("project.html", "המיזם: איילון דרום", "מיזם הטמנת קווי 161 ק״ו לאורך איילון דרום, בתל אביב־יפו, בחולון, בבת ים ובראשון לציון.", project)

services = phero("תחומי פעילות", "אנחנו עוסקים בנקודת המפגש שבין תשתית, תכנון ועיר. כל תחום נשען על האחרים.", "מה אנחנו עושים") + f'''
<section><div class="wrap grid g2">
<article class="card">{icon("people")}<h2>פיתוח מרחב עירוני</h2><p>כשתשתית עילית מפנה את מקומה, נפתח מרחב שאפשר לתכנן מחדש: שדרות, שבילים, שטחים פתוחים ודופן רחוב פעילה. אנחנו מלווים את המעבר מרצועת מגבלות לחלק חי מהעיר, יחד עם הרשויות ועם מתכנני הערים.</p></article>
<article class="card">{icon("tower")}<h2>הטמנת תשתיות חשמל</h2><p>הטמנת קווי מתח עליון היא פרויקט הנדסי, סטטוטורי וכלכלי בבת אחת. אנחנו מרכזים את העבודה מול גופי החשמל וההולכה, מול גורמי התכנון ומול הגופים שהתוואי עובר בשטחם, מהמיפוי הראשון ועד הפיקוח על הביצוע.</p></article>
<article class="card">{icon("city")}<h2>התחדשות עירונית</h2><p>מתחמים רבים לאורך צירי תשתית לא מתקדמים מפני שהם נמצאים בתוך מסדרון בטיחות. הסרת המגבלה יכולה לשחרר תוכניות שחיכו שנים. אנחנו עובדים עם היזמים ועם בעלי הזכויות כדי לזהות את המתחמים האלה ולקדם אותם.</p></article>
<article class="card">{icon("leaf")}<h2>קיימות ואנרגיה נקייה</h2><p>תשתית חשמל מודרנית היא חלק מעיר בת קיימא. אנחנו משלבים שיקולי סביבה, ניצול יעיל של קרקע והיערכות למערכת אנרגיה מתפתחת כבר בשלב התכנון, בליווי ייעוץ סביבתי מקצועי.</p></article>
</div></section>
{CTA}'''
page("services.html", "תחומי פעילות", "פיתוח מרחב עירוני, הטמנת תשתיות חשמל, התחדשות עירונית, קיימות ואנרגיה נקייה.", services)

method = phero("שיטת העבודה", "מיזם בהיקף כזה לא מתקדם בצעדים בודדים. אנחנו מנהלים אותו כמערכת אחת, עם מסלולים שמתקדמים במקביל ומפת דרכים ברורה.", "איך זה עובד") + f'''
<section><div class="wrap">
<div class="sec-head"><span class="eyebrow">שישה מסלולים</span><h2>מהלך אחד, שישה מסלולי עבודה מסונכרנים</h2><p>העיקרון פשוט: כל מסלול מתקדם תחת ניהול מרכזי אחד, עם לוח זמנים, החלטות וממשקים משותפים.</p></div>
{tracks_html()}
</div></section>
<section class="alt"><div class="wrap">
<div class="sec-head"><span class="eyebrow">מפת הדרכים</span><h2>מבדיקת היתכנות לביצוע מוסכם</h2><p>לוחות הזמנים ייקבעו אחרי בדיקה הנדסית וסטטוטורית. המסגרת נועדה לסנכרן בין מסלולי העבודה.</p></div>
{road_html()}
</div></section>
<section><div class="wrap">
<div class="sec-head"><span class="eyebrow">מול כל יזם</span><h2>תהליך העבודה מול יזם ובעל זכויות</h2><p>תהליך סדור ושקוף בחמישה שלבים, מהפנייה הראשונה ועד הליווי השוטף.</p></div>
{steps(DEV_STEPS)}
</div></section>
{CTA}'''
page("method.html", "שיטת העבודה", "ששת מסלולי העבודה, מפת הדרכים בשלושה שלבים ותהליך העבודה מול יזם בחמישה שלבים.", method)

mgmt = phero("ההנהלה", "ניסיון בהובלת רשויות מקומיות לצד מומחיות מחקרית בתחום הסביבה והקרינה.", "מי מוביל") + f'''
<section><div class="wrap grid g2">
<article class="card person">
<div class="avatar" aria-hidden="true">מ״א</div>
<div>
<h2>עו״ד מושיקו ארז</h2>
<span class="role">מנכ״ל וסגן יו״ר הדירקטוריון</span>
<p>מושיקו מביא יותר מ־20 שנות ניהול במערכות ציבוריות ומוניציפליות מורכבות. הוא מכיר את הציר הזה לכל אורכו, ומוביל את החיבור בין השלטון המקומי, גופי התשתית והיזמים.</p>
<ul>
<li>לשעבר מנכ״ל עיריית רחובות</li>
<li>לשעבר מנכ״ל המועצה המקומית קדימה־צורן</li>
<li>לשעבר סמנכ״ל עיריית ראשון לציון</li>
<li>ניסיון בהובלת מערכי פיתוח, תחבורה והתחדשות עירונית ובממשקים עם הממשלה ועם יזמים</li>
</ul>
<p>{mail(EMAIL_CEO)}</p>
</div>
</article>
<article class="card person">
<div class="avatar" aria-hidden="true">ל״ר</div>
<div>
<h2>ד״ר לירן רז</h2>
<span class="role">בעלים ומייסד</span>
<p>ד״ר לירן רז הוא חוקר ומומחה לקרינה, ומשמש יועץ הסביבה והקיימות של המיזם. הוא גיבש את הגישה המקצועית שעליה נשען המיזם.</p>
<ul>
<li>דוקטור (PhD) מאוניברסיטת חיפה</li>
<li>יותר מ־25 שנות ניסיון בהקמה ובניהול של קבוצת ייעוץ הנדסי־סביבתי</li>
<li>ליווי מקצועי של פרויקטי תשתית ותחבורה לאומיים</li>
<li>מרצה ומדריך בכיר בקורס להכשרת מודדי קרינה מטעם המשרד להגנת הסביבה</li>
<li>מחבר מאמרים בכתבי עת מדעיים שפיטים</li>
</ul>
<p>{mail(EMAIL_LIRAN)}</p>
</div>
</article>
</div></section>
<section class="alt"><div class="wrap">
<div class="about-entity"><div class="sec-head"><h2>על הקבוצה</h2><p>קבוצת שחפים היא המותג שתחתיו פועלת שפע חיים קיימות אנרגיה וסביבה בע״מ, החברה שיוזמת ומובילה את מיזם הטמנת קווי המתח לאורך איילון דרום.</p></div><div class="logo-plate">{PIC.format(cls="entity-logo")}</div></div>
<div class="sec-head"><h2>ממשל תאגידי</h2><p>הדירקטוריון מחבר בין ניסיון בתשתיות לאומיות, בממשלה ובשלטון המקומי. ההרכב המלא יפורסם בהמשך, לאחר השלמת בדיקת ניגודי העניינים.</p></div>
</div></section>
{CTA}'''
page("management.html", "ההנהלה", "הנהלת קבוצת שחפים: עו״ד מושיקו ארז, מנכ״ל וסגן יו״ר, וד״ר לירן רז, בעלים ומייסד.", mgmt)

dev = phero("יזמים ובעלי זכויות", "יש לכם קרקע, תוכנית או פרויקט לאורך איילון דרום שנתקעו בגלל קווי המתח? אנחנו רוצים להכיר אתכם.", "הזמנה להצטרף") + f'''
<section><div class="wrap split">
<div>
<h2>למה כדאי להצטרף עכשיו</h2>
<p>המיזם נבנה סביב העיקרון שמי שנהנה מהסרת המגבלה משתתף גם בעיצוב הפתרון. ככל שנכיר מוקדם יותר את המתחמים, את הזכויות ואת החסמים, כך המיפוי יהיה מדויק יותר, והמנגנון שייבנה ישקף טוב יותר את הצרכים שלכם.</p>
<p>ההצטרפות לשלב המיפוי לא מחייבת אתכם להתקשרות. היא מאפשרת לנו לבחון יחד אם ואיך המיזם משפיע על המתחם שלכם.</p>
</div>
<div class="card">
<h3>מה נשמח לקבל מכם</h3>
<ul>
<li>גוש וחלקה, או כתובת המתחם</li>
<li>הזכויות הקיימות והתוכנית החלה</li>
<li>סטטוס הקידום: תכנון, הגשה, היתר</li>
<li>החסמים שמעכבים אתכם, ובעיקר מגבלות שנובעות מהקווים</li>
</ul>
<a class="btn btn-navy" href="contact.html">שליחת פרטי מתחם</a>
</div>
</div></section>
<section class="alt"><div class="wrap">
<div class="sec-head"><h2>מה קורה אחרי הפנייה</h2><p>תהליך סדור בחמישה שלבים. בכל שלב תדעו מה מצופה מכם ומה אתם מקבלים.</p></div>
{steps(DEV_STEPS)}
</div></section>
<section><div class="wrap">
<div class="sec-head"><h2>מה יקרה בהמשך המהלך</h2></div>
{steps([
 ("התארגנות", "ריכוז היזמים ובעלי הזכויות, הגדרת נציגויות וגיבוש עקרונות ההתקשרות."),
 ("בדיקת היתכנות", "מיפוי תכנוני והנדסי, שמאות, חלופות תוואי והערכת סיכונים."),
 ("הסדרה משותפת", "תיאום עם הרשויות ועם גופי התשתית ואישור מתווה התכנון והמימון."),
 ("תכנון וביצוע", "קידום האישורים, תכנון מפורט, התקשרויות לביצוע ופיקוח על שלבי ההטמנה."),
 ("מימוש ומעקב", "אימות השלמת העבודות, קידום הסרת המגבלות ומעקב אחר המימוש."),
])}
<p class="disclaimer">המידע בעמוד זה אינו הצעה לציבור, ואינו ייעוץ משפטי, ייעוץ מס או ייעוץ השקעות. תנאי ההשתתפות ייקבעו רק בהסכם מפורט.</p>
</div></section>'''
page("developers.html", "יזמים ובעלי זכויות", "הזמנה ליזמים ולבעלי זכויות לאורך איילון דרום להצטרף למיפוי ולעיצוב מנגנון המימון והביצוע.", dev)

contact = phero("צור קשר", "נשמח לשמוע מכם: רשויות, גופי תשתית, יזמים, בעלי זכויות ותושבים.", "דברו איתנו") + f'''
<section><div class="wrap split top">
<div>
<h2>פרטי התקשרות</h2>
<ul class="contact-list">
<li>{icon("mail","")}<div><b>עו״ד מושיקו ארז, מנכ״ל</b><br>{mail(EMAIL_CEO)}</div></li>
<li>{icon("mail","")}<div><b>ד״ר לירן רז, בעלים ומייסד</b><br>{mail(EMAIL_LIRAN)}</div></li>
<li>{icon("pin","")}<div><b>כתובת המשרד</b><br>מגדלי TOU (תאומי רובינשטיין), יצחק שדה 4, קומה 17, תל אביב-יפו 6777520</div></li>
</ul>
</div>
<div class="card">
<h2>טופס פנייה</h2>
<p class="hint">שליחת הטופס פותחת את תוכנת הדואר שלכם עם הפנייה מוכנה. המידע לא נשמר באתר. שדות המסומנים ב־<span class="req" aria-hidden="true">*</span> הם שדות חובה.</p>
<form id="contact-form" novalidate>
<div class="field"><label for="name">שם מלא <span class="req" aria-hidden="true">*</span></label><input id="name" name="name" type="text" autocomplete="name" required aria-required="true" aria-describedby="name-err"><p class="err" id="name-err" hidden></p></div>
<div class="field"><label for="org">ארגון או חברה</label><input id="org" name="org" type="text" autocomplete="organization"></div>
<div class="field"><label for="email">דוא״ל <span class="req" aria-hidden="true">*</span></label><input id="email" name="email" type="email" autocomplete="email" dir="ltr" required aria-required="true" aria-describedby="email-err"><p class="err" id="email-err" hidden></p></div>
<div class="field"><label for="topic">נושא הפנייה</label><select id="topic" name="topic"><option>יזם או בעל זכויות</option><option>רשות מקומית או גוף ציבורי</option><option>גוף תשתית או מימון</option><option>תושב או פנייה כללית</option><option>נגישות</option></select></div>
<div class="field"><label for="message">תוכן הפנייה <span class="req" aria-hidden="true">*</span></label><textarea id="message" name="message" required aria-required="true" aria-describedby="message-err"></textarea><p class="err" id="message-err" hidden></p></div>
<div class="field"><div class="check"><input id="consent" name="consent" type="checkbox" required aria-required="true" aria-describedby="consent-err"><label for="consent">קראתי את <a href="privacy.html">מדיניות הפרטיות</a> ואני מסכים/ה שישתמשו בפרטים כדי לחזור אליי.</label></div><p class="err" id="consent-err" hidden></p></div>
<button class="btn btn-navy" type="submit">שליחת הפנייה</button>
<p id="form-status" class="status" role="status" aria-live="polite"></p>
</form>
</div>
</div></section>'''
page("contact.html", "צור קשר", "יצירת קשר עם קבוצת שחפים: דוא״ל וכתובת המשרד במגדלי TOU (תאומי רובינשטיין), יצחק שדה 4, קומה 17, תל אביב-יפו.", contact)

acc = phero("הצהרת נגישות", "אנחנו רוצים שכל אחד ואחת יוכלו להשתמש באתר בקלות ובעצמאות.", "נגישות") + f'''
<section><div class="wrap prose">
<p>האתר נבנה בהתאם לתקנות שוויון זכויות לאנשים עם מוגבלות (התאמות נגישות לשירות), התשע״ג־2013, ולתקן הישראלי ת״י 5568, שמבוסס על הנחיות WCAG 2.0, ברמת AA.</p>
<h2>מה עשינו באתר</h2>
<ul>
<li>האתר כתוב בעברית ומוגדר כמסמך מימין לשמאל, עם הגדרת שפה תקינה.</li>
<li>אפשר לנווט בכל האתר באמצעות המקלדת בלבד, וקישור "דילוג לתוכן הראשי" מופיע בראש כל עמוד.</li>
<li>מיקוד המקלדת מסומן במסגרת בולטת.</li>
<li>מבנה הכותרות היררכי, ויש אזורי ניווט, תוכן ראשי וכותרת תחתונה מסומנים.</li>
<li>ניגודיות הצבעים בין הטקסט לרקע עומדת ביחס הנדרש לרמה AA.</li>
<li>לאיורים יש תיאור טקסטואלי, ואיורים דקורטיביים מוסתרים מקוראי מסך.</li>
<li>אפשר להגדיל את הטקסט בדפדפן עד 200% בלי לאבד תוכן, והאתר מותאם לטלפונים ולמסכים קטנים.</li>
<li>בטופס הפנייה לכל שדה יש תווית, ושגיאות מוצגות בטקסט ומוקראות לקוראי מסך.</li>
<li>האתר מכבד את העדפת המשתמש להפחתת תנועה.</li>
</ul>
<h2>מגבלות ידועות</h2>
<p>אנחנו ממשיכים לבדוק את האתר. אם נתקלתם ברכיב שאינו נגיש, נשמח לדעת ולתקן.</p>
<h2>רכז הנגישות</h2>
<p>לפניות בנושא נגישות אפשר לכתוב אלינו ל־{mail(EMAIL_CEO)}, או בדואר לכתובת מגדלי TOU (תאומי רובינשטיין), יצחק שדה 4, קומה 17, תל אביב-יפו 6777520. נשתדל להשיב בתוך 14 ימי עבודה.</p>
<p>מידע נוסף על זכויות אנשים עם מוגבלות זמין באתר <a href="https://www.gov.il/he/departments/moj_disability_rights" rel="noopener noreferrer">נציבות שוויון זכויות לאנשים עם מוגבלות</a>.</p>
<p>ההצהרה עודכנה בדצמבר 2026.</p>
</div></section>'''
page("accessibility.html", "הצהרת נגישות", "הצהרת הנגישות של אתר קבוצת שחפים, לפי ת״י 5568 ברמת AA.", acc)

priv = phero("מדיניות פרטיות", "מה קורה למידע שלכם כשאתם גולשים באתר או פונים אלינו.", "פרטיות ואבטחה") + f'''
<section><div class="wrap prose">
<p>מדיניות זו חלה על האתר של קבוצת שחפים ושל שפע חיים קיימות אנרגיה וסביבה בע״מ (להלן: "החברה"). היא נכתבה ברוח חוק הגנת הפרטיות, התשמ״א־1981, ותקנותיו.</p>
<h2>איזה מידע נאסף</h2>
<p>האתר עצמו אינו אוסף מידע אישי. אין בו עוגיות מעקב, אין כלי ניתוח תנועה ואין פרסומות. הגופנים והקבצים נטענים מהשרת של האתר, בלי פנייה לשירותים חיצוניים.</p>
<p>טופס הפנייה לא שולח מידע לשרת. כשאתם לוחצים "שליחת הפנייה", נפתחת תוכנת הדואר שלכם עם הודעה מוכנה, ואתם מחליטים אם לשלוח אותה. אם תשלחו, נקבל את מה שכתבתם בהודעה: בדרך כלל שם, כתובת דוא״ל ותוכן הפנייה.</p>
<p>שירות האחסון של האתר (GitHub Pages) עשוי לרשום באופן אוטומטי נתונים טכניים, כמו כתובת IP, לצורכי אבטחה ותפעול, לפי מדיניות הפרטיות שלו.</p>
<h2>למה אנחנו משתמשים במידע</h2>
<ul>
<li>כדי להשיב לפנייה שלכם ולנהל איתכם קשר בעניין שבגללו פניתם.</li>
<li>לא נמכור את המידע ולא נעביר אותו לצד שלישי לצורכי שיווק.</li>
<li>נעביר מידע לגורם אחר רק אם הדבר נדרש לטיפול בפנייה ובהסכמתכם, או אם החוק מחייב זאת.</li>
</ul>
<h2>אבטחת מידע</h2>
<p>האתר מוגש בחיבור מוצפן (HTTPS), וכולל מדיניות אבטחת תוכן שמונעת הרצה של קוד ממקורות חיצוניים. פניות שמגיעות בדוא״ל נשמרות בתיבות הדואר של החברה, והגישה אליהן מוגבלת לבעלי תפקידים שצריכים לטפל בהן.</p>
<h2>הזכויות שלכם</h2>
<p>אתם רשאים לבקש לעיין במידע שנשמר עליכם, לתקן אותו או למחוק אותו. אפשר לפנות אלינו ל־{mail(EMAIL_CEO)}.</p>
<p>מידע נוסף על הגנת הפרטיות בישראל זמין באתר <a href="https://www.gov.il/he/departments/the_privacy_protection_authority" rel="noopener noreferrer">הרשות להגנת הפרטיות</a>.</p>
<h2>עדכונים</h2>
<p>ייתכן שנעדכן את המדיניות מעת לעת. הגרסה הנוכחית עודכנה בדצמבר 2026.</p>
</div></section>'''
page("privacy.html", "מדיניות פרטיות", "מדיניות הפרטיות ואבטחת המידע של אתר קבוצת שחפים.", priv)

nf = '''<section><div class="wrap prose"><h1>העמוד לא נמצא</h1><p>ייתכן שהכתובת שגויה או שהעמוד הועבר.</p><a class="btn btn-navy" href="index.html">חזרה לעמוד הבית</a></div></section>'''
page("404.html", "העמוד לא נמצא", "העמוד המבוקש לא נמצא.", nf)

# sitemap / robots / favicon
pages = [f for f, _ in NAV] + ["accessibility.html", "privacy.html"]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
    f'  <url><loc>{BASE}{"" if p == "index.html" else p}</loc><lastmod>{TODAY}</lastmod></url>\n' for p in pages) + '</urlset>\n'
open(os.path.join(OUT, "sitemap.xml"), "w").write(sm)
robots = "User-agent: *\nDisallow: /\n" if NOINDEX else f"User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n"
open(os.path.join(OUT, "robots.txt"), "w").write(robots)
fav = LOGO.replace('fill="currentColor" aria-hidden="true" focusable="false"', 'xmlns="http://www.w3.org/2000/svg" fill="#0e2747"')
open(os.path.join(OUT, "assets/favicon.svg"), "w").write(fav)
open(os.path.join(OUT, ".nojekyll"), "w").write("")
print("built", len(pages) + 1, "pages for", BASE)

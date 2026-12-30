# -*- coding: utf-8 -*-
"""Build docs/ from src/*.txt and exams/*.txt (needs only the standard library).

Chapter file:   ## id | title      a topic; below it text lines ("- " / "# " lists, "| a | b |" tables, raw <html>,
                <svg>…</svg> then "^ caption", and boxes  :::must Title … ::: (must trap tip note key steps ex))
                ? question         check-yourself question; the lines under it (up to a blank line) are the answer
                @PRACTICE          multiple-choice blocks (see below)
                @REVIEW            "# heading" and "? question" + answer blocks
Question block: % topic / stem lines / "+ right option" / "- wrong option :: why wrong" / "= solution" / "! note" ; blank line ends it
                practice options are shuffled deterministically, exam options keep their order
Exam file:      id/title/kind/intro lines, @MC blocks, @OPEN  "% topic", stem, "? part", answer
**bold** and ==highlight== work everywhere.  Figures use short macros inside <svg>:
  [[x,y,classes,anchor|text]]      text; anchor m(iddle) / l(eft edge) / r(ight edge); Hebrew is detected
  [[>x1,y1,x2,y2,cls]]             straight arrow       [[~x1,y1,cx,cy,x2,y2,cls]]  curved arrow
  [[mem:x,y,w]]                    horizontal lipid bilayer, 30 high
"""
import glob, hashlib, html, io, math, os, random, re, sys
import glossary
sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")
HEB = "\u0590-\u05FF"
LET = "אבגדה"
errors = []

# (id, lectures, short name, title, blurb)
CH = [
 ("ch01", "שיעור 1", "התא", "התא, מים וליפידים", "תאוריית התא, פרוקריוט ואוקריוט, שטח פנים ונפח, מים, הידרופילי והידרופובי, חומצות שומן וטריגליצרידים."),
 ("ch02", "שיעור 2", "ממברנה", "ממברנת התא: ליפידים וחלבונים", "פוספוליפידים, גליקוליפידים וכולסטרול, נוזליות, חומצות אמינו, ארבע רמות המבנה וחלבוני ממברנה."),
 ("ch03", "שיעור 3", "מעבר חומרים", "מעבר חומרים דרך הממברנה", "דיפוזיה, תעלות, נשאים, משאבות, משאבת נתרן-אשלגן והעברה אקטיבית משנית."),
 ("ch04", "שיעור 4", "DNA", "DNA: מבנה, אריזה ושכפול", "נוקלאוטיד, קשר פוספודיאסטרי, זיווג בסיסים, גדילים אנטי-מקבילים, כרומטין, שכפול וההבדלים מ-RNA."),
 ("ch05", "שיעור 5", "שעתוק", "שעתוק ועיבוד RNA", "sense ו-antisense, פרומוטור, פקטורי שעתוק, שלבי השעתוק, CAP, זנב poly A ושחבור."),
 ("ch06", "שיעור 6", "תרגום", "תרגום, קיפול ופירוק של חלבונים", "הקוד הגנטי, tRNA, ריבוזום, שלבי התרגום, מסגרת קריאה ומוטציות, צ'פרונים, יוביקוויטין ופרוטאוזום."),
 ("ch07", "שיעור 7", "הכוונה", "הכוונת חלבונים: גרעין ו-ER", "רצפי הכוונה, NLS ואימפורטין, S-ER, SRP וטרנסלוקטור, חלבון מסיס וחלבון טרנסממברנלי."),
 ("ch08", "שיעור 8", "גולג'י", "ER, גולג'י והפרשה", "צ'פרונים וגליקוזילציה ב-ER, מבנה הגולג'י, עיבוד, pH, רצף KDEL ואקסוציטוזיס."),
 ("ch09", "שיעור 9", "ליזוזום", "ליזוזום ואנדוציטוזיס", "M6P, אוטופאגיה, אנדוציטוזיס מבוקר רצפטורים, LDL, קלטרין ו-COP, פינוציטוזיס ופאגוציטוזיס."),
 ("ch10", "שיעורים 10–11", "שלד", "השלד התוך-תאי", "אקטין, מיקרוטובולי וסיבי ביניים, חלבוני עזר, קינסין, דיניין ומיוזין, ריסים ושוטונים."),
 ("ch12", "שיעורים 11–12", "מיטוכונדריה", "מיטוכונדריה והפקת אנרגיה", "מבנה, כניסת חלבונים, גליקוליזה, קרבס, שרשרת הולכת האלקטרונים, חלקיק F וחשבון ה-ATP."),
 ("ch13", "שיעור 13", "מחזור התא", "מחזור התא ואפופטוזיס", "שלבי המחזור, ציקלין ו-CDK, נקודות בקרה, p53, נקרוזיס ואפופטוזיס, קספאזות וציטוכרום c."),
]

# ------------------------------------------------------------------ text
RUN = re.compile(r"[A-Za-z0-9α-ωΔ(\[][A-Za-z0-9α-ωΔ₀-₉⁰-⁹¹²³⁺⁻+'′’.,:/·×=→⇌%()\[\]°–−\-]*(?: +[A-Za-z0-9α-ωΔ(\[=→⇌+×−~≈][A-Za-z0-9α-ωΔ₀-₉⁰-⁹¹²³⁺⁻+'′’.,:/·×=→⇌%()\[\]°–−\-]*)*")
def iso_text(t):
    """isolate Latin/number runs that carry symbols, so 5', H⁺, (–) or a formula cannot jump sides in RTL text"""
    def w(m):
        r = m.group(0); tail = ""
        k = re.search(r"[,.:;] ", r)
        if k: return w1(r[:k.start()]) + k.group(0) + RUN.sub(w, r[k.end():])
        return w1(r)
    def w1(r):
        tail = ""
        while r and (r[-1] in " .,:-–=" or (r[-1] == ")" and r.count(")") > r.count("(")) or (r[-1] in "([" )):
            tail = r[-1] + tail; r = r[:-1]
        lead = ""
        while r and (r[0] in " =" or r[0] in "([" and r.count(r[0]) > r.count(")" if r[0] == "(" else "]")):
            lead += r[0]; r = r[1:]
        if not r or re.fullmatch(r"[A-Za-z0-9]+|[A-Za-z ]+", r): return lead + r + tail
        return f'{lead}<bdi class="li" dir="ltr">{r}</bdi>{tail}'
    return RUN.sub(w, t)

SKIP = re.compile(r'(<svg.*?</svg>|<bdi.*?</bdi>|<(?P<t>span|div|td)\b[^>]*class="(?:[^"]* )?(?:f|seq|eq|fx|en)(?: [^"]*)?"[^>]*>.*?</(?P=t)>)', re.S)
def iso(h):
    def chunk(s):
        return "".join(x if x.startswith("<") else iso_text(x) for x in re.split(r"(<[^>]*>|&\w+;|&#\d+;)", s))
    out, p = [], 0
    for m in SKIP.finditer(h):
        out += [chunk(h[p:m.start()]), m.group(0)]; p = m.end()
    out.append(chunk(h[p:]))
    return "".join(out)

NIS = '<span class="nis" title="תוספת להבנה. לא מופיע במצגות של הקורס">לא במצגת</span>'
def inl(t):
    t = t.replace("{+}", NIS)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    return iso(re.sub(r"==(.+?)==", r"<mark>\1</mark>", t))
TAGS = {"must": "חובה לזכור", "trap": "מלכודת", "tip": "טיפ", "note": "הערה", "key": "הרעיון", "steps": "", "ex": "דוגמה פתורה"}
def lines(t):
    """HTML-lite text -> blocks (paragraphs, lists, tables, figures, boxes)"""
    out, buf, kind = [], [], None
    def flush():
        nonlocal buf, kind
        if kind == "table":
            rows = [[c.strip() for c in re.sub(r"^\||\|$", "", r.strip()).split("|")] for r in buf]
            if len({len(r) for r in rows}) > 1: errors.append("uneven table: " + buf[0])
            def cell(c, tag="td"): return f"<{tag}>{inl(c)}</{tag}>"
            out.append('<div class="tbl"><table><thead><tr>' + "".join(cell(c, "th") for c in rows[0]) + "</tr></thead><tbody>" +
                       "".join("<tr>" + "".join(cell(c, "th" if i == 0 else "td") for i, c in enumerate(r)) + "</tr>" for r in rows[1:]) + "</tbody></table></div>")
        elif buf: out.append(f"<{kind}>" + "".join(f"<li>{inl(x)}</li>" for x in buf) + f"</{kind}>")
        buf, kind = [], None
    L = t.split("\n"); i = 0
    while i < len(L):
        l = L[i].strip(); i += 1
        if not l: flush(); continue
        k = "ul" if l.startswith("- ") else "ol" if l.startswith("# ") else "table" if l.startswith("|") else None
        if k:
            if kind not in (None, k): flush()
            kind = k; buf.append(l if k == "table" else l[2:]); continue
        flush()
        if l.startswith(":::"):
            nm, _, title = l[3:].partition(" "); body = []
            while i < len(L) and L[i].strip() != ":::": body.append(L[i]); i += 1
            i += 1; inner = lines("\n".join(body))
            if nm not in TAGS: errors.append("unknown box " + nm)
            if nm == "steps": out.append(re.sub("<ol>", '<ol class="steps">', re.sub(r"<li>(.*?)</li>", r"<li><div>\1</div></li>", inner, flags=re.S)))
            elif nm == "ex": out.append(f'<div class="ex"><header>{iso(title or TAGS[nm])}</header><div class="body">{inner}</div></div>')
            elif nm == "key": out.append(f'<div class="key"><span class="tag">{iso(title or TAGS[nm])}</span>{inner}</div>')
            else: out.append(f'<div class="callout {nm}"><span class="tag">{iso(title or TAGS[nm])}</span>{inner}</div>')
        elif l.startswith("<svg"):
            b = [l]
            while "</svg>" not in b[-1]: b.append(L[i]); i += 1
            cap = ""
            if i < len(L) and L[i].startswith("^ "): cap = f"<figcaption>{inl(L[i][2:])}</figcaption>"; i += 1
            out.append(f'<figure>{fig(chr(10).join(b))}{cap}</figure>')
        elif l.startswith("<"): out.append(iso(l))
        elif l.startswith("## "):
            hid, _, tt = l[3:].partition(" | "); out.append(f'<h2 id="{hid}">{inl(tt)}</h2>')
        elif l.startswith("### "): out.append(f"<h4>{inl(l[4:])}</h4>")
        elif not re.search(f"[{HEB}]", l): out.append(f'<p class="seqline"><span class="f">{l}</span></p>')
        else: out.append(f"<p>{inl(l)}</p>")
    flush()
    return "".join(out)

def questions(t, key, shuffle):
    """parse multiple-choice blocks"""
    qs = []
    for blk in re.split(r"\n(?=% )", "\n" + t.strip()):
        blk = blk.strip()
        if not blk: continue
        q = {"t": "", "q": [], "sol": [], "note": []}; opts = []; cur = "q"
        for l in blk.split("\n"):
            if l.startswith("% "): q["t"] = l[2:].strip()
            elif l.startswith("+ "): opts.append((l[2:].strip(), "")); right = len(opts) - 1; cur = "o"
            elif cur in "qo" and l.startswith("- "):
                o, sep, w = l[2:].partition(" :: ")
                if not sep: errors.append(f"{key}: no reason for option: {o}")
                opts.append((o.strip(), w.strip())); cur = "o"
            elif l.startswith("= "): cur = "sol"; q["sol"].append(l[2:])
            elif l.startswith("! "): cur = "note"; q["note"].append(l[2:])
            elif cur == "o":
                if l.strip(): errors.append(f"{key}: stray line {l}")
            else: q[cur].append(l)
        idx = list(range(len(opts)))
        if sum(not w for _, w in opts) != 1: errors.append(f"{key}: need exactly one right option in: {q['q'][:1]}"); continue
        if shuffle: random.Random(int(hashlib.md5((key + q["q"][0]).encode()).hexdigest(), 16)).shuffle(idx)
        if not q["sol"]: errors.append(f"{key}: no solution: {q['q'][0]}")
        q.update(o=[opts[i][0] for i in idx], why=[opts[i][1] for i in idx], a=[k for k, i in enumerate(idx) if not opts[i][1]][0],
                 q="\n".join(q["q"]), sol="\n".join(q["sol"]), note="\n".join(q["note"]))
        qs.append(q)
    return qs

def qa(t):
    """'# heading' and '? question' + answer (up to the next blank line)"""
    out = []
    for blk in re.split(r"\n\s*\n", t.strip()):
        blk = blk.strip()
        if blk.startswith("# ") and "\n" not in blk: out.append({"h": blk[2:]})
        elif blk.startswith("? "):
            q, _, a = blk[2:].partition("\n")
            if not a: errors.append("no answer: " + q)
            out.append({"q": q, "a": a})
        elif blk: errors.append("stray block: " + blk[:60])
    return out

# ------------------------------------------------------------------ figures
def head(x, y, ang, cls, s=9):
    pts = [(x, y)] + [(x - s * math.cos(ang + d), y - s * math.sin(ang + d)) for d in (.45, -.45)]
    return f'<path class="h-{cls}" d="M{pts[0][0]:.1f} {pts[0][1]:.1f}L{pts[1][0]:.1f} {pts[1][1]:.1f}L{pts[2][0]:.1f} {pts[2][1]:.1f}Z"/>'
def macro(m):
    b = m.group(1)
    if b.startswith("mem:"):
        x, y, w = map(float, b[4:].split(","))
        return f'<rect transform="translate({x:g} {y:g})" width="{w:g}" height="30" fill="url(#memb)"/>'
    if b[0] in ">~":
        p = b[1:].split(","); n = 4 if b[0] == ">" else 6
        v = list(map(float, p[:n])); cls = p[n].strip() if len(p) > n else "ln"
        ax, ay = (v[0], v[1]) if n == 4 else (v[2], v[3])
        ex, ey = v[-2], v[-1]; ang = math.atan2(ey - ay, ex - ax)
        bx, by = ex - 6 * math.cos(ang), ey - 6 * math.sin(ang)
        mid = "L" if n == 4 else f"Q{v[2]:g} {v[3]:g} "
        return f'<path class="{cls}" d="M{v[0]:g} {v[1]:g}{mid}{bx:.1f} {by:.1f}"/>' + head(ex, ey, ang, cls)
    a, t = b.split("|", 1); p = [q.strip() for q in a.split(",")]
    cls = p[2] if len(p) > 2 else ""; an = p[3] if len(p) > 3 else "m"
    heb = bool(re.search(f"[{HEB}]", t))
    anc = {"m": "middle", "l": "end" if heb else "start", "r": "start" if heb else "end"}[an]
    d = ' direction="rtl"' if heb else ""
    if heb:  # keep symbols attached to Latin runs
        t = re.sub(r"[A-Za-z0-9][A-Za-z0-9₀-₉⁺⁻+'′/–×\-]*", lambda k: k.group(0) if re.fullmatch("[A-Za-z0-9]+", k.group(0)) else "\u2066" + k.group(0) + "\u2069", t)
    return f'<text x="{p[0]}" y="{p[1]}" text-anchor="{anc}"{d}{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}>{t}</text>'
def fig(s):
    return re.sub(r"\[\[(.+?)\]\]", macro, s)
def figs(h):
    return re.sub(r"<svg.*?</svg>", lambda m: fig(m.group(0)), h, flags=re.S)

# ------------------------------------------------------------------ blocks
def check_box(items):
    out = ['<div class="check"><span class="tag">בדקו את עצמכן</span>']
    for i, it in enumerate(items, 1):
        out.append(f'<div class="cq"><div class="q"><span class="qn">{i}</span><span class="qt">{inl(it["q"])}</span></div>'
                   f'<details class="reveal"><summary>הצגת התשובה</summary><div class="a">{lines(it["a"])}</div></details></div>')
    return "\n".join(out) + "</div>"

def mc(q, n, key, cls="pq"):
    a = q["a"]; o = q["o"]; why = q.get("why", [])
    w = f"{key} q{n}"
    if not 0 <= a < len(o): errors.append(f"{w}: bad answer index")
    if len(set(o)) != len(o): errors.append(f"{w}: duplicate options")
    if len(why) != len(o): errors.append(f"{w}: why has {len(why)} of {len(o)}")
    for i, x in enumerate(why):
        if (i == a) != (not x): errors.append(f"{w}: why[{i}] must be empty only for the right answer")
    opts = "".join(f'<li><button type="button" class="xo" data-i="{i}"><span class="L">{LET[i]}</span><span class="t">{inl(x)}</span></button></li>' for i, x in enumerate(o))
    wh = "".join(f"<li><b>{LET[i]}.</b> {inl(x)}</li>" for i, x in enumerate(why) if x)
    fb = '<p class="pq-fb" aria-live="polite"></p>' if cls == "pq" else ""
    note = f'<div class="callout note"><span class="tag">הערה על השאלה</span>{lines(q["note"])}</div>' if q.get("note") else ""
    hd = (f'<div class="pq-h"><span class="xn">{n}</span><small>{iso(q["t"])}</small></div>' if cls == "pq"
          else f'<h3><span class="xn">{n}</span><small>{iso(q["t"])}</small></h3>')
    return f'''<article class="{cls}" id="{key}-{n}" data-a="{a}">{hd}
<div class="xstem">{lines(q["q"])}</div>
<ol class="xopts">{opts}</ol>{fb}
<details class="xsol"><summary>פתרון מנומק</summary><div class="xbody"><p class="xans">התשובה הנכונה: <b>{LET[a]}</b></p>
{lines(q["sol"])}{note}
<div class="xwhy"><b>למה לא האחרות:</b><ul>{wh}</ul></div></div></details></article>'''

DEFS = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><pattern id="memb" width="10" height="30" patternUnits="userSpaceOnUse">
<path d="M3.6 6V14M6.4 6V14M3.6 24V16M6.4 24V16" stroke="#c9973a" stroke-width="1.3"/><circle cx="5" cy="5" r="4" fill="#d9663f"/><circle cx="5" cy="25" r="4" fill="#d9663f"/></pattern></defs></svg>'''
LICENSE = '''<aside class="lic" aria-label="רישיון"><b>© 2026 כל הזכויות שמורות.</b> התוכן באתר מיועד ללימוד בתוך האתר בלבד. אסור להעתיק, לצלם, להוריד, להפיץ, לפרסם, לתרגם או לשנות אותו, כולו או חלקו, ואסור להשתמש בו מחוץ לאתר בכל דרך שהיא, בלי אישור מראש ובכתב מבעלי האתר. מותר להדפיס ללימוד אישי. הזכויות בחומרי הקורס ובמבחן לדוגמה שייכות לבעליהן.</aside>'''
def page(fn, title, desc, body, part="", scripts=("site.js",), nav=""):
    links = "".join(f'<a class="pill{" on" if c[0]==nav else ""}" data-part="{c[0]}" href="{c[0]}.html">{c[2]}</a>' for c in CH)
    body = glossary.link(body, fn)
    s = f'''<!doctype html>
<html lang="he" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Assistant:wght@400;500;600;700;800&family=Frank+Ruhl+Libre:wght@400;500;700;900&display=swap">
<link rel="stylesheet" href="site.css">
<link rel="stylesheet" href="exam.css">
<link rel="stylesheet" href="bio.css">
<link rel="stylesheet" href="notes.css">
<link rel="stylesheet" href="glossary.css">{'<link rel="stylesheet" href="memory.css">' if fn == "memory.html" else ""}
<script data-goatcounter="https://zivgabel.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>
</head>
<body{f' data-part="{part}"' if part else ''}>
{DEFS}
<nav class="topbar" aria-label="ניווט"><div class="in">
<a class="pill go" href="index.html">דף הבית</a>{links}
<a class="pill" data-part="sum" href="summary.html">דף סיכום</a><a class="pill{" on" if nav=="gloss" else ""}" data-part="gloss" href="glossary.html">מושגי יסוד</a><a class="pill{" on" if nav=="mem" else ""}" data-part="mem" href="memory.html">משחקי זיכרון</a><a class="pill{" on" if nav=="vid" else ""}" data-part="vid" href="videos.html">סרטונים</a><a class="pill" data-part="exam" href="exams.html">מבחנים</a>
<button class="pill btn" id="themeBtn" type="button">מצב תצוגה</button>
</div></nav>
{body}
{LICENSE}
{"".join(f'<script src="{x}"></script>' for x in (*scripts, *(() if fn.startswith("exam") or nav == "mem" else ("glossary-data.js", "glossary.js")), *(() if nav == "mem" else ("notes.js",))))}
</body>
</html>'''
    if "[[" in s: errors.append(f"{fn}: unexpanded macro")
    io.open(os.path.join(DOCS, fn), "w", encoding="utf-8", newline="\n").write(s)

AA = "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG"
AA3 = dict(zip("FLSYCWPHQRIMTNKVADEG*", "Phe Leu Ser Tyr Cys Trp Pro His Gln Arg Ile Met Thr Asn Lys Val Ala Asp Glu Gly עצירה".split()))
def codon_table():
    B = "UCAG"; h = '<div class="tbl codons" dir="ltr"><table><tr><th></th>' + "".join(f"<th>_{b}_</th>" for b in B) + "</tr>"
    for i, a in enumerate(B):
        h += f"<tr><th>{a}__</th>"
        for j, b in enumerate(B):
            h += "<td>" + "<br>".join((lambda x: f'<span class="{"stop" if x == "*" else "start" if x == "M" else ""}"><b>{a+b+c}</b> {AA3[x]}</span>')(AA[16*i+4*j+k]) for k, c in enumerate(B)) + "</td>"
        h += "</tr>"
    return h + "</table></div>"
def read(p): return io.open(p, encoding="utf-8").read().replace("\r", "").replace("{{codons}}", codon_table())
def src(n): return os.path.join(ROOT, "src", n)

# ------------------------------------------------------------------ videos
def load_videos():
    """src/videos.txt: "chNN section" line, then "youtube id or url | he/en/none | m:ss | who made it | what it shows" """
    out, cur, used = {}, None, set()
    p = src("videos.txt")
    for n, l in enumerate(read(p).split("\n") if os.path.exists(p) else [], 1):
        l = l.strip()
        if not l or l.startswith("//"): continue
        x = l.split(" | ")
        if len(x) == 1:
            cur = tuple(l.split()); used = set()
            if len(cur) != 2 or cur in out: errors.append(f"videos.txt:{n}: bad section {l}")
            out[cur] = []; continue
        if len(x) != 5 or x[1] not in VLANG or not re.fullmatch(r"\d+:\d\d|-", x[2]): errors.append(f"videos.txt:{n}: {l}"); continue
        if x[0] in used: errors.append(f"videos.txt:{n}: repeated in the section")
        used.add(x[0]); url = x[0] if x[0].startswith("https://") else "https://www.youtube.com/watch?v=" + x[0]
        out[cur].append(dict(url=url, lang=x[1], len=x[2], who=x[3], t=x[4]))
    return out
VLANG = {"he": "בעברית", "hesub": "כתוביות בעברית", "en": "באנגלית", "none": "בלי דיבור"}
def vlist(vs):
    def mins(t):
        if t == "-": return ""
        m, s = map(int, t.split(":")); m = max(1, round(m + s / 60)); return " · דקה" if m == 1 else f" · {m} דקות" if m < 11 else f" · {m} דקה"
    return '<ul class="vids">' + "".join(f'<li><a href="{v["url"]}" target="_blank" rel="noopener noreferrer">{iso(v["t"])}</a><small><bdi dir="rtl">{v["who"]}</bdi> · {VLANG[v["lang"]]}{mins(v["len"])}</small></li>' for v in vs) + "</ul>"
def videos_page():
    out = []
    for c in CH:
        vs = [(k[1], v) for k, v in VID.items() if k[0] == c[0]]
        out.append(f'<section class="topic" data-part="{c[0]}" id="{c[0]}"><h3>{iso(c[3])}</h3>' + "".join(f'<h4><a href="{c[0]}.html#{s}">{iso(SECT[c[0], s])}</a></h4>{vlist(v)}' for s, v in vs) + "</section>")
    toc = "".join(f'<a href="#{c[0]}">{c[2]}</a>' for c in CH)
    page("videos.html", "סרטונים – ביולוגיה של התא", "סרטוני הסבר מהרשת לכל נושא", f'<header class="part-head"><div class="d">רואים ומבינים</div><h1>סרטונים</h1><p>סרטוני הסבר מהרשת לכל נושא בקורס. אותם קישורים מופיעים גם בתוך הפרקים.</p><div class="toc">{toc}</div></header>'
         f'<main class="page"><div class="flow">{VTIP}{"".join(out)}</div></main>', "vid", nav="vid")
    print("videos", sum(map(len, VID.values())), "links in", len(VID), "topics,", len({v["url"] for x in VID.values() for v in x}), "different")
VTIP = '''<div class="callout tip"><span class="tag">איך לצפות</span><ul><li>קודם סרטון, ואחריו הנושא בפרק. ככה הטקסט כבר מוכר.</li><li>סרטון באנגלית: ביוטיוב לוחצים על גלגל השיניים, "כתוביות", "תרגום אוטומטי" ובוחרים עברית. ברוב הסרטונים זה עובד.</li><li>הסרטונים כלליים ולא נעשו לקורס הזה. אם מספר או שם שונים מהפרק, למבחן הולכים לפי הפרק והמצגת.</li></ul></div>'''
VID, SECT = {}, {}

stats = {}
def chapter(i):
    cid, lec, short, title, blurb = CH[i]
    if not os.path.exists(src(cid + ".txt")): errors.append(cid + " missing"); return
    t = read(src(cid + ".txt"))
    t, _, rv = t.partition("\n@REVIEW\n"); t, _, pr = t.partition("\n@PRACTICE\n")
    secs, body, nchk = [], [], 0
    for n, blk in enumerate(re.split(r"^## ", t, flags=re.M)[1:], 1):
        hd, _, rest = blk.partition("\n"); sid, ttl = [x.strip() for x in hd.split("|", 1)]
        m = re.search(r"^\? ", rest, re.M)
        chk = qa(rest[m.start():]) if m else []; rest = rest[:m.start()] if m else rest
        if not 1 <= len(chk) <= 3: errors.append(f"{cid} {sid}: {len(chk)} check questions")
        nchk += len(chk); secs.append((sid, ttl))
        SECT[cid, sid] = ttl; vs = VID.get((cid, sid))
        vb = f'<div class="vbox noterm"><span class="tag">▶ סרטונים שמסבירים את זה</span>{vlist(vs)}</div>' if vs else ""
        body.append(f'<section class="topic" id="{sid}"><h3><span class="n">{n}</span><span>{iso(ttl)}</span></h3>\n{lines(rest)}\n{vb}\n{check_box(chk)}</section>')
    pr = questions(pr, cid, True); rv = qa(rv); tail = ""
    if pr:
        tail += (f'<section class="topic practice" id="practice"><h3><span class="n">✎</span>תרגול</h3><p>{len(pr)} שאלות אמריקאיות בסגנון המבחן. לוחצים על תשובה ורואים מיד אם היא נכונה. אם לא – אפשר לנסות שוב, או לפתוח את הפתרון.</p>'
                 + "\n".join(mc(q, n, "pq") for n, q in enumerate(pr, 1)) + "</section>")
    nrv = sum("q" in r for r in rv)
    if rv:
        b = []; k = 0
        for r in rv:
            if "h" in r: b.append(f'<h4>{iso(r["h"])}</h4>'); continue
            k += 1
            b.append(f'<details class="sol"><summary><span>{k}. {inl(r["q"])}</span></summary><div class="body">{lines(r["a"])}</div></details>')
        tail += f'<section class="topic" id="review"><h3><span class="n">?</span>שאלות החזרה של הקורס, עם תשובות</h3><p>{nrv} שאלות לפי דף החזרה. כדאי לענות קודם בקול או על דף, ורק אז לפתוח.</p>' + "\n".join(b) + "</section>"
    toc = "".join(f'<a href="#{x}">{iso(y)}</a>' for x, y in secs) + '<a href="#practice">תרגול</a><a href="#review">שאלות החזרה</a>'
    prev = f'<a href="{CH[i-1][0]}.html">→ {CH[i-1][3]}</a>' if i else ""
    nxt = f'<a href="{CH[i+1][0]}.html">{CH[i+1][3]} ←</a>' if i + 1 < len(CH) else '<a href="exams.html">למבחנים ←</a>'
    main = "\n".join(body)
    page(cid + ".html", title + " – ביולוגיה של התא", blurb, f'''<header class="part-head"><div class="d">{lec}</div><h1>{title}</h1><p>{iso(blurb)}</p><div class="toc">{toc}</div><p class="nohelp"><b>מילה לא מוכרת?</b> מסמנים אותה (בטלפון: לחיצה ארוכה) ולוחצים על <b>מה זה?</b>. אם היא במילון של האתר ההסבר נפתח כאן, ואם לא, נפתח חיפוש בגוגל. במילים עם קו מנוקד מספיק לגעת.</p></header>
<main class="page"><div class="flow">
{main}
{tail}
<div class="cta">{prev}{nxt}</div>
</div></main>
<footer>נבנה מתוך המצגות ודפי החזרה של הקורס. אם משהו נראה לא נכון, כדאי לבדוק מול המצגת.</footer>''', cid, nav=cid)
    stats[cid] = f"{len(secs)} topics, {nchk} checks, {len(pr)} practice, {nrv} review, {main.count('<svg')} figures"

def memory():
    """memory.html + memory-data.js from src/memory.txt:  "## id | name | blurb" deck, "term | fact | hook" pair,
    "@sort title" + "= bucket : item ; item", "@order title" + "# step" """
    names = {c[0]: (c[1], c[2]) for c in CH}; decks, cur, g = [], None, None
    for n, l in enumerate(read(src("memory.txt")).split("\n"), 1):
        l = l.strip()
        if not l: g = None; continue
        def bad(m): errors.append(f"memory.txt:{n}: {m}: {l}")
        if l.startswith("## "):
            x = l[3:].split(" | "); i = x[0]; sub, name = names[i] if i in names else (x[2], x[1])
            cur = dict(id=i, name=name, sub=sub, pairs=[], sort=[], order=[]); decks.append(cur); g = None
        elif l.startswith("@sort "): g = dict(t=l[6:], b=[], i=[]); cur["sort"].append(g)
        elif l.startswith("@order "): g = dict(t=l[7:], s=[]); cur["order"].append(g)
        elif l.startswith("= "):
            b, it = l[2:].split(" : "); g["b"].append(inl(b)); g["i"] += [[inl(x.strip()), len(g["b"]) - 1] for x in it.split(" ; ")]
        elif l.startswith("# "): g["s"].append(inl(l[2:]))
        else:
            x = l.split(" | ")
            if len(x) not in (2, 3): bad("needs term | fact | hook"); continue
            if len(x[0]) > 34 or len(x[1]) > 46: bad("too long for a card")
            if any(x[0] == p[3] or inl(x[1]) == p[1] for p in cur["pairs"]): bad("repeated in the deck")
            cur["pairs"].append([inl(x[0]), inl(x[1]), inl(x[2]) if len(x) > 2 else "", x[0]])
    for d in decks:
        for s in d["sort"]:
            if len({i[0] for i in s["i"]}) < len(s["i"]): errors.append("memory: repeated item in " + s["t"])
    import json
    io.open(os.path.join(DOCS, "memory-data.js"), "w", encoding="utf-8", newline="\n").write("window.MEMORY=" + json.dumps(decks, ensure_ascii=False, separators=(",", ":")) + ";\n")
    print("memory", {d["id"]: len(d["pairs"]) for d in decks}, sum(len(d["pairs"]) for d in decks), "pairs", sum(len(d["sort"]) for d in decks), "sorts", sum(len(d["order"]) for d in decks), "orders")
    page("memory.html", "משחקי זיכרון – ביולוגיה של התא", "משחקים לשינון החומר למבחן", read(src("memory.html")), "mem", ("site.js", "memory-data.js", "memory.js"), nav="mem")

def fifty():
    """exam-60.html from src/fifty.txt: same blocks as @PRACTICE, but the topic line is "% chNN section | name" """
    qs = questions(read(src("fifty.txt")), "fifty", True); out = []; nf = 0; last = None; names = {c[0]: c for c in CH}
    for n, q in enumerate(qs, 1):
        ref, _, name = q["t"].partition(" | "); ref = tuple(ref.split())
        if ref not in SECT: errors.append(f"fifty.txt: no section {ref}"); continue
        if "<svg" in q["q"] or "\n|" in q["q"]: nf += 1
        q["t"] = name
        back = f'<p class="xguide">לחזרה: <a href="{ref[0]}.html#{ref[1]}">{names[ref[0]][3]}, {iso(SECT[ref])}</a></p>'
        out.append(mc(q, n, "q").replace('<div class="xwhy">', back + '<div class="xwhy">', 1))
    page("exam-60.html", "שאלות ברמת המבחן – ביולוגיה של התא", "שאלות אמריקאיות עם איורים, גרפים ותוצאות ניסוי", f'''<header class="hero xhero"><div class="kicker">ביולוגיה של התא · תרגול</div><h1>{len(qs)} שאלות ברמת המבחן</h1>
<p class="lede">{nf} מהן עם איור, גרף או טבלה. לוחצים על תשובה ורואים מיד אם היא נכונה. העמוד זוכר איפה עצרתן. השאלות נכתבו לתרגול ואינן שאלות של הקורס.</p>
<div class="fbar"><span class="fcount" aria-live="polite"></span><button class="xbtn" type="button" data-f="next">לשאלה הבאה שלא נפתרה</button><button class="xbtn ghost" type="button" data-f="wrong" aria-pressed="false">רק שאלות שטעיתי בהן</button><button class="xbtn ghost" type="button" data-f="reset">התחלה מחדש</button></div></header>
<main class="xwrap" id="fifty">{"".join(out)}</main>''', "exam", ("site.js", "fifty.js"))
    stats["exam-60"] = f"{len(qs)} questions, {nf} with a figure or a table"
    return len(qs), nf

def load_exam(p):
    t = read(p); hd, _, t = t.partition("\n@MC\n"); m, _, op = t.partition("\n@OPEN\n")
    d = dict(l.split(": ", 1) for l in hd.strip().split("\n")); d["mc"] = questions(m, d["id"], d["id"] != "sample"); d["open"] = []
    for blk in re.split(r"\n(?=% )", "\n" + op.strip()):
        blk = blk.strip()
        if not blk: continue
        top, _, rest = blk.partition("\n"); parts = re.split(r"^\? ", rest, flags=re.M)
        d["open"].append({"t": top[2:], "q": parts[0].strip(), "parts": [dict(zip(("q", "a"), p.partition("\n")[::2])) for p in parts[1:]]})
    return d

def exam(d):
    eid = d["id"]
    out = [f'''<header class="hero xhero"><div class="kicker">ביולוגיה של התא · {d["kind"]}</div><h1>{d["title"]}</h1>
<p class="lede">{iso(d["intro"])}</p>
<div class="xbar"><button class="xbtn" type="button" data-act="print-exam">הדפסת המבחן</button><button class="xbtn" type="button" data-act="print-key">הדפסה עם פתרונות</button><button class="xbtn ghost" type="button" data-act="reset">התחלה מחדש</button></div></header>
<main class="xwrap" data-exam="{eid}"><h2 class="xsec">שאלות אמריקאיות</h2>''']
    for n, q in enumerate(d["mc"], 1): out.append(mc(q, n, "q", "xq"))
    out.append('<h2 class="xsec">שאלות פתוחות</h2>')
    for n, q in enumerate(d["open"], len(d["mc"]) + 1):
        parts = "".join(f'<div class="xpart"><div class="xpq">{lines(p["q"])}</div><details class="xsol"><summary>פתרון</summary><div class="xbody">{lines(p["a"])}</div></details></div>' for p in q["parts"])
        out.append(f'<article class="xq open" id="q-{n}"><h3><span class="xn">{n}</span><small>{iso(q["t"])}</small></h3><div class="xstem">{lines(q["q"])}</div>{parts}</article>')
    out.append('<div class="xdone"><button class="xbtn big" type="button" data-act="check">סיום ובדיקה</button><div class="xscore" aria-live="polite"></div></div></main>')
    page(f"exam-{eid}.html", d["title"] + " – ביולוגיה של התא", "מבחן עם פתרונות מנומקים", "\n".join(out), "exam", ("site.js", "exam.js"))
    stats["exam-" + eid] = (len(d["mc"]), len(d["open"]))

if __name__ == "__main__":
    glossary.load(src("glossary.txt"), errors)
    VID.update(load_videos())
    for i in range(len(CH)): chapter(i)
    ex = [load_exam(p) for p in sorted(glob.glob(os.path.join(ROOT, "exams", "*.txt")), key=lambda p: ("sample" not in p, p))]
    for d in ex: exam(d)
    nq, nf = fifty()
    cards = f'<a class="day" href="exam-60.html"><div class="d">תרגול</div><h2>{nq} שאלות ברמת המבחן</h2><p>{nf} מהן עם איור, גרף או טבלה · תשובה מיד אחרי כל שאלה</p></a>' + "".join(f'<a class="day xcard" href="exam-{d["id"]}.html" data-exam="{d["id"]}"><div class="d">{d["kind"]}</div><h2>{d["title"]}</h2><p>{len(d["mc"])} אמריקאיות · {len(d["open"])} פתוחות · פתרון מנומק לכל תשובה</p><p class="xlast"></p></a>' for d in ex)
    page("exams.html", "מבחנים – ביולוגיה של התא", "מבחן לדוגמה פתור ומבחני תרגול", f'''<header class="hero xhero"><div class="kicker">ביולוגיה של התא</div><h1>מבחנים</h1>
<p class="lede">מתחילות מהמבחן לדוגמה של הקורס, ואז ממשיכות למבחני התרגול באותו מבנה. בכל שאלה מוסבר גם למה כל אחת מהתשובות האחרות לא נכונה.</p></header>
<main class="xwrap"><div class="days xcards">{cards}</div>
<div class="callout tip"><span class="tag">איך להתאמן</span><ul><li>פותרים ברצף ועם שעון, בלי לפתוח פתרונות באמצע.</li><li>אחרי "סיום ובדיקה" קוראים את הפתרון גם בשאלות שצדקתן בהן.</li><li>כל טעות ← חוזרים לפרק המתאים.</li></ul></div></main>''', "exam", ("site.js", "exam.js"))
    if os.path.exists(src("summary.txt")):
        page("summary.html", "דף סיכום – ביולוגיה של התא", "כל הטבלאות והמושגים במקום אחד", '<header class="part-head"><div class="d">חזרה מהירה</div><h1>דף סיכום</h1><p>הטבלאות והמושגים של כל הקורס במקום אחד. אפשר להדפיס.</p></header><main class="page"><div class="flow">' + lines(read(src("summary.txt"))) + "</div></main>", "sum", nav="sum")
    if os.path.exists(src("index.html")):
        cs = "".join(f'<section class="day" data-part="{c[0]}"><div class="d">{c[1]}</div><h2>{c[3]}</h2><p>{iso(c[4])}</p><div class="btns"><a class="main" href="{c[0]}.html">לפרק</a><a href="{c[0]}.html#practice">תרגול</a></div></section>' for c in CH)
        page("index.html", "ביולוגיה של התא – הכנה למבחן", "חומר מוסבר, תרגול ומבחנים", iso(read(src("index.html"))).replace("{{chapters}}", cs))
    memory()
    for k in VID:
        if k not in SECT: errors.append("videos.txt: no section " + " ".join(k))
    videos_page()
    glossary.build(page, lines, inl, iso, fig, CH, DOCS)
    for k, v in stats.items(): print(k, v)
    for e in errors: print("ERROR", e)
    sys.exit(bool(errors))

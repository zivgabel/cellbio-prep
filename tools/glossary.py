"""Glossary: parses src/glossary.txt, links every occurrence of a term in the pages, and writes glossary.html + glossary-data.js"""
import re, io, os, json, html
from collections import defaultdict, Counter
import mols
T, SECS, ERR, ORDER = {}, [], [], []
RX = None; WHERE = defaultdict(dict); VARIANTS = Counter(); BY = {}
H = "א-ת"
NO_M = {"גן": "", "יון": "", "בסיס": "(?! 10)", "גנים": "", "יונים": "", "בסיסים": "", "דופן": ""}  # "מגן" and "מיון" are different words; "בבסיס 10" is a logarithm
def load(p, errors):
    global RX, ERR
    ERR = errors; cur = None
    for l in io.open(p, encoding="utf-8").read().replace("\r", "").split("\n"):
        if l.startswith("@@") or not l.strip(): continue
        if l.startswith("# "): a, b = l[2:].split(" | "); SECS.append((a, b, [])); continue
        if l.startswith("@ "):
            i, name, en, al = [x.strip() for x in l[2:].split(" | ")]
            if i in T: ERR.append("glossary: duplicate id " + i)
            cur = T[i] = dict(id=i, name=name, en=en, al=[x.strip() for x in al.split(";")], d=[], more=[], img="", alt="", lab="", cap="", rel=[]); SECS[-1][2].append(i)
            for x in cur["al"]:
                if BY.get(x, i) != i: ERR.append(f"glossary: alias {x} in {i} and {BY[x]}")
                BY[x] = i
        elif l.startswith("> "): cur["more"].append(l[2:])
        elif l.startswith("img:"): cur["img"] = l[4:].strip()
        elif l.startswith("alt:"): cur["alt"] = l[4:].strip()
        elif l.startswith("rel:"): cur["rel"] = l[4:].split()
        elif l.startswith("^ "): cur["cap"] = l[2:]
        elif l.startswith("[["): cur["lab"] += l
        else: cur["d"].append(l)
    for t in T.values():
        for r in t["rel"]:
            if r not in T: ERR.append(f"glossary {t['id']}: unknown related term {r}")
        if t["img"] and not t["alt"]: ERR.append(f"glossary {t['id']}: no alt")
    alts = []
    ORDER[:] = sorted(BY, key=len, reverse=True)
    for x in ORDER:
        e = re.escape(x)
        if re.search(f"[{H}]", x):
            pre = "(?:[והבלש]|של|שב|וב|ול|וה|שה|מה)?" if x in NO_M else "[ושכהבלמ]{0,3}"
            if x == "ולין": pre = "[והבלמש]?"  # "כולין" is choline
            e = e.replace(r"\ ", "[ \u00a0]ה?") + NO_M.get(x, "")
            alts.append(f"(?<![{H}A-Za-z0-9]){pre}{e}(?!['׳\"״]?[{H}])")
        else: alts.append(f"(?<![A-Za-z0-9₀-₉]){e}(?![A-Za-z0-9₀-₉])")
    RX = re.compile("|".join(f"(?P<a{k}>{a})" for k, a in enumerate(alts)))

VOID = {"br", "img", "input", "hr", "meta", "link", "path", "circle", "rect", "image", "line", "ellipse", "polygon", "use"}
SKIP_TAG = {"a", "h1", "h2", "h3", "script", "style", "footer", "title"}
SKIP_CLS = {"f", "seq", "seqline", "codons", "toc", "cta", "tag", "pq-h", "xn", "L", "noterm"}
def link(h, fn, own=None):
    """wrap the terms in links (new tab), or in plain spans inside buttons and summaries, where a link is not allowed"""
    if own is None and (fn in ("glossary.html", "videos.html") or fn.startswith("exam")): return h  # no hints in the exams
    out, st, sec = [], [], ""
    for tok in re.split(r"(<[^>]*>)", h):
        if tok.startswith("<"):
            m = re.match(r"<(/?)([a-zA-Z0-9]+)", tok)
            if m:
                tag = m.group(2).lower()
                if m.group(1):
                    while st and st.pop()[0] != tag: pass
                elif tag not in VOID and not tok.endswith("/>"):
                    c = re.search(r'class="([^"]*)"', tok); c = set(c.group(1).split()) if c else set()
                    skip = tag in SKIP_TAG or bool(c & SKIP_CLS); plain = tag in ("button", "summary")
                    if st: skip |= st[-1][1]; plain |= st[-1][2]
                    st.append((tag, skip, plain))
                    i = re.search(r'\bid="([^"]*)"', tok)
                    if tag in ("section", "article") and i: sec = i.group(1)
            out.append(tok)
        elif not tok.strip() or (st and st[-1][1]): out.append(tok)
        else:
            plain = bool(st) and st[-1][2]
            def w(m):
                a = ORDER[int(m.lastgroup[1:])]; i = BY[a]
                if i == own: return m.group(0)
                near = tok[max(0, m.start() - 12):m.end() + 12]  # the same word in another sense
                if (i == "template" and fn == "ch10.html") or (i == "cellwall" and own is None and fn != "ch01.html") or (i == "inhibitor" and re.search("מעכב התמצקות|פוספט ה?מעכב", near)): return m.group(0)
                if own is None: VARIANTS[(i, m.group(0))] += 1; WHERE[i].setdefault(fn, sec)
                if plain: return f'<span class="gl" data-g="{i}">{m.group(0)}</span>'
                return (f'<a class="gl" data-g="{i}" href="#{i}">' if own else f'<a class="gl" data-g="{i}" href="glossary.html#{i}" target="_blank" rel="noopener" draggable="false">') + m.group(0) + "</a>"
            out.append(RX.sub(w, tok))
    return "".join(out)

def build(page, lines, inl, iso, fig, CH, DOCS):
    names = {c[0] + ".html": c[2] for c in CH}; names.update({"summary.html": "דף סיכום"}); order = list(names)
    data, out, used = {}, [], set()
    for sid, title, ids in SECS:
        out.append(f'<section class="gsec" id="s-{sid}"><h2>{title}</h2><div class="ggrid">')
        for i in ids:
            t = T[i]; d = "".join(f"<p>{inl(x)}</p>" for x in t["d"]); f = ""
            if t["img"]:
                n = t["img"]; used.add(n)
                if not os.path.exists(f"{DOCS}/img/g-{n}.webp"): ERR.append(f"glossary {i}: no picture g-{n}")
                f = (f'<svg class="r3" viewBox="0 0 320 190" role="img" aria-label="{html.escape(t["alt"])}"><image href="img/g-{n}.webp" width="320" height="190"/>'
                     + (mols.letters(n) if n in mols.PLACE else "") + fig(t["lab"]) + "</svg>")
            data[i] = dict(t=iso(t["name"]), e=t["en"], a=t["al"], d=d, f=f)
            wh = [p for p in order if p in WHERE[i]]
            if not WHERE[i] and i != "fructose": ERR.append(f"glossary: {i} is not mentioned anywhere")
            chips = "".join(f'<a href="{p}{"#" + WHERE[i][p] if WHERE[i][p] else ""}">{names[p]}</a>' for p in wh)
            out.append(f'<article class="gcard" id="{i}" data-al="{html.escape(" ".join(t["al"]))}"><h3>{iso(t["name"])}<span class="en" dir="ltr" lang="en">{t["en"]}</span></h3>'
                       + (f'<figure class="xfig">{f}' + (f'<figcaption>{inl(t["cap"])}</figcaption>' if t["cap"] else "") + "</figure>" if f else "")
                       + link(d + "".join(f'<p class="more">{inl(x)}</p>' for x in t["more"]), "glossary.html", i)
                       + (f'<div class="gx"><b>קשור ל:</b>' + "".join(f'<a class="gl" data-g="{r}" href="#{r}">{iso(T[r]["name"])}</a>' for r in t["rel"]) + "</div>" if t["rel"] else "")
                       + (f'<div class="gx w"><b>איפה זה בחומר:</b>{chips}</div>' if chips else "") + "</article>")
        out.append("</div></section>")
    for n in mols.PLACE:
        if n not in used: ERR.append("glossary: unused picture " + n)
    toc = "".join(f'<a href="#s-{a}">{b}</a>' for a, b, _ in SECS)
    leg = "".join(f'<span><i style="background:{c}"></i>{n}</span>' for c, n in (("#7b8494", "פחמן C"), ("#d9534f", "חמצן O"), ("#3f7fd0", "חנקן N"), ("#fff", "מימן H"), ("#ee8a2a", "זרחן P"), ("#f2c230", "גופרית S"), ("#d5d8de", "שאר המולקולה")))
    page("glossary.html", "מושגי יסוד – ביולוגיה של התא", "הסבר קצר ואיור למושגים שמופיעים בחומר", f'''<header class="part-head"><div class="d">מילים לא מוכרות</div><h1>מושגי יסוד</h1><p>{len(T)} מושגים מהחומר. לכל אחד הסבר קצר, ואיור כשהמבנה עוזר להבין. בפרקים ובדף הסיכום, ריחוף או נגיעה במילה עם קו מנוקד מציגים את ההסבר, ולחיצה פותחת את העמוד הזה.</p><div class="toc">{toc}</div></header>
<main class="page"><div class="gwrap"><div class="gfind"><label for="gq">חיפוש מושג</label><input id="gq" type="search" autocomplete="off" placeholder="למשל: פוספט"><span id="gn" aria-live="polite"></span></div>
<div class="gleg"><b>צבעי האטומים:</b>{leg}</div>
{"".join(out)}
</div></main>
<footer>האיורים הם סכמות להמחשה. הגדלים והצבעים אינם אמיתיים.</footer>''', "gloss", nav="gloss")
    io.open(os.path.join(DOCS, "glossary-data.js"), "w", encoding="utf-8", newline="\n").write("/* generated by tools/build.py */\nwindow.GLOSS=" + json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + ";\n")
    print("glossary:", len(T), "terms,", len(used), "pictures,", sum(VARIANTS.values()), "links")
    if os.environ.get("GLOSS"):
        for i in T: print(i, " ".join(f"{v}:{n}" for (k, v), n in VARIANTS.most_common() if k == i))

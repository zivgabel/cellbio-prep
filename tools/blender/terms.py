"""Pictures of the glossary (docs/glossary.html): one 320x190 scene per term, named g-<id>. Labels are in src/glossary.txt."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kit import *
from scenes import ladder, pump, pent, turned, vtail, fatty, proteasome
import mols
EL = {"C": "7b8494", "H": "white", "O": "red", "N": "blue", "P": "orange", "S": "yellow", "R": "green", "X": "lgrey"}
def term(name): return fig("g-" + name, 320, 190)
def molecule(name):
    for at, bonds, s in mols.placed(name):
        for a, b, o in bonds:
            p, q = at[a], at[b]; dx, dy = q[1] - p[1], q[2] - p[2]; L = math.hypot(dx, dy); nx, ny = -dy / L, dx / L
            for e in ((0,) if o == 1 else (-1, 1)):
                w = s * (.15 if o == 1 else .11); k = e * s * .12
                tube([(p[1] + nx * k, p[2] + ny * k, p[3]), (q[1] + nx * k, q[2] + ny * k, q[3])], max(2.4, w), "grey", smooth=0)
        for e, x, y, h, r in at:
            if e == "R": blob(x, y, r, r, EL["R"], r, 3, .16, h=h)
            else: ball(x, y, r, EL[e[0]], h)
for _n in mols.PLACE:
    FIGS["g-" + _n] = (320, 190, (lambda k: lambda: molecule(k))(_n))
def _mannose():
    molecule("mannose")
    for at, _, s in mols.placed("mannose"):  # glow behind the OH on C2, the only difference (atoms 8, 9)
        (_, x, y, h, r), (_, X, Y, _, _) = at[8], at[9]; ball((2 * x + X) / 3, (2 * y + Y) / 3, 19, "yellow", -30, a=.45)
FIGS["g-mannose"] = (320, 190, _mannose)
# ---------------------------------------------------------------- charges, bonds, water
@term("ion")
def f():
    ball(74, 88, 38, "purple"); ball(74 + 47, 62, 6.5, "blue", 10); ball(246, 88, 30, "purple"); ball(186, 40, 6.5, "blue", 10)
@term("proton")
def f():
    ball(88, 88, 58, "lblue", a=.22); ball(88, 88, 13, "red"); ball(126, 58, 7, "blue", 30); ball(238, 88, 13, "red")
@term("ionic")
def f():
    ball(114, 90, 32, "purple"); ball(192, 90, 46, "green")
@term("hbond")
def f():
    def w(x, y, a):
        ball(x, y, 27, "red")
        for t in a: q = math.radians(t); ball(x + 37 * math.cos(q), y + 37 * math.sin(q), 18, "white", 4)
    w(82, 74, (32, 137)); w(228, 116, (-70, 35)); p, q = (128, 95), (190, 108)
    for i in range(5): t = (i + .5) / 5; ball(p[0] + (q[0] - p[0]) * t + 2, p[1] + (q[1] - p[1]) * t, 2.6, "grey")
@term("hydrophobic")
def f():
    r = random.Random(4)
    for i, y in enumerate((60, 80, 100, 120)): chain(f"M{112 + i%2*5} {y}q12 -9 24 0t24 0t24 0t24 0", 8, "yellow", (i % 2) * 6)
    for i in range(30):
        a = i * 2 * math.pi / 30; k = 1 + .22 * (i % 2); x, y = 160 + 112 * k * math.cos(a), 90 + 62 * k * math.sin(a)
        if 10 < y < 168: ball(x, y, 6, "red"); ball(x + 5, y + 4, 3.5, "white", 3); ball(x - 5, y + 4, 3.5, "white", 3)
@term("disulfide")
def f():
    chain("M22 40C80 20 120 62 160 44S250 26 298 44", 9, "purple"); chain("M22 142C80 160 120 122 160 138S250 158 298 138", 9, "purple")
    tube([(160, 46), (160, 136)], 6, "grey", -2); ball(160, 74, 14, "yellow", 4); ball(160, 108, 14, "yellow", 4)
@term("ph")
def f():
    r = random.Random(5)
    for x, n in ((20, 2), (172, 26)):
        bowl(rr(x, 34, 128, 96, 26), 40, 8, "blue", "lblue")
        for i in range(n): ball(x + 24 + r.random() * 80, 54 + r.random() * 56, 5.5, "red", -8)
@term("gradient")
def f():
    r = random.Random(8); mem(20, 104, 280, 56)
    for i in range(26): ball(26 + (i * 41 % 268), 28 + r.random() * 38, 6.5, "green", 20)
    for x in (70, 236): ball(x, 146, 6.5, "green", 20)
@term("potential")
def f(): mem(20, 100, 280, 60)
@term("polymer")
def f():
    ball(44, 88, 17, "blue"); tube([(118, 98), (302, 98)], 6, "grey", -6)
    for i in range(6): ball(122 + i * 35, 88 + (12 if i % 2 else -4), 17, "blue")
@term("macromolecule")
def f():
    ball(58, 92, 7, "red"); ball(52, 97, 4, "white", 3); ball(64, 97, 4, "white", 3); folded(206, 90, 66, "purple", 11, 5, 80)
# ---------------------------------------------------------------- sugars
def hexslab(x, y, r, col, h=0): slab([(x + r * math.cos(math.radians(60 * k)), y + r * .9 * math.sin(math.radians(60 * k))) for k in range(6)], r * .55, col, h, r * .16)
@term("polysaccharide")
def f():
    P0 = [(26 + 33 * i, 116) for i in range(9)]; B = [(142 + 24, 84), (190, 62), (223, 62), (256, 62)]; T = [(92 - 8, 84), (66, 60), (100, 34)]
    for L in (P0, [P0[4]] + B, [P0[2]] + T[:2]): tube(L, 5, "grey", -6, smooth=0)
    for x, y in P0 + B + T[:2]: hexslab(x, y, 15, "orange")
@term("sucrose")
def f():
    tube([(104, 92), (160, 74), (214, 92)], 9, "grey", -4); ball(160, 74, 14, "red", 4); hexslab(82, 92, 48, "blue"); slab(pent(238, 92, 48), 26, "green", 0, 8)
@term("glycoprotein")
def f():
    mem(14, 122, 292, 56, holes=((160, 34),)); blob(160, 114, 32, 44, "blue", 28, 2, .15)
    sugar(146, 74, 8, "purple", h=14); sugar(182, 78, 8, "purple", h=14)
# ---------------------------------------------------------------- nucleic acids and carriers
@term("nadh")
def f():
    blob(74, 88, 40, 32, "grey", 28, 2, .15); blob(246, 88, 40, 32, "orange", 28, 2, .15); ball(232, 60, 10, "blue", 26); ball(258, 60, 10, "blue", 26)
@term("gene")
def f():
    t = .024; q = 0
    for a, b, c1, c2 in ((10, 104, "grey", "lgrey"), (104, 222, "blue", "red"), (222, 310, "grey", "lgrey")):
        n = (b - a) * t; helix(a, 84, b, 84, 26, n, c1, c2, 7, ph=q, rw=4, rung=("yellow", "green", "purple", "teal") if c1 == "blue" else ("lgrey",) * 4); q += 2 * math.pi * n
@term("helicase")
def f():
    helix(8, 88, 142, 88, 24, 3.1, "blue", "orange", 7, rw=4); tube("M150 74C190 66 220 40 308 34", 8, "blue"); tube("M150 104C190 112 220 134 308 142", 8, "orange"); blob(158, 88, 27, 32, "green", 27, 4, .18)
    for i in range(5): u = i / 5; x = 206 + i * 22; ya, yb = 60 - i * 5.6 + (3 if i < 2 else 0), 116 + i * 5.6 - (3 if i < 2 else 0); tube([(x, ya), (x, ya + 14)], 4, ("yellow", "green", "purple", "teal")[i % 4], -2, smooth=0); tube([(x, yb), (x, yb - 14)], 4, ("purple", "teal", "yellow", "green")[i % 4], -2, smooth=0)
@term("polymerase")
def f():
    tube([(14, 122), (306, 122)], 10, "orange"); tube([(14, 74), (168, 74)], 10, "green")
    for i in range(20): x = 24 + i * 14.4; k = i * 7 % 4; C4 = ("yellow", "green", "purple", "teal"); tube([(x, 122), (x, 98)], 5, C4[k], -2, smooth=0, cap=False); x < 166 and tube([(x, 98), (x, 74)], 5, C4[(k + 2) % 4], -2, smooth=0, cap=False)
    blob(182, 96, 40, 44, "purple", 26, 3, .16, h=-14)
@term("chromatid")
def f():
    tube([(72 + 6 * math.sin(t * 2), 88 + t * 60) for t in [i / 8 - 1 for i in range(17)]], 21, "blue", wob=.35); chroma(232, 88, 122, 22, "blue", "lblue")
# ---------------------------------------------------------------- proteins
@term("peptide")
def f():
    p = [(38 + 41 * i, 92 + (13 if i % 2 else -13)) for i in range(7)]; tube(p, 7, "grey", -5, smooth=0)
    for q, c in zip(p, ("blue", "green", "orange", "purple", "yellow", "teal", "red")): ball(*q, 17, c)
@term("dimer")
def f():
    blob(56, 88, 32, 34, "blue", 30, 2, .16); blob(200, 88, 32, 34, "blue", 30, 2, .16); blob(254, 90, 32, 34, "green", 30, 5, .16)
@term("conformation")
def f(): pump(82, 88, True); pump(238, 88, False); ball(82, 58, 11, "yellow", 14); ball(238, 122, 11, "yellow", 14)
def enz(x, y, r=46, col="blue"):
    a = [math.radians(-50 + 280 * k / 40) for k in range(41)]
    slab([(x + r * math.cos(q), y + r * math.sin(q)) for q in a] + [(x, y - r * .1)], 40, col, 0, 2.5)
def sub(x, y, s=1., col="yellow", part=0):
    A, B, D, M_ = (x - 25 * s, y - 30 * s), (x + 25 * s, y - 30 * s), (x, y), (x, y - 30 * s)
    slab([A, B, D] if not part else [A, M_, D] if part < 0 else [M_, B, D], 24, col, 4, 5)
@term("enzyme")
def f():
    enz(58, 106, 42); sub(58, 64, .95); enz(164, 106, 42); sub(164, 94, .95); enz(270, 106, 42); sub(258, 58, .95, part=-1); sub(284, 58, .95, "orange", 1)
@term("inhibitor")
def f():
    enz(160, 108, 50); sub(160, 96, 1.15, "red"); sub(258, 66, 1.05)
@term("phosphorylation")
def f(): blob(66, 90, 42, 38, "blue", 34, 4, .16); blob(250, 90, 46, 34, "blue", 34, 4, .22); ball(286, 56, 15, "orange", 20)
@term("protease")
def f():
    chain("M16 92C50 70 84 112 124 92", 8.5, "red"); chain("M196 92C236 72 268 112 304 90", 8.5, "red"); blob(160, 58, 27, 27, "green", 24, 3, .16, rot=0); slab([(146, 74), (174, 74), (160, 112)], 16, "green", 6, 4)
@term("receptor")
def f():
    mem(14, 122, 292, 56, holes=((160, 13),)); tube([(160, 158), (160, 76)], 13, "purple", 6); tube([(136, 40), (140, 58), (160, 76), (180, 58), (184, 40)], 13, "purple", 6); ball(160, 46, 14, "yellow", 8)
@term("collagen")
def f():
    for k, c in enumerate(("blue", "green", "orange")): tube([(14 + 292 * i / 160, 88 + 17 * math.cos(2 * math.pi * k / 3 + i * .13), 17 * math.sin(2 * math.pi * k / 3 + i * .13)) for i in range(161)], 17, c, smooth=0)
# ---------------------------------------------------------------- inside the cell
@term("cell")
def f():
    bowl(ell(160, 90, 144, 80), 74, 9, "teal", "lteal"); nucleus(118, 88, 36, -14); mito(222, 58, 28, 15, -8, 12); mito(196, 132, 26, 14, -8, -10)
    golgi(236, 106, .42, 4, H=95, gap=30, h=-10); ball(54, 104, 11, "green", -10)
@term("vesicle")
def f():
    ring_lipids(160, 90, 66, "head", full=True); ring_lipids(160, 90, 38, "head", out=False, full=False)
    balls(((150, 84), (170, 80), (160, 100), (178, 98), (143, 101)), 7, "green", 6)
@term("vacuole")
def f():
    bowl(rr(24, 16, 272, 142, 20), 60, 12, "green", "lgreen"); blob(180, 88, 88, 48, "lblue", 26, 2, .05, h=-26); nucleus(66, 110, 24, -16, tangle=("blue", "red"))
    for x, y in ((66, 50), (100, 38)): blob(x, y, 14, 9, "4c9a5b", 9, 1, .08, h=-12)
@term("chloroplast")
def f():
    bowl(ell(160, 90, 136, 66), 60, 8, "green", "lgreen")
    for x, n, y in ((82, 4, 104), (130, 6, 116), (182, 5, 112), (232, 4, 106)): [cyl(x, y - i * 9, 20, 7, "4c9a5b", tilt=28, h=-8 + i) for i in range(n)]
    tube([(82, 98), (232, 98)], 4, "green", -22)
@term("microvilli")
def f():
    for i, x in enumerate((14, 114, 214)):
        bowl(rr(x, 62, 94, 104, 14), 40, 7, "teal", "lteal"); ball(x + 47, 126, 17, "purple", -12)
        for k in range(8): tube([(x + 10 + k * 10.6, 64), (x + 10 + k * 10.6, 32)], 6.5, "teal", 0)
@term("ecm")
def f():
    r = random.Random(3)
    for i in range(13): x = -10 + i * 26; y = 104 + r.random() * 56; tube([(max(8, x - 50), y + r.random() * 30 - 15, -i * 2), (min(312, x + 74), y + r.random() * 34 - 17, -i * 2)], 5.5, ("orange", "lorange", "yellow")[i % 3])
    bowl(rr(56, 12, 208, 74, 34), 36, 7, "teal", "lteal"); ball(150, 48, 17, "purple", -12)
    for x in (112, 208): tube([(x, 62), (x, 112)], 8, "blue", 8)
@term("peroxisome")
def f(): bowl(ell(160, 90, 68, 68), 60, 8, "green", "lgreen"); box(134, 66, 52, 48, 7, "yellow", 34, -22, 6)
@term("polymerization")
def f(): actin(20, 216, 90, 15); ball(256, 62, 15, "red"); ball(292, 104, 15, "red")
@term("spindle")
def f():
    for y in (34, 66, 118, 150):
        for e in (-1, 1): tube([(160 + e * 134, 92, -6), (160 + e * 82, 92 + (y - 92) * .72, -6), (160 + e * 12, y, -6)], 3.6, "green")
    for e in (-1, 1): ball(160 + e * 136, 92, 12, "orange")
    for y in (34, 66, 118, 150): turned(lambda: chroma(160, y, 34, 9, "purple", "lpurple"), (160, y), 0)
# ---------------------------------------------------------------- living things
@term("phage")
def f():
    v, g = ico(1); R = Matrix.Rotation(.36, 3, "Y") @ Matrix.Rotation(.2, 3, "X"); link(mesh([R @ Vector((p.x * 34, p.y * 40, p.z * 34)) * S for p in v], g, "purple", smooth=False), P(160, 48))
    helix(160, 86, 160, 134, 7, 5, "blue", "lblue", 5, rung=None); cyl(160, 110, 6, 50, "blue"); cyl(160, 137, 16, 6, "grey", tilt=20)
    for e in (-1, 1):
        for w, h in ((58, 14), (34, -14)): tube([(160 + e * 8, 137, h), (160 + e * w * .72, 108, h), (160 + e * w, 158, h)], 3.6, "grey", smooth=0)
    tube([(20, 166), (300, 166)], 7, "yellow", -8)
@term("macrophage")
def f():
    blob(112, 92, 78, 62, "teal", 44, 3, .3, 1.5); tube([(160, 56), (206, 38), (240, 50)], 26, "teal", 0); tube([(160, 126), (208, 146), (242, 130)], 26, "teal", 0); ball(92, 92, 23, "purple", 34)
    for x, y, a in ((214, 82, 20), (226, 104, -15), (286, 80, 60)): q = math.radians(a); tube([(x - 13 * math.cos(q), y - 13 * math.sin(q)), (x + 13 * math.cos(q), y + 13 * math.sin(q))], 13, "orange", 10)
@term("neuron")
def f():
    blob(62, 88, 28, 27, "yellow", 24, 2, .2); ball(62, 88, 11, "purple", 20)
    for d in ("M46 70C36 50 24 46 14 30", "M54 64C54 44 46 34 50 16", "M44 100C30 112 22 116 12 136", "M56 112C54 130 60 142 52 160", "M34 86C24 86 18 82 6 84"): tube(d, 7, "yellow", -2)
    tube("M84 90C130 104 170 76 262 90", 9, "yellow", -2)
    for y in (48, 90, 132): tube([(258, 90), (276, 90 + (y - 90) * .55), (292, y)], 6, "yellow", -2); ball(296, y, 9, "yellow")
@term("rbc")
def f():
    K = 64; pr = [(0, 5), (.25, 5.6), (.5, 9), (.72, 12.5), (.88, 11.5), (.97, 7), (1, 0)]; pr = [(a, b) for a, b in pr] + [(a, -b) for a, b in pr[-2::-1]]; cu = [Vector((a * 46, b)) for a, b in pr]
    for _ in range(3): cu = [cu[0]] + [z for a, b in zip(cu, cu[1:]) for z in (a * .75 + b * .25, a * .25 + b * .75)] + [cu[-1]]
    vs = [Vector((c.x * math.cos(2 * math.pi * k / K), c.x * math.sin(2 * math.pi * k / K), c.y)) * S for c in cu for k in range(K)]; n = len(cu)
    fs = [(i * K + k, (i + 1) * K + k, (i + 1) * K + (k + 1) % K, i * K + (k + 1) % K) for i in range(n - 1) for k in range(K)]; me = mesh(vs, fs, "red")
    for x, y, a, b, s in ((80, 76, -35, 20, 1.), (190, 98, -62, -12, 1.), (270, 62, -10, 30, .8)): o = link(me, P(x, y)); o.rotation_euler = (math.radians(a), math.radians(b), 0); o.scale = (s,) * 3
@term("coa")
def f():
    for y, load in ((46, False), (128, True)):
        blob(52, y, 30, 24, "purple", 24, 3, .15); tube([(80, y), (110, y - 7), (140, y + 7), (170, y - 7), (200, y)], 10, "teal", -4)
        ball(214, y, 15, "yellow", 4)
        if load: tube([(214, y), (292, y)], 5, "grey", -6, smooth=0); ball(252, y, 14, EL["C"]); ball(286, y, 14, EL["C"])
        else: tube([(214, y), (244, y)], 5, "grey", -6, smooth=0); ball(243, y, 10, "white")
# ---------------------------------------------------------------- terms that have their own chapter
@term("lysosome")
def f():
    bowl(ell(160, 86, 76, 72), 66, 9, "red", "lred"); blob(86, 86, 16, 22, "purple", 20, 1, .15, h=6); r = random.Random(1)
    for i, p in enumerate(((148, 50), (186, 58), (126, 80), (196, 98), (158, 122), (124, 114))): blob(*p, 11, 9.5, "orange", 10, i, .25, h=-18, sub=4)
    for i in range(12): a = r.random() * 6.28; q = 50 * r.random() ** .5; ball(160 + q * math.cos(a), 86 + q * math.sin(a), 3.6, "yellow", -8)
@term("autophagy")
def f():
    bowl(ell(92, 84, 66, 66), 56, 6, "green", "lgreen"); bowl(ell(92, 84, 55, 55), 48, 5, "green", "lgreen", -4); mito(92, 84, 37, 21); blob(260, 84, 34, 34, "red", 32, 2, .07)
@term("symporter")
def f():
    mem(10, 100, 300, 58, holes=((86, 30), (234, 30)))
    for x, c in ((86, "purple"), (234, "orange")):
        for e in (-1, 1): blob(x + e * 17, 97, 19, 40, c, 24, x + e, .13, rot=8 * e)
    for x, y, c in ((74, 34, "yellow"), (98, 34, "green"), (222, 34, "yellow"), (246, 160, "green")): ball(x, y, 8, c, 40)
@term("diffusion")
def f():
    mem(10, 104, 300, 58, holes=((234, 30),))
    for e in (-1, 1): blob(234 + e * 17, 101, 19, 40, "teal", 24, 5 + e, .13, rot=8 * e)
    balls(((50, 34), (72, 22), (90, 38), (108, 24), (80, 160)), 6.5, "red", 30)
    for x, y in ((206, 32), (234, 22), (262, 34), (234, 162)): turned(lambda: hexslab(x, y, 10, "orange", 30), (x, y), 0)
@term("porin")
def f():
    mem(10, 100, 300, 58, holes=((160, 40),)); cyl(160, 96, 38, 62, "teal", tilt=30, hole=22)
    balls(((130, 26), (160, 20), (188, 30), (146, 40), (174, 166)), 6.5, "orange", 40)
@term("translocator")
def f():
    mem(10, 100, 300, 58, holes=((160, 34),))
    for e in (-1, 1): blob(160 + e * 22, 97, 19, 40, "blue", 24, 3 + e, .13)
    chain("M96 28C130 14 160 30 160 60V136C160 160 184 166 214 156", 7, "red", 26)
@term("fattyacid")
def f(): fatty(66, 40, 14); fatty(66, 104, 13, 6)
@term("triglyceride")
def f():
    tube("M78 42V138", 9, "orange")
    for y in (42, 90, 138):
        ball(78, y, 15, "orange"); ball(98, y, 9, "red", 6)
        for k in range(13): ball(112 + k * 13, y + (5 if k % 2 else -5), 8, "blue"); ball(112 + k * 13, y + (12 if k % 2 else -12), 4.5, "white", 5)
@term("chromatin")
def f():
    pts = []
    for i in range(6):
        x, y = 30 + i * 25, 74 if i % 2 else 104; ball(x, y, 12, "orange")
        pts += [(x + 14 * math.cos(q), y + 14 * math.sin(q) * .5, 14 * math.sin(q + 1.6)) for q in [k * .5 - 2 for k in range(18)]]
    tube([(12, 90)] + pts + [(176, 90)], 4, "blue", smooth=1); chroma(262, 88, 118, 22, "purple", "purple")
@term("lamin")
def f():
    bowl(ell(160, 86, 118, 74), 66, 9, "purple", "lpurple"); r = random.Random(2)
    for k in range(3): tube([(160 + (104 - 3 * k) * math.cos(a), 86 + (60 - 3 * k) * math.sin(a), -4 - 7 * k + 3 * math.sin(a * 9 + k * 2)) for a in [i * 2 * math.pi / 90 for i in range(91)]], 4.5, "green", smooth=0)
    chrom_tangle(160, 86, 66, 36, "blue", 5, 3, 80, -14, 24); chrom_tangle(160, 86, 66, 36, "red", 5, 6, 60, -14, 24)
@term("promoter")
def f(): ladder(12, 308, 76, 104, "blue", "orange"); box(54, 62, 76, 56, 12, "green", 34, bev=8); blob(92, 58, 34, 25, "purple", 28, 2, .15, h=10)
@term("tfactor")
def f():
    ladder(12, 308, 86, 114, "blue", "orange"); box(120, 72, 72, 56, 12, "green", 34, bev=8); blob(162, 60, 34, 25, "purple", 28, 2, .15, h=10)
    blob(66, 82, 22, 27, "yellow", 24, 4, .2, h=8); blob(108, 72, 17, 20, "teal", 22, 5, .2, h=14)
@term("ubiquitin")
def f():
    blob(66, 96, 38, 36, "orange", 32, 4, .18); folded(136, 98, 33, "red", 7.5, 4, 40); balls(((158, 62), (178, 47), (200, 38), (223, 36)), 11, "yellow", 6)
@term("proteasome")
def f():
    proteasome(160, 96, 1.05); chain("M40 26C80 6 120 40 150 14C158 8 160 20 160 34", 5.5, "red", 4)
    for x, y in ((214, 142), (240, 124), (246, 154)): chain(f"M{x} {y}q10 -7 22 0", 5, "red", 6)
@term("adaptor")
def f(): blob(66, 86, 40, 38, "blue", 34, 2, .16); blob(254, 86, 40, 38, "green", 34, 6, .16); blob(160, 86, 56, 19, "yellow", 20, 3, .12, h=8)

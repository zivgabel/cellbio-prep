"""Molecules for the glossary, atom by atom (used by Blender for the picture and by build.py for the letters on the atoms).
Coordinates: bond length 1, y up. Element codes: C O N P S H, "O-" = charged oxygen, "R" = side chain, "X" = the rest of a bigger molecule."""
import math
def hexa(cx, cy, a0=30, r=1.0): return [(cx + r * math.cos(math.radians(a0 + 60 * k)), cy + r * math.sin(math.radians(a0 + 60 * k))) for k in range(6)]
class Mol:
    def __init__(s): s.a = []; s.b = []
    def at(s, el, x, y, z=0): s.a.append((el, x, y, z)); return len(s.a) - 1
    def on(s, i, el, ang, L=1.0, o=1, z=0):
        """new atom bonded to atom i, in direction ang (degrees)"""
        _, x, y, zz = s.a[i]; j = s.at(el, x + L * math.cos(math.radians(ang)), y + L * math.sin(math.radians(ang)), zz + z); s.b.append((i, j, o)); return j
    def bond(s, i, j, o=1): s.b.append((i, j, o))
    def ring(s, els, pts, dbl=()):
        q = [s.at(e, *p) for e, p in zip(els, pts)]
        for k in range(len(q)): s.bond(q[k], q[(k + 1) % len(q)], 2 if k in dbl else 1)
        return q
    def oh(s, i, ang, bend=60): o = s.on(i, "O", ang, .95); s.on(o, "H", ang + bend, .72); return o
def phosphates(m, start, ang, n):
    """chain of n phosphates hanging on oxygen `start`"""
    o = start
    for k in range(n):
        p = m.on(o, "P", ang, 1.05); m.on(p, "O", ang - 90, 1.0, 2); m.on(p, "O-", ang + 90, 1.0)
        o = m.on(p, "O-" if k == n - 1 else "O", ang, 1.05)
def sugar5(m, c1, deoxy, ph=0):
    """ribose ring to the lower left of position c1; returns the index of C1'"""
    r = .85; cx, cy = c1[0] - r * math.cos(math.radians(18)), c1[1] - r * math.sin(math.radians(18))
    p = [(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in (90, 18, -54, -126, 162)]
    q = m.ring(["O", "C", "C", "C", "C"], p); c5 = m.on(q[4], "C", 118); o5 = m.on(c5, "O", 180)
    m.on(q[2], "H" if deoxy else "O", -75, .75 if deoxy else .95) if deoxy else m.oh(q[2], -75)
    m.oh(q[3], -105, -60)
    if ph: phosphates(m, o5, 180, ph)
    else: m.on(o5, "H", 120, .72)
    return q[1]
def adenine(m):
    """returns N9"""
    v = hexa(0, 0); C6, C5, C4, N3, C2, N1 = [m.at(e, *v[k]) for e, k in (("C", 1), ("C", 2), ("C", 3), ("N", 4), ("C", 5), ("N", 0))]
    for a, b, o in ((C6, N1, 2), (N1, C2, 1), (C2, N3, 2), (N3, C4, 1), (C4, C5, 2), (C5, C6, 1)): m.bond(a, b, o)
    N7, C8, N9 = m.at("N", -1.817, .809), m.at("C", -2.405, 0), m.at("N", -1.817, -.809)
    for a, b, o in ((C5, N7, 1), (N7, C8, 2), (C8, N9, 1), (N9, C4, 1)): m.bond(a, b, o)
    n = m.on(C6, "N", 90); m.on(n, "H", 30, .72); m.on(n, "H", 150, .72); return N9
def nuc(ph, deoxy):
    m = Mol(); n9 = adenine(m); c1 = sugar5(m, (-2.1, -1.8), deoxy, ph); m.bond(n9, c1); return m
def make():
    D = {}
    def new(k): D[k] = Mol(); return D[k]
    m = new("phosphate"); o = m.at("O", 0, 0); m.on(o, "X", 180, 1.05); p = m.on(o, "P", 0, 1.05); m.on(p, "O", 90, 1, 2); m.on(p, "O-", -90); m.on(p, "O-", 0)
    m = new("sulfate"); o = m.at("O", 0, 0); m.on(o, "X", 180, 1.05); p = m.on(o, "S", 0, 1.05); m.on(p, "O", 90, 1, 2); m.on(p, "O", -90, 1, 2); m.on(p, "O-", 0)
    m = new("hydroxyl"); x = m.at("X", 0, 0); o = m.on(x, "O", 0, 1.1); m.on(o, "H", 50, .8)
    m = new("carboxyl"); x = m.at("X", 0, 0); c = m.on(x, "C", 0, 1.1); m.on(c, "O", 60, 1, 2); o = m.on(c, "O", -60); m.on(o, "H", 0, .78)
    m = new("amino"); x = m.at("X", 0, 0); n = m.on(x, "N", 0, 1.1); m.on(n, "H", 55, .8); m.on(n, "H", -55, .8)
    m = new("methyl"); x = m.at("X", 0, 0); c = m.on(x, "C", 0, 1.1); [m.on(c, "H", a, .8) for a in (75, 0, -75)]
    m = new("water"); o = m.at("O", 0, 0); m.on(o, "H", -38, 1); m.on(o, "H", -142, 1)
    m = new("ethane"); c = m.at("C", 0, 0); d = m.on(c, "C", 0, 1.15); [m.on(c, "H", a, .8) for a in (105, 180, 255)]; [m.on(d, "H", a, .8) for a in (75, 0, -75)]
    m = new("ethene"); c = m.at("C", 0, 0); d = m.on(c, "C", 0, 1.05, 2); [m.on(c, "H", a, .8) for a in (120, 240)]; [m.on(d, "H", a, .8) for a in (60, -60)]
    m = new("glycerol"); a = m.at("C", 0, 1.05); b = m.at("C", 0, 0); c = m.at("C", 0, -1.05); m.bond(a, b); m.bond(b, c)
    for q in (a, b, c): m.oh(q, 0, 45); m.on(q, "H", 180, .75)
    m.on(a, "H", 90, .75); m.on(c, "H", -90, .75)
    m = new("glucose"); q = m.ring(["O", "C", "C", "C", "C", "C"], [hexa(0, 0, 60)[k] for k in (0, 5, 4, 3, 2, 1)])  # O5 C1 C2 C3 C4 C5, clockwise
    m.oh(q[1], 0, 60); m.oh(q[2], -60, 60); m.oh(q[3], -120, -60); m.oh(q[4], 180, -60); c6 = m.on(q[5], "C", 120); m.oh(c6, 180, -60)
    m = new("fructose"); q = m.ring(["O", "C", "C", "C", "C"], [(.85 * math.cos(math.radians(t)), .85 * math.sin(math.radians(t))) for t in (90, 18, -54, -126, 162)])  # O5 C2 C3 C4 C5, clockwise
    c1 = m.on(q[1], "C", 62); m.oh(c1, 0, 60); m.oh(q[1], -20, -60); m.oh(q[2], -65, 60); m.oh(q[3], -115, -60); c6 = m.on(q[4], "C", 118); m.oh(c6, 180, -60)
    for k, up in (("glucose_side", 0), ("mannose_side", 1)):  # ring seen from the side (Haworth): up / down is real; the two differ only at C2
        m = new(k); q = m.ring(["O", "C", "C", "C", "C", "C"], [(.35, .95, -.3), (2.1, 0), (1.05, -.95, .3), (-.55, -.95, .3), (-1.95, 0), (-1.05, .95, -.3)])
        m.oh(q[1], -90, 60); m.oh(q[2], 90 if up else -90, 75 if up else -60); m.oh(q[3], 90, 75); m.oh(q[4], -90, 60); c6 = m.on(q[5], "C", 90); m.oh(c6, 180, -60)
    for k, dx in ((True, 0), (False, 0)):
        m = new("deoxyribose" if k else "ribose"); c = sugar5(m, (0, 0), k); m.oh(c, 30, 40)
    for k, args in (("nucleotide", (1, True)), ("atp", (3, False))): D[k] = nuc(*args)
    m = new("adenine"); n = adenine(m); m.on(n, "X", -110, .95)
    m = new("cytosine"); v = hexa(0, 0); N1, C2, N3, C4, C5, C6 = [m.at(e, *v[k]) for e, k in (("N", 4), ("C", 5), ("N", 0), ("C", 1), ("C", 2), ("C", 3))]
    for a, b, o in ((N1, C2, 1), (C2, N3, 1), (N3, C4, 2), (C4, C5, 1), (C5, C6, 2), (C6, N1, 1)): m.bond(a, b, o)
    m.on(C2, "O", -30, 1, 2); n = m.on(C4, "N", 90); m.on(n, "H", 30, .72); m.on(n, "H", 150, .72); m.on(N1, "X", -90, .95)
    m = new("benzene"); v = hexa(0, 0); q = m.ring("CCCCCC", v, (0, 2, 4)); [m.on(q[k], "H", 30 + 60 * k, .75) for k in range(6)]
    m = new("butane"); q = [m.at("C", .9 * k, .25 if k % 2 else -.25) for k in range(4)]; [m.bond(q[k], q[k + 1]) for k in range(3)]
    for k in range(4): u = 90 if k % 2 else -90; m.on(q[k], "H", u + 28, .75, z=.3); m.on(q[k], "H", u - 28, .75, z=-.3)
    m.on(q[0], "H", 150, .75); m.on(q[3], "H", -30, .75)
    m = new("urea"); c = m.at("C", 0, 0); m.on(c, "O", 90, 1, 2)
    for a, h in ((-30, (-90, 30)), (210, (-90, 150))): n = m.on(c, "N", a); [m.on(n, "H", x, .75) for x in h]
    s3 = math.sqrt(3); m = new("steroid"); I = {}
    def pt(x, y):
        k = (round(x, 2), round(y, 2))
        if k not in I: I[k] = m.at("C", x, y)
        return I[k]
    done = set()
    def rg(P):
        q = [pt(*p) for p in P]
        for a, b in zip(q, q[1:] + q[:1]):
            if frozenset((a, b)) not in done: done.add(frozenset((a, b))); m.bond(a, b)
    rg(hexa(0, 0)); rg(hexa(s3, 0)); rg(hexa(1.5 * s3, 1.5)); x = 1.5 * s3 + s3 / 2
    rg([(x, 1), (x + .951, 1 - .309), (x + 1.539, 1.5), (x + .951, 2.309), (x, 2)])
    m = new("acetylcoa"); a = m.at("C", 0, 0); [m.on(a, "H", t, .8) for t in (120, 180, 240)]; b = m.on(a, "C", 0, 1.05); m.on(b, "O", 90, 1, 2); s = m.on(b, "S", -30, 1.2); m.on(s, "X", 25, 1.2)
    m = new("pyruvate"); a = m.at("C", 0, 0); [m.on(a, "H", t, .8) for t in (120, 180, 240)]; b = m.on(a, "C", 0, 1.05); m.on(b, "O", 90, 1, 2); c = m.on(b, "C", 0, 1.1); m.on(c, "O", 60, 1, 2); m.on(c, "O-", -60)
    m = new("aminoacid"); c = m.at("C", 0, 0); n = m.on(c, "N", 180, 1.1); m.on(n, "H", 120, .78); m.on(n, "H", 240, .78); m.on(c, "H", 90, .8); m.on(c, "R", -90, 1.25)
    k = m.on(c, "C", 0, 1.1); m.on(k, "O", 60, 1, 2); o = m.on(k, "O", -60); m.on(o, "H", 0, .78)
    return D
M = make()
# picture name -> [(molecule, centre x, centre y, px per bond)]
PLACE = {k: [(k, 160, y, s)] for k, y, s in (("phosphate", 95, 46), ("sulfate", 95, 46), ("hydroxyl", 95, 62), ("carboxyl", 92, 52), ("amino", 95, 56), ("methyl", 95, 56), ("glycerol", 95, 41),
         ("glucose", 92, 32), ("nucleotide", 90, 25), ("atp", 88, 24), ("urea", 92, 44), ("steroid", 88, 34), ("acetylcoa", 92, 48), ("pyruvate", 84, 46), ("aminoacid", 88, 42))}
PLACE.update(covalent=[("water", 160, 88, 66)], doublebond=[("ethane", 82, 85, 36), ("ethene", 240, 85, 40)], pentoses=[("ribose", 80, 84, 27), ("deoxyribose", 238, 84, 27)],
             fructose=[("glucose", 80, 84, 25), ("fructose", 240, 84, 25)], mannose=[("glucose_side", 80, 86, 28), ("mannose_side", 240, 72.7, 28)], bases=[("adenine", 95, 88, 33), ("cytosine", 246, 88, 33)], oils=[("benzene", 80, 85, 33), ("butane", 232, 85, 34)])
RAD = {"H": .27, "P": .43, "S": .43, "R": .55, "X": .5}
def placed(name):
    """[(atoms [(el, x, y, h, r)], bonds, scale)] in picture pixels, y down"""
    out = []
    for k, cx, cy, s in PLACE[name]:
        m = M[k]; xs = [a[1] for a in m.a]; ys = [a[2] for a in m.a]; mx, my = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
        out.append(([(e, cx + (x - mx) * s, cy - (y - my) * s, z * s, RAD.get(e[0], .36) * s) for e, x, y, z in m.a], m.b, s))
    return out
def letters(name):
    """SVG letters on the atoms (ready markup, not macros)"""
    return "".join(f'<text class="at {"d" if e in "HSX" else ""}" x="{x:.1f}" y="{y + r * .42:.1f}" text-anchor="middle" style="font-size:{max(7.5, r * 1.15):.1f}px">{e.replace("-", "⁻")}</text>'
                   for at, _, s in placed(name) for e, x, y, h, r in at if e != "X" and r > 6.2)

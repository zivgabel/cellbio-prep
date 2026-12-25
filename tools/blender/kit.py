"""Small modelling kit for the figures. Coordinates are the SVG ones: x right, y down, h towards the viewer (all in svg px)."""
import bpy, math, random, re
from mathutils import Vector, Matrix, noise
S = .02
C = dict(blue="3f7fc4", green="4c9a5b", orange="e08a2e", red="cf4a45", purple="8a63b8", yellow="e8c02f", grey="9aa3ae", teal="2f9a9e",
         head="d9663f", tail="e0b860", white="eef0f3", sand="ecd3a8", lred="e58f86", lblue="9cc3ea", lgreen="a4d3a8", lpurple="c3abdf", lorange="f2c48c",
         lyellow="f3e19a", lteal="93d0d2", lgrey="cdd3da", dark="4a5160", pink="eba5a8")
def lin(h):
    v = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    return [c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4 for c in v] + [1]
_m = {}
def mat(col, a=1., rough=.42):
    k = (col, a, rough)
    if k not in _m:
        m = bpy.data.materials.new(str(k)); m.use_nodes = True
        b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
        b.inputs["Base Color"].default_value = lin(C.get(col, col)); b.inputs["Roughness"].default_value = rough
        b.inputs["Alpha"].default_value = a
        b.inputs["Coat Weight"].default_value = .25; b.inputs["Coat Roughness"].default_value = .25
        _m[k] = m
    return _m[k]
def P(x, y, h=0): return Vector((x * S, -y * S, h * S))
def link(me, loc=(0, 0, 0), name="o"):
    o = bpy.data.objects.new(name, me); o.location = loc; bpy.context.scene.collection.objects.link(o); return o
def mesh(vs, fs, col, a=1., smooth=True, sharp=None, rough=.42):
    me = bpy.data.meshes.new("m"); me.from_pydata([tuple(v) for v in vs], [], fs); me.materials.append(mat(col, a, rough))
    if smooth: me.shade_smooth()
    if sharp: me.set_sharp_from_angle(angle=math.radians(sharp))
    me.validate(); me.update(); return me
# ---------------------------------------------------------------- spheres and blobs
_ico = {}
def ico(n):
    if n not in _ico:
        import bmesh
        b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=n, radius=1); b.verts.ensure_lookup_table()
        _ico[n] = ([v.co.copy() for v in b.verts], [[v.index for v in f.verts] for f in b.faces]); b.free()
    return _ico[n]
_sph = {}
def ball(x, y, r, col, h=0, a=1.):
    k = (col, a)
    if k not in _sph: v, f = ico(4); _sph[k] = mesh(v, f, col, a)
    o = link(_sph[k], P(x, y, h)); o.scale = (r * S,) * 3; return o
def balls(pts, r, col, h=0):
    for p in pts: ball(p[0], p[1], r, col, p[2] if len(p) > 2 else h)
def blob(x, y, rx, ry, col, rz=None, seed=0, amp=.16, freq=2.1, h=0, a=1., rot=0, sub=5):
    """bumpy protein-like body"""
    v, f = ico(sub); off = Vector((seed * 7.3, seed * 3.1, seed * 1.7)); rz = rz or min(rx, ry); R = Matrix.Rotation(-math.radians(rot), 3, "Z"); m = min(rx, ry, rz); g = [Vector((p.x * rx, p.y * ry, p.z * rz)) * (freq / m * .8) for p in v]
    vs = [R @ Vector((p.x * rx, p.y * ry, p.z * rz)) * S * (1 + amp * (noise.noise(e + off) + .35 * noise.noise(e * 2.6 + off)) * m / max(m, (p.x**2 * rx**2 + p.y**2 * ry**2 + p.z**2 * rz**2) ** .5)) for p, e in zip(v, g)]
    return link(mesh(vs, f, col, a), P(x, y, h))
# ---------------------------------------------------------------- svg paths
def arc(x0, y0, rx, ry, phi, fa, fs, x, y, n=24):
    phi = math.radians(phi); c, s = math.cos(phi), math.sin(phi); dx, dy = (x0 - x) / 2, (y0 - y) / 2
    a, b = c * dx + s * dy, -s * dx + c * dy; l = a * a / rx / rx + b * b / ry / ry
    if l > 1: rx *= l ** .5; ry *= l ** .5
    q = max(0, (rx*rx*ry*ry - rx*rx*b*b - ry*ry*a*a) / (rx*rx*b*b + ry*ry*a*a)) ** .5 * (-1 if fa == fs else 1)
    cx_, cy_ = q * rx * b / ry, -q * ry * a / rx; cx, cy = c*cx_ - s*cy_ + (x0+x)/2, s*cx_ + c*cy_ + (y0+y)/2
    t0 = math.atan2((b - cy_) / ry, (a - cx_) / rx); t1 = math.atan2((-b - cy_) / ry, (-a - cx_) / rx); d = t1 - t0
    if fs and d < 0: d += 2 * math.pi
    if not fs and d > 0: d -= 2 * math.pi
    return [(cx + c*rx*math.cos(t0+d*i/n) - s*ry*math.sin(t0+d*i/n), cy + s*rx*math.cos(t0+d*i/n) + c*ry*math.sin(t0+d*i/n)) for i in range(1, n+1)]
def svg(d, n=16):
    """path data -> list of (points, closed)"""
    tk = re.findall(r"[MmLlHhVvCcSsQqTtAaZz]|-?(?:\d*\.\d+|\d+\.?)", d); out = []; cur = []; x = y = 0; i = 0; cmd = ""; ctl = None
    while i < len(tk):
        if tk[i].isalpha(): cmd = tk[i]; i += 1
        c = cmd.upper(); rel = cmd.islower()
        def take(k):
            nonlocal i
            v = [float(t) for t in tk[i:i+k]]; i += k; return v
        def ab(v): return [(v[j] + (x if rel else 0), v[j+1] + (y if rel else 0)) for j in range(0, len(v), 2)]
        if c == "Z": out.append((cur, True)); x, y = cur[0]; cur = []; ctl = None; continue
        if c == "M":
            if cur: out.append((cur, False))
            (x, y), = ab(take(2)); cur = [(x, y)]; cmd = "l" if rel else "L"; ctl = None; continue
        if not cur: cur = [(x, y)]
        if c == "L": (x, y), = ab(take(2)); cur.append((x, y)); ctl = None
        elif c == "H": v, = take(1); x = v + (x if rel else 0); cur.append((x, y)); ctl = None
        elif c == "V": v, = take(1); y = v + (y if rel else 0); cur.append((x, y)); ctl = None
        elif c in "CS":
            if c == "C": a, b, e = ab(take(6))
            else: b, e = ab(take(4)); a = (2*x - ctl[0], 2*y - ctl[1]) if ctl else (x, y)
            for k in range(1, n+1):
                t = k/n; u = 1-t; cur.append(tuple(u**3*p + 3*u*u*t*q + 3*u*t*t*r + t**3*s for p, q, r, s in zip((x, y), a, b, e)))
            ctl = b; x, y = e
        elif c in "QT":
            if c == "Q": a, e = ab(take(4))
            else: e, = ab(take(2)); a = (2*x - ctl[0], 2*y - ctl[1]) if ctl else (x, y)
            for k in range(1, n+1):
                t = k/n; u = 1-t; cur.append(tuple(u*u*p + 2*u*t*q + t*t*r for p, q, r in zip((x, y), a, e)))
            ctl = a; x, y = e
        elif c == "A":
            v = take(5); (ex, ey), = ab(take(2)); cur += arc(x, y, *v, ex, ey); x, y = ex, ey; ctl = None
    if cur: out.append((cur, False))
    return out
def resample(pts, step, closed=False):
    pts = [Vector((*p, 0)[:3]) if len(p) < 3 else Vector(p) for p in pts]
    if closed: pts = pts + [pts[0]]
    L = [0]
    for a, b in zip(pts, pts[1:]): L.append(L[-1] + (b - a).length)
    n = max(2, round(L[-1] / step)); out = []; j = 0
    for k in range(n + (0 if closed else 1)):
        t = L[-1] * k / n
        while j < len(L) - 2 and L[j+1] < t: j += 1
        s = (t - L[j]) / max(1e-9, L[j+1] - L[j]); out.append(pts[j].lerp(pts[j+1], s))
    return out
def sm(pts, k=2, closed=False):
    for _ in range(k):
        n = len(pts); pts = [p if not closed and i in (0, n-1) else (pts[i-1] + p * 2 + pts[(i+1) % n]) / 4 for i, p in enumerate(pts)]
    return pts
def tube(d, w, col, h=0, a=1., dz=None, cap=True, smooth=2, wob=0, seed=0):
    """round (or, with dz, flattened) tube of width w along path data or a point list; points may carry their own h"""
    for pts, closed in (svg(d) if isinstance(d, str) else [(d, False)]):
        p = sm(resample(pts, max(2.2, w * .3), closed), smooth, closed); n = len(p); r = w / 2; z = (dz or w) / 2; vs = []; fs = []; K = 20
        def ring(c, t, k, sc=1, sh=0):
            t = t.normalized(); up = Vector((0, 0, 1)); nn = t.cross(up)
            nn = nn.normalized() if nn.length > .05 else Vector((1, 0, 0)); b = nn.cross(t).normalized(); q = c + t * sh
            f = 1 + (wob * noise.noise(Vector((q.x * .09, q.y * .09, seed * 5.)))if wob else 0)
            for i in range(K):
                an = 2 * math.pi * i / K; e = q + (nn * math.cos(an) * r + b * math.sin(an) * z) * sc * f; vs.append(P(e.x, e.y, e.z + h))
        T = [(p[(i+1) % n] - p[i-1]) if closed or 0 < i < n-1 else (p[1] - p[0] if i == 0 else p[-1] - p[-2]) for i in range(n)]
        cs = [math.radians(x) for x in (75, 55, 35, 15)]
        if not closed and cap:
            for x in cs: ring(p[0], T[0], 0, math.cos(x), -r * math.sin(x))
        for i in range(n): ring(p[i], T[i], i)
        if not closed and cap:
            for x in reversed(cs): ring(p[-1], T[-1], 0, math.cos(x), r * math.sin(x))
        m = len(vs) // K
        for i in range(m if closed else m - 1):
            for j in range(K): q = (i + 1) % m; fs.append((i*K+j, i*K+(j+1) % K, q*K+(j+1) % K, q*K+j))
        if not closed: fs += [tuple(range(K))[::-1], tuple(range((m-1)*K, m*K))]
        o = link(mesh(vs, fs, col, a))
    return o
def beads(d, r, col, h=0, step=None, cols=None):
    for pts, closed in (svg(d) if isinstance(d, str) else [(d, False)]):
        for i, p in enumerate(resample(pts, step or r * 1.75, closed)): ball(p.x, p.y, r, cols[i % len(cols)] if cols else col, h + p.z)
# ---------------------------------------------------------------- slabs
def slab(d, dz, col, h=0, bev=5, a=1., rough=.42):
    """filled outline, dz thick, rounded edges; h is the middle"""
    cu = bpy.data.curves.new("s", "CURVE"); cu.dimensions = "2D"; cu.fill_mode = "BOTH"; cu.bevel_depth = bev * S; cu.bevel_resolution = 5
    cu.extrude = max(0, dz / 2 - bev) * S; cu.offset = -bev * S
    for pts, _ in (svg(d) if isinstance(d, str) else [(d, True)]):
        if (Vector(pts[0]) - Vector(pts[-1])).length < .01: pts = pts[:-1]
        s = cu.splines.new("POLY"); s.points.add(len(pts) - 1); s.use_cyclic_u = True
        for q, p in zip(s.points, pts): v = P(*p); q.co = (v.x, v.y, 0, 1)
    cu.materials.append(mat(col, a, rough)); return link(cu, (0, 0, h * S))
def rr(x, y, w, h, r):
    r = min(r, w / 2 - .01, h / 2 - .01); out = []
    for cx, cy, s in ((x+w-r, y+r, -90), (x+w-r, y+h-r, 0), (x+r, y+h-r, 90), (x+r, y+r, 180)):
        out += [(cx + r * math.cos(math.radians(s + 90 * k / 8)), cy + r * math.sin(math.radians(s + 90 * k / 8))) for k in range(9)]
    return out
def ell(x, y, rx, ry, n=72): return [(x + rx * math.cos(2*math.pi*k/n), y + ry * math.sin(2*math.pi*k/n)) for k in range(n)]
def box(x, y, w, h_, r, col, dz=26, h=0, bev=5, a=1.): return slab(rr(x, y, w, h_, r), dz, col, h, min(bev, dz / 2, r * .9 or 1), a)
def sweep(o, rx=0, ry=0, rz=0, at=None):
    """turn an object about a point (x, y, h) in degrees"""
    c = P(*(at or (0, 0, 0))); M = Matrix.Translation(c) @ Matrix.Rotation(math.radians(rx), 4, "X") @ Matrix.Rotation(math.radians(ry), 4, "Y") @ Matrix.Rotation(-math.radians(rz), 4, "Z") @ Matrix.Translation(-c)
    o.matrix_world = M @ o.matrix_basis; return o
def cyl(x, y, r, L, col, ang=0, tilt=0, h=0, hole=0, a=1., r2=None):
    """solid cylinder; ang 0 = vertical on screen; tilt shows its top; r2 = lower radius"""
    r2 = r if r2 is None else r2; b = min(3, r * .3); K = 48
    prof = [(0, L/2), (r-b, L/2), (r-b*.3, L/2-b*.3), (r, L/2-b), (r2, -L/2+b), (r2-b*.3, -L/2+b*.3), (r2-b, -L/2), (0, -L/2)]
    if hole: prof = [(hole, L/2)] + prof[1:-1] + [(hole, -L/2)]
    vs = [Vector((q * math.cos(2*math.pi*k/K), z, q * math.sin(2*math.pi*k/K))) * S for q, z in prof for k in range(K)]; n = len(prof); fs = []
    for i in range(n if hole else n - 1):
        for k in range(K): j = (i + 1) % n; fs.append((i*K+k, i*K+(k+1) % K, j*K+(k+1) % K, j*K+k))
    o = link(mesh(vs, fs, col, a, sharp=50), P(x, y, h)); o.rotation_euler = (Matrix.Rotation(-math.radians(ang), 3, "Z") @ Matrix.Rotation(math.radians(tilt), 3, "X")).to_euler(); return o
# ---------------------------------------------------------------- open shells (cutaways)
def bowl(out, depth, th, col, inn=None, h=0, a=1., rim=None):
    """back half of a closed body whose outline is out (points around a centre); you look into it"""
    if isinstance(out, str): out = svg(out)[0][0]
    p = resample(out, 5, True); n = len(p); c = sum(p, Vector()) / n; K = 16
    ar = sum(p[i-1].x * p[i].y - p[i].x * p[i-1].y for i in range(n)); sg = 1 if ar > 0 else -1; q = []
    for i in range(n): t = (p[(i+1) % n] - p[i-1]).normalized(); q.append(p[i] + Vector((-t.y, t.x, 0)) * sg * th)
    def surf(pp, dep):
        vs = []
        for i in range(K + 1):
            t = math.pi / 2 * i / K; s, z = max(math.cos(t), .001) ** .8, math.sin(t)
            vs += [P(*(c + (e - c) * s).xy, h - z * dep) for e in pp]
        return vs, [(i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j) for i in range(K) for j in range(n)]
    v, f = surf(p, depth); link(mesh(v, f, col, a)); v, f = surf(q, depth - th); link(mesh(v, f, inn or col, a))
    tube([tuple((e + g) / 2)[:2] for e, g in zip(p, q)] + [tuple((p[0] + q[0]) / 2)[:2]], th * 1.06, rim or col, h, a, cap=False)
# ---------------------------------------------------------------- lipids
_lip = {}
def lipid(col, tails):
    k = (col, tails)
    if k not in _lip:
        v, f = ico(3); r = 5.7; vs = [q * r * S for q in v]; fs = list(f); nh = len(fs)
        if tails:
            for sx in (-2.3, 2.3):
                b = len(vs); K = 8; pr = [(sx + .7 * math.sin(t * 1.3 + sx), -r + 1 - t * 1.75) for t in range(7)]
                for x, y in pr: vs += [Vector((x + 1.15 * math.cos(q * math.pi / 4), y, 1.15 * math.sin(q * math.pi / 4))) * S for q in range(K)]
                fs += [(b+i*K+j, b+i*K+(j+1) % K, b+(i+1)*K+(j+1) % K, b+(i+1)*K+j) for i in range(6) for j in range(K)]
        me = mesh(vs, fs, col); me.materials.append(mat("tail"))
        for i, q in enumerate(me.polygons): q.material_index = int(i >= nh)
        _lip[k] = me
    return _lip[k]
def mem(x, y, w, depth=62, tilt=24, holes=(), col="head", col2=None, T=17):
    """bilayer seen a little from above; y is its middle at the front edge; holes = (x, half width[, 1 upper / -1 lower leaflet only])"""
    t = math.radians(tilt); g = 11.4; n = int(w / g); x += (w - (n - 1) * g) / 2; rows = int(depth / g)
    for j in range(rows):
        for i in range(n):
            px = x + i * g + (g / 2 if j % 2 and i < n - 1 else 0); d = j * g * .9
            cut = [q for q in holes if abs(px - q[0]) < q[1] and d < q[1] * 2.2 + 8]
            for s in (1, -1):
                if s < 0 and j > 1 or any(len(q) < 3 or q[2] == s for q in cut): continue
                o = link(lipid(col if s > 0 or not col2 else col2, j < 2), P(px, y - s * T * math.cos(t) - d * math.sin(t), s * T * math.sin(t) - d * math.cos(t)))
                o.rotation_euler = (t if s > 0 else t + math.pi, 0, 0)
def ring_lipids(x, y, r, col="head", out=True, h=0, tails=True, full=True):
    """cut face of a lipid shell + the heads of its back half"""
    n = int(2 * math.pi * r / 11.6)
    for i in range(n):
        a = 2 * math.pi * i / n; o = link(lipid(col, tails), P(x + r * math.cos(a), y - r * math.sin(a), h)); o.rotation_euler = (0, 0, a - math.pi / 2 + (0 if out else math.pi))
    if full:
        k = int(4 * math.pi * r * r / 125)
        for i in range(k):
            z = 1 - 2 * (i + .5) / k; q = (1 - z * z) ** .5; a = i * 2.39996
            if z < -.12: ball(x + r * q * math.cos(a), y + r * q * math.sin(a), 5.7, col, h + r * z)
# ---------------------------------------------------------------- molecules
def helix(x0, y0, x1, y1, r, turns, c1="blue", c2="red", w=5, h=0, rung=("yellow", "green", "purple", "teal"), nr=10, ph=0, rw=3):
    a, b = Vector((x0, y0, 0)), Vector((x1, y1, 0)); t = (b - a).normalized(); n = Vector((-t.y, t.x, 0)); z = Vector((0, 0, 1)); N = int(40 * turns)
    def pt(u, f): q = 2 * math.pi * turns * u + ph + f; return a.lerp(b, u) + n * r * math.cos(q) - z * r * math.sin(q)
    for f, c in ((0, c1), (2.4, c2)): tube([tuple(pt(i / N, f)) for i in range(N + 1)], w, c, h, smooth=0)
    if rung:
        for i in range(int(turns * nr)):
            u = (i + .5) / int(turns * nr); p, q = pt(u, 0), pt(u, 2.4); m = (p + q) / 2; k = i * 7 % 4
            tube([tuple(p), tuple(m)], rw, rung[k], h, smooth=0, cap=False); tube([tuple(m), tuple(q)], rw, rung[(k + 2) % 4], h, smooth=0, cap=False)
def actin(x0, x1, y, r, c1="red", c2=None, h=0, split=None):
    """two-start bead filament; beads left of split take c2"""
    n = int((x1 - x0) / (r * 1.15))
    for i in range(n):
        x = x0 + (x1 - x0) * (i + .5) / n; q = i * 2.9; ball(x, y + r * .62 * math.cos(q), r, c2 if split and x < split else c1, h + r * .62 * math.sin(q))
def mtube(x0, x1, y, R=22, c1="green", c2="teal", br=5.6, tilt=0, skip=None, h=0):
    n = int((x1 - x0) / (br * 1.75))
    for i in range(n):
        for k in range(13):
            if skip and skip(i / n, k): continue
            q = 2 * math.pi * k / 13; x = x0 + (i + .5) * (x1 - x0) / n + k / 13 * br * 1.7
            if math.sin(q) > -.75: ball(x, y + R * math.cos(q), br, c1 if (i // 1) % 2 else c2, h + R * math.sin(q))
def ribo(x, y, s=1., cl="blue", cs="lblue", seed=1, h=0, a=1., al=1.):
    """ribosome, about 84 x 78 at s=1: large subunit above, small below"""
    blob(x, y - 12*s, 41*s, 29*s, cl, 30*s, seed, .26, 2.6, h, a=a); blob(x + 2*s, y + 21*s, 37*s, 15*s, cs, 22*s, seed + 4, .26, 2.6, h + 2, a=al)
def chroma(x, y, L, w, col, col2=None, rot=0, gap=None, h=0, arms=1.):
    """metaphase chromosome: two sister chromatids joined at the centromere"""
    g = gap or w * .62; c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    for e, k in ((-1, col), (1, col2 or col)):
        pts = [(e * (g * (.55 + .75 * abs(t) ** 1.4)), t * L / 2) for t in [i / 8 - 1 for i in range(17)]]
        tube([(x + c*u - s*v, y + s*u + c*v) for u, v in pts], w, k, h, wob=.35, seed=e)
def chrom_tangle(x, y, rx, ry, col, w=4, seed=1, n=60, h=0, dz=None):
    rnd = random.Random(seed); pts = [(x, y, 0)]; dz = dz or min(rx, ry) * .5; d = Vector((1, 0, 0))
    while len(pts) < n:
        d = (d + Vector([rnd.gauss(0, .55) for _ in range(3)])).normalized(); q = Vector(pts[-1]) + d * w * 2.4
        e = Vector(((q.x - x) / rx, (q.y - y) / ry, q.z / dz))
        if e.length > .95: d = (Vector((x, y, 0)) - q).normalized(); continue
        pts.append(tuple(q))
    return tube(pts, w, col, h)
def folded(x, y, r, col, w=6, seed=3, n=46, h=0): return chrom_tangle(x, y, r, r, col, w, seed, n, h, r * .7)
def nucleus(x, y, r, h=0, pores=9, tangle=("blue", "red")):
    bowl(ell(x, y, r, r), r * .9, max(5, r * .12), "purple", "lpurple", h)
    for i in range(pores):
        a = 2 * math.pi * i / pores + .3; o = cyl(x + r * .95 * math.cos(a), y + r * .95 * math.sin(a), r * .085, r * .2, "lgrey", 90 + math.degrees(a), 0, h + 2, r * .035)
    for i, c in enumerate(tangle): chrom_tangle(x, y, r * .72, r * .72, c, max(2.4, r * .07), i + 2, 70, h - r * .1, r * .4)
def mito(x, y, rx, ry, h=0, rot=0, cr=5):
    """closed-looking small mitochondrion, cut open"""
    n0 = set(bpy.data.objects); bowl(rr(x - rx, y - ry, 2*rx, 2*ry, ry), ry * .9, max(3, ry * .16), "orange", "lorange", h)
    w = max(3., ry * .17); X = rx * .8; Y = ry * .68; pts = [(x - X, y)]
    for i in range(cr * 2 + 1):
        u = x - X * .82 + 1.64 * X * i / (cr * 2); pts += [(u, y - Y if i % 2 else y + Y)]
    tube(pts + [(x + X, y)], w, "red", h - 1, dz=ry * .7, smooth=3)
    if rot:
        for o in set(bpy.data.objects) - n0: sweep(o, rz=rot, at=(x, y, h))
def vesicle(x, y, r, col, inn=None, h=0, th=None): bowl(ell(x, y, r, r), r * .95, th or max(3.5, r * .13), col, inn, h)
def coat(x, y, r, col="green", h=0, a0=0, a1=360):
    """clathrin-like cage on the rim and behind it"""
    n = int(r * (a1 - a0) / 360 * .62)
    for i in range(n): a = math.radians(a0 + (a1 - a0) * (i + .5) / n); ball(x + r * math.cos(a), y + r * math.sin(a), 4.6, col, h)
def golgi(x, y, s=1., n=4, cols=("lorange", "f0b05e", "orange", "b86a14"), gap=36, H=150, h=0):
    for i in range(n):
        q = H * (.82 if i in (0, n-1) else 1) * s / 2; X = x + i * gap * s
        tube(f"M{X} {y-q}Q{X+22*s} {y} {X} {y+q}", 15 * s, cols[i % len(cols)], h, dz=70 * s)
        for e in (-1, 1): blob(X, y + e * q, 11 * s, 12 * s, cols[i % len(cols)], 24 * s, i, .1, h=h)
def chain(d, r=5.5, col="red", h=0, cols=None): beads(d, r, col, h, r * 1.6, cols)
def sugar(x, y, r=7, col="purple", up=-1, h=0):
    """branched sugar tree growing from (x, y) upwards (up=-1) or downwards (up=1)"""
    q = r * 1.75
    for a, b in ((0, 1), (0, 2), (-1, 2.9), (1, 2.9)): ball(x + a * q * .75, y + up * b * q, r, col, h)
def receptor(x, y, L, w, col, up=-1, h=0):
    """Y-shaped receptor: foot at y, arms open in direction up"""
    tube([(x, y), (x, y + up * L * .6)], w, col, h); g = L * .3
    tube([(x - g, y + up * L), (x - g * .8, y + up * L * .75), (x, y + up * L * .55), (x + g * .8, y + up * L * .75), (x + g, y + up * L)], w, col, h)
# ---------------------------------------------------------------- scene
FIGS = {}
def fig(name, w, h):
    def d(f): FIGS[name] = (w, h, f); return f
    return d
def setup(w, h, samples=96, k=2):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    for q in (_m, _sph, _lip): q.clear()
    s = bpy.context.scene; s.render.engine = "CYCLES"; s.cycles.samples = samples; s.cycles.use_denoising = True; s.cycles.device = "GPU"
    s.cycles.transparent_max_bounces = 24; s.render.film_transparent = True; s.render.resolution_x = w * k; s.render.resolution_y = h * k
    s.render.image_settings.file_format = "PNG"; s.render.image_settings.color_mode = "RGBA"; s.view_settings.view_transform = "Standard"
    ca = bpy.data.cameras.new("c"); ca.type = "ORTHO"; ca.ortho_scale = max(w, h) * S; ca.clip_end = 500; o = link(ca, P(w / 2, h / 2, 5000)); s.camera = o
    wo = bpy.data.worlds.new("w"); s.world = wo; wo.use_nodes = True; bg = next(n for n in wo.node_tree.nodes if n.type == "BACKGROUND"); bg.inputs[0].default_value = (.93, .96, 1, 1); bg.inputs[1].default_value = .62
    for d, e, an in (((.55, -.75, -1), 2.3, 14), ((-.8, .3, -.7), .5, 40)):
        l = bpy.data.lights.new("s", "SUN"); l.energy = e; l.angle = math.radians(an); q = link(l); q.rotation_euler = Vector(d).to_track_quat("-Z", "Y").to_euler()

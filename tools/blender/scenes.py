"""All figures, one function each; positions follow the labels in src/*.txt"""
from kit import *
import random
def ladder(x0, x1, y1, y2, c1="blue", c2="orange", w=8, h=0, step=13, rung=("yellow", "green", "purple", "teal")):
    """flat double strand"""
    tube([(x0, y1), (x1, y1)], w, c1, h); tube([(x0, y2), (x1, y2)], w, c2, h); m = (y1 + y2) / 2; n = int((x1 - x0) / step)
    for i in range(n):
        x = x0 + (i + .5) * (x1 - x0) / n; k = i * 7 % 4; tube([(x, y1), (x, m)], 4, rung[k], h - 1, smooth=0, cap=False); tube([(x, m), (x, y2)], 4, rung[(k + 2) % 4], h - 1, smooth=0, cap=False)
def vtail(x, y0, y1, kink=None, col="blue", h=0):
    n = int((y1 - y0) / 9.5); sh = 0
    for i in range(n):
        if kink and i > kink: sh += 2.6
        ball(x + (3.4 if i % 2 else -3.4) + sh, y0 + 5 + i * 9.5, 7, "teal" if kink and i in (kink, kink + 1) else col, h)
        ball(x + (9 if i % 2 else -9) + sh, y0 + 5 + i * 9.5, 3.8, "white", h + 3)
def helixrod(x, y0, y1, r, col, h=0):
    """alpha helix standing in a membrane: a rod with a ribbon wound round it"""
    n = int((y1 - y0) / 1.6); cyl(x, (y0 + y1) / 2, r * .62, y1 - y0, col, h=h)
    tube([(x + r * .78 * math.cos(i * .55), y0 + (y1 - y0) * i / n, r * .78 * math.sin(i * .55)) for i in range(n + 1)], r * .62, col, h, smooth=0)
# ================================================================= chapter 1
@fig("ch01-1", 700, 300)
def f():
    bowl(rr(30, 90, 210, 110, 55), 46, 11, "orange", "lorange")
    chrom_tangle(134, 146, 42, 26, "red", 4.5, 4, 70, -8, 14)
    r = random.Random(2)
    for i in range(26):
        a = r.random() * 6.28; q = .62 + .2 * r.random(); blob(135 + 88 * q * math.cos(a), 145 + 44 * q * math.sin(a), 4.4, 4, "purple", 4, i, .2, h=-12, sub=3)
    tube("M32 150C10 160 14 185 2 200", 4, "grey", -4)
    bowl(ell(490, 160, 185, 98), 80, 9, "teal", "lteal")
    nucleus(440, 158, 50)
    for i, y in enumerate((0, 1, 2)): tube(f"M{502+i*13} {126-i*4}q18 {32+i*4} 0 {64+i*8}", 7, "blue", -6, dz=44)
    for i in range(9): blob(531 + 8 * math.sin(i * .37), 122 + i * 9, 3.6, 3.6, "purple", 3.6, i, .2, h=15, sub=3)
    mito(592, 122, 33, 17, rot=-12); mito(388, 108, 22, 12, rot=35, cr=4)
    for i in range(4): tube(f"M{566+i*3} {182+i*9}Q592 {190+i*9} {618-i*3} {182+i*9}", 6.5, ("lorange", "f0b05e", "orange", "b86a14")[i], -4, dz=36)
    for p in ((632, 186, 6), (640, 201, 5), (556, 214, 5)): ball(*p, "orange")
    ball(392, 214, 12, "green"); ball(520, 226, 8, "green")
@fig("ch01-2", 660, 210)
def f():
    for x, y, a in ((82.5, 112.5, 25), (290, 100, 50), (530, 69, 100)):
        n = {25: 1, 50: 2, 100: 4}[a]; u = a / n
        for i in range(n):
            for j in range(n):
                for k in range(n):
                    o = box(-u/2, -u/2, u, u, 2.5, "blue" if (i + j + k) % 2 else "lblue", u, 0, 2)
                    c = Vector(((i - (n-1)/2) * u, (j - (n-1)/2) * u, (k - (n-1)/2) * u)) * S
                    R = Matrix.Rotation(math.radians(22), 4, "X") @ Matrix.Rotation(math.radians(-28), 4, "Y"); o.matrix_world = Matrix.Translation(P(x, y)) @ R @ Matrix.Translation(c) @ Matrix.Scale(.86, 4)
@fig("ch01-3", 660, 230)
def f():
    for (x, y), hs in (((150, 110), ((112, 152), (190, 152))), ((330, 150), ((380, 125), (345, 200)))):
        ball(x, y, 38, "red")
        for a, b in hs: ball(a, b, 24, "white", 10)
    for i in range(6): ball(219 + i * 13.5, 152 , 3, "grey", 10)
def fatty(x, y, n, kink=None, h=0):
    """carboxyl head + zigzag chain; carbon grey, oxygen red"""
    p = [(x, y)]; a = 0
    for i in range(n):
        if kink == i: a = 52
        s = 32 if i % 2 else -32; p.append((p[-1][0] + 15 * math.cos(math.radians(a + s)), p[-1][1] + 15 * math.sin(math.radians(a + s))))
    for i, (u, v) in enumerate(p):
        ball(u, v, 8.5, "orange" if i == 0 else "teal" if kink and i in (kink, kink + 1) else "blue", h)
        if i:
            for e in (-1, 1): ball(u, v + (9 if i % 2 == 0 else -9) * .6, 4.6, "white", h + e * 8)
    ball(x - 12, y - 8, 8, "red", h); ball(x - 12, y + 8, 8, "red", h)
@fig("ch01-4", 700, 300)
def f():
    fatty(40, 72, 13); fatty(40, 178, 12, 6)
    ring_lipids(380, 150, 74, "orange")
    r = random.Random(1)
    for i in range(22):
        a = i * 2 * math.pi / 22; tube([(380 + 62 * math.cos(a), 150 + 62 * math.sin(a), -4), (380 + 34 * math.cos(a + .1), 150 + 34 * math.sin(a + .1), -8), (380 + 12 * math.cos(a), 150 + 12 * math.sin(a), -10)], 4, "tail")
    for i, y in enumerate((100, 150, 200)):
        ball(543, y, 15, "orange"); ball(560, y, 9, "red", 6)
        for k in range(8): ball(573 + k * 12.5, y + (5 if k % 2 else -5), 8, "blue"); ball(573 + k * 12.5, y + (12 if k % 2 else -12), 4.5, "white", 5)
    tube("M543 100V200", 9, "orange")
# ================================================================= chapter 2
@fig("ch02-1", 700, 290)
def f():
    blob(120, 57, 46, 16, "purple", 18, 1, .1); ball(120, 90, 17, "red", 4); box(82, 107, 76, 22, 9, "orange", 24)
    vtail(103, 128, 240); vtail(137, 128, 240, 5)
    for p in ((350, 50), (350, 72), (350, 94), (331, 50)): ball(*p, 11.5, "green")
    box(312, 107, 76, 22, 9, "orange", 24); vtail(333, 128, 240); vtail(367, 128, 240)
    ball(570, 121, 17, "red")
    def hexa(x, y, r, n=6, a0=30): return [(x + r * math.cos(math.radians(a0 + 360 * k / n)), y + r * math.sin(math.radians(a0 + 360 * k / n))) for k in range(n)]
    for x, y, r, n, a in ((560, 149, 15, 6, 30), (585, 163, 15, 6, 30), (560, 178, 15, 6, 30), (584, 191, 13, 5, 0)): tube(hexa(x, y, r, n, a) + hexa(x, y, r, n, a)[:1], 7, "yellow", smooth=0); slab(hexa(x, y, r, n, a), 4, "lyellow", 0, 1)
    for i, p in enumerate(((588, 210), (580, 220), (588, 230), (580, 240))): ball(*p, 6.5, "blue")
@fig("ch02-2", 700, 250)
def f():
    ring_lipids(110, 120, 52)
    for i in range(18): a = i * math.pi / 9; tube([(110 + 36 * math.cos(a), 120 + 36 * math.sin(a), -4), (110 + 10 * math.cos(a), 120 + 10 * math.sin(a), -8)], 3, "tail")
    mem(250, 125, 180, 80)
    ring_lipids(580, 120, 70); ring_lipids(580, 120, 36, out=False, full=False); ball(580, 120, 27, "lblue", -12)
@fig("ch02-3", 700, 240)
def f():
    for a in ("M88 90h18", "M154 90h18", "M130 108v26", "M392 90h16", "M442 90h18", "M532 90h18", "M584 90h18"): tube(a, 7, "grey", -4)
    box(20, 68, 70, 44, 20, "blue", 34, bev=14); box(105, 68, 50, 44, 20, "grey", 34, bev=14); box(170, 68, 80, 44, 20, "red", 34, bev=14); blob(130, 150, 25, 21, "yellow", 20, 2, .12)
    box(335, 68, 60, 44, 20, "blue", 34, bev=14); ball(425, 90, 22, "yellow"); box(458, 68, 76, 44, 20, "green", 34, bev=14); ball(567, 90, 22, "yellow"); box(600, 68, 80, 44, 20, "red", 34, bev=14)
@fig("ch02-4", 700, 220)
def f():
    for i, c in enumerate(("orange", "blue", "green", "red", "purple", "yellow")): ball(26 + i * 21, 90 + (4 if i % 2 else -4), 12, c)
    n = 90; tube([(186 + 80 * i / n, 92 + 21 * math.cos(i * .29), -21 * math.sin(i * .29)) for i in range(n)], 9, "blue", dz=14, smooth=0)
    for i, x in enumerate((285, 303, 321)): slab(f"M{x-4} {118 if i%2 else 66}h8v{-34 if i%2 else 34}h6l-10 {-16 if i%2 else 16}l-10 {16 if i%2 else -16}h6z", 8, "green", 0, 2)
    chrom_tangle(440, 92, 44, 38, "purple", 9, 11, 48, dz=26)
    for i, (x, y, c) in enumerate(((597, 68, "red"), (639, 70, "blue"), (598, 107, "blue"), (639, 108, "red"))): blob(x, y, 24, 23, c, 23, i, .2, h=(i % 3) * 6)
@fig("ch02-5", 700, 260)
def f():
    mem(20, 130, 660, 74, holes=((132, 24), (302, 34), (453, 22, 1)))
    blob(132, 126, 25, 40, "blue", 25, 1, .18)
    for x, a in ((284, -4), (320, 4)): blob(x, 126, 16, 39, "teal", 22, x, .14, rot=a)
    blob(453, 108, 25, 22, "purple", 24, 3, .16); blob(560, 158, 36, 14, "green", 18, 4, .16, h=16); blob(205, 90, 28, 14, "green", 18, 5, .16, h=4)
    sugar(132, 88, 6.5, "orange"); sugar(620, 94, 6.5, "orange")
# ================================================================= chapter 3
def turned(f, at, deg):
    n0 = set(bpy.data.objects); f(); bpy.context.view_layer.update()
    for o in set(bpy.data.objects) - n0: o.matrix_world = Matrix.Translation(P(*at)) @ Matrix.Rotation(-math.radians(deg), 4, "Z") @ Matrix.Translation(-P(*at)) @ o.matrix_world
@fig("ch03-1", 700, 300)
def f():
    turned(lambda: mem(290, 145, 270, 60), (435, 145), 90)
    for p in ((330, 50), (352, 44), (556, 50)): ball(*p, 7, "green", 40)
    for p in ((330, 113), (350, 119), (512, 113)): ball(*p, 7, "blue", 40)
@fig("ch03-2", 720, 330)
def f():
    mem(20, 155, 680, 66, holes=((217, 26), (355, 27), (502, 28), (650, 32)))
    balls(((60, 50), (80, 65), (95, 45), (75, 85), (75, 212)), 7.5, "green")
    for x in (199, 235): blob(x, 153, 14, 38, "blue", 22, x, .14)
    balls(((200, 60), (220, 78), (238, 55), (217, 214)), 7.5, "orange")
    blob(341, 150, 17, 38, "teal", 22, 3, .14, rot=-13); blob(369, 150, 17, 38, "teal", 22, 4, .14, rot=13); balls(((335, 60), (355, 80), (375, 58), (355, 214)), 8.5, "yellow")
    blob(488, 153, 17, 38, "red", 23, 5, .14, rot=9); blob(516, 153, 17, 38, "red", 23, 6, .14, rot=-9); balls(((502, 75), (485, 210), (502, 225), (520, 208)), 7.5, "orange")
    blob(633, 153, 19, 38, "purple", 23, 7, .14, rot=-7); blob(668, 153, 19, 38, "purple", 23, 8, .14, rot=7)
    balls(((630, 55), (645, 72), (625, 80), (640, 226)), 7.5, "orange"); balls(((670, 72), (655, 239), (672, 233), (689, 222)), 8.5, "yellow")
@fig("ch03-3", 700, 210)
def f():
    r = random.Random(4)
    for x, c in ((40, "green"), (380, "orange")):
        mem(x, 107, 280, 58)
        for i in range(12): ball(x + 15 + r.random() * 95 + (155 if i % 2 else 0), 38 + r.random() * 26, 6, c)
        for i in range(3): ball(x + 25 + i * 100, 158 + r.random() * 12, 6, c)
    slab("M168 58h24v78h16l-28 36-28-36h16z", 22, "green", 40, 5); slab("M514 58h12v78h9l-15 26-15-26h9z", 18, "orange", 40, 4)
@fig("ch03-4", 700, 270)
def f():
    mem(390, 137, 290, 62, holes=((435, 27), (535, 30), (635, 30)))
    for x, c, a in ((435, "teal", 10), (535, "purple", 10), (635, "orange", 10)): blob(x - 16, 134, 18, 38, c, 23, x, .13, rot=-8); blob(x + 16, 134, 18, 38, c, 23, x + 1, .13, rot=8)
def pump(x, y, up, h=0):
    """pump open to the outside (up) or to the cytosol"""
    for e in (-1, 1): blob(x + e * 17, y, 15, 42, "green", 24, 5 + e, .13, rot=(11 if up else -11) * e, h=h)
    blob(x, y + (24 if up else -24), 20, 14, "green", 20, 9, .12, h=h - 4)
@fig("ch03-5", 720, 250)
def f():
    xs = (67, 187, 307, 427, 547); mem(10, 115, 600, 56, holes=[(x, 33) for x in xs])
    for x, u in zip(xs, (0, 0, 1, 1, 0)): pump(x, 112, u)
    for x in (67, 187): balls(((x - 9, 136), (x + 9, 136), (x, 122)), 7.5, "orange", 12)
    balls(((298, 86), (316, 86), (307, 100)), 7.5, "orange", 12); balls(((418, 88), (437, 88)), 8, "purple", 12); balls(((538, 128), (556, 128)), 8, "purple", 12)
    for x in (222, 342, 462): ball(x + 4, 137, 12, "red", 26)
@fig("ch03-6", 700, 330)
def f():
    for x in list(range(136, 300, 15)) + list(range(376, 550, 15)): tube([(x, 76), (x, 50)], 11, "teal", -6)
    bowl(rr(120, 70, 440, 190, 20), 60, 10, "teal", "lteal"); r = random.Random(3)
    for i in range(38): ball(150 + r.random() * 385, 100 + r.random() * 125, 5.5, "yellow", -34)
    for i in range(14): ball(150 + r.random() * 380, 38 + r.random() * 9, 4.5, "orange", 10)
    blob(319, 73, 16, 27, "purple", 20, 1, .14, h=8); blob(351, 73, 16, 27, "purple", 20, 2, .14, h=8)
    blob(209, 258, 13, 25, "blue", 18, 3, .14, h=8); blob(232, 258, 13, 25, "blue", 18, 4, .14, h=8); blob(463, 260, 36, 26, "red", 22, 5, .16, h=4)
# ================================================================= chapter 4
def pent(x, y, r): return [(x + r * math.cos(math.radians(-90 + 72 * k)), y + r * .9 * math.sin(math.radians(-90 + 72 * k))) for k in range(5)]
@fig("ch04-1", 700, 290)
def f():
    for a in ("M96 80L152 98", "M236 100L280 95", "M150 98V100"): tube(a, 7, "grey", -4)
    ball(70, 80, 29, "yellow"); slab(pent(195, 114, 49), 26, "orange", 0, 8); box(275, 68, 80, 54, 14, "blue", 28, bev=9)
    for i, c in enumerate(("blue", "green", "red")):
        y = i * 85; tube([(462, 45 + y), (482, 60 + y)], 6, "grey", -4); tube([(528, 62 + y), (552, 63 + y)], 6, "grey", -4)
        if i < 2: tube([(490, 88 + y), (456, 120 + y)], 7, "red", -4)
        ball(450, 45 + y, 17, "yellow"); slab(pent(505, 70 + y, 28), 20, "orange", 0, 6); box(548, 48 + y, 52, 32, 9, c, 22, bev=6)
@fig("ch04-2", 700, 230)
def f():
    tube([(82, 47), (618, 47)], 19, "orange"); tube([(82, 181), (618, 181)], 19, "orange")
    for i in range(7): ball(95 + i * 85, 47, 12, "lorange", 6); ball(95 + i * 85, 181, 12, "lorange", 6)
    for i, b in enumerate("ATGCAT"):
        c = dict(A="blue", T="red", G="green", C="purple"); t = dict(A="T", T="A", G="C", C="G")[b]; x = 110 + i * 80; L = dict(A=44, G=44, T=34, C=34)
        box(x, 56, 50, L[b], 8, c[b], 24, -2, 5); box(x, 172 - L[t], 50, L[t], 8, c[t], 24, -2, 5)
        for k in range(2 if b in "AT" else 3):
            u = x + 25 + (k - (.5 if b in "AT" else 1)) * 14
            for q in range(4): ball(u, 56 + L[b] + (116 - L[b] - L[t]) * (q + .5) / 4, 2.6, "grey", 6)
@fig("ch04-3", 720, 200)
def f():
    helix(16, 90, 116, 90, 17, 2.2, w=6)
    cyl(205, 90, 27, 40, "orange", tilt=22); n = 90; tube([(205 + 33 * math.cos(3.6 + i / n * 11.6), 104 - 28 * i / n - 11 * math.sin(3.6 + i / n * 11.6), 33 * math.sin(3.6 + i / n * 11.6)) for i in range(n)], 7, "blue", smooth=0)
    pts = []
    for i in range(6):
        x, y = 312 + i * 23, 78 if i % 2 else 104; ball(x, y, 11.5, "orange")
        pts += [(x + 13 * math.cos(q), y + 13 * math.sin(q) * .5, 13 * math.sin(q + 1.6)) for q in [k * .5 - 2 for k in range(18)]]
    tube([(298, 92)] + pts + [(448, 90)], 3.6, "blue", smooth=1)
    chroma(540, 90, 104, 19, "purple", "purple"); nucleus(660, 90, 42, tangle=("blue", "red", "green"))
@fig("ch04-4", 700, 250)
def f():
    helix(36, 120, 236, 120, 17, 3.4, "blue", "blue", 7)
    tube("M232 106C265 100 290 74 335 62", 7, "blue"); tube("M232 134C265 142 290 166 335 180", 7, "blue")
    helix(330, 68, 620, 50, 17, 4.6, "blue", "green", 7); helix(330, 176, 620, 198, 17, 4.6, "blue", "green", 7); blob(256, 120, 22, 26, "orange", 22, 3, .18)
# ================================================================= chapter 5
def strand(x0, x1, y, col="red", w=6, h=0, up=-1, amp=4, stubs=True):
    n = 40; tube([(x0 + (x1 - x0) * i / n, y + amp * math.sin(i * .45), 0) for i in range(n + 1)], w, col, h)
    if stubs:
        for i in range(2, n, 3): x = x0 + (x1 - x0) * i / n; q = y + amp * math.sin(i * .45); tube([(x, q), (x, q + up * w * 1.7)], w * .5, ("yellow", "green", "purple", "teal")[i % 4], h, smooth=0)
@fig("ch05-1", 700, 200)
def f():
    bowl(rr(10, 24, 430, 120, 44), 60, 10, "purple", "lpurple"); o = cyl(435, 84, 17, 24, "lgrey", 90, 0, 6, 9)
    helix(36, 84, 132, 84, 16, 2.1, h=-10); strand(228, 322, 84, "orange", 7, -10); strand(398, 488, 84, "red", 7, 16); folded(636, 84, 32, "green", 9, 6, 40)
@fig("ch05-2", 700, 190)
def f():
    for y, c in ((25, "blue"), (70, "orange"), (135, "red")):
        tube([(112, y + 17), (548, y + 17)], 9, "l" + c, -12)
        for i in range(9): box(112 + i * 49, y - 1, 42, 36, 8, c, 24, 0, 5)
@fig("ch05-3", 700, 260)
def f():
    ladder(228, 562, 52, 80, "blue", "orange"); box(148, 38, 84, 54, 12, "green", 34, bev=8); blob(256, 66, 24, 28, "purple", 26, 2, .14, h=8)
    ladder(148, 482, 182, 210, "orange", "blue"); box(478, 168, 84, 54, 12, "green", 34, bev=8); blob(454, 196, 24, 28, "purple", 26, 3, .14, h=8)
@fig("ch05-4", 700, 210)
def f():
    for a, b in ((20, 215), (250, 450), (485, 680)): ladder(a, b, 78, 98)
    box(36, 66, 34, 44, 9, "green", 30, bev=7); blob(86, 88, 38, 31, "purple", 28, 1, .16, h=2)
    blob(366, 88, 44, 32, "purple", 30, 2, .16, h=2); tube("M340 106C330 132 306 136 276 136", 7, "red", 26)
    box(605, 66, 40, 44, 9, "red", 30, bev=7); strand(522, 608, 135, "red", 7)
@fig("ch05-5", 700, 250)
def f():
    tube([(150, 59), (500, 59)], 12, "grey", -4)
    for x in (80, 280, 480): box(x, 43, 90, 32, 10, "blue", 28, bev=8)
    ball(140, 184, 17, "orange"); 
    for i in range(3): box(156 + i * 89, 168, 88, 32, 10, "blue", 28, bev=8)
    beads([(430, 184), (536, 184)], 7, "orange")
# ================================================================= chapter 6
@fig("ch06-1", 700, 270)
def f():
    tube("M341 60V108C312 92 260 98 260 130S312 166 341 150V190", 10, "green"); tube("M359 56V108C388 92 440 98 440 130S388 166 359 150V190", 10, "green")
    for y in (70, 82, 94, 160, 172, 184): tube([(341, y), (359, y)], 5, "lgreen", -2, smooth=0)
    for e in (-1, 1):
        for i in range(3): x = 350 + e * (28 + i * 13); tube([(x, 103 + i), (x, 156 - i)], 5, "lgreen", -4, smooth=0)
    ball(350, 36, 26, "yellow", 4)
    tube([(322, 192), (380, 192)], 9, "green", -2)
    for i in range(3): box(309 + i * 28, 194, 26, 32, 6, "purple", 22, bev=5); box(309 + i * 28, 231, 26, 30, 6, "red", 22, bev=5)
    tube([(120, 259), (600, 259)], 9, "red", -6)
    for i in range(18):
        x = 134 + i * 27
        if not 300 < x < 400: tube([(x, 257), (x, 240)], 6, ("yellow", "green", "purple", "teal")[i % 4], -6, smooth=0)
@fig("ch06-2", 700, 270)
def f():
    blob(350, 104, 166, 88, "blue", 60, 3, .13, 2.4, h=-70); blob(350, 212, 176, 33, "orange", 48, 5, .16, 2.4, h=-30)
    for x, c in ((225, "grey"), (315, "green"), (405, "yellow")): box(x, 88, 70, 86, 20, c, 30, 0, 12)
    tube([(110, 180), (600, 180)], 8, "red", 22)
    for i in range(34): tube([(118 + i * 14.4, 179), (118 + i * 14.4, 170)], 4, ("yellow", "green", "purple", "teal")[i % 4], 22, smooth=0)
@fig("ch06-3", 720, 270)
def f():
    for x in (120, 360, 600): blob(x, 108, 98, 40, "blue", 34, x, .12, 2.4, h=-42); blob(x, 172, 92, 15, "lorange", 26, x + 1, .14, 2.4, h=-34)
    for x in (120, 360, 530): box(x - 13, 83, 26, 42, 11, "green", 22, 0, 9)
    for x in (190, 430, 600): box(x - 13, 83, 26, 42, 11, "purple", 22, 0, 9)
    for x, k in ((120, 3), (190, 1), (430, 4), (600, 4)):
        for i in range(k): ball(x, 72 - i * 17, 10, "yellow", 6)
    for a in (10, 250, 490): tube([(a, 157), (a + 220, 157)], 7, "red", 6)
@fig("ch06-4", 700, 210)
def f():
    for y, cs in ((42, ["blue"] * 5 + ["red"]), (137, ["blue"] + ["orange"] * 6)):
        tube([(64, y + 14), (68 + 82 * len(cs), y + 14)], 8, "grey", -10)
        for i, c in enumerate(cs): box(60 + 82 * i, y - 2, 76, 32, 9, c, 26, 0, 6)
def proteasome(x, y, k=1.):
    for j in range(4):
        for i in range(7): a = i * 2 * math.pi / 7 + j * .2; blob(x + 23*k * math.cos(a), y + (j - 1.5) * 15*k - 5 * math.sin(a), 11*k, 9.5*k, "lpurple" if j % 3 == 0 else "purple", 11*k, i + j, .12, h=23*k * math.sin(a), sub=3)
    for e in (-1, 1):
        for i in range(9): a = i * 2 * math.pi / 9; blob(x + 25*k * math.cos(a), y + e * 42*k - 5 * math.sin(a), 13*k, 13*k, "teal", 13*k, i + 5 * e, .22, h=25*k * math.sin(a), sub=3)
@fig("ch06-5", 720, 260)
def f():
    blob(60, 93, 30, 28, "blue", 26, 1, .16); ball(60, 52, 12, "yellow", 6); blob(180, 93, 30, 28, "green", 26, 2, .16); ball(180, 52, 12, "yellow", 6)
    blob(299, 102, 26, 26, "green", 24, 3, .16); blob(346, 103, 27, 27, "orange", 24, 4, .16, h=4); ball(299, 64, 12, "yellow", 6); folded(396, 92, 25, "red", 7, 4, 34)
    folded(516, 98, 27, "red", 7, 4, 38); balls(((516, 66), (524, 50), (536, 37), (552, 28)), 9.5, "yellow")
    proteasome(655, 92)
# ================================================================= chapter 7
@fig("ch07-1", 700, 280)
def f():
    ribo(350, 62, .95); folded(400, 78, 15, "red", 5, 4, 26)
    folded(75, 178, 30, "red", 8, 6, 44); nucleus(215, 178, 37)
    for i in range(5): tube(f"M{325+i*1} {152+i*13}q15 -9 30 0t30 0", 7, "blue", 0, dz=50)
    for i in range(12): ball(322 + (i % 6) * 13, 146 + (i // 6) * 53, 3.6, "purple", 18)
    mito(495, 178, 47, 26, rot=-8); vesicle(632, 178, 34, "green", "lgreen"); box(618, 164, 28, 28, 4, "yellow", 24, -4, 4)
@fig("ch07-2", 720, 300)
def f():
    for y in (140, 158):
        for a, b in ((20, 212), (288, 542), (618, 700)): slab(rr(a, y - 5, b - a, 10, 5), 90, "lpurple", -10, 4)
    for x in (250, 580):
        for e in (-1, 1): blob(x + e * 32, 149, 13, 25, "grey", 30, x + e, .16)
        blob(x, 149, 40, 16, "lgrey", 12, x, .1, h=-40)
    ball(70, 60, 22, "orange"); blob(158, 59, 37, 20, "blue", 22, 1, .12)
    blob(248, 222, 36, 19, "blue", 22, 1, .12); ball(196, 222, 20, "orange"); ball(318, 222, 24, "green")
    blob(518, 222, 36, 19, "blue", 22, 1, .12); ball(574, 222, 22, "green"); ball(600, 75, 24, "lgreen")
@fig("ch07-3", 700, 240)
def f():
    mem(30, 117, 280, 62, holes=((215, 30),)); mem(390, 117, 280, 62, holes=((535, 30),)); blob(215, 116, 29, 37, "green", 24, 2, .15); blob(535, 116, 29, 37, "orange", 24, 3, .15)
    def lip(x, y, c, up=1, h=20):
        ball(x, y, 8.5, c, h)
        for e in (-3, 3): tube([(x + e, y + up * 6), (x + e * 1.2, y + up * 10), (x + e, y + up * 15)], 3.2, "tail", h)
    for x in (60, 92, 124): lip(x, 101, "purple")
    lip(480, 101, "blue"); lip(268, 133, "purple", -1); lip(588, 133, "blue", -1)
@fig("ch07-4", 720, 280)
def f():
    mem(330, 188, 375, 62, holes=((405, 26), (483, 17), (585, 26)))
    for i, (x, y) in enumerate(((80, 74), (230, 74), (405, 122), (585, 122))): ribo(x, y, .92, seed=3)
    tube("M80 104c-6 8 6 14 0 24", 6, "red", 10); tube("M230 104c-6 6 6 10 0 20", 6, "red", 10); tube("M405 146V160", 6, "red", 24); tube("M585 146V206c-24 6-22 22 0 18s26 8 6 20", 6, "red", 26)
    for x, y in ((80, 137), (230, 133)): box(x - 8, y - 12, 16, 26, 7, "yellow", 16, 12, 6)
    tube("M246 112a20 20 0 1 1-6 36", 14, "purple", 14); tube("M424 146c26 -8 48 4 54 14", 13, "purple", 14)
    blob(483, 188, 16, 34, "purple", 20, 4, .14)
    for x in (405, 585):
        for e in (-1, 1): blob(x + e * 15, 188, 11, 33, "green", 20, x + e, .14, h=-2)
@fig("ch07-5", 720, 270)
def f():
    xs = [499 + 24 * i for i in range(7)]; mem(15, 126, 690, 50, holes=((230, 12), (360, 12), (400, 12), (571, 86)))
    chain("M76 172c-34 14 22 30 0 46s32 14 30-6", 5, "lred", 10)
    helixrod(230, 102, 150, 10, "red"); chain("M230 98c0-28 25-28 25-46", 5, "lred", 4); chain("M230 154c0 26-25 28-25 46", 5, "lred", 4)
    helixrod(360, 102, 150, 10, "yellow"); helixrod(400, 102, 150, 10, "red"); chain("M360 98c0-22-20-22-20-42", 5, "lred", 4); chain("M400 98c0-22 20-22 20-42", 5, "lred", 4); chain("M360 154c0 40 40 40 40 0", 5, "lred", 4)
    for i, x in enumerate(xs): helixrod(x, 102, 150, 9.5, "red" if i % 2 else "yellow", 4)
    chain("M499 98V58", 4.6, "lred", 4); chain("M643 154V200", 4.6, "lred", 4)
    for i in range(6): a = xs[i]; chain(f"M{a} {98 if i%2 else 154}c0 {-22 if i%2 else 22} 24 {-22 if i%2 else 22} 24 0", 4.4, "lred", 4)
# ================================================================= chapter 8
@fig("ch08-1", 700, 230)
def f():
    mem(20, 118, 660, 60, holes=((420, 27), (190, 32))); ribo(420, 54, .95)
    for e in (-1, 1): blob(420 + e * 16, 117, 11, 32, "green", 20, e, .14)
    tube("M420 82V152c0 28-60 10-58 42", 7, "red", 24); blob(190, 119, 33, 27, "orange", 24, 5, .14)
    sugar(110, 136, 8, "purple", 1); tube([(110, 128), (110, 144)], 5, "grey", 0); [ball(*p, 7.5, "purple", 26) for p in ((350, 172), (338, 163), (338, 180), (326, 156), (326, 186))]
@fig("ch08-2", 720, 270)
def f():
    for i in range(3): tube(f"M{30+i*19} 40q-20 95 0 190", 11, "blue", 0, dz=84)
    r = random.Random(5)
    for i in range(16): ball(79 - 9 * math.sin(math.pi * i / 15), 45 + i * 12, 4.2, "purple", 8)
    for p in ((122, 90), (150, 140), (122, 188)): vesicle(*p, 15, "green", "lgreen")
    golgi(240, 135, 1., 4, gap=39)
    for p in ((424, 75), (430, 135), (424, 195)): vesicle(*p, 15, "red", "lred"); ball(*p, 5, "yellow")
@fig("ch08-3", 700, 145)
def f():
    r = random.Random(7)
    for i, (x, w, c, n) in enumerate(((20, 150, "blue", 1), (195, 150, "yellow", 4), (370, 150, "orange", 10), (545, 140, "red", 24))):
        bowl(rr(x, 34, w, 54, 24), 26, 7, c, "l" + c)
        for k in range(n): ball(x + 22 + (w - 44) * ((k * .618 + .3) % 1), 48 + 26 * ((k * .414 + .4) % 1), 4.6, "red", -4)
@fig("ch08-4", 700, 220)
def f():
    bowl(rr(20, 50, 220, 130, 30), 50, 10, "blue", "lblue"); bowl(rr(460, 50, 220, 130, 30), 50, 10, "orange", "lorange")
    blob(100, 104, 25, 23, "green", 20, 1, .12, h=-4); receptor(182, 134, 54, 9, "purple", h=-4)
    blob(560, 88, 25, 21, "green", 20, 1, .12, h=2); receptor(560, 143, 50, 9, "purple", h=-6); vesicle(350, 145, 17, "purple", "lpurple"); blob(350, 145, 8, 8, "green", 8, 2)
@fig("ch08-5", 700, 260)
def f():
    vesicle(110, 185, 46, "yellow", "lyellow"); tube([(110, 126), (110, 162)], 8, "red", 12); [ball(*p, 7.5, "purple", 12) for p in ((110, 170), (101, 183), (119, 183))]; balls(((88, 200), (130, 205), (110, 212)), 6.5, "green", -10)
    W = 80; slab("M20 82H292C300 82 300 90 300 96C300 168 380 168 380 96C380 90 380 82 388 82H680V94H392V96C392 184 288 184 288 96V94H20Z", W, "yellow", -34, 4)
    tube([(340, 138), (340, 188)], 8, "red", 12); [ball(*p, 7.5, "purple", 12) for p in ((340, 130), (331, 117), (349, 117))]; balls(((318, 104), (362, 76), (330, 58), (348, 42)), 6.5, "green", 10)
    tube([(580, 64), (580, 116)], 8, "red", 12); [ball(*p, 7.5, "purple", 12) for p in ((580, 56), (571, 43), (589, 43))]
# ================================================================= chapter 9
@fig("ch09-1", 700, 270)
def f():
    bowl(ell(330, 130, 104, 104), 90, 11, "red", "lred"); blob(234, 130, 22, 28, "purple", 24, 1, .15, h=6); blob(427, 130, 22, 28, "teal", 24, 2, .15, h=6)
    for i, p in enumerate(((322, 70), (366, 84), (300, 178), (358, 182), (288, 96), (384, 160), (330, 196), (376, 118))): blob(*p, 13, 11, "orange", 11, i, .25, h=-20, sub=4)
    r = random.Random(1)
    for i in range(16): a = r.random() * 6.28; q = 40 + 40 * r.random() ** .5; ball(330 + q * math.cos(a), 130 + q * math.sin(a), 3.8, "yellow", -10)
def cargo(x, y, m=True, h=0):
    blob(x, y, 16, 15, "orange", 14, 3, .2, h=h)
    if m: tube([(x + 12, y), (x + 24, y)], 4, "grey", h); ball(x + 28, y, 8, "red", h)
@fig("ch09-2", 720, 230)
def f():
    for x, w, c in ((15, 130, "blue"), (200, 150, "orange"), (405, 140, "yellow"), (600, 110, "red")): bowl(rr(x, 50, w, 90, 28), 40, 9, c, "l" + c)
    blob(62, 84, 16, 15, "orange", 14, 3, .2); [ball(*p, 5.5, "purple") for p in ((83, 84), (93, 77), (93, 91), (103, 84))]
    cargo(236, 84); turned(lambda: receptor(306, 104, 40, 7, "purple"), (306, 84), -90)
    blob(438, 84, 16, 15, "orange", 14, 3, .2); turned(lambda: receptor(505, 104, 40, 7, "purple"), (505, 84), -90); blob(655, 84, 17, 16, "orange", 15, 3, .2)
@fig("ch09-3", 720, 200)
def f():
    mito(80, 92, 38, 21); tube("M27 122C8 58 60 22 128 44", 8, "green", 0, dz=60)
    bowl(ell(250, 90, 53, 53), 48, 6, "green", "lgreen"); bowl(ell(250, 90, 44, 44), 40, 5, "green", "lgreen", -4); mito(250, 90, 30, 17)
    blob(395, 90, 30, 30, "red", 28, 2, .07)
    bowl(ell(535, 90, 50, 50), 44, 8, "red", "lred"); r = random.Random(3)
    for i in range(20): a = r.random() * 6.28; q = 34 * r.random() ** .5; ball(535 + q * math.cos(a), 90 + q * math.sin(a), 4.6, ("orange", "yellow", "blue", "green")[i % 4], -10)
@fig("ch09-4", 720, 330)
def f():
    W = 90; slab("M20 72H86C96 72 98 78 99 84C104 144 180 144 185 84C186 78 188 72 198 72H700V84H198L197 86C190 160 94 160 87 86L86 84H20Z", W, "teal", -40, 4)
    L = lambda x, y, r=11, h=0: blob(x, y, r, r, "yellow", r, 1, .1, h=h, sub=4)
    for p in ((117, 84), (142, 98), (167, 84)): L(*p)
    for a in ((112, 96, 103, 112), (142, 110, 142, 128), (172, 96, 181, 112)): tube([a[:2], a[2:]], 7, "purple")
    coat(142, 88, 60, "green", 4, 12, 168); [coat(142, 88, 60, "green", -30 - 20 * k, 12, 168) for k in range(2)]
    vesicle(290, 140, 32, "teal", "lteal"); coat(290, 140, 37, "green", 2); L(281, 134, 9, -4); L(300, 148, 9, -4)
    vesicle(425, 180, 47, "yellow", "lyellow"); L(410, 184, 10, -10); L(436, 198, 10, -10)
    for x in (412, 438): tube([(x, 140), (x, 160)], 7, "purple", 6)
    vesicle(560, 225, 44, "orange", "lorange"); L(545, 205, 8, -10); L(575, 246, 8, -10)
    for i, p in enumerate(((655, 190), (670, 200), (686, 192), (700, 202))): ball(*p, 6.5, "yellow")
@fig("ch09-5", 720, 230)
def f():
    for i in range(4): tube(f"M{32+i*24} 76q-14 40 0 80", 13, "blue", 0, dz=70)
    golgi(262, 116, .62, 4, gap=58)
    vesicle(560, 38, 31, "red", "lred"); vesicle(652, 38, 28, "orange", "lorange")
    slab(rr(520, 164, 180, 13, 6), 90, "teal", -20, 5)
    for x, y, c in ((195, 98, "blue"), (195, 140, "orange"), (452, 80, "green"), (610, 116, "green")): vesicle(x, y, 11, "grey", "lgrey"); coat(x, y, 15, c)
def bact(x, y, a=0, h=0, k=1.):
    q = math.radians(a); c, s_ = math.cos(q) * 13 * k, math.sin(q) * 13 * k; tube([(x - c, y - s_), (x + c, y + s_)], 19 * k, "green", h)
@fig("ch09-6", 720, 320)
def f():
    r = random.Random(5)
    def dots(x, y, R, n, col, sz, h=-10):
        for _ in range(n): a = r.random() * 6.28; q = R * r.random() ** .5; ball(x + q * math.cos(a), y + q * math.sin(a), sz, col, h)
    slab("M20 38H66C76 38 78 44 78 52C80 82 112 82 114 52C114 44 116 38 126 38H700V50H128C126 50 126 52 126 56C120 96 72 96 66 56C66 52 66 50 64 50H20Z", 80, "teal", -40, 4)
    ball(96, 56, 7, "purple")
    for x, y in ((48, 122), (92, 150), (118, 112)): vesicle(x, y, 20, "teal", "lteal"); ball(x, y, 7, "purple", -4)
    vesicle(235, 130, 46, "yellow", "lyellow"); dots(235, 130, 28, 4, "purple", 7); dots(235, 130, 32, 4, "yellow", 3.8)
    for x in (222, 248): tube([(x, 90), (x, 108)], 6, "blue", 6)
    vesicle(395, 130, 48, "orange", "lorange"); dots(395, 130, 28, 4, "purple", 7); dots(395, 130, 36, 11, "yellow", 3.8)
    vesicle(592, 130, 58, "red", "lred"); dots(592, 130, 40, 9, "purple", 4); dots(592, 130, 44, 24, "yellow", 3.8)
    for i, p in enumerate(((566, 112), (610, 100), (622, 142), (582, 158), (594, 128))): blob(*p, 10, 9, "orange", 9, i, .25, h=-6, sub=4)
    golgi(262, 252, .52, 4, gap=48); vesicle(475, 260, 26, "red", "lred")
    for i, p in enumerate(((466, 252), (484, 256), (474, 270))): blob(*p, 7.5, 7, "orange", 7, i, .25, h=-4, sub=4)
@fig("ch09-7", 720, 240)
def f():
    for x in (95, 272, 448, 625): bowl(ell(x, 128, 58, 54), 40, 7, "teal", "lteal"); ball(x - 24, 150, 15, "purple", -8)
    bact(95, 67, 0, 10)
    bact(272, 54, 0, 6); tube([(236, 88), (228, 64), (234, 36), (252, 28)], 13, "teal", 4); tube([(308, 88), (316, 64), (310, 36), (292, 28)], 13, "teal", 4)
    vesicle(452, 110, 28, "yellow", "lyellow", 6, 5); bact(452, 110, 20, 4); vesicle(484, 150, 14, "red", "lred", 6)
    for p in ((480, 147), (488, 153)): ball(*p, 4, "orange", 4)
    vesicle(632, 116, 34, "red", "lred", 6, 5); r = random.Random(2)
    for i, p in enumerate(((620, 104), (644, 110), (630, 132))): blob(*p, 7.5, 7, "orange", 7, i, .25, h=2, sub=4)
    for i in range(14): a = r.random() * 6.28; q = 25 * r.random() ** .5; ball(632 + q * math.cos(a), 116 + q * math.sin(a), 3.6, "green", 0)
# ================================================================= chapter 10
def minicell(x, y): bowl(rr(x - 52, y - 36, 104, 72, 22), 34, 7, "teal", "lteal")
@fig("ch10-1", 720, 270)
def f():
    actin(36, 206, 80, 9.5)
    for k in range(8):
        a = k * math.pi / 4; tube([(272 + 176 * i / 50, 80 + 11 * math.cos(a + i * .16), 11 * math.sin(a + i * .16)) for i in range(51)], 8.5, "purple" if k % 2 else "lpurple", smooth=0)
    mtube(515, 685, 80, 24)
    for x in (120, 360, 600): minicell(x, 195)
    tube(rr(78, 169, 84, 52, 14) + rr(78, 169, 84, 52, 14)[:1], 5, "red", -8); tube(rr(84, 175, 72, 40, 10) + rr(84, 175, 72, 40, 10)[:1], 3.5, "red", -12)
    r = random.Random(3)
    for i in range(16): a = i * math.pi / 8; tube([(360 + 14 * math.cos(a), 195 + 11 * math.sin(a), -14), (360 + 30 * math.cos(a + .35), 195 + 20 * math.sin(a + .35), -10), (360 + 45 * math.cos(a), 195 + 29 * math.sin(a), -6)], 3.2, "purple")
    ball(360, 195, 13, "lpurple", -14); ball(600, 195, 7, "orange", -6)
    for i in range(12): a = i * math.pi / 6 + .2; tube([(600 + 7 * math.cos(a), 195 + 6 * math.sin(a)), (600 + 43 * math.cos(a), 195 + 27 * math.sin(a))], 3.8, "green", -8)
@fig("ch10-2", 720, 240)
def f():
    n = 22
    for i in range(n): x = 178 + i * 14.6; q = i * 2.9; ball(x, 110 + 11 * math.cos(q), 16.5, "lred" if x < 336 else "red", 11 * math.sin(q))
    ball(108, 68, 16.5, "lred"); ball(562, 66, 16.5, "red"); ball(606, 112, 16.5, "red")
@fig("ch10-3", 720, 270)
def f():
    for a, x, y in ((90, 66, 118), (0, 76, 138)):
        for k in range(9):
            q = k * 2 * math.pi / 9
            if a: tube([(x - 24, y + 10 * math.cos(q), 10 * math.sin(q)), (x + 20, y + 10 * math.cos(q), 10 * math.sin(q))], 6, "orange")
            else: tube([(x + 10 * math.cos(q), y - 8, 10 * math.sin(q) + 14), (x + 10 * math.cos(q), y + 28, 10 * math.sin(q) + 14)], 6, "orange")
    blob(70, 125, 46, 44, "lorange", 24, 2, .12, h=-34)
    for i in range(12): a = i * .52; ball(70 + 45 * math.cos(a), 125 + 43 * math.sin(a), 4.5, "purple", -4)
    mtube(116, 402, 73, 17, "lgreen", "9cc9a6", 4.6); mtube(402, 462, 73, 17, "green", "2f7a40", 4.6); mtube(116, 344, 163, 17, "lgreen", "9cc9a6", 4.6)
    for e in (-1, 1): beads([(346, 163 + e * 12, 0), (366, 163 + e * 17, 0), (382, 163 + e * 32, 0), (377, 163 + e * 46, 0)], 5, "lgreen")
    for p in ((480, 47), (482, 98), (504, 105)): ball(*p, 5.5, "green"); ball(p[0] + 8, p[1], 5.5, "2f7a40")
    for p in ((404, 142), (412, 182), (424, 160)): ball(*p, 5.5, "lgreen")
    for k in range(13): a = k * 2 * math.pi / 13; [ball(250 + 24 * math.cos(a) + j * 1.8, 236 + 24 * math.sin(a) - j * 1.2, 6, "green" if j % 2 == 0 else "teal", -j * 9) for j in range(4)]
@fig("ch10-4", 720, 240)
def f():
    mtube(100, 620, 166, 19, "lgreen", "green", 5.4); vesicle(40, 162, 25, "purple", "lpurple"); tube("M28 156q8 -10 24 0M30 170q10 8 22 -2", 4, "blue", -8)
    for x, c, d in ((250, "blue", 1), (520, "orange", -1)):
        ball(x, 66, 28, "yellow"); 
        n = 40
        for f_ in (0, math.pi): tube([(x + 4 * math.cos(i * .4 + f_), 92 + i * .72, 4 * math.sin(i * .4 + f_)) for i in range(n)], 5, c, 8, smooth=0)
        tube([(x, 118), (x - 15, 134)], 6, c, 8); tube([(x, 118), (x + 15, 134)], 6, c, 8)
        k = 9 if d > 0 else 14; blob(x - 16, 139, k, k * .85, c, 9, 1, .16, h=12); blob(x + 16, 139, k, k * .85, c, 9, 2, .16, h=12)
@fig("ch10-5", 700, 250)
def f():
    n0 = set(bpy.data.objects); L = 150
    def rod(x, y, r, c):
        o = cyl(x, y, r, L, c, h=-L / 2, hole=r * .55); o.rotation_euler = (math.pi / 2, 0, 0)
    for k in range(9):
        a = k * 2 * math.pi / 9 - math.pi / 2; e = (math.cos(a), math.sin(a)); t = (-e[1], e[0])
        for s in (-1, 1): rod(190 + 80 * e[0] + s * 10 * t[0], 122 + 80 * e[1] + s * 10 * t[1], 12, "green" if s < 0 else "3a7d49")
        tube([(190 + (82 + u) * e[0] + v * t[0], 122 + (82 + u) * e[1] + v * t[1]) for u, v in ((6, 20), (9, 28), (3, 34))], 6.5, "orange", 0); tube([(190 + (82 + u) * e[0] + v * t[0], 122 + (82 + u) * e[1] + v * t[1]) for u, v in ((-8, 20), (-8, 28), (-3, 33))], 6.5, "orange", 0)
        tube([(190 + 68 * e[0], 122 + 68 * e[1]), (190 + 30 * e[0], 122 + 30 * e[1])], 3, "grey", -3)
    for s in (-1, 1): rod(190 + s * 13, 122, 12, "teal")
    o = cyl(190, 122, 108, L, "lteal", h=-L / 2 - 4, hole=103); o.rotation_euler = (math.pi / 2, 0, 0);  bpy.context.view_layer.update()
    M = Matrix.Translation(P(180, 142)) @ Matrix.Rotation(math.radians(14), 4, "X") @ Matrix.Rotation(math.radians(-16), 4, "Y") @ Matrix.Scale(.84, 4) @ Matrix.Translation(-P(190, 122))
    for o in set(bpy.data.objects) - n0:
        if o.type == "MESH": o.matrix_world = M @ o.matrix_world
# ================================================================= chapter 12
def fo(x, y, k=1.):
    """F particle: ring in the membrane, stalk, six-part head below"""
    for i in range(10): a = i * math.pi / 5; cyl(x + 17*k * math.cos(a), y - 7*k * math.sin(a), 6.5*k, 48*k, "lpurple" if i % 2 else "purple", tilt=24, h=17*k * math.sin(a))
    cyl(x, y + 40*k, 5.5*k, 42*k, "dark"); tube([(x + 27*k, y - 24*k), (x + 40*k, y + 20*k), (x + 30*k, y + 66*k)], 5*k, "grey", -8)
    for i in range(6): a = i * math.pi / 3 + .3; blob(x + 17*k * math.cos(a), y + 76*k, 15*k, 25*k, ("purple", "lpurple")[i % 2], 14*k, i, .12, h=17*k * math.sin(a))
@fig("ch12-1", 720, 280)
def f():
    bowl(rr(140, 36, 400, 196, 98), 90, 10, "orange", "lorange")
    d = "M235 58H445c50 0 80 38 80 77s-30 77-80 77H430V120c0-14-24-14-24 0v92H350V120c0-14-24-14-24 0v92H270V120c0-14-24-14-24 0v92h-11c-50 0-80-38-80-77s30-77 80-77z"
    slab(d, 12, "pink", -40, 3); tube(d, 8, "red", -14, dz=64)
    tube("M190 118a17 12 0 1 1 0 .1", 4, "purple", -20)
    for i, p in enumerate(((300, 85), (385, 90), (470, 160), (300, 165), (460, 100), (215, 170), (380, 190), (490, 130))): blob(*p, 6, 5.5, "blue", 5, i, .25, h=-22, sub=3)
@fig("ch12-4", 740, 330)
def f():
    mem(20, 165, 700, holes=((80, 32), (178, 21, -1), (320, 32), (460, 32), (613, 22)))
    blob(80, 170, 33, 46, "blue", 30, 1, .22); blob(178, 184, 27, 27, "grey", 24, 2, .22, h=6); blob(320, 168, 32, 42, "green", 30, 3, .22); blob(460, 168, 33, 42, "orange", 30, 4, .22)
    ball(245, 165, 14, "yellow", 14); blob(390, 128, 18, 17, "purple", 17, 5, .15, h=6)
    fo(613, 165)
@fig("ch12-2", 720, 270)
def f():
    mem(20, 94, 680, 30, T=15, holes=((285, 27),)); mem(20, 174, 680, 30, T=15, holes=((285, 27),), col="red")
    chain("M62 50H132", 5.5, "red"); box(38, 41, 28, 18, 8, "yellow", 18, 2, 6); blob(104, 50, 16, 15, "green", 15, 1, .16, h=8)
    for y in (94, 174):
        for e in (-1, 1): blob(285 + e * 16, y, 11, 25, "blue", 19, y + e, .14)
    tube("M285 50V212", 6.5, "red", 22); box(271, 203, 28, 18, 8, "yellow", 18, 22, 6); blob(287, 54, 16, 15, "green", 15, 1, .16, h=28); blob(312, 214, 15, 14, "purple", 14, 2, .16, h=20)
    folded(518, 212, 24, "red", 7, 4, 40); box(562, 208, 28, 18, 8, "yellow", 18, 2, 6)
@fig("ch12-3", 720, 250)
def f():
    bowl(rr(222, 24, 488, 172, 84), 70, 10, "orange", "lorange")
    p = [(60 + 21 * math.cos(math.radians(60 * k)), 100 + 21 * math.sin(math.radians(60 * k))) for k in range(6)]
    for i, q in enumerate(p): ball(*q, 10, "red" if i == 0 else "blue"); ball(60 + (q[0] - 60) * 1.62, 100 + (q[1] - 100) * 1.62, 5.5, "white", 3)
    for y in (80, 122): [ball(138 + i * 14, y + (4 if i % 2 else -4), 9, "blue" if i < 2 else "red") for i in range(3)]
    for k in range(8): a = k * math.pi / 4; ball(320 + 32 * math.cos(a), 100 + 30 * math.sin(a), 8.5, ("green", "lgreen")[k % 2], -8)
    tube([(320 + 32 * math.cos(a / 9), 100 + 30 * math.sin(a / 9), -8) for a in range(58)], 4, "grey", smooth=0)
    mem(425, 92, 262, 26, holes=((450, 14), (490, 14), (530, 14), (632, 14)), T=14, col="red")
    for x, c in ((450, "blue"), (490, "green"), (530, "orange")): blob(x, 90, 15, 25, c, 17, x, .18)
    fo(632, 90, .72)
@fig("ch12-5", 700, 210)
def f():
    for x, g, c in ((115, 11, "blue"), (350, 3, "red"), (585, 22, "green")):
        for e in (-1, 1): blob(x + e * (31 + g), 78, 34, 37, c if e < 0 else "l" + c, 30, 3 + e, .12, rot=e * g * .9)
    ball(108, 70, 8, "yellow", 34); ball(119, 78, 8, "yellow", 34); ball(113, 92, 7, "red", 34)
    for x, y in ((350, 76), (585, 62)): ball(x - 9, y, 8, "yellow", 34); ball(x + 3, y + 5, 8, "yellow", 34); ball(x + 13, y + 11, 7, "red", 34)
# ================================================================= chapter 13
def cell(x, y, r, col="teal", nuc=.52, h=0):
    bowl(ell(x, y, r, r), r * .8, max(3, r * .13), col, "l" + col if "l" + col in C else col, h)
    if nuc: ball(x, y, r * nuc, "purple", h - r * .25)
@fig("ch13-1", 720, 345)
def f():
    def seg(a, b, c): tube([(250 + 105 * math.cos(math.radians(a + (b - a) * i / 40)), 165 + 105 * math.sin(math.radians(a + (b - a) * i / 40))) for i in range(41)], 38, c, 0, dz=30, smooth=0)
    for a, b, c in ((-88, 28, "blue"), (32, 148, "green"), (152, 218, "orange"), (222, 268, "red")): seg(a, b, c)
    for a in (30, 220, 246): q = math.radians(a); ball(250 + 105 * math.cos(q), 165 + 105 * math.sin(q), 15, "yellow", 14)
    cell(401, 165, 24); cell(250, 316, 26); 
    cell(92, 185, 31); cell(148, 34, 21, nuc=0); cell(180, 34, 21, nuc=0)
    for x in (145, 183): [tube([(x, 24 + i * 7), (x + (5 if x > 160 else -5), 27 + i * 7), (x, 30 + i * 7)], 4, "purple", 0) for i in range(3)]
    cell(468, 38, 25, "grey")
@fig("ch13-3", 720, 225)
def f():
    for a, b in ((20, 210), (260, 450)): ladder(a, b, 100, 114, "blue", "orange", 7)
    for x in (115, 355): box(x - 26, 91, 52, 32, 10, "yellow", 30, 0, 7); blob(x, 76, 32, 16, "purple", 18, x, .14, h=2)
    blob(318, 52, 17, 15, "red", 15, 3, .16)
    for x in (312, 398): [blob(x + 5 * math.sin(k * 1.05) * .9, 107 + 15 * math.cos(k * 1.05), 6.5, 6.5, "green", 7, k, .15, h=15 * math.sin(k * 1.05), sub=3) for k in range(6)]
    for y, s, c in ((100, -1, "blue"), (114, 1, "orange")):
        tube(f"M500 {y}C530 {y} 535 {y+s*32} 560 {y+s*32}H630C655 {y+s*32} 660 {y} 690 {y}", 7, c); tube(f"M556 {y+s*18}H634", 7, "green")
        for i in range(8): x = 560 + i * 10; tube([(x, y + s * 31), (x, y + s * 19)], 3.6, ("yellow", "green", "purple", "teal")[i % 4], -1, smooth=0)
    for x in (526, 664): [blob(x, 107 + 15 * math.cos(k * 1.05), 6.5, 6.5, "green", 7, k, .15, h=15 * math.sin(k * 1.05), sub=3) for k in range(6)]
@fig("ch13-4", 720, 225)
def f():
    helix(20, 72, 62, 72, 15, .95); helix(80, 80, 124, 80, 15, 1.); 
    for i in range(7): a = i * .9; tube([(71 + 9 * math.cos(a), 75 + 9 * math.sin(a)), (71 + 19 * math.cos(a), 75 + 19 * math.sin(a))], 4.5, "yellow", 14, smooth=0)
    for i, (a, b) in enumerate(((-13, -13), (13, -13), (-13, 13), (13, 13))): blob(220 + a, 75 + b, 18, 17, "purple" if i in (0, 3) else "lpurple", 16, i, .2)
    ladder(316, 434, 80, 96, "blue", "orange", 7); 
    for i, (a, b) in enumerate(((-9, -8), (9, -8), (-9, 8), (9, 8))): blob(338 + a, 70 + b, 12, 11, "purple" if i in (0, 3) else "lpurple", 12, i, .2, h=6)
    strand(372, 434, 58, "red", 6)
    blob(516, 82, 26, 28, "blue", 24, 2, .15); blob(548, 88, 18, 20, "yellow", 18, 3, .15); blob(528, 54, 21, 14, "orange", 16, 4, .16, h=14)
    cell(665, 76, 36)
@fig("ch13-5", 740, 330)
def f():
    mito(88, 90, 62, 34); 
    for e in (-1, 1): blob(150, 82 + e * 11, 11, 9, "red", 12, e, .16, h=10)
    blob(224, 90, 19, 18, "purple", 18, 1, .12)
    for i in range(7): a = i * 2 * math.pi / 7; tube([(312 + 9 * math.cos(a), 118 + 9 * math.sin(a)), (312 + 26 * math.cos(a), 118 + 26 * math.sin(a))], 9, "blue"); blob(312 + 27 * math.cos(a), 118 + 27 * math.sin(a), 9, 9, "lblue", 9, i, .15); ball(312 + 14 * math.cos(a), 118 + 14 * math.sin(a), 5, "purple", 8)
    blob(515, 86, 47, 40, "red", 38, 4, .1); blob(685, 86, 52, 42, "teal", 40, 5, .08)
    turned(lambda: receptor(612, 104, 36, 7, "green", h=30), (612, 86), -90); tube([(558, 86), (590, 86)], 7, "red", 30); ball(595, 86, 8, "red", 30)
    for i, x in enumerate((352, 388, 424, 460)): blob(x - 7, 246, 11, 16, "yellow", 13, i, .18); blob(x + 8, 246, 11, 16, "orange", 13, i + 4, .18)

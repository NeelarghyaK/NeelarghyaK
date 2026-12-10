"""Builds six candidate animated pixel characters + a preview page.
Run: python tools/make_options.py  -> assets/options/*.svg, preview.html"""
from pathlib import Path
from pixel import Anim, box, g, hop, line, mirror, sprite, svg

W, H, S = 64, 40, 5
OUT = Path(__file__).resolve().parent.parent / "assets" / "options" / "set1-scenes"
OUT.mkdir(parents=True, exist_ok=True)


# ------------------------------------------------------------ 1. slime + graph
def slime():
    a = Anim(7)
    nodes = {"A": (8, 30), "B": (20, 13), "E": (32, 31), "C": (44, 17), "D": (56, 29)}
    edges = ["AB", "AE", "BE", "BC", "EC", "CD", "ED"]
    colour = {"A": "R", "B": "B", "E": "Y", "C": "R", "D": "B"}  # a proper 3-colouring
    order = ["A", "B", "E", "C", "D"]
    body = "".join(box(x, y, 1, 1, "#3a4466") for x in range(2, 64, 6) for y in range(3, 40, 6))
    body += "".join(line(*nodes[e[0]], *nodes[e[1]], "l") for e in edges)
    node_rows = [".XXX.", "XXXXX", "XXXXX", "XXXXX", ".XXX."]
    land = {"A": 0.0}
    for i in range(1, 5):
        land[order[i]] = 0.5 + (i - 1) + 0.6
    for k, (x, y) in nodes.items():
        body += sprite(x - 2, y - 2, [r.replace("X", "w") for r in node_rows])
        ranges = [(land[k], 6.0)] + ([(6.8, 7)] if k == "A" else [])
        body += g(a.vis(ranges), sprite(x - 2, y - 2, [r.replace("X", colour[k]) for r in node_rows]))
    # slime path
    top = {k: (x, y - 2) for k, (x, y) in nodes.items()}
    samples, squash = [(0, *top["A"])], []
    for i in range(4):
        t0 = 0.5 + i
        samples += hop(t0, 0.6, top[order[i]], top[order[i + 1]], 9)
        squash += [(t0 - 0.12, t0), (t0 + 0.6, t0 + 0.75)]
    for t0 in (4.4, 4.9):  # celebration bounces
        samples += hop(t0, 0.35, top["D"], top["D"], 4, 4)
        squash += [(t0 + 0.35, t0 + 0.45)]
    samples += hop(6.0, 0.8, top["D"], top["A"], 16, 12)
    squash += [(5.85, 6.0), (6.8, 6.95)]
    normal = sprite(-4, -6, ["..yyyy..", ".yWyyyy.", "yyyyyyyy", "yyKyyKyy", "yyyyyyyy", ".gggggg."])
    flat = sprite(-5, -4, ["..yyyyyy..", ".yWyyyyyyy.", "yyyKyyKyyyy"[:10], ".gggggggg."])
    flip = [(s, e) for s, e in squash]
    nonflat = []
    cur = 0
    for s, e in sorted(flip):
        nonflat.append((cur, s))
        cur = e
    nonflat.append((cur, 7))
    body += g(a.move(samples), g(a.vis(nonflat), normal) + g(a.vis(flip), flat))
    sparkle = sprite(54, 14, ["..Y..", ".Y.Y.", "Y...Y", ".Y.Y.", "..Y.."])
    body += g(a.vis([(4.4, 4.7), (4.9, 5.2), (5.4, 5.7)]), sparkle)
    return svg(W, H, S, a, body, "A slime hops across a graph, colouring each node", "#1a1c2c")


# ------------------------------------------------------------ 2. cat coder
def cat():
    a = Anim(6)
    body = box(0, 32, W, 8, "#3a2b4a") + box(0, 31, W, 1, "#5a4570")
    body += box(46, 4, 12, 11, "l") + box(47, 5, 10, 9, "n") + box(51, 5, 1, 9, "l")
    body += sprite(48, 6, [".YY", "YY.", "YY.", ".YY"])
    body += "".join(g(a.vis([(i, i + 0.7)], 2.1) if i else "", box(x, y, 1, 1, "W")) for i, (x, y) in enumerate([(55, 7), (53, 11), (49, 12)]))
    # tail (two frames) drawn behind body
    tA = [(39, 29), (40, 28), (41, 27), (42, 26), (42, 25), (42, 24), (41, 23), (41, 22)]
    tB = [(39, 29), (40, 28), (41, 27), (42, 26), (43, 25), (44, 24), (45, 23), (45, 22)]
    def tail(pts):
        return "".join(box(x, y, 2, 1, "O" if i < len(pts) - 2 else "o") for i, (x, y) in enumerate(pts))
    body += g(a.alt(1.2), tail(tA)) + g(a.alt(1.2, True), tail(tB))
    body += sprite(22, 21, [
        "..OOOOOOOOOOOO..",
        ".OOOOOOOOOOOOOO.",
        "OOOOOOOOOOOOOOOO", "OOOOOOOOOOOOOOOO", "OOOOOOOOOOOOOOOO",
        "OOOOOOOOOOOOOOOO", "OOOOOOOOOOOOOOOO", "oOOOOOOOOOOOOOOo", "oOOOOOOOOOOOOOOo",
    ])
    head = sprite(24, 9, [
        ".O..........O.",
        ".OO........OO.",
        ".OPO......OPO.",
        ".OOOOoOOoOOOO.",
        "OOOOOoOOoOOOOO",
        "OOOOOOOOOOOOOO",
        "OOOWKOOOOWKOOO",
        "OOOKKOOOOKKOOO",
        "OOOOOWPPWOOOOO",
        ".OOOWWWWWWOOO.",
        "..OOOOOOOOOO..",
        "...oooooooo...",
    ])
    blink = sprite(27, 15, ["OOOOOOOOO", "KK....KK."[:0] + "KKOOOOKKO"])
    ear = sprite(24, 9, [".O", "OO", ".."]) + box(25, 9, 1, 1, "#262b44")
    body += g(a.vis([(0, 6)]), head)
    body += g(a.vis([(2.0, 2.15), (4.6, 4.75)]), blink)
    body += g(a.vis([(3.2, 3.5)]), box(24, 9, 2, 2, "#262b44") + sprite(23, 10, ["OO"]))
    body += sprite(26, 21, [
        "llllllllllll", "lLLLLLLLLLLl", "lLLLLLLLLLLl", "lLLLLYLLLLLl",
        "lLLYYYYLLLLl", "lLLLLYLLLLLl", "lLLLLLLLLLLl", "lLLLLLLLLLLl", "llllllllllll",
    ])
    body += box(16, 30, 34, 1, "D") + box(16, 31, 34, 1, "d") + box(18, 32, 2, 8, "d") + box(46, 32, 2, 8, "d")
    pawn = sprite(10, 24, [".KK.", "KKKK", ".KK.", ".KK.", "KKKK", "KKKK"])
    body += box(8, 30, 8, 1, "D") + box(8, 31, 8, 1, "d")
    body += pawn
    pa, pb = sprite(24, 28, ["WW", ".."]) + sprite(38, 29, ["WW"]), sprite(24, 29, ["WW"]) + sprite(38, 28, ["WW"])
    body += g(a.alt(0.36), pa) + g(a.alt(0.36, True), pb)
    zz = sprite(40, 6, ["KKK", "..K", ".K.", "K..", "KKK"])
    body += g(a.vis([(4.0, 5.6)]), g("", sprite(40, 6, ["WWW", "..W", ".W.", "W..", "WWW"])))
    return svg(W, H, S, a, body, "A cat typing on a laptop at night", "#262b44")


# ------------------------------------------------------------ 3. chess knight
KNIGHT = [
    "....K.K.....",
    "...KWKWK....",
    "..KmWWWWK...",
    ".KmWWWWWWK..",
    ".KmWKKWWWWK.",
    "KmmWKWWWWWWK",
    "KmWWWWWWWWWK",
    "KmWWWWWWWPWK",
    "KmWWWWKKKKK.",
    ".KWWWWK.....",
    ".KWWWWK.....",
    "KwWWWWwK....",
    "KKKKKKKK....",
]


def knight():
    a = Anim(10)
    x0, y0, cw, ch = 8, 14, 8, 6
    body = box(x0 - 2, y0 - 2, 6 * cw + 4, 4 * ch + 4, "d") + box(x0 - 1, y0 - 1, 6 * cw + 2, 4 * ch + 2, "D")
    for c in range(6):
        for r in range(4):
            body += box(x0 + c * cw, y0 + r * ch, cw, ch, "#e4d2aa" if (c + r) % 2 == 0 else "#7a5c4a")
    body += sprite(x0 + 5 * cw + 2, y0 + 3 * ch - 4, [".KK.", "KKKK", ".KK.", "KKKK"])  # a pawn to chase
    path = [(0, 3), (1, 1), (3, 0), (4, 2), (5, 0)]
    pos = [(x0 + c * cw + cw // 2, y0 + r * ch + ch - 1) for c, r in path]
    samples = [(0, *pos[0])]
    for i in range(4):
        samples += hop(0.4 + i, 0.5, pos[i], pos[i + 1], 8)
    for i in range(4):
        samples += hop(5.4 + i, 0.5, pos[4 - i], pos[3 - i], 8)
    for base, p in ((4.2, pos[4]), (9.2, pos[0])):
        for j in range(6):
            samples.append((base + j * 0.12, p[0] + (1 if j % 2 == 0 else -1), p[1]))
        samples.append((base + 0.72, *p))
    right = sprite(-6, -13, KNIGHT)
    left = sprite(-6, -13, mirror(KNIGHT))
    heart = sprite(7, -16, [".R.R.", "RRRRR", ".RRR.", "..R.."])
    body += g(a.move(samples), g(a.vis([(0, 5.3)]), right) + g(a.vis([(5.3, 10)]), left)
              + g(a.vis([(4.2, 5.0), (9.2, 10)]), heart))
    return svg(W, H, S, a, body, "A cute chess knight hopping in L-shapes", "#2b2140")


# ------------------------------------------------------------ 4. robot
def robot():
    a = Anim(6)
    body = box(0, 33, W, 7, "#1d3b47") + box(0, 32, W, 1, "#2d5a6b")
    body += "".join(box(x, y, 1, 1, "#2d5a6b") for x, y in [(6, 6), (14, 12), (50, 5), (57, 14), (9, 22), (54, 24)])
    bot = ""
    bot += box(31, 6, 2, 5, "l")
    bot += g(a.alt(1.0), box(30, 4, 4, 3, "R")) + g(a.alt(1.0, True), box(30, 4, 4, 3, "#5a2030"))
    bot += sprite(23, 11, [
        "..LLLLLLLLLLLLLL..",
        ".LLLLLLLLLLLLLLLL.",
        "LLkkkkkkkkkkkkkkLL",
    ] + ["LLkkkkkkkkkkkkkkLL"] * 8 + [
        "LLLLLLLLLLLLLLLLLL",
        "LLLLLLLLLLLLLLLLLL",
        "lLLLLLLrLLLLLLLLLl",
        ".llllllllllllllll.",
    ])
    sx, sy = 25, 13
    eyes = sprite(sx + 3, sy + 3, [".C.....C.", "C.C...C.C"]) + sprite(sx + 5, sy + 6, ["CCC"[:0] + ".CCC."])
    blink = sprite(sx + 3, sy + 4, ["CCC...CCC"])
    heart = sprite(sx + 3, sy + 1, [".pp.pp.", "ppppppp", "ppppppp", ".ppppp.", "..ppp..", "...p..."])
    gg = sprite(sx + 2, sy + 1, [".yy...yy.", "y....y...", "y.yy.y.yy", "y..y.y..y", ".yy...yy."])
    bot += g(a.vis([(0, 1.3), (1.45, 2)]), eyes) + g(a.vis([(1.3, 1.45)]), blink)
    bot += g(a.vis([(2, 4)]), heart) + g(a.vis([(4, 6)]), gg)
    bot += sprite(19, 19, ["LL.", "LLL", "LLL", ".LL", ".ll"])  # left arm
    up1 = sprite(41, 9, [".LL", "LLL", "LL.", "LL.", "LL.", "LL.", "LLL", "LLL"])
    up2 = sprite(41, 9, ["LL.", "LLL", ".LL", "LL.", "LL.", "LL.", "LLL", "LLL"])
    rest = sprite(41, 19, ["LLL", "LLL", "LL.", "ll."])
    bot += g(a.vis([(2, 4)]), g(a.alt(0.5), up1) + g(a.alt(0.5, True), up2)) + g(a.vis([(0, 2), (4, 6)]), rest)
    tread = box(22, 28, 20, 4, "K")
    tA = "".join(box(x, 29, 1, 2, "l") for x in range(23, 41, 3))
    tB = "".join(box(x, 29, 1, 2, "l") for x in range(24, 42, 3))
    bot += tread + g(a.alt(0.4), tA) + g(a.alt(0.4, True), tB)
    body += g(a.move([(0, 0, 0), (0.4, 0, 1), (0.8, 0, 0)], 0.8), bot)
    return svg(W, H, S, a, body, "A tiny robot blinking, showing a heart and GG", "#12303a")


# ------------------------------------------------------------ 5. ghost gamer
def ghost():
    a = Anim(6)
    body = "".join(g(a.alt(1.6 + i * 0.3), box(x, y, 1, 1, "w")) for i, (x, y) in enumerate(
        [(4, 4), (22, 3), (40, 7), (58, 3), (52, 14), (13, 10), (60, 22)]))
    body += box(0, 35, W, 5, "#1d2552")
    tv = box(4, 17, 18, 15, "D") + box(5, 18, 16, 13, "d") + box(6, 19, 14, 11, "K")
    tv += line(9, 16, 7, 13, "l") + line(16, 16, 18, 13, "l") + box(8, 32, 2, 3, "d") + box(17, 32, 2, 3, "d")
    tv += box(7, 26, 1, 3, "C") + g(a.move([(0, 0, 0), (0.5, 0, -2), (1, 0, -1), (1.5, 0, 0)], 2), box(18, 25, 1, 3, "C"))
    ball = [(0, 8, 20), (0.5, 11, 23), (1, 14, 26), (1.5, 17, 23), (2, 14, 20), (2.5, 11, 22), (3, 8, 24)]
    tv += g(a.move([(t, x - 8, y - 20) for t, x, y in ball] + [(3.5, 0, 0)], 3.5), box(8, 20, 1, 1, "y"))
    body += tv
    G = [
        ".....KKKKKK.....", "...KKWWWWWWKK...", "..KWWWWWWWWWWK..", ".KWWWWWWWWWWWWK.",
        ".KWWWWWWWWWWWWK.", "KWWWKKWWWWKKWWWK", "KWWWKKWWWWKKWWWK", "KWWWWWWWWWWWWWWK",
        "KWWPWWWKKWWWPWWK", "KWWWWWWWWWWWWWWK", "KWWWWWWWWWWWWWWK", "KWWWWWWWWWWWWWWK",
        "KWWWWWWWWWWWWWWK", "KWWWWWWWWWWWWWWK",
    ]
    wA = ["KWWWKWWWWWKWWWWK", "KWWK.KWWWK.KWWK.", ".KK...KKK...KK.."]
    wB = ["KWWWWWKWWWWWKWWK", ".KWWK.KWWWK.KWWK", "..KK...KKK...KK."]
    gx, gy = 36, 12
    gh = sprite(gx, gy, G) + g(a.alt(0.6), sprite(gx, gy + 14, wA)) + g(a.alt(0.6, True), sprite(gx, gy + 14, wB))
    gh += sprite(gx + 2, gy + 10, [
        ".WkkkkkkkkkW.", "WkLkkkkkkRkkW", "kLLLkkkkRkYk.", ".kLkkkkkkYk..", "..kk....kk...",
    ])
    gh += g(a.vis([(4.3, 4.45)]), sprite(gx + 4, gy + 5, ["WW....WW", "KK....KK"]))
    body += g(a.move([(0, 0, 0), (0.5, 0, -1), (1.0, 0, -2), (1.5, 0, -1), (2.0, 0, 0)], 2.0), gh)
    for i, (x, col, d) in enumerate([(38, "p", 0.0), (47, "Y", 1.0), (52, "p", 2.0)]):
        shape = [".p.p.", "ppppp", ".ppp.", "..p.."] if col == "p" else ["..Y..", ".YYY.", "..Y.."]
        rise = [(d + j * 0.2, 0, -j * 2) for j in range(6)] + [(d + 1.2, 0, 0)]
        body += g(a.vis([(d, d + 1.2)]), g(a.move(rise), sprite(x, 9, shape)))
    return svg(W, H, S, a, body, "A ghost floating and playing video games", "#29366f")


# ------------------------------------------------------------ 6. frog vs fly
def frog():
    a = Anim(6)
    body = box(0, 0, W, 14, "#5aa7c9") + box(0, 14, W, 26, "#2b6a8c")
    body += box(0, 14, W, 1, "#7fc8de")
    body += "".join(g(a.alt(1.4 + (i % 3) * 0.4, i % 2 == 1), box(x, y, 4, 1, "#4f93b5")) for i, (x, y) in enumerate(
        [(30, 19), (50, 23), (8, 37), (44, 37), (56, 33), (26, 38)]))
    body += "".join(line(x, 25, x + (1 if i % 2 else -1), 10 + i * 2, "g") for i, x in enumerate([58, 60, 62]))
    body += sprite(2, 31, ["...gggggggggggggggg...", ".ggggggggggggggggggggg", "ggggggGgggggggggggggg.", ".GGGGGGGGGGGGGGGGGGG.."])
    body += sprite(28, 32, ["..gggggggggggggg..", "gggggggggggggggggg", ".GGGGGGGGGGGGGGGG."])
    for c in range(4):
        for r in range(3):
            body += box(31 + c * 3, 26 + r * 2, 3, 2, "#e4d2aa" if (c + r) % 2 == 0 else "#7a5c4a")
    body += sprite(32, 23, [".W.", "WWW", ".W.", "WWW"]) + sprite(39, 22, [".K.", "KKK", ".K.", ".K.", "KKK"])
    fx, fy = 6, 21
    F = [
        "..ggg....ggg..", ".gWWKg..gWWKg.", ".gWWKggggWWKg.", "gggggggggggggg", "gggggggggggggg",
        "gPgKKKKKKKKKPg", "gggggggggggggg", "Gggyyyyyyyyggg", ".Ggyyyyyyyygg.", "..GGG....GGG..",
    ]
    body += sprite(fx, fy, F)
    body += g(a.vis([(4.4, 4.6), (4.8, 5.0), (5.2, 5.4)]), sprite(fx - 1, fy + 3, ["g" + "." * 14 + "g"] * 3))
    body += g(a.vis([(4.2, 4.4)]), line(fx + 13, fy + 5, 30, 19, "p"))
    loop = [(t * 0.3, 46 + 6 * __import__("math").cos(t * 0.9), 15 + 4 * __import__("math").sin(t * 1.3)) for t in range(13)]
    path = loop + [(4.2, 30, 19), (4.3, 30, 19), (5.0, 66, 12), (6.0, *loop[0][1:])]
    fly = sprite(-1, -1, ["KKK", ".K."]) + g(a.alt(0.2), sprite(-2, -3, ["WW.WW", "WW.WW"])) + g(a.alt(0.2, True), sprite(-2, -2, ["WW.WW"]))
    body += g(a.vis([(0, 4.3), (5.0, 6)]), g(a.move(path), fly))
    return svg(W, H, S, a, body, "A frog on a lily pad plays chess and catches a fly", "#2b6a8c")


OPTIONS = [
    ("1", "Slime blob", "Hops across a graph and colours each node (a proper 3-colouring), then celebrates.", slime),
    ("2", "Cat coder", "Types on a laptop at night, tail swishing, blinks, ear twitch, dozes off for a moment.", cat),
    ("3", "Knight buddy", "A cute chess knight hopping in real L-shaped moves, with a victory wiggle.", knight),
    ("4", "Tiny robot", "Antenna blinks, happy eyes, then waves with a heart, then GG.", robot),
    ("5", "Ghost gamer", "Floats with a controller in front of a little retro TV; hearts and stars pop out.", ghost),
    ("6", "Frog vs fly", "A frog plays chess on a lily pad, then snaps up the fly with its tongue.", frog),
]

cards = ""
for num, name, desc, fn in OPTIONS:
    (OUT / f"option{num}.svg").write_text(fn(), encoding="utf-8")
    cards += f"""<div class="card"><img src="option{num}.svg" alt="{name}"><h2><span>#{num}</span> {name}</h2><p>{desc}</p></div>"""

(OUT / "preview.html").write_text(f"""<!DOCTYPE html><html><head><meta charset="utf-8"><title>Pick your pixel buddy</title>
<style>
body{{margin:0;background:#0d1117;color:#e6edf3;font-family:system-ui,Segoe UI,sans-serif;padding:32px}}
h1{{text-align:center;font-weight:600;margin:0 0 6px}} .sub{{text-align:center;color:#8b949e;margin:0 0 28px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(380px,1fr));gap:24px;max-width:1300px;margin:auto}}
.card{{background:#161b22;border:1px solid #30363d;border-radius:12px;padding:16px}}
.card img{{width:100%;height:auto;display:block;border-radius:8px}}
h2{{font-size:18px;margin:14px 0 4px}} h2 span{{color:#58a6ff}} p{{margin:0;color:#8b949e;font-size:14px;line-height:1.45}}
.light{{background:#fff;color:#1f2328}} .light .card{{background:#f6f8fa;border-color:#d0d7de}}
button{{display:block;margin:0 auto 24px;background:#21262d;color:#e6edf3;border:1px solid #30363d;border-radius:6px;padding:6px 14px;cursor:pointer}}
</style></head><body>
<h1>Pick your pixel buddy</h1><p class="sub">All six are original, animated with CSS only, so they'll work inside a GitHub README.</p>
<button onclick="document.body.classList.toggle('light')">Toggle GitHub light / dark</button>
<div class="grid">{cards}</div></body></html>""", encoding="utf-8")
print("built", [p.name for p in sorted(OUT.iterdir())])

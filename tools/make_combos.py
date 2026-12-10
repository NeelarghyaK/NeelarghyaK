"""Three-animal banner combos with interactions (transparent bg, CSS only).
Run: python tools/make_combos.py -> assets/options/set4-combos/*.svg + preview.html"""
import math
from pathlib import Path
import make_meadow as m
from make_animals import bunny, sausage, overlay, single, back_and_forth
from make_animals2 import capybara
from pixel import PAL, Anim, hop, mirror, sprite

W, H, S = m.W, m.H, m.S
OUT = Path(__file__).resolve().parent.parent / "assets" / "options" / "set4-combos"
OUT.mkdir(parents=True, exist_ok=True)


def wrap(anim, body, label, with_bird=True):
    m.css.clear(); m.body.clear()
    m.css.append("@keyframes flip{0%{opacity:1}50%{opacity:0}100%{opacity:0}}")
    tree = m.tree()
    if with_bird:
        m.bird_layer()
    style = anim.style().replace("</style>", "".join(m.css) + "</style>")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W * S}" height="{H * S}" '
            f'shape-rendering="crispEdges" role="img" aria-label="{label}"><title>{label}</title>{style}'
            f'{tree}{body}{"".join(m.body)}</svg>')


def both(anim, ranges_r, ranges_l, rows, pal, mirror_too=True):
    out = f'<g class="{anim.vis(ranges_r)}">{sprite(0, 0, rows, pal)}</g>'
    if mirror_too:
        out += f'<g class="{anim.vis(ranges_l)}">{sprite(0, 0, mirror(rows), pal)}</g>'
    return out


def shift(ranges, dt):
    return [(s + dt, e + dt) for s, e in ranges]


# ------------------------------------------------------------- A: cat + ball + tortoise
CAT_PAL = {**PAL, "V": "#8fa8ff", "v": "#5c6fd6", "n": "#3d3b8e", "p": "#ff8fab", "K": "#1a1c2c"}
WALK_A = [
    "..........V....V", "..........VV..VV", "..........VVVVVV", ".V........VKVVKV", "V.........VVVpVV",
    ".VVVVVVVVVVVVVV.", "..VnVVnVVnVVVV..", "..VVVVVVVVVVVV..", "..vvvvvvvvvvvv..", "..V.V......V.V..",
]
WALK_B = WALK_A[:9] + [".V...V....V...V."]
SIT = [
    "..........V....V", "..........VV..VV", "..........VVVVVV", "..........VKVVKV", "..........VVVpVV",
    ".........VVVVVV.", "......VVVVnVVV..", "V....VVVVVnVVV..", ".V..VVVVVVVnVV..", "..VvvvvvvvVVVV..",
]
SWIPE = overlay(SIT, ["VV"], 14, 7)
CROUCH = ["." * 16] + WALK_A[:8] + ["..VVvvvvvvvvVV.."]
BALL_PAL = {**PAL, "R": "#ff5d73", "Y": "#ffd60a"}
BALL_A = [".RY.", "RRYY", "YYRR", ".YR."]
BALL_B = [".YR.", "YYRR", "RRYY", ".RY."]
TORT_PAL = {**PAL, "S": "#5a189a", "G": "#ffd60a", "s": "#3c096c", "T": "#80ed99", "t": "#52b788", "K": "#1a1c2c"}
TORT = [
    ".....SSSSSS......", "...SSGSSGSSS.....", "..SGSSSGSSSGS.TT.", ".SSSSGSSSGSSSTTKT",
    "tSSSSSSSSSSSSTTTT", ".ssssssssssssss..",
]


def cat_ball_tortoise():
    C, HC = 10.0, 5.0
    a = Anim(C)
    A, B = 14, 62
    M = A + B + 20
    cy, by = H - 10, H - 4
    # cat path for the first half (facing right), mirrored for the second half
    half = [(0, A, cy), (1.5, A, cy)]
    half += [(1.5 + 1.5 * k / 30, A + (B - 6 - A) * k / 30, cy) for k in range(31)]
    half += [(3.0 + 0.1 * k, B - 6 + (k % 2), cy) for k in range(6)]
    half += hop(3.6, 0.5, (B - 6, cy), (B + 20, cy), 9, 10)
    half += [(HC - 0.001, B + 20, cy)]
    cat = half + [(t + HC, M - x, y) for t, x, y in half]
    # ball rolls with decaying bounces
    bh = [(0, A + 16, by)]
    for k in range(27):
        u = k / 26
        e = 1 - (1 - u) ** 2
        bh.append((0.7 + 1.3 * u, A + 16 + (B - A) * e, by - 3 * abs(math.sin(3 * math.pi * u)) * (1 - u)))
    bh.append((HC - 0.001, B + 16, by))
    ball = bh + [(t + HC, M + 12 - x, y) for t, x, y in bh]

    r = dict(sit=[(0, .5), (.7, 1.5)], swipe=[(.5, .7)], walk=[(1.5, 3.0)], crouch=[(3.0, 3.6)], jump=[(3.6, 4.1)])
    left_sit = [(4.1, 5.0)]
    walk_alt = (f'<g class="{a.alt(.24)}">{{}}</g><g class="{a.alt(.24, True)}">{{}}</g>')
    body_r, body_l = "", ""
    for key, rows in (("sit", SIT), ("swipe", SWIPE), ("crouch", CROUCH), ("jump", WALK_A)):
        rr = r[key]
        body_r += f'<g class="{a.vis(rr + shift(left_sit, HC) if key == "sit" else rr)}">{sprite(0, 0, rows, CAT_PAL)}</g>'
        ll = shift(rr, HC) + (left_sit if key == "sit" else [])
        body_l += f'<g class="{a.vis(ll)}">{sprite(0, 0, mirror(rows), CAT_PAL)}</g>'
    body_r += f'<g class="{a.vis(r["walk"])}">' + walk_alt.format(sprite(0, 0, WALK_A, CAT_PAL), sprite(0, 0, WALK_B, CAT_PAL)) + "</g>"
    body_l += f'<g class="{a.vis(shift(r["walk"], HC))}">' + walk_alt.format(
        sprite(0, 0, mirror(WALK_A), CAT_PAL), sprite(0, 0, mirror(WALK_B), CAT_PAL)) + "</g>"
    cat_svg = f'<g class="{a.move(cat)}">{body_r}{body_l}</g>'

    rolling = [(.7, 2.0), (HC + .7, HC + 2.0)]
    still = [(0, .7), (2.0, HC + .7), (HC + 2.0, C)]
    ball_svg = (f'<g class="{a.move(ball)}"><g class="{a.vis(still)}">{sprite(0, 0, BALL_A, BALL_PAL)}</g>'
                f'<g class="{a.vis(rolling)}"><g class="{a.alt(.16)}">{sprite(0, 0, BALL_A, BALL_PAL)}</g>'
                f'<g class="{a.alt(.16, True)}">{sprite(0, 0, BALL_B, BALL_PAL)}</g></g></g>')

    # the tortoise: very slow, very unbothered, walks the whole width
    TC = 90
    tw = 17
    span = W + tw + 4
    xs = [(-tw - 2 + k, True) for k in range(span)] + [(W + 2 - k, False) for k in range(span)]
    r0 = int(len(xs) * 0.12)                      # start already on screen
    xs = xs[r0:] + xs[:r0]
    step = TC / len(xs)
    tpts = [(i * step, x, H - 7) for i, (x, _) in enumerate(xs)] + [(TC, xs[0][0], H - 7)]
    right_r, left_r, i = [], [], 0
    while i < len(xs):
        j = i
        while j < len(xs) and xs[j][1] == xs[i][1]:
            j += 1
        (right_r if xs[i][1] else left_r).append((i * step, j * step))
        i = j
    legs_a, legs_b = TORT + ["..TT......TT....."], TORT + ["...TT....TT......"]
    blink = overlay(legs_a, ["T"], 15, 3)

    def tface(f):
        return (f'<g class="{a.alt(1.6)}">{sprite(0, 0, f(legs_a), TORT_PAL)}</g>'
                f'<g class="{a.alt(1.6, True)}">{sprite(0, 0, f(legs_b), TORT_PAL)}</g>'
                f'<g class="{a.vis([(3.6, 3.9)], 4.0)}">{sprite(0, 0, f(blink), TORT_PAL)}</g>')
    tort_svg = (f'<g class="{a.move(tpts, TC)}"><g class="{a.vis(right_r, TC)}">{tface(lambda x: x)}</g>'
                f'<g class="{a.vis(left_r, TC)}">{tface(mirror)}</g></g>')
    return wrap(a, tort_svg + ball_svg + cat_svg, "A cat chasing and pouncing on a ball while a tortoise strolls by, unbothered")


# ------------------------------------------------------------- B: the chase
def chase(dog_colors=None):
    C = 14.0
    a = Anim(C)
    dog_f, dog_pal = sausage()
    dog_pal = {**dog_pal, **(dog_colors or {})}
    bun_f, bun_pal = bunny()
    gap = 36
    bun, dog = [], []
    n = 120
    for k in range(n + 1):                      # 0-6s: bunny runs right, dog chasing
        t = 6 * k / n
        x = -12 + (W + 62) * k / n
        u = (t % .5) / .5
        bun.append((t, x, H - 11 - 7 * 4 * u * (1 - u)))
        dog.append((t, x - gap, H - 11))
    for k in range(n + 1):                      # 7-13s: dog flees left, bunny chasing
        t = 7 + 6 * k / n
        x = W + 4 - (W + 70) * k / n
        u = ((t - 7) % .5) / .5
        dog.append((t, x, H - 11))
        bun.append((t, x + gap, H - 11 - 7 * 4 * u * (1 - u)))
    bun.append((C, *bun[-1][1:])); dog.append((C, *dog[-1][1:]))
    R, L = [(0, 6.5)], [(6.5, C)]
    hop_air = [(k * .5 + .06, k * .5 + .44) for k in range(int(C / .5))]

    def bunny_face(f):
        ground = [(0, C)]
        return (f'<g class="{a.vis(hop_air)}">{sprite(0, 0, f(bun_f[1]), bun_pal)}</g>'
                f'<g class="{a.vis([(s, e) for s, e in zip([0] + [h[1] for h in hop_air], [h[0] for h in hop_air] + [C])])}">'
                f'{sprite(0, 0, f(bun_f[0]), bun_pal)}</g>')
    bun_svg = (f'<g class="{a.move(bun)}"><g class="{a.vis(R)}">{bunny_face(lambda x: x)}</g>'
               f'<g class="{a.vis(L)}">{bunny_face(mirror)}</g></g>')

    def dog_face(f):
        return (f'<g class="{a.alt(.16)}">{sprite(0, 0, f(dog_f[0]), dog_pal)}</g>'
                f'<g class="{a.alt(.16, True)}">{sprite(0, 0, f(dog_f[1]), dog_pal)}</g>')
    sweat = sprite(3, -3, [".B", "BB"], {**PAL, "B": "#48cae4"})
    bang = sprite(24, -6, ["Y", "Y", "Y", ".", "Y"], {**PAL, "Y": "#ffd60a"})
    dog_svg = (f'<g class="{a.move(dog)}"><g class="{a.vis(R)}">{dog_face(lambda x: x)}'
               f'<g class="{a.vis([(0, 6.5)])}">{bang}</g></g>'
               f'<g class="{a.vis(L)}">{dog_face(mirror)}<g class="{a.alt(.3)}">{sweat}</g></g></g>')
    return wrap(a, dog_svg + bun_svg, "A sausage dog chases a bunny, then the bunny chases the dog back")


# ------------------------------------------------------------- C: capybara taxi
def capy_taxi():
    import make_animals as ma
    ma.H = H
    cap_f, cap_pal = capybara()
    up, down, sit, bird_pal = m.bird()
    pal = {**cap_pal, **bird_pal, "d": "#ffd60a", "o": "#ff9f1c", "C": cap_pal["C"], "c": cap_pal["c"], "O": cap_pal["O"]}
    baby = ["...dd..", "..ddKo.", "d.dddd.", "dddddd.", ".dddd.."]
    feet = {0: "..o.o..", 1: "...o..."}

    def frame(i):
        canvas = ["." * 48] * 19
        for j, x in enumerate((0, 9, 18)):
            canvas = overlay(canvas, baby + [feet[(i + j) % 2]], x, 13)
        canvas = overlay(canvas, cap_f[i], 29, 8)
        return overlay(canvas, sit, 29, 0)
    return single(lambda: ([frame(0), frame(1)], pal), 40, back_and_forth(40),
                  "A capybara gives the bird a ride while three ducklings follow", frame_ms=0.5)


def capy_with_tree():
    svg = capy_taxi()
    m.css.clear(); m.body.clear()
    tree = m.tree()
    i = svg.index("</style>") + len("</style>")
    return svg[:i] + tree + svg[i:]


COMBOS = [
    ("1", "Cat, ball & unbothered tortoise",
     "The cat swats a ball, chases it, wiggles, pounces over it and swats it back, again and again. "
     "A purple-and-gold tortoise slowly crosses the whole screen, not caring at all. The bird visits the tree.",
     cat_ball_tortoise),
    ("2", "The chase",
     "A sausage dog chases a bouncing bunny off-screen... then they come back the other way, with the bunny "
     "chasing the panicking dog (sweat drops included). The bird visits the tree.",
     chase),
    ("3", "Capybara taxi",
     "The calm matcha capybara strolls along with the bird riding on its back and three ducklings waddling behind.",
     capy_with_tree),
]

if __name__ == "__main__":
    secs = ""
    for key, name, desc, fn in COMBOS:
        (OUT / f"combo{key}.svg").write_text(fn(), encoding="utf-8")
        secs += (f'<section><h2><span>#{key}</span> {name}</h2><p>{desc}</p>'
                 f'<div class="box dark"><img src="combo{key}.svg"></div><div class="box light"><img src="combo{key}.svg"></div></section>')
    (OUT / "preview.html").write_text(f"""<!DOCTYPE html><html><head><meta charset="utf-8"><title>Three-animal combos</title><style>
body{{margin:0;background:#010409;color:#e6edf3;font-family:system-ui,Segoe UI,sans-serif;padding:24px}}
h1{{text-align:center;font-weight:600;margin:0 0 4px}}.sub{{text-align:center;color:#8b949e;margin:0 0 24px}}
section{{max-width:900px;margin:0 auto 34px}}h2{{font-size:19px;margin:0 0 2px}}h2 span{{color:#58a6ff}}p{{color:#8b949e;margin:0 0 10px;font-size:14px}}
.box{{border:1px solid #30363d;border-radius:8px;padding:8px 18px;margin-bottom:6px}}.dark{{background:#0d1117}}.light{{background:#fff}}img{{display:block;width:100%}}
</style></head><body><h1>Three-animal combos</h1><p class="sub">Each shown on GitHub dark, then light.</p>{secs}</body></html>""", encoding="utf-8")
    print("built", sorted(p.name for p in OUT.iterdir()))

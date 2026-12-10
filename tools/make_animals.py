"""Set 2: transparent-background animal characters that roam across the README.
Run: python tools/make_animals.py -> assets/options/set2-animals/*.svg + preview.html"""
import math
from pathlib import Path
from pixel import PAL, Anim, mirror, sprite

OUT = Path(__file__).resolve().parent.parent / "assets" / "options" / "set2-animals"
OUT.mkdir(parents=True, exist_ok=True)
W, H, S = 168, 30, 5  # 840 x 150 px strip, transparent


def overlay(base, extra, dx=0, dy=0):
    rows = [list(r) for r in base]
    for j, r in enumerate(extra):
        for i, ch in enumerate(r):
            if ch != ".":
                rows[dy + j][dx + i] = ch
    return ["".join(r) for r in rows]


def pad(rows, w):
    return [r.ljust(w, ".") for r in rows]


# ---------------------------------------------------------------- characters
# Each returns (frames, palette); frames all face right and share one size.

def catraffe():
    pal = {**PAL, "V": "#b8a4ff", "v": "#7f6ad8", "T": "#5ef0c4", "p": "#ff8fb1", "K": "#1a1c2c"}
    base = pad([
        "............VVV..VVV",
        "............VpV..VpV",
        "............VVVVVVVV",
        "............VVKVVKVV",
        "...........pVVVVVVpV",
        "............VVVppVVv",
        ".............VVVVVv.",
        ".............VTVV...",
        ".............VVVT...",
        ".............TVVV...",
        ".............VVTV...",
        ".............VVVV...",
        ".............TVVV...",
        "...VVVVVVVVVVVVVV...",
        "..VVTVVVVVTVVVVVV...",
        "..VVVVVTVVVVVTVVV...",
        "..VVVVVVVVVVVVVVV...",
        "...vvvvvvvvvvvvvv...",
    ], 20)
    legsA = ["...v.v.......v.v", "...v.v.......v.v", "...K.K.......K.K"]
    legsB = ["..v...v.....v...v", "..v...v.....v...v", "..K...K.....K...K"]
    tailA = ["v.", ".v", ".v", "v."]
    tailB = [".T", "v.", "v.", ".v"]
    fa = overlay(overlay(base + ["." * 20] * 3, legsA, 0, 18), tailA, 1, 9)
    fb = overlay(overlay(base + ["." * 20] * 3, legsB, 0, 18), tailB, 1, 9)
    return [fa, fb], pal


def sausage():
    pal = {**PAL, "A": "#2ec4b6", "a": "#1a8f86", "E": "#ff7a59", "Y": "#ffd23f", "K": "#1a1c2c", "p": "#ff6b8b"}
    base = pad([
        "......................AAAA...",
        ".....................AAAAAA..",
        "....................EEAKAAAAA",
        "..AAAAAAAAAAAAAAAAAYEEAAAAAAK",
        ".AAAAAAAAAAAAAAAAAAYEEAAAAAA.",
        ".AAAAAAAAAAAAAAAAAAY.EAApp...",
        "..aaaaaaaaaaaaaaaaaa.........",
    ], 29)
    legsA = ["...a.a..........a.a..", "...K.K..........K.K.."]
    legsB = ["..a...a........a...a.", "..K...K........K...K."]
    tailA = ["a.", ".a", "..."]
    tailB = ["..", "a.", ".a"]
    fa = overlay(overlay(["." * 29] * 2 + base + ["." * 29] * 2, legsA, 0, 9), tailA, 0, 3)
    fb = overlay(overlay(["." * 29] * 2 + base + ["." * 29] * 2, legsB, 0, 9), tailB, 0, 3)
    return [fa, fb], pal


def bird():
    pal = {**PAL, "U": "#4cc9f0", "u": "#caf0f8", "m": "#f72585", "r": "#ffb703", "K": "#1a1c2c"}
    base = pad([
        "..........",
        "..........",
        "..........",
        "....UUUU..",
        "...UUUUKU.",
        "..UUUUUUUrr",
        "mUUUUUUUUr.",
        "mmUuuuuUU..",
        "..UuuuuU...",
        "...UUUU....",
        "..........",
        "..........",
    ], 11)
    up = overlay(base, ["..mm", ".mmm", "mmm.", "mm.."], 2, 0)
    down = overlay(base, ["mmmm", ".mmm", "..mm"], 2, 7)
    return [up, down], pal


def bunny():
    pal = {**PAL, "N": "#ffd166", "n": "#ef476f", "K": "#1a1c2c", "W": "#f4f4f4", "p": "#ef476f"}
    sit = [
        ".....N.N..",
        ".....NnNn.",
        ".....NnNn.",
        ".....NNNN.",
        "....NNNNNN",
        "....NNNKNN",
        "..NNNNNNNp",
        ".NNNNNNNN.",
        "WNNNNNNNN.",
        ".NNNNNNN..",
        "..NN..NN..",
    ]
    leap = [
        "......N.N.",
        "......NnNn",
        ".....NNnNn",
        "....NNNNNN",
        "...NNNNNNN",
        "..NNNNNNKN",
        ".NNNNNNNNp",
        "WNNNNNNNN.",
        ".NNNNNNN..",
        "NN....NN..",
        "..........",
    ]
    return [sit, leap], pal


def snail():
    pal = {**PAL, "Z": "#7209b7", "z": "#b5179e", "q": "#4cc9f0", "X": "#80ffdb", "x": "#48bfa3", "K": "#1a1c2c"}
    base = pad([
        "..................K.K",
        "..................X.X",
        "....zzzzz.........X.X",
        "...zZZZZZz........XXX",
        "..zZqqqqZZz......XXKX",
        "..zZqZZqqZz......XXXX",
        "..zZqZzZqZz.....XXXX.",
        "..zZqZZZqZz....XXXX..",
        "...zZqqqZz...XXXXX...",
        "XXXXXXXXXXXXXXXXXX...",
        "xxxxxxxxxxxxxxxxx....",
    ], 21)
    alt = [".................K..K", "..................XX."] + base[2:]
    return [base, alt], pal


# ---------------------------------------------------------------- motion
def walker(a, frames, pal, cycle, step, path_fn, flip=True, frame_ms=0.3):
    """Two-frame character following path_fn(t)->(x,y); faces direction of travel."""
    h = len(frames[0])
    w = max(len(r) for r in frames[0])
    right = "".join(f'<g class="{c}">{sprite(0, 0, f, pal)}</g>'
                    for c, f in zip((a.alt(frame_ms), a.alt(frame_ms, True)), frames))
    left = "".join(f'<g class="{c}">{sprite(0, 0, mirror(f), pal)}</g>'
                   for c, f in zip((a.alt(frame_ms), a.alt(frame_ms, True)), frames))
    n = int(cycle / step)
    samples = [(i * step, *path_fn(i * step, w, h)) for i in range(n + 1)]
    half = cycle / 2
    inner = f'<g class="{a.vis([(0, half)])}">{right}</g>' + (f'<g class="{a.vis([(half, cycle)])}">{left}</g>' if flip else "")
    return f'<g class="{a.move(samples)}">{inner}</g>'


def back_and_forth(cycle, y_fn=lambda t, x: 0):
    def path(t, w, h):
        half = cycle / 2
        span = W + w + 4
        x = -w - 2 + span * (t / half) if t <= half else W + 2 - span * ((t - half) / half)
        return x, H - h - 1 + y_fn(t, x)
    return path


def hopping(cycle, hop_len=1.0, height=7):
    def y(t, x):
        u = (t % hop_len) / hop_len
        return -height * 4 * u * (1 - u)
    return back_and_forth(cycle, y)


def flying(cycle):
    return back_and_forth(cycle, lambda t, x: -12 + 4 * math.sin(t * 2.6))


def svg(anim, body, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W * S}" height="{H * S}" '
            f'shape-rendering="crispEdges" role="img" aria-label="{label}"><title>{label}</title>'
            f'{anim.style()}{body}</svg>')


def single(fn, cycle, path, label, step=0.05, frame_ms=0.3):
    a = Anim(cycle)
    frames, pal = fn()
    return svg(a, walker(a, frames, pal, cycle, step, path, frame_ms=frame_ms), label)


def bunny_svg():
    a = Anim(12)
    frames, pal = bunny()
    hop_len = 0.6
    # sit frame on the ground, leap frame in the air
    cyc = 12
    h = len(frames[0]); w = 10
    path = hopping(cyc, hop_len, 8)
    n = int(cyc / 0.05)
    samples = [(i * 0.05, *path(i * 0.05, w, h)) for i in range(n + 1)]
    air = []
    t = 0.0
    while t < cyc:
        air.append((t + 0.08, t + hop_len - 0.08))
        t += hop_len
    ground = []
    cur = 0
    for s, e in air:
        ground.append((cur, s)); cur = e
    ground.append((cur, cyc))
    half = cyc / 2

    def face(rows_sit, rows_leap):
        return (f'<g class="{a.vis(ground)}">{sprite(0, 0, rows_sit, pal)}</g>'
                f'<g class="{a.vis(air)}">{sprite(0, 0, rows_leap, pal)}</g>')
    inner = (f'<g class="{a.vis([(0, half)])}">{face(*frames)}</g>'
             f'<g class="{a.vis([(half, cyc)])}">{face(mirror(frames[0]), mirror(frames[1]))}</g>')
    return svg(a, f'<g class="{a.move(samples)}">{inner}</g>', "A yellow bunny hopping across")


SETS = [
    ("a", "Catraffe", "A lavender cat with a giraffe neck and mint spots, strolling with a flicky tail.",
     lambda: single(catraffe, 14, back_and_forth(14), "A long-necked lavender cat walking across")),
    ("b", "Sausage dog", "An extra-long teal dachshund with coral ears and a yellow collar, wagging as it trots.",
     lambda: single(sausage, 12, back_and_forth(12), "A long teal dachshund trotting across", frame_ms=0.25)),
    ("c", "Bird", "An electric-blue bird with magenta wings, flapping and bobbing as it flies by.",
     lambda: single(bird, 9, flying(9), "A blue and magenta bird flying across", frame_ms=0.18)),
    ("d", "Bunny", "A sunny-yellow bunny with pink ears, bouncing across in little hops.", bunny_svg),
    ("e", "Galaxy snail", "A mint snail with a purple swirl shell, slowly sliding across and wiggling its eye stalks.",
     lambda: single(snail, 40, back_and_forth(40), "A snail with a purple shell sliding across", step=0.2, frame_ms=0.8)),
]

def build():
    cards = ""
    for key, name, desc, fn in SETS:
        (OUT / f"animal-{key}.svg").write_text(fn(), encoding="utf-8")
        cards += f"""<section><h2><span>{key}</span> {name}</h2><p>{desc}</p>
    <div class="dark"><img src="animal-{key}.svg"></div><div class="light"><img src="animal-{key}.svg"></div></section>"""

    (OUT / "preview.html").write_text(f"""<!DOCTYPE html><html><head><meta charset="utf-8"><title>Pixel animals</title>
    <style>
    body{{margin:0;background:#010409;color:#e6edf3;font-family:system-ui,Segoe UI,sans-serif;padding:28px}}
    h1{{text-align:center;margin:0 0 4px;font-weight:600}} .sub{{text-align:center;color:#8b949e;margin:0 0 26px}}
    section{{max-width:900px;margin:0 auto 30px}} h2{{font-size:18px;margin:0 0 2px}} h2 span{{color:#58a6ff;text-transform:uppercase;margin-right:4px}}
    p{{margin:0 0 10px;color:#8b949e;font-size:14px}}
    .dark,.light{{border-radius:8px;border:1px solid #30363d;padding:6px 0;margin-bottom:6px;overflow:hidden}}
    .dark{{background:#0d1117}} .light{{background:#ffffff}}
    img{{display:block;width:100%;height:auto}}
    </style></head><body><h1>Pixel animals, round 2</h1>
    <p class="sub">No background: they roam across the page. Each one is shown on GitHub's dark and light themes.</p>
    {cards}</body></html>""", encoding="utf-8")
    print("built", sorted(p.name for p in OUT.iterdir()))


if __name__ == "__main__":
    build()

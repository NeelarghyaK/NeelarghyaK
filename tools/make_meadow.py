"""The profile banner: three pixel animals roaming at their own pace, plus a bird
that flies in, perches on a pixel tree, looks around and flies off.
Transparent background; CSS-only animation (safe for a GitHub README <img>).
Run: python tools/make_meadow.py -> assets/meadow.svg (now kept under assets/options/)"""
from pathlib import Path
from pixel import PAL, mirror, sprite
from make_animals import catraffe, sausage, pad, overlay
from make_animals2 import capybara

W, H, S = 168, 44, 5
TREE_X, TREE_Y = 124, 9
css, body = [], []


def frames_svg(frames, pal, period, key):
    css.append(f".fa{key}{{animation:flip {period}s infinite steps(1,end)}}"
               f".fb{key}{{animation:flip {period}s infinite steps(1,end) reverse}}")
    out = []
    for flipped in (False, True):
        fr = [mirror(f) if flipped else f for f in frames]
        out.append(f'<g class="fa{key}">{sprite(0, 0, fr[0], pal)}</g><g class="fb{key}">{sprite(0, 0, fr[1], pal)}</g>')
    return out


def roamer(i, fn, cycle, offset, period):
    """Walks right off-screen, turns, walks back; pixel-snapped with steps()."""
    frames, pal = fn()
    w, h = max(len(r) for r in frames[0]), len(frames[0])
    y = H - h
    x0, x1 = -w - 1, W + 1
    n = x1 - x0
    d = f"animation-delay:-{offset}s"
    css.append(
        f".m{i}{{animation:m{i} {cycle}s infinite;{d}}}"
        f"@keyframes m{i}{{0%{{transform:translate({x0}px,{y}px);animation-timing-function:steps({n},end)}}"
        f"50%{{transform:translate({x1}px,{y}px);animation-timing-function:steps({n},end)}}"
        f"100%{{transform:translate({x0}px,{y}px)}}}}"
        f".r{i}{{animation:face {cycle}s infinite steps(1,end);{d}}}"
        f".l{i}{{animation:face {cycle}s infinite steps(1,end) reverse;{d}}}"
    )
    right, left = frames_svg(frames, pal, period, i)
    body.append(f'<g class="m{i}"><g class="r{i}">{right}</g><g class="l{i}">{left}</g></g>')


# ------------------------------------------------------------------ tree
def tree():
    leaf, light, dark, bloom = "#2a9d8f", "#52d1b5", "#1f6f66", "#ff8fab"
    bark, bark_d = "#7a5240", "#4e342e"
    blobs = [(8, 11, 7.5), (17, 10, 7.5), (12, 5, 6.5), (4, 14, 4.5), (21, 14, 4.5)]
    px = []
    for y in range(0, 20):
        for x in range(0, 26):
            if any((x - cx) ** 2 + (y - cy) ** 2 <= r * r for cx, cy, r in blobs):
                col = leaf
                if any((x - cx + 2) ** 2 + (y - cy + 2) ** 2 <= (r - 2.5) ** 2 for cx, cy, r in blobs):
                    col = light
                if y > 15 or (x > 20 and y > 12):
                    col = dark
                if (x * 7 + y * 13) % 23 == 0 and col != dark:
                    col = bloom
                px.append((x, y, col))
    out = "".join(f'<rect x="{TREE_X + x}" y="{TREE_Y + y}" width="1" height="1" fill="{c}"/>' for x, y, c in px)
    trunk = (f'<rect x="{TREE_X + 11}" y="{TREE_Y + 16}" width="4" height="19" fill="{bark}"/>'
             f'<rect x="{TREE_X + 14}" y="{TREE_Y + 16}" width="1" height="19" fill="{bark_d}"/>'
             f'<rect x="{TREE_X + 9}" y="{TREE_Y + 33}" width="8" height="2" fill="{bark}"/>')
    # branch sticking out to the left for the bird to sit on
    branch = (f'<rect x="{TREE_X + 1}" y="{TREE_Y + 24}" width="10" height="1" fill="{bark}"/>'
              f'<rect x="{TREE_X + 9}" y="{TREE_Y + 23}" width="2" height="1" fill="{bark}"/>'
              + "".join(f'<rect x="{TREE_X + x}" y="{TREE_Y + y}" width="1" height="1" fill="{c}"/>'
                        for x, y, c in [(0, 22, leaf), (1, 22, light), (0, 23, leaf), (1, 23, leaf), (2, 23, light), (-1, 23, dark)]))
    grass = "".join(f'<rect x="{TREE_X + x}" y="{H - 1}" width="1" height="1" fill="#38b764"/>' for x in range(4, 23))
    grass += "".join(f'<rect x="{TREE_X + x}" y="{H - 2}" width="1" height="1" fill="#38b764"/>' for x in (5, 7, 19, 21))
    return trunk + out + branch + grass


# ------------------------------------------------------------------ bird
def bird():
    pal = {**PAL, "U": "#4cc9f0", "u": "#caf0f8", "m": "#f72585", "r": "#ffb703", "K": "#1a1c2c"}
    base = pad([
        "....UUUU...", "...UUUUKU..", "..UUUUUUUrr", "mUUUUUUUUr.",
        "mmUuuuuUU..", "..UuuuuU...", "...UUUU....", "...........",
    ], 11)
    top = ["." * 11] * 3
    up = overlay(top + base, ["..mm", ".mmm", "mmm.", "mm.."], 2, 0)
    down = overlay(top + base, ["mmmm", ".mmm", "..mm"], 2, 7)
    sit = overlay(overlay(top + base, ["mmm.", ".mmm"], 3, 7), ["....r.r...."], 0, 10)
    return up, down, sit, pal


def bird_layer():
    up, down, sit, pal = bird()
    C = 18
    perch = (TREE_X - 3, TREE_Y + 24 - 11)          # feet land on the branch
    start, leave = (-14, 4), (W + 4, -6)
    pts = []
    for k in range(41):                               # 0-4s fly in, gently bobbing
        u = k / 40
        x = start[0] + (perch[0] - start[0]) * u
        y = start[1] + (perch[1] - start[1]) * u ** 1.6 + (2 if k % 6 < 3 else 0) * (1 - u)
        pts.append((4 * u, x, y))
    pts.append((9.0, *perch))                         # 4-9s sit on the branch
    for k in range(1, 31):                            # 9-12s take off and leave
        u = k / 30
        pts.append((9 + 3 * u, perch[0] + (leave[0] - perch[0]) * u, perch[1] + (leave[1] - perch[1]) * u - 6 * u * (1 - u)))
    pts.append((C, *leave))
    kf = "".join(f"{round(t / C * 100, 3)}%{{transform:translate({round(x)}px,{round(y)}px)}}" for t, x, y in pts)
    css.append(f".bm{{animation:bm {C}s infinite steps(1,end)}}@keyframes bm{{{kf}}}")

    def vis(name, ranges):
        pts2 = sorted({0, C, *[t for r in ranges for t in r]})
        on = lambda p: any(s <= p < e for s, e in ranges)
        k2 = "".join(f"{round(p / C * 100, 3)}%{{opacity:{1 if on(p) else 0}}}" for p in pts2[:-1])
        k2 += f"100%{{opacity:{1 if on(pts2[-2]) else 0}}}"
        css.append(f".{name}{{animation:{name} {C}s infinite steps(1,end)}}@keyframes {name}{{{k2}}}")
        return name

    fly = vis("bfly", [(0, 4), (9, 12)])
    sit_r = vis("bsr", [(4, 6.2), (7.4, 9)])
    sit_l = vis("bsl", [(6.2, 7.4)])
    css.append(".bfa{animation:flip .3s infinite steps(1,end)}.bfb{animation:flip .3s infinite steps(1,end) reverse}")
    blink = sprite(7, 4, ["U"], pal)
    css.append(".bbl{animation:bbl 2.2s infinite steps(1,end)}@keyframes bbl{0%{opacity:0}90%{opacity:1}100%{opacity:1}}")
    body.append(
        f'<g class="bm"><g class="{fly}"><g class="bfa">{sprite(0, 0, up, pal)}</g><g class="bfb">{sprite(0, 0, down, pal)}</g></g>'
        f'<g class="{sit_r}">{sprite(0, 0, sit, pal)}<g class="bbl">{blink}</g></g>'
        f'<g class="{sit_l}">{sprite(0, 0, mirror(sit), pal)}</g></g>'
    )


# ------------------------------------------------------------------ assemble
def build():
    css.append("@keyframes flip{0%{opacity:1}50%{opacity:0}100%{opacity:0}}"
               "@keyframes face{0%{opacity:1}50%{opacity:0}100%{opacity:0}}")
    body.append(tree())
    for i, (fn, cycle, offset, period) in enumerate([
        (capybara, 36, 0, 0.5),
        (catraffe, 26, 15, 0.3),
        (sausage, 18, 6, 0.25),
    ]):
        roamer(i, fn, cycle, offset, period)
    bird_layer()

    label = "Pixel animals wandering across, and a bird that perches on a tree"
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W * S}" height="{H * S}" '
           f'shape-rendering="crispEdges" role="img" aria-label="{label}"><title>{label}</title>'
           f'<style>{"".join(css)}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>'
           f'{"".join(body)}</svg>')
    out = Path(__file__).resolve().parent.parent / "assets" / "meadow.svg"
    out.write_text(svg, encoding="utf-8")
    print(f"wrote {out.name}: {len(svg) // 1024} KB")


if __name__ == "__main__":
    build()

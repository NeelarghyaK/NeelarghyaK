"""Generates assets/coder-scene.svg: an original animated pixel-art scene.

A pixel character types on a laptop at night, waves and says "HI!",
while a warehouse bot drives past and a football bounces.
Run:  python tools/make_scene.py
"""
from pathlib import Path

W, H, S = 96, 40, 6  # grid width, grid height, pixel size

PAL = {
    "K": "#1a1c2c",  # outline / dark
    "S": "#f2c29b",  # skin
    "s": "#d9956b",  # skin shadow
    "p": "#e8838b",  # blush
    "H": "#2b2140",  # hair
    "T": "#3b5dc9",  # hoodie
    "t": "#29366f",  # hoodie shade
    "W": "#f4f4f4",  # white
    "L": "#94b0c2",  # laptop
    "l": "#566c86",  # laptop shade
    "G": "#73eff7",  # glow
    "D": "#8b5a3c",  # desk
    "d": "#5d3a29",  # desk shade
    "M": "#ef7d57",  # mug / orange
    "c": "#4a2a1a",  # coffee
    "Y": "#ffcd75",  # yellow
    "F": "#8b9bb4",  # window frame
    "g": "#10172e",  # night glass
    "R": "#ffcd75",  # robot body
    "r": "#c98f3a",  # robot shade
}


def sprite(x0, y0, rows):
    """ASCII rows -> list of (x, y, w, colour) runs; '.' is transparent."""
    runs = []
    for dy, row in enumerate(rows):
        dx = 0
        while dx < len(row):
            ch = row[dx]
            if ch == ".":
                dx += 1
                continue
            start = dx
            while dx < len(row) and row[dx] == ch:
                dx += 1
            runs.append((x0 + start, y0 + dy, dx - start, PAL[ch]))
    return runs


def rects(runs):
    return "".join(
        f'<rect x="{x}" y="{y}" width="{w}" height="1" fill="{c}"/>' for x, y, w, c in runs
    )


def box(x, y, w, h, c):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>'


def group(cls, runs_or_svg):
    body = runs_or_svg if isinstance(runs_or_svg, str) else rects(runs_or_svg)
    return f'<g class="{cls}">{body}</g>'


# ---------------------------------------------------------------- scene parts
background = (
    box(0, 0, W, 37, "#262b44")
    + box(0, 37, W, 1, "#566c86")
    + box(0, 38, W, 2, "#333c57")
)

window = (
    box(6, 4, 16, 14, PAL["F"])
    + box(7, 5, 14, 12, PAL["g"])
    + box(14, 5, 1, 12, PAL["F"])
    + box(5, 17, 18, 1, "#c0cbdc")
)
moon = rects(sprite(8, 6, [".YY.", "YYYY", "YYYY", ".YY."]))
stars = "".join(
    f'<rect class="tw tw{i % 3}" x="{x}" y="{y}" width="1" height="1" fill="#f4f4f4"/>'
    for i, (x, y) in enumerate([(12, 7), (17, 6), (19, 10), (16, 13), (9, 14), (12, 11), (20, 15)])
)

desk = (
    box(22, 30, 54, 1, PAL["D"])
    + box(22, 31, 54, 1, PAL["d"])
    + box(24, 32, 2, 5, PAL["d"])
    + box(72, 32, 2, 5, PAL["d"])
)

head = sprite(42, 8, [
    "...HHHHHH...",
    ".HHHHHHHHHH.",
    "HHHHHHHHHHHH",
    "HHHHHHHHHHHH",
    "HHSSSSSHSSHH",
    "HSSSSSSSSSSH",
    "HSSKSSSSKSSH",
    "SSSKSSSSKSSS",
    "HSpSSSSSSpSH",
    ".SSSSSSSSSS.",
    ".SSSSKKSSSS.",
    "..ssSSSSss..",
])
blink = sprite(44, 14, ["SSSSSSSS", "SKSSSSKS"])  # eyes closed overlay
neck = sprite(46, 20, ["SSSS"])
torso = sprite(40, 21, [
    "..TTTTttttTTTT..",
    ".TTTTTTWWTTTTTT.",
    "TTTTTTTWWTTTTTTT",
    "TTTTTTTTTTTTTTTT",
    "TTTTTTTTTTTTTTTT",
    "tTTTTTTTTTTTTTTt",
    "tTTTTTTTTTTTTTTt",
    "tTTTTTTTTTTTTTTt",
    "tTTTTTTTTTTTTTTt",
])
laptop = sprite(42, 21, [
    "llllllllllll",
    "lLLLLLLLLLLl",
    "lLLLLLLLLLLl",
    "lLLLLGGLLLLl",
    "lLLLGLLGLLLl",
    "lLLLLGGLLLLl",
    "lLLLLLLLLLLl",
    "lLLLLLLLLLLl",
    "llllllllllll",
])
laptop_glow = box(43, 20, 10, 1, "#73eff7")

hands_a = sprite(40, 28, ["SS" + "." * 14, "." * 14 + "SS"])
hands_b = sprite(40, 28, ["." * 14 + "SS", "SS" + "." * 14])
right_hand_rest = sprite(40, 28, ["SS"])  # viewer-left hand stays on keyboard while waving

wave_a = sprite(54, 10, [
    "..SS.",
    ".SSSS",
    ".SSSS",
    "..TT.",
    "..TT.",
    "..TT.",
    "..TT.",
    "..TT.",
    ".TTT.",
    "TTT..",
    "TT...",
])
wave_b = sprite(54, 10, [
    "...SS",
    "..SSS",
    "..SSS",
    "..TT.",
    "..TT.",
    "..TT.",
    "..TT.",
    "..TT.",
    ".TTT.",
    "TTT..",
    "TT...",
])

bubble = (
    box(63, 2, 15, 9, PAL["K"])
    + box(64, 3, 13, 7, PAL["W"])
    + rects(sprite(61, 10, ["..KW", ".KW.", "K..."]))
    + rects(sprite(66, 4, [
        "K.K.KKK.K",
        "K.K..K..K",
        "KKK..K..K",
        "K.K..K...",
        "K.K.KKK.K",
    ]))
)

knight = sprite(29, 24, [
    "..WW.",
    ".WWWW",
    "WWKWW",
    "..WWW",
    ".WWW.",
    "WWWWW",
])

mug = sprite(62, 25, [
    "cccc..",
    "MMMMMM",
    "MMMM.M",
    "MMMMMM",
    "MMMM..",
])
steam = "".join(
    f'<g class="steam st{i}">{rects(sprite(x, 19, rows))}</g>'
    for i, (x, rows) in enumerate([
        (62, ["W.", ".W", "W.", ".W"]),
        (64, [".W", "W.", ".W", "W."]),
    ])
)

robot = sprite(0, 32, [
    "..MMMM..",
    "RRRRRRRR",
    "RGRRRRRr",
    "rrrrrrrr",
    ".KK..KK.",
])

ball = sprite(84, 32, [
    ".WWW.",
    "WKWKW",
    "WWKWW",
    "WKWKW",
    ".WWW.",
])

# ---------------------------------------------------------------- animation
CYCLE = 7  # seconds; typing for first ~70%, waving for the rest
style = f"""
.type{{animation:typeVis {CYCLE}s infinite steps(1,end)}}
.wave{{animation:waveVis {CYCLE}s infinite steps(1,end)}}
@keyframes typeVis{{0%{{opacity:1}}70%{{opacity:0}}100%{{opacity:0}}}}
@keyframes waveVis{{0%{{opacity:0}}70%{{opacity:1}}100%{{opacity:1}}}}
.fa{{animation:alt .36s infinite steps(1,end)}}
.fb{{animation:alt .36s infinite steps(1,end) reverse}}
@keyframes alt{{0%{{opacity:1}}50%{{opacity:0}}100%{{opacity:0}}}}
.bob{{animation:bob .72s infinite steps(1,end)}}
@keyframes bob{{0%{{transform:translateY(0)}}50%{{transform:translateY(1px)}}100%{{transform:translateY(0)}}}}
.blink{{opacity:0;animation:blink 3.5s infinite steps(1,end)}}
@keyframes blink{{0%{{opacity:0}}92%{{opacity:1}}97%{{opacity:0}}100%{{opacity:0}}}}
.tw{{animation:tw 2.4s infinite steps(1,end)}}
.tw1{{animation-delay:-.8s}}.tw2{{animation-delay:-1.6s}}
@keyframes tw{{0%{{opacity:1}}60%{{opacity:.25}}80%{{opacity:1}}100%{{opacity:1}}}}
.steam{{animation:steam 2.2s infinite steps(4,end)}}
.st1{{animation-delay:-1.1s}}
@keyframes steam{{0%{{transform:translateY(2px);opacity:0}}25%{{opacity:.9}}100%{{transform:translateY(-3px);opacity:0}}}}
.glow{{animation:glow 1.6s infinite steps(2,end)}}
@keyframes glow{{0%{{opacity:.35}}50%{{opacity:.7}}100%{{opacity:.35}}}}
.bot{{animation:drive 11s infinite linear}}
@keyframes drive{{0%{{transform:translateX(-10px)}}100%{{transform:translateX({W + 2}px)}}}}
.led{{animation:alt .5s infinite steps(1,end)}}
.ball{{animation:bounce .9s infinite cubic-bezier(.3,0,.7,1) alternate}}
@keyframes bounce{{0%{{transform:translateY(0)}}100%{{transform:translateY(-6px)}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.wave,.blink{{opacity:0}}}}
"""

svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W * S}" height="{H * S}" shape-rendering="crispEdges" role="img" aria-label="Pixel-art coder typing at a laptop at night, then waving hello">
<title>Pixel coder waving hello</title>
<style>{style}</style>
<defs><clipPath id="r"><rect width="{W}" height="{H}" rx="3"/></clipPath></defs>
<g clip-path="url(#r)">
{background}{window}{moon}{stars}
<g class="ball">{rects(ball)}</g>
{rects(knight)}{rects(mug)}{steam}
<g class="type"><g class="bob">{rects(head)}<g class="blink">{rects(blink)}</g></g></g>
<g class="wave">{rects(head)}<g class="blink">{rects(blink)}</g></g>
{rects(neck)}{rects(torso)}
<g class="glow">{laptop_glow}</g>
{rects(laptop)}
{desk}
<g class="type"><g class="fa">{rects(hands_a)}</g><g class="fb">{rects(hands_b)}</g></g>
<g class="wave">{rects(right_hand_rest)}<g class="fa">{rects(wave_a)}</g><g class="fb">{rects(wave_b)}</g>{bubble}</g>
<g class="bot">{rects(robot)}</g>
</g>
</svg>
"""

out = Path(__file__).resolve().parent.parent / "assets" / "options" / "set0-coder" / "coder-scene.svg"
out.parent.mkdir(exist_ok=True)
out.write_text(svg, encoding="utf-8")
print(f"wrote {out} ({len(svg)} bytes)")

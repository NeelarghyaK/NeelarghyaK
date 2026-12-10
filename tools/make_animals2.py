"""Set 3: more roaming pixel animals in unusual colour combos.
Run: python tools/make_animals2.py -> assets/options/set3-animals/*.svg + preview.html"""
from pathlib import Path
from pixel import PAL
from make_animals import back_and_forth, flying, overlay, pad, single

OUT = Path(__file__).resolve().parent.parent / "assets" / "options" / "set3-animals"
OUT.mkdir(parents=True, exist_ok=True)


def axolotl():
    pal = {**PAL, "A": "#9db4ff", "a": "#6b7fd7", "g": "#ff5d73", "K": "#1a1c2c", "p": "#ff8fab", "w": "#dbe4ff"}
    body = pad([
        ".........g.....g..",
        "..........gAAAAAg.",
        ".........gAAAAAAAA",
        ".........AAAKAAAKA",
        "...AAAAAAAAAAApAAA",
        "..AAAAAAAAAAAAKKA.",
        "..AwwwwwwwwwwwAA..",
        "...aaaaaaaaaaaa...",
        "..................",
    ], 18)
    fa = overlay(body, ["...a.a......a.a"], 0, 8)
    fa = overlay(fa, ["aa", ".a"], 0, 3)
    fb = overlay(body, ["..a...a....a...a"], 0, 8)
    fb = overlay(fb, ["..", "aa"], 0, 3)
    fb = overlay(fb, ["g.......g", ".g.....g."], 9, 0)
    return [fa, fb], pal


def capybara():
    pal = {**PAL, "C": "#9bc98a", "c": "#5f8f52", "O": "#ff9f1c", "g": "#2ec4b6", "K": "#1a1c2c"}
    body = pad([
        "...........gOO....",
        "..........OOOO....",
        ".........c.OO.c...",
        ".CCCCCCCCCCCCCCC..",
        "CCCCCCCCCCCCCKCCC.",
        "CCCCCCCCCCCCCCCCCc",
        "CCCCCCCCCCCCCCCcKc",
        "CCCCCCCCCCCCCCCCC.",
        ".ccccccccccccccc..",
        "..................",
        "..................",
    ], 18)
    leg_a = [".c.c........c.c", ".c.c........c.c"]
    leg_b = ["c...c......c...c", "c...c......c...c"]
    return [overlay(body, leg_a, 0, 9), overlay(body, leg_b, 0, 9)], pal


def penguin():
    pal = {**PAL, "B": "#118ab2", "b": "#073b4c", "W": "#f4f4f4", "r": "#ff9f1c", "K": "#1a1c2c", "p": "#ff8fab"}
    body = pad([
        "...BBBB...",
        "..BBBBBB..",
        ".BBBBWKB..",
        ".BBBWWWBrr",
        ".BBWWpWWB.",
        "BBBWWWWWB.",
        "BBBWWWWWWB",
        "BBBWWWWWWB",
        "BBBWWWWWWB",
        ".BBWWWWWB.",
        "..BWWWWB..",
        "..........",
    ], 10)
    fa = overlay(overlay(body, ["b", "b", "b"], 1, 5), ["..rr..rr.."], 0, 11)
    fb = overlay(overlay(body, ["b.", ".b", ".b"], 0, 5), ["...rr.rr.."], 0, 11)
    return [fa, fb], pal


def fox():
    pal = {**PAL, "F": "#00bbf9", "f": "#0077b6", "T": "#00f5d4", "t": "#f15bb5", "w": "#fee440", "K": "#1a1c2c"}
    body = pad([
        "...............F...F...",
        "...............FF.FF...",
        "...............FFFFFF..",
        "tt.............FFFKFFFF",
        "ttTT..........FFFFFFFFK",
        ".TTTTFFFFFFFFFFFFwwww..",
        "..TTTFFFFFFFFFFFFwww...",
        "...TTFFFFFFFFFFFFF.....",
        "....fffffffffffff......",
        ".......................",
        ".......................",
    ], 23)
    leg_a = ["....f.f.......f.f", "....f.f.......f.f"]
    leg_b = ["...f...f.....f...f", "..f.....f...f.....f"]
    return [overlay(body, leg_a, 0, 9), overlay(body, leg_b, 0, 9)], pal


def dragon():
    pal = {**PAL, "D": "#7b2cbf", "y": "#ffd60a", "w": "#48cae4", "h": "#ff9f1c", "K": "#1a1c2c", "k": "#c77dff"}
    body = pad([
        "...........h.h...",
        "..........DDDDD..",
        "..........DDKDDD.",
        "..........DDDDDDD",
        ".........DDDDDDkD",
        "DD.....DDDDDD....",
        ".DD..DDDyyDD.....",
        "..DDDDDyyyDD.....",
        "...DDDyyyDD......",
        "....DDDDDD.......",
        ".....D..D........",
    ], 17)
    top = ["." * 17] * 4
    up = overlay(top + body, ["...ww", "..www", ".www.", "www..", "ww..."], 4, 5)
    down = overlay(top + body, ["wwww.", ".www.", "..ww.", "...w."], 3, 9)
    return [up, down], pal


def ducks():
    pal = {**PAL, "M": "#4ea8de", "m": "#5e60ce", "o": "#ff9f1c", "d": "#ffd60a", "K": "#1a1c2c"}
    mom = [
        "......MMM....", ".....MMMMM...", ".....MMMKMM..", ".....MMMMMooo", "......MMMM...",
        "M....MMMM....", "MMMMMMMMMM...", "MMMmmmmMMMM..", ".MMMmmmMMMM..", "..MMMMMMMM...",
    ]
    baby = ["...dd..", "..ddKo.", "d.dddd.", "dddddd.", ".dddd.."]
    feet = {"A": "..o.o..", "B": "...o..."}
    mom_feet = {"A": "...o...o.....", "B": "....o.o......"}

    def frame(first):
        canvas = ["." * 40] * 11
        for i, x in enumerate((0, 9, 18)):
            step = first if i % 2 == 0 else ("B" if first == "A" else "A")
            canvas = overlay(canvas, baby + [feet[step]], x, 5)
        return overlay(canvas, mom + [mom_feet[first]], 27, 0)
    return [frame("A"), frame("B")], pal


SETS = [
    ("f", "Axolotl", "Periwinkle axolotl with coral gills, waddling with a wiggly tail and fluttering gills.",
     lambda: single(axolotl, 14, back_and_forth(14), "A periwinkle axolotl walking across", frame_ms=0.35)),
    ("g", "Matcha capybara", "A chill matcha-green capybara wearing an orange on its head. Walks very calmly.",
     lambda: single(capybara, 20, back_and_forth(20), "A green capybara with an orange on its head", frame_ms=0.5)),
    ("h", "Penguin", "A teal penguin with rosy cheeks, waddling and flapping its little flippers.",
     lambda: single(penguin, 16, back_and_forth(16), "A teal penguin waddling across", frame_ms=0.25)),
    ("i", "Neon fox", "A cyber blue fox with a mint tail, pink tail tip and yellow chest, trotting fast.",
     lambda: single(fox, 8, back_and_forth(8), "A neon blue fox trotting across", frame_ms=0.18)),
    ("j", "Mini dragon", "A purple dragon with a yellow belly and sky-blue wings, flapping as it flies by.",
     lambda: single(dragon, 10, flying(10), "A small purple dragon flying across", frame_ms=0.2)),
    ("k", "Duck family", "A blue mama duck leading three yellow ducklings in a line, bobbing as they go.",
     lambda: single(ducks, 18, back_and_forth(18), "A duck leading three ducklings across", frame_ms=0.3)),
]

if __name__ == "__main__":
    cards = ""
    for key, name, desc, fn in SETS:
        (OUT / f"animal-{key}.svg").write_text(fn(), encoding="utf-8")
        cards += (f'<section><h2><span>{key}</span> {name}</h2><p>{desc}</p>'
                  f'<div class="dark"><img src="animal-{key}.svg"></div><div class="light"><img src="animal-{key}.svg"></div></section>')
    tpl = (Path(__file__).resolve().parent.parent / "assets" / "options" / "set2-animals" / "preview.html").read_text(encoding="utf-8")
    head = tpl[: tpl.index("<body>")]
    (OUT / "preview.html").write_text(
        head + '<body><h1>Pixel animals, round 3</h1><p class="sub">No background, roaming across. '
        "Shown on GitHub's dark and light themes.</p>" + cards + "</body></html>", encoding="utf-8")
    print("built", sorted(p.name for p in OUT.iterdir()))

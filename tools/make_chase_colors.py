"""Colour variants of the chase combo's sausage dog."""
from pathlib import Path
from make_combos import chase, OUT

VARIANTS = [
    ("a", "Sunset coral", "Coral-peach body, plum ears, yellow collar", {"A": "#ff8c69", "a": "#d9624a", "E": "#7b2cbf", "Y": "#ffd60a"}),
    ("b", "Lavender", "Lavender body, pink ears, gold collar", {"A": "#b8a4ff", "a": "#7f6ad8", "E": "#ff8fb1", "Y": "#ffb703"}),
    ("c", "Bubblegum", "Bubblegum-pink body, purple ears, yellow collar", {"A": "#ff9ecd", "a": "#e06aa6", "E": "#7b2cbf", "Y": "#ffd60a"}),
    ("d", "Classic choco", "Chocolate body, caramel ears, red collar", {"A": "#8b5a3c", "a": "#5d3a29", "E": "#c9733a", "Y": "#ff5d73"}),
    ("e", "Charcoal & gold", "Charcoal body, dusty-rose ears, gold collar", {"A": "#4a4e69", "a": "#22223b", "E": "#c9ada7", "Y": "#ffd60a"}),
    ("f", "Tangerine", "Tangerine body, deep-purple ears, white collar", {"A": "#ff9f1c", "a": "#d97706", "E": "#6a4c93", "Y": "#f4f4f4"}),
]
secs = ""
for key, name, desc, cols in VARIANTS:
    (OUT / f"chase-{key}.svg").write_text(chase(cols), encoding="utf-8")
    sw = "".join(f'<i style="background:{c}"></i>' for c in (cols["A"], cols["a"], cols["E"], cols["Y"]))
    secs += (f'<section><h2><span>{key.upper()}</span> {name} <b>{sw}</b></h2><p>{desc}</p>'
             f'<div class="box dark"><img src="chase-{key}.svg"></div><div class="box light"><img src="chase-{key}.svg"></div></section>')
(OUT / "chase-colors.html").write_text(f"""<!DOCTYPE html><html><head><meta charset="utf-8"><title>Chase: dog colours</title><style>
body{{margin:0;background:#010409;color:#e6edf3;font-family:system-ui,Segoe UI,sans-serif;padding:24px}}
h1{{text-align:center;font-weight:600;margin:0 0 4px}}.sub{{text-align:center;color:#8b949e;margin:0 0 24px}}
section{{max-width:900px;margin:0 auto 34px}}h2{{font-size:19px;margin:0 0 2px;display:flex;align-items:center;gap:8px}}h2 span{{color:#58a6ff}}
h2 b{{display:inline-flex;gap:3px}}h2 i{{width:14px;height:14px;border-radius:3px;display:inline-block;border:1px solid #30363d}}
p{{color:#8b949e;margin:0 0 10px;font-size:14px}}.box{{border:1px solid #30363d;border-radius:8px;padding:8px 18px;margin-bottom:6px}}
.dark{{background:#0d1117}}.light{{background:#fff}}img{{display:block;width:100%}}</style></head><body>
<h1>The chase: sausage dog colours</h1><p class="sub">Same scene, six dog colours. Each on GitHub dark, then light.</p>{secs}</body></html>""", encoding="utf-8")
print("built", sorted(p.name for p in OUT.iterdir() if p.name.startswith("chase")))

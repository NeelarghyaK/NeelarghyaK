"""Tiny helpers for hand-made animated pixel-art SVGs (no scripts, CSS only,
so they render inside a GitHub README <img>)."""

PAL = {
    "K": "#1a1c2c", "k": "#333c57", "W": "#f4f4f4", "w": "#c0cbdc",
    "L": "#94b0c2", "l": "#566c86", "R": "#b13e53", "r": "#ef7d57",
    "Y": "#ffcd75", "y": "#a7f070", "g": "#38b764", "G": "#257179",
    "B": "#41a6f6", "b": "#3b5dc9", "n": "#29366f", "C": "#73eff7",
    "p": "#ff8fa3", "P": "#e8838b", "O": "#f2a65a", "o": "#c9733a",
    "D": "#8b5a3c", "d": "#5d3a29", "S": "#f2c29b", "m": "#7b4fa0",
    "c": "#4a2a1a",
}


def sprite(x0, y0, rows, pal=PAL):
    runs = []
    for dy, row in enumerate(rows):
        dx = 0
        while dx < len(row):
            ch = row[dx]
            if ch == ".":
                dx += 1
                continue
            st = dx
            while dx < len(row) and row[dx] == ch:
                dx += 1
            runs.append(f'<rect x="{x0 + st}" y="{y0 + dy}" width="{dx - st}" height="1" fill="{pal[ch]}"/>')
    return "".join(runs)


def mirror(rows):
    w = max(len(r) for r in rows)
    return [r.ljust(w, ".")[::-1] for r in rows]


def box(x, y, w, h, c):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{PAL.get(c, c)}"/>'


def line(x0, y0, x1, y1, c):
    """Bresenham line as 1px rects."""
    out, dx, dy = [], abs(x1 - x0), -abs(y1 - y0)
    sx, sy = (1 if x0 < x1 else -1), (1 if y0 < y1 else -1)
    err = dx + dy
    while True:
        out.append(box(x0, y0, 1, 1, c))
        if x0 == x1 and y0 == y1:
            return "".join(out)
        e2 = 2 * err
        if e2 >= dy:
            err += dy
            x0 += sx
        if e2 <= dx:
            err += dx
            y0 += sy


class Anim:
    """Collects CSS keyframe animations for one SVG."""

    def __init__(self, cycle):
        self.cycle, self.css, self.n = cycle, [], 0

    def _add(self, frames, dur=None, extra=""):
        self.n += 1
        name = f"a{self.n}"
        body = "".join(f"{round(t * 100, 3)}%{{{v}}}" for t, v in frames)
        self.css.append(
            f".{name}{{animation:{name} {dur or self.cycle}s infinite steps(1,end){extra}}}"
            f"@keyframes {name}{{{body}}}"
        )
        return name

    def vis(self, ranges, dur=None):
        """Visible during the given (start, end) second ranges of the cycle."""
        D = dur or self.cycle
        pts = sorted({0.0, 1.0, *[min(max(t / D, 0), 1) for r in ranges for t in r]})

        def on(p):
            return any(s / D <= p < e / D for s, e in ranges)

        fr = [(p, f"opacity:{1 if on(p) else 0}") for p in pts[:-1]]
        fr.append((1.0, fr[-1][1]))
        return self._add(fr, dur)

    def move(self, samples, dur=None):
        """samples: [(seconds, x, y)] -> snapped translate keyframes."""
        D = dur or self.cycle
        samples = sorted(samples)
        if samples[0][0] > 0:
            samples.insert(0, (0, *samples[-1][1:]))
        if samples[-1][0] < D:
            samples.append((D, *samples[-1][1:]))
        return self._add([(t / D, f"transform:translate({round(x)}px,{round(y)}px)") for t, x, y in samples], dur)

    def alt(self, period, reverse=False):
        """Toggle visibility every period/2 seconds (two-frame flip-book)."""
        return self._add([(0, "opacity:1"), (0.5, "opacity:0"), (1, "opacity:0")], period,
                         " reverse" if reverse else "")

    def style(self):
        return ("<style>" + "".join(self.css)
                + "@media (prefers-reduced-motion:reduce){*{animation:none!important}}</style>")


def hop(t0, dur, p, q, h, n=8):
    """Parabolic jump samples from p to q starting at t0."""
    out = []
    for i in range(n + 1):
        u = i / n
        out.append((t0 + dur * u, p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u - h * 4 * u * (1 - u)))
    return out


def svg(w, h, scale, anim, body, label, bg):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w * scale}" height="{h * scale}" '
        f'shape-rendering="crispEdges" role="img" aria-label="{label}"><title>{label}</title>{anim.style()}'
        f'<defs><clipPath id="r"><rect width="{w}" height="{h}" rx="3"/></clipPath></defs>'
        f'<g clip-path="url(#r)"><rect width="{w}" height="{h}" fill="{bg}"/>{body}</g></svg>'
    )


def g(cls, inner):
    return f'<g class="{cls}">{inner}</g>'

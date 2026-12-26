"""Generate the notebook's geometric examples and torus knot illustrations."""
from itertools import combinations
from math import cos, sin, tau, pi
from pathlib import Path

ASSETS = Path("docs/assets")
KNOTS = [(2, 3), (2, 5), (3, 4)]


def example1086(size: int) -> str:
    """Draw Marquardt's sets from small_n.json, linked in records.json."""
    points = [(0, 0), (1, 0), (2, 0), (3, 0), (0, 1), (2, 1), (4, 1),
              (0, 2), (1, 2), (2, 2), (3, 2)]
    if size == 11:
        selected = ((1, 0), (2, 1), (1, 2))
        expected = 60
    elif size == 12:
        points.insert(4, (4, 0))
        selected = ((3, 0), (4, 0), (3, 2))
        expected = 74
    else:
        raise ValueError("No illustration available for this size.")

    def unit_area(triple):
        (x, y), (a, b), (c, d) = triple
        return abs((a-x)*(d-y) - (b-y)*(c-x)) == 2

    unit = [triple for triple in combinations(points, 3) if unit_area(triple)]
    if len(set(points)) != size or len(unit) != expected or selected not in unit:
        raise ValueError(f"Check the {size}-point example and highlighted unit triangle.")
    if size == 12 and sum((4, 0) in triple for triple in unit) != 14:
        raise ValueError("Check the contribution of the twelfth point.")
    triangle = " ".join(f"{x},{y}" for x, y in selected)
    dots = "".join(f'<circle cx="{x}" cy="{y}" r=".102"/>' for x, y in points)
    return f"""<svg class="points" role="img" viewBox="-.25 -.25 4.5 2.5"
      aria-label="Max Marquardt’s {size} points. One of the {expected} triangles of area one is shaded.">
      <g transform="translate(0 2) scale(1 -1)">
        <path d="M0 0H4V2H0ZM0 1H4M1 0V2M2 0V2M3 0V2" fill="none" stroke="#cdd7cb" stroke-width=".023"/>
        <polygon points="{triangle}" fill="#f3c5a6" stroke="#b54423" stroke-width=".043"/>
        <g fill="#005e50" stroke="#f3f5ef" stroke-width=".032">{dots}</g>
      </g></svg>"""


def knot(p: int, q: int) -> str:
    """Project a thin bundle of nearby torus curves, drawing the far arcs first."""
    def point(t, u):
        a = p * t + pi / 2
        b = q * t + u
        r = 135 + 81 * cos(b)
        return r * cos(a), -r * sin(a), sin(b)

    def xy(t, u):
        x, y, _ = point(t, u)
        return f"{x:.1f},{y:.1f}"

    span = tau / (q * 2)
    groups = []
    for i in range(2*q):
        center = (i + .5) * span
        curves = []
        for j in range(27):
            u = (j/26 - .5) * 1.35
            pts = [xy(span*(i + k/86), u) for k in range(87)]
            curves.append(f'<path d="M{" ".join(pts)}"/>')
        # One opaque strip at each crossing separates the overpass from the underpass.
        sides = [xy(span*(i + k/86), -0.675) for k in range(87)]
        sides += [xy(span*(i + k/86), 0.675) for k in reversed(range(87))]
        z = point(center, 0)[2]
        color = "#006c60" if z > 0 else "#003f39"
        groups.append((z, f'<g stroke="{color}" stroke-width="1.18" fill="none">'
                         f'<path d="M{" ".join(sides)}Z" stroke="none" fill="#faf9f3"/>'
                         + "".join(curves) + '</g>'))
    return "".join(group for _, group in sorted(groups))


def generate() -> dict[Path, str]:
    files = {}
    for i, (p, q) in enumerate(KNOTS):
        paths = knot(p, q)
        view = "-227 -227 454 454"
        files[ASSETS/f"knot-{i+1}.svg"] = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{view}">'
                                           f'<title>Torus knot ({p}, {q})</title>{paths}</svg>\n')
        if i == 0:
            files[ASSETS/"cover.svg"] = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1240 360">
<title>The Erdős Notebook by Iban Ameztoy</title>
<defs><pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="#e1e6dd" stroke-width="1"/></pattern></defs>
<rect width="1240" height="360" fill="#faf9f3"/>
<rect x="740" width="500" height="360" fill="url(#grid)"/>
<g transform="translate(978 188) scale(.74)">{paths}</g>
<path d="M62 78h48" stroke="#c65232" stroke-width="4"/>
<text x="128" y="84" font-family="monospace" font-size="18" letter-spacing="3.3" fill="#00594e">IBAN AMEZTOY</text>
<text x="56" y="200" font-family="Georgia,serif" font-size="89" letter-spacing="-4" fill="#152d29">Erdős <tspan font-style="italic" fill="#006657">Notebook</tspan><tspan fill="#c65232">.</tspan></text>
<text x="62" y="274" font-family="sans-serif" font-size="23" fill="#435950">Research notes on Erdős problems and formal proofs in Lean</text>
</svg>\n"""
    return files


if __name__ == "__main__":
    for path, data in generate().items():
        path.write_text(data, encoding="utf-8")

from pathlib import Path

from wigglystuff import MATH_COLORS

STATIC = Path(__file__).resolve().parents[1] / "wigglystuff" / "static"


def test_widget_css_matches_math_colors():
    # The three formula widgets hard-code the palette in CSS and list the
    # macro names in JS; both must stay in step with MATH_COLORS.
    for stem in ("latex-tangle", "formula-dag", "formula-animation"):
        css = (STATIC / f"{stem}.css").read_text()
        js = (STATIC / f"{stem}.js").read_text()
        names = ", ".join(f'"{name}"' for name in MATH_COLORS)
        assert f"const MATH_COLORS = [{names}];" in js, stem
        for name, shades in MATH_COLORS.items():
            rule = f".wiggly-math-{name} {{ color: light-dark({shades['light']}, {shades['dark']}); }}"
            assert rule in css, (stem, name)

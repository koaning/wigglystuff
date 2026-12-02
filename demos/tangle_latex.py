# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "marimo>=0.23.3",
#     "wigglystuff==0.6.3",
# ]
# ///

import marimo

__generated_with = "0.26.0"
app = marimo.App()


@app.cell
def _():
    import math

    import marimo as mo

    from wigglystuff import FormulaDAG, MATH_COLORS, ObservablePlot, TangleLatex

    return FormulaDAG, MATH_COLORS, ObservablePlot, TangleLatex, math, mo


@app.cell(hide_code=True)
def _(mo):
    theme = mo.ui.dropdown(
        options=["auto", "light", "dark"], value="auto", label="Widget theme"
    )
    mo.vstack(
        [
            mo.md(r"""
            # Tangle parameters in LaTeX

            Drag any colored value horizontally. Click it to type an exact value,
            and use **Reset** to return to the values declared in Python.
            """),
            theme,
        ],
        gap=0.5,
    )
    return (theme,)


@app.cell(hide_code=True)
def _(TangleLatex, mo, theme):
    numbers = mo.ui.anywidget(
        TangleLatex(
            latex=r"y = \note{bend}{\tangle{a}}x^2 + \tangle{b}x + \tangle{c}",
            parameters={
                "a": {
                    "value": 1.5,
                    "min_value": -5,
                    "max_value": 5,
                    "step": 0.1,
                    "digits": 1,
                    "color": {"light": "#246bce", "dark": "#75a7ff"},
                },
                "b": {
                    "value": -2,
                    "min_value": -10,
                    "max_value": 10,
                    "step": 0.5,
                    "digits": 1,
                    "color": {"light": "#b45b1b", "dark": "#ffad66"},
                },
                "c": {
                    "value": 0.5,
                    "min_value": -5,
                    "max_value": 5,
                    "step": 0.1,
                    "digits": 1,
                    "color": {"light": "#147a68", "dark": "#5ed5bd"},
                },
            },
            notes={"bend": "how sharply it bends; below $0$ flips it"},
            theme=theme.value,
        )
    )
    return (numbers,)


@app.cell(hide_code=True)
def _(ObservablePlot, mo, numbers):
    a, b, c = numbers.values["a"], numbers.values["b"], numbers.values["c"]
    # committed_values holds the values from before the current drag.
    a0, b0, c0 = (numbers.committed_values[k] for k in "abc")
    _xs = [-5 + i * 10 / 200 for i in range(201)]
    curve = [{"x": x, "y": a * x**2 + b * x + c} for x in _xs]
    _reference = [{"x": x, "y": a0 * x**2 + b0 * x + c0} for x in _xs]
    parabola = ObservablePlot(
        """
        Plot.plot({
            y: { grid: true },
            marks: [
                Plot.ruleY([0]),
                Plot.ruleX([0]),
                Plot.line(reference, { x: "x", y: "y", stroke: "#246bce", strokeDasharray: "4,4" }),
                Plot.line(curve, { x: "x", y: "y", stroke: "#246bce", strokeWidth: 2 }),
            ],
        })
        """,
        variables={"curve": curve, "reference": _reference},
        width=420,
        height=300,
    )
    mo.hstack(
        [
            parabola,
            mo.vstack(
                [
                    mo.md("### Numbers in the formula"),
                    numbers,
                    mo.md(f"Current values: `{numbers.values}`"),
                    mo.md("While you drag, `values` follows along and `committed_values` keeps the numbers from before the drag, drawn as the dashed line."),
                ],
                gap=0.5,
            ),
        ],
        align="center",
        gap=2,
    )


@app.cell(hide_code=True)
def _(TangleLatex, mo, theme):
    symbols = mo.ui.anywidget(
        TangleLatex(
            latex=(
                r"p(x) = \note{norm}{\frac{1}{\tangle{sigma}\sqrt{2\pi}}}"
                r"\exp\!\left(-\frac{(x-\note{center}{\tangle{mu}})^2}"
                r"{2\note{width}{\tangle{sigma}}^2}\right)"
            ),
            parameters={
                "mu": {
                    "value": 0,
                    "min_value": -4,
                    "max_value": 4,
                    "step": 0.1,
                    "digits": 1,
                    "display": "symbol",
                    "symbol": r"\mu",
                    "label": "mean",
                    "color": {"light": "#a23b78", "dark": "#f08bc2"},
                },
                "sigma": {
                    "value": 1,
                    "min_value": 0.1,
                    "max_value": 4,
                    "step": 0.1,
                    "digits": 1,
                    "display": "symbol",
                    "symbol": r"\sigma",
                    "label": "standard deviation",
                    "color": {"light": "#6f5cbd", "dark": "#b9a8ff"},
                },
            },
            notes={
                "norm": "keeps the area under the curve at $1$",
                "center": "**mean**: where the bell is centered",
                "width": "**standard deviation**: how wide the bell is",
            },
            reveal_all_on_drag=False,
            editor="inline",
            theme=theme.value,
        )
    )
    return (symbols,)


@app.cell(hide_code=True)
def _(ObservablePlot, math, mo, symbols):
    def _normal(x, mu, sigma):
        return math.exp(-((x - mu) ** 2) / (2 * sigma**2)) / (
            sigma * math.sqrt(2 * math.pi)
        )

    mu, sigma = symbols.values["mu"], symbols.values["sigma"]
    mu0, sigma0 = symbols.committed_values["mu"], symbols.committed_values["sigma"]
    _xs = [-6 + i * 12 / 200 for i in range(201)]
    pdf = [{"x": x, "y": _normal(x, mu, sigma)} for x in _xs]
    _reference = [{"x": x, "y": _normal(x, mu0, sigma0)} for x in _xs]
    bell = ObservablePlot(
        """
        Plot.plot({
            y: { grid: true },
            marks: [
                Plot.ruleY([0]),
                Plot.line(reference, { x: "x", y: "y", stroke: "#a23b78", strokeDasharray: "4,4" }),
                Plot.areaY(pdf, { x: "x", y: "y", fill: "#a23b78", fillOpacity: 0.15 }),
                Plot.line(pdf, { x: "x", y: "y", stroke: "#a23b78", strokeWidth: 2 }),
            ],
        })
        """,
        variables={"pdf": pdf, "reference": _reference},
        width=420,
        height=300,
    )
    mo.hstack(
        [
            bell,
            mo.vstack(
                [
                    mo.md("### Symbols that reveal together while dragging"),
                    symbols,
                    mo.md(f"Current values: `{symbols.values}`"),
                    mo.md("While you drag, `values` follows along and `committed_values` keeps the numbers from before the drag, drawn as the dashed line."),
                ],
                gap=0.5,
            ),
        ],
        align="center",
        gap=2,
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Old and new values

    Next to `values`, a `TangleLatex` also stores `committed_values`. While you
    drag, `values` follows the pointer and `committed_values` keeps the numbers
    from before the drag. When you let go, the two match again. Drag a number
    below and watch the rows split.
    """)


@app.cell
def _(TangleLatex, mo, theme):
    line = mo.ui.anywidget(
        TangleLatex(
            latex=r"y = \tangle{m}x + \tangle{c}",
            parameters={
                "m": {"value": 2, "min_value": -10, "max_value": 10, "step": 0.5},
                "c": {"value": 1, "min_value": -10, "max_value": 10, "step": 0.5},
            },
            theme=theme.value,
        )
    )
    return (line,)


@app.cell(hide_code=True)
def _(line, mo):
    mo.vstack(
        [
            line,
            mo.md(f"""
    | | `m` | `c` |
    | --- | --- | --- |
    | `values` | {line.values["m"]:g} | {line.values["c"]:g} |
    | `committed_values` | {line.committed_values["m"]:g} | {line.committed_values["c"]:g} |
    """),
        ],
        gap=1,
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Matrices

    There is no special matrix input: a matrix is LaTeX layout, so put a
    `\tangle{...}` in each cell of a `pmatrix` and every entry becomes its own
    draggable number. Drag the entries to warp the unit square; it turns red
    when the determinant goes negative and the square flips over.
    """)


@app.cell
def _(TangleLatex, mo, theme):
    # Show the letters; the whole matrix turns into numbers while you drag.
    _entry = {"min_value": -3, "max_value": 3, "step": 0.1, "display": "symbol"}
    transform = mo.ui.anywidget(
        TangleLatex(
            latex=r"A = \begin{pmatrix} \tangle{a} & \tangle{b} \\ \tangle{c} & \tangle{d} \end{pmatrix}",
            parameters={
                "a": {"value": 1, "symbol": "a", **_entry},
                "b": {"value": 0.5, "symbol": "b", **_entry},
                "c": {"value": 0, "symbol": "c", **_entry},
                "d": {"value": 1, "symbol": "d", **_entry},
            },
            reveal_all_on_drag=True,
            theme=theme.value,
        )
    )
    return (transform,)


@app.cell(hide_code=True)
def _(ObservablePlot, mo, transform):
    def _square(values):
        a, b, c, d = (values[k] for k in "abcd")
        # The unit square's corners, each multiplied by A.
        corners = [(0, 0), (1, 0), (1, 1), (0, 1), (0, 0)]
        return [{"x": a * x + b * y, "y": c * x + d * y} for x, y in corners]

    _v = transform.values
    det = _v["a"] * _v["d"] - _v["b"] * _v["c"]
    warped = ObservablePlot(
        """
        Plot.plot({
            x: { domain: [-3, 3], grid: true },
            y: { domain: [-3, 3], grid: true },
            marks: [
                Plot.ruleY([0]),
                Plot.ruleX([0]),
                Plot.line(before, { x: "x", y: "y", stroke: "#888", strokeDasharray: "4,4" }),
                Plot.line(square, { x: "x", y: "y", stroke: color, strokeWidth: 2, fill: color, fillOpacity: 0.25 }),
                Plot.arrow(basis, { x1: 0, y1: 0, x2: "x", y2: "y", stroke: "label", strokeWidth: 2 }),
            ],
        })
        """,
        variables={
            "square": _square(_v),
            "before": _square(transform.committed_values),
            "basis": [
                {"x": _v["a"], "y": _v["c"], "label": "first column"},
                {"x": _v["b"], "y": _v["d"], "label": "second column"},
            ],
            "color": "#d1495b" if det < 0 else "#246bce",
        },
        width=340,
        height=340,
    )
    mo.hstack(
        [
            warped,
            mo.vstack(
                [
                    transform,
                    mo.md(rf"$\det A = {det:.2f}$, so the square's area is scaled by ${abs(det):.2f}$."),
                    mo.md("The arrows are the columns of `A`: where the two unit vectors land. The dashed outline is the square from before the drag."),
                ],
                gap=0.5,
            ),
        ],
        align="center",
        gap=2,
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Give a variable its own color

    Wrap any part of a formula in `\red{...}`, `\orange{...}`, `\green{...}`,
    `\blue{...}` or `\purple{...}`. Each color has a light and a dark shade,
    and the widget picks the one that matches its theme. The same pairs are
    available in Python as `MATH_COLORS`, so a draggable number (through its
    `color`) and a chart can use exactly the color of the symbol they belong to.

    Once formulas start building on each other, it helps to *show* how. That
    is what [FormulaDAG](https://koaning.github.io/wigglystuff/reference/formula-dag/)
    is for: the same `\tangle{...}` numbers as TangleLatex, but spread over
    several formulas, with an arrow wherever one uses another through
    `\use{name}`. A formula's `color` sets its symbol and its arrows. Below,
    $\vec{u}$ is red, $\vec{v}$ blue and their sum $\vec{w}$ green: in the
    formulas, the numbers, the arrows and the chart.
    """)


@app.cell
def _(FormulaDAG, MATH_COLORS, mo, theme):
    _entry = {"min_value": -3, "max_value": 3, "step": 0.1, "digits": 1}
    _red = {"color": MATH_COLORS["red"], **_entry}
    _blue = {"color": MATH_COLORS["blue"], **_entry}
    vectors = mo.ui.anywidget(
        FormulaDAG(
            {
                "u": {
                    "tex": r"\vec{u} = \begin{pmatrix} \tangle{ux} \\ \tangle{uy} \end{pmatrix}",
                    "label": "first vector",
                    "color": MATH_COLORS["red"],
                },
                "v": {
                    "tex": r"\vec{v} = \begin{pmatrix} \tangle{vx} \\ \tangle{vy} \end{pmatrix}",
                    "label": "second vector",
                    "color": MATH_COLORS["blue"],
                },
                "w": {
                    "tex": r"\vec{w} = \use{u} + \use{v}",
                    "label": "their sum",
                    "color": MATH_COLORS["green"],
                },
            },
            parameters={
                "ux": {"value": 3, **_red},
                "uy": {"value": 1, **_red},
                "vx": {"value": 1, **_blue},
                "vy": {"value": 2.5, **_blue},
            },
            theme=theme.value,
        )
    )
    return (vectors,)


@app.cell
def _(theme):
    theme


@app.cell(hide_code=True, expand_output=True)
def _(MATH_COLORS, ObservablePlot, mo, theme, vectors):
    _v = vectors.values
    _u = (_v["ux"], _v["uy"])
    _vv = (_v["vx"], _v["vy"])
    _w = (_u[0] + _vv[0], _u[1] + _vv[1])
    # Solid arrows from the origin; dashed copies close the parallelogram.
    _arrows = [
        {"x2": _u[0], "y2": _u[1], "color": "red", "label": "u"},
        {"x2": _vv[0], "y2": _vv[1], "color": "blue", "label": "v"},
        {"x2": _w[0], "y2": _w[1], "color": "green", "label": "w"},
    ]
    _ghosts = [
        {"x1": _u[0], "y1": _u[1], "x2": _w[0], "y2": _w[1], "color": "blue"},
        {"x1": _vv[0], "y1": _vv[1], "x2": _w[0], "y2": _w[1], "color": "red"},
    ]
    _plot = ObservablePlot(
        """
        // Each MATH_COLORS entry has a light and a dark shade. Use the theme
        // dropdown's choice, or on "auto" the notebook's: marimo marks <body>
        // with .dark or .light. The chart picks it up whenever it redraws.
        const body = document.body.classList;
        const dark = theme === "dark" || (theme === "auto" && (body.contains("dark")
            || (!body.contains("light") && matchMedia("(prefers-color-scheme: dark)").matches)));
        const color = (d) => palette[d.color][dark ? "dark" : "light"];
        // Filled arrowheads like FormulaDAG's (twice as long as half-wide),
        // sized in pixels. The tip sits 3.5px past the end of the line, where
        // the head is exactly as wide as the stroke, so the line can't peek out.
        const head = (color) => d3.create("svg:marker")
            .attr("viewBox", "0 -6 14 12")
            .attr("markerWidth", 14)
            .attr("markerHeight", 12)
            .attr("markerUnits", "userSpaceOnUse")
            .attr("refX", 10.5)
            .attr("orient", "auto")
            .call((m) => m.append("path").attr("d", "M0,-6L14,0L0,6Z").attr("fill", color))
            .node();
        return Plot.plot({
            width,
            height,
            inset: 8,
            x: { domain: [-6, 6], ticks: 7, grid: true, label: null },
            y: { domain: [-6, 6], ticks: 7, grid: true, label: null },
            color: { type: "identity" },
            marks: [
                Plot.ruleX([0], { strokeOpacity: 0.35 }),
                Plot.ruleY([0], { strokeOpacity: 0.35 }),
                Plot.link(ghosts, {
                    x1: "x1", y1: "y1", x2: "x2", y2: "y2",
                    stroke: color, strokeWidth: 2, strokeOpacity: 0.6, strokeDasharray: "6,5",
                }),
                Plot.link(arrows, {
                    x1: 0, y1: 0, x2: "x2", y2: "y2",
                    stroke: color, strokeWidth: 3, markerEnd: head,
                }),
                Plot.dot([0], { x: 0, y: 0, r: 3.5, fill: "currentColor" }),
                Plot.text(arrows, {
                    x: "x2", y: "y2", text: "label", fill: color,
                    dx: 10, dy: -10, fontSize: 18, fontStyle: "italic", fontFamily: "serif",
                }),
            ],
        })
        """,
        variables={
            "arrows": _arrows,
            "ghosts": _ghosts,
            "palette": MATH_COLORS,
            "theme": theme.value,
        },
        width=420,
        height=420,
    )
    mo.vstack(
        [
            vectors,
            mo.hstack(
                [
                    _plot,
                    mo.md("Drag the numbers: $\\vec{u}$ and $\\vec{v}$ start at the origin, the dashed copies close the parallelogram, and $\\vec{w}$ runs along its diagonal."),
                ],
                align="center",
                gap=2,
            ),
        ],
        gap=1,
    )


if __name__ == "__main__":
    app.run()

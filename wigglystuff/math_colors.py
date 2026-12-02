"""Shared color palette for math in the formula widgets.

``TangleLatex``, ``FormulaDAG`` and ``FormulaAnimation`` understand the macros
``\\red{...}``, ``\\orange{...}``, ``\\green{...}``, ``\\blue{...}`` and
``\\purple{...}``. Each colors its argument with the light shade below in a
light theme and the dark shade in a dark theme. Use the same entries for
charts or tangle numbers so a variable keeps one color everywhere::

    from wigglystuff import MATH_COLORS

    MATH_COLORS["blue"]  # {"light": "#1f4acd", "dark": "#7793ea"}

The CSS of the three widgets hard-codes these values; keep them in step.
"""

MATH_COLORS = {
    "red": {"light": "#a32b20", "dark": "#e3796f"},
    "orange": {"light": "#a04f1b", "dark": "#df7f42"},
    "green": {"light": "#2b6a4e", "dark": "#44a87b"},
    "blue": {"light": "#1f4acd", "dark": "#7793ea"},
    "purple": {"light": "#5932ce", "dark": "#9f88e3"},
}

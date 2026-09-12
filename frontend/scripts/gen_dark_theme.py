#!/usr/bin/env python3
"""
Generate src/styles/dark.css from src/styles/main.css.

main.css is authored as a light theme with ~400 hardcoded colour literals.
Rather than hand-tokenising every one, this script mirrors each colour-bearing
declaration into an `html[data-theme="dark"]`-scoped rule with the colour
perceptually inverted (hue preserved, lightness mapped through a curve tuned so
near-whites become near-blacks and mid-tone accents stay vivid).

Re-run after editing main.css:
    python3 scripts/gen_dark_theme.py
"""
from __future__ import annotations

import colorsys
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "src", "styles", "main.css")
OUT = os.path.join(HERE, "..", "src", "styles", "dark.css")

# Properties whose values we mirror into the dark layer.
COLOR_PROPS = re.compile(
    r"^(color|background|background-color|background-image|border|border-top|border-right"
    r"|border-bottom|border-left|border-color|border-top-color|border-right-color"
    r"|border-bottom-color|border-left-color|outline|outline-color|box-shadow|text-shadow"
    r"|fill|stroke|caret-color|accent-color|text-decoration-color|column-rule|column-rule-color"
    r"|scrollbar-color)$"
)

HEX = re.compile(r"#([0-9a-fA-F]{3,8})\b")
RGB = re.compile(r"rgba?\(\s*([\d.]+)\s*,\s*([\d.]+)\s*,\s*([\d.]+)\s*(?:,\s*([\d.]+)\s*)?\)")

# Lightness response curve: (source L, dark-theme L), monotonically decreasing.
CURVE = [(0, 96), (12, 92), (22, 87), (32, 79), (45, 70), (55, 63),
         (65, 48), (75, 34), (85, 25), (92, 20), (96, 17), (100, 15)]

# The base surfaces are pinned rather than curved. In the light theme the page
# is a hair darker than the cards; in dark the elevation has to flip, and source
# lightness alone can't tell a page background (#f5f7f3) apart from a hover
# tint (#edf2ed) - they differ by two points. Everything else follows CURVE,
# which keeps tints *lighter* than the panels they sit on, as it should be.
PINNED = {
    "ffffff": "#151b19",   # card / panel surface
    "fdfefe": "#151b19",
    "fcfdfc": "#131817",
    "fbfdfb": "#121716",
    "fbfcfa": "#121716",   # sidebar
    "fafbfa": "#121716",
    "f9fbf9": "#121716",
    "f5f7f3": "#0c100f",   # app background
    "f8faf8": "#101514",
    "f8faf9": "#101514",
}


def map_lightness(l: float) -> float:
    for i in range(len(CURVE) - 1):
        x0, y0 = CURVE[i]
        x1, y1 = CURVE[i + 1]
        if x0 <= l <= x1:
            t = 0 if x1 == x0 else (l - x0) / (x1 - x0)
            return y0 + t * (y1 - y0)
    return CURVE[-1][1]


def invert_rgb(r: int, g: int, b: int) -> tuple[int, int, int]:
    h, l, s = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
    l100, s100 = l * 100, s * 100
    nl = map_lightness(l100)
    if l100 >= 86:          # near-white surfaces -> quiet dark surfaces
        ns = min(s100, 16)
    elif l100 <= 28:        # dark ink -> light ink, keep it calm
        ns = min(s100, 42)
    else:                   # accents keep (and slightly gain) their punch
        ns = min(100, s100 * 1.08)
    nr, ng, nb = colorsys.hls_to_rgb(h, nl / 100, ns / 100)
    return round(nr * 255), round(ng * 255), round(nb * 255)


def expand_hex(h: str) -> tuple[int, int, int, str]:
    """-> (r, g, b, alpha_suffix)"""
    if len(h) in (3, 4):
        h = "".join(c * 2 for c in h)
    alpha = h[6:8] if len(h) == 8 else ""
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), alpha


def transform_value(value: str, shadow: bool) -> str:
    def hex_sub(m: re.Match) -> str:
        raw = m.group(1).lower()
        if len(raw) == 3:
            raw = "".join(c * 2 for c in raw)
        r, g, b, alpha = expand_hex(m.group(1))
        if shadow:
            return "#000000" + (alpha if alpha else "")
        if raw[:6] in PINNED:
            return PINNED[raw[:6]] + alpha
        r, g, b = invert_rgb(r, g, b)
        return "#%02x%02x%02x%s" % (r, g, b, alpha)

    def rgb_sub(m: re.Match) -> str:
        r, g, b = (int(round(float(m.group(i)))) for i in (1, 2, 3))
        a = m.group(4)
        if shadow:
            # Shadows on a dark ground read as depth, not glow: push to black
            # and deepen the alpha so the elevation stays visible.
            na = min(1.0, float(a) * 2.2) if a is not None else 0.55
            return "rgba(0, 0, 0, %s)" % round(na, 3)
        r, g, b = invert_rgb(r, g, b)
        return "rgba(%d, %d, %d, %s)" % (r, g, b, a) if a is not None else "rgb(%d, %d, %d)" % (r, g, b)

    return RGB.sub(rgb_sub, HEX.sub(hex_sub, value))


def has_literal_color(value: str) -> bool:
    return bool(HEX.search(value) or RGB.search(value))


def references_var(value: str) -> bool:
    return "var(" in value


def prefix_selector(sel: str) -> str:
    sel = sel.strip()
    out = []
    for part in sel.split(","):
        p = part.strip()
        if not p:
            continue
        if p == ":root" or p.startswith(":root"):
            out.append(p.replace(":root", 'html[data-theme="dark"]', 1))
        elif p == "html" or p.startswith("html.") or p.startswith("html["):
            out.append(p.replace("html", 'html[data-theme="dark"]', 1))
        elif p == "*" or p.startswith("*"):
            out.append('html[data-theme="dark"] ' + p)
        else:
            out.append('html[data-theme="dark"] ' + p)
    return ", ".join(out)


def strip_comments(css: str) -> str:
    return re.sub(r"/\*.*?\*/", "", css, flags=re.S)


def strip_imports(css: str) -> str:
    # @import urls contain `;` inside the query string, which would confuse the
    # top-level block splitter. Nothing in them needs a dark variant anyway.
    return re.sub(r"@import[^\n]*\n", "", css)


def split_blocks(css: str):
    """Yield (selector_or_atrule, body) at the top level of `css`."""
    i, n, start = 0, len(css), 0
    while i < n:
        ch = css[i]
        if ch == "{":
            depth, j = 1, i + 1
            while j < n and depth:
                if css[j] == "{":
                    depth += 1
                elif css[j] == "}":
                    depth -= 1
                j += 1
            yield css[start:i].strip(), css[i + 1:j - 1]
            i = start = j
            continue
        if ch == ";" and css[start:i].strip().startswith("@"):
            i += 1
            start = i
            continue
        i += 1


def convert_declarations(body: str) -> list[str]:
    kept = []
    for decl in body.split(";"):
        decl = decl.strip()
        if not decl or ":" not in decl:
            continue
        prop, _, value = decl.partition(":")
        prop, value = prop.strip(), value.strip()
        is_custom = prop.startswith("--")
        if not is_custom and not COLOR_PROPS.match(prop.lower()):
            continue
        literal = has_literal_color(value)
        # A var()-only colour needs no transforming - the token it reads is
        # already redefined for dark. It still has to be re-emitted, because
        # this layer's selectors are more specific than main.css's: without a
        # copy here, a base rule's dark colour would outrank the modifier rule
        # that overrides it in main.css (.button beating .button-secondary).
        if not literal and not references_var(value):
            continue
        shadow = "shadow" in prop.lower()
        new_value = transform_value(value, shadow) if literal else value
        kept.append("  %s: %s;" % (prop, new_value))
    return kept


def convert(css: str, indent: str = "") -> list[str]:
    out = []
    for sel, body in split_blocks(css):
        if not sel:
            continue
        low = sel.lower()
        if low.startswith("@import") or low.startswith("@keyframes") or low.startswith("@font-face"):
            continue
        if low.startswith("@media") or low.startswith("@supports") or low.startswith("@container"):
            inner = convert(body, indent + "  ")
            if inner:
                out.append("%s%s {" % (indent, sel))
                out.extend(inner)
                out.append("%s}" % indent)
            continue
        decls = convert_declarations(body)
        if decls:
            out.append("%s%s {" % (indent, prefix_selector(sel)))
            out.extend(indent + d for d in decls)
            out.append("%s}" % indent)
    return out


def main() -> None:
    with open(SRC, encoding="utf-8") as fh:
        css = strip_imports(strip_comments(fh.read()))
    lines = convert(css)
    header = (
        "/* AUTO-GENERATED by scripts/gen_dark_theme.py - do not edit by hand.\n"
        "   Source: src/styles/main.css. Re-run the script after changing it:\n"
        "     python3 scripts/gen_dark_theme.py\n"
        "   Hand-written dark overrides belong in src/styles/dark-overrides.css. */\n\n"
    )
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(header + "\n".join(lines) + "\n")
    print("wrote %s (%d lines)" % (os.path.relpath(OUT), len(lines) + 5))


if __name__ == "__main__":
    main()

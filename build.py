"""Generates every theme format, dark and light, from tokens.json.   Run:  python build.py   (no dependencies)
python build.py --check   only checks that the generated files match tokens.json (exit code 1 if not).

Templates use @name@ for a colour (#RRGGBB), @name/0.4@ for it with alpha in the target's own notation, and
@r:card@ for a radius in px. tk/vizcraft_ttk/tcl has its own generator, tk/make_tk_theme.py; preview/ uses css/.
"""
import json
import re
import sys
from pathlib import Path

CHECK = "--check" in sys.argv
STALE = []

ROOT = Path(__file__).resolve().parent
T = json.loads((ROOT / "tokens.json").read_text(encoding="utf-8"))
THEMES = ("dark", "light")
LISTS = ("dataColors", "sequential")
C = {t: {k: v["$value"].upper() for k, v in T["theme"][t].items() if k not in LISTS} for t in THEMES}
DATA = {t: [c.upper() for c in T["theme"][t]["dataColors"]["$value"]] for t in THEMES}
SEQ = {t: [c.upper() for c in T["theme"][t]["sequential"]["$value"]] for t in THEMES}
R = {k: int(v["$value"].removesuffix("px")) for k, v in T["radius"].items()}
FONTS = {k: v["$value"] for k, v in T["font"].items()}
GRAD = {k: v["$value"] for k, v in T["gradient"].items()}
VERSION = "1.1.0"
HEADER = "Vizcraft Theme - generated from tokens.json by build.py, do not edit by hand. Copyright 2026 Vizcraft.pl Jacek Jabłonowski. SPDX-License-Identifier: Apache-2.0"


def rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def fill(template: str, theme: str, alpha) -> str:
    """@name@ -> colour, @name/0.25@ -> alpha(colour, 0.25), @r:card@ -> radius, @data1@.. -> chart colours."""
    def sub(m):
        key = m.group(1)
        if key.startswith("r:"):
            return str(R[key[2:]])
        if "/" in key:
            name, a = key.split("/")
            return alpha(C[theme][name], float(a))
        if re.fullmatch(r"data\d", key):
            return DATA[theme][int(key[4:]) - 1]
        return C[theme][key]
    return re.sub(r"@([\w:]+(?:/[\d.]+)?)@", sub, template)


def css_alpha(h, a):
    r, g, b = rgb(h)
    return f"rgb({r} {g} {b} / {a:g})"


def argb(h, a):   # #AARRGGBB (WPF, Qt hex)
    return f"#{round(a * 255):02X}{h[1:]}"


def rgba_hex(h, a):   # #RRGGBBAA (VS Code)
    return f"{h}{round(a * 255):02X}"


def write(rel: str, text: str):
    p = ROOT / rel
    text = text.lstrip("\n")
    if CHECK:
        if not p.exists() or p.read_text(encoding="utf-8") != text:
            STALE.append(rel)
        return
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8", newline="\n")
    print("wrote", rel)


def font_stack(name):
    return ", ".join(f'"{f}"' if " " in f else f for f in FONTS[name])


def kebab(s):
    return re.sub(r"([A-Z])", lambda m: "-" + m.group(1).lower(), s)


def pascal(s):
    return s[0].upper() + s[1:]


def grad(name, theme):
    return [C[theme][k] for k in GRAD[name]]


# --------------------------------------------------------------------------------------------------- CSS
def css_vars(t):
    c, a = C[t], css_alpha
    dark = t == "dark"
    v = {
        "bg": c["bg"],
        "surface-1": a(c["surface"], 0.65) if dark else c["surface"],
        "surface-2": "rgb(255 255 255 / 0.04)" if dark else c["surfaceHi"],
        "surface-1-solid": c["surface"], "surface-2-solid": c["surfaceHi"], "surface-top": c["surfaceTop"],
        "border": "rgb(255 255 255 / 0.07)" if dark else c["border"], "border-solid": c["border"],
        "control-border": c["controlBorder"],
        "text": c["text"], "text-muted": c["muted"], "text-faint": c["faint"],
        "magenta": c["magenta"], "magenta-text": c["magentaText"], "magenta-bright": c["magentaBright"],
        "magenta-button": c["magentaButton"], "magenta-deep": c["magentaDeep"],
        "cyan": c["cyan"], "green": c["green"], "amber": c["amber"], "focus": c["focus"],
        "positive": c["positive"], "negative": c["negative"], "on-accent": c["onAccent"],
    }
    for n in ("magenta", "cyan", "green", "amber"):
        v[f"{n}-tint"] = a(c[n], 0.15 if dark else 0.1)
        v[f"{n}-line"] = a(c[n], 0.3 if dark else 0.35)
    v.update({f"data-{i + 1}": x for i, x in enumerate(DATA[t])})
    v["data-axis"] = "rgb(255 255 255 / 0.15)" if dark else c["border"]
    v.update({f"seq-{i + 1}": x for i, x in enumerate(SEQ[t])})
    if dark:
        v["panel-highlight"] = "inset 0 1px 0 rgb(255 255 255 / 0.05)"
        v["glow-active-a"] = f"0 0 18px -6px {a(c['magentaBright'], .55)}, inset 0 0 24px 2px {a(c['magenta'], .14)}"
        v["glow-active-b"] = f"0 0 26px -4px {a(c['cyan'], .45)}, inset 0 0 24px 2px {a(c['cyan'], .12)}"
        v["glow-button"] = f"0 0 18px -2px {a(c['magentaBright'], .45)}"
    else:
        v["panel-highlight"] = "none"
        v["glow-active-a"] = f"0 6px 18px -8px {a(c['magentaBright'], .45)}"
        v["glow-active-b"] = f"0 6px 22px -6px {a(c['cyan'], .4)}"
        v["glow-button"] = f"0 6px 16px -6px {a(c['magentaBright'], .5)}"
    return "\n".join(f"  --vz-{k}: {x};" for k, x in v.items())


def css():
    shared = "\n".join([f"  --vz-radius-{k}: {v}px;" for k, v in R.items()]
                       + [f"  --vz-space-{i + 1}: {s}px;" for i, s in enumerate((4, 8, 12, 16, 24, 32, 48))]
                       + ["  --vz-ease: cubic-bezier(0.4, 0, 0.2, 1);", "  --vz-duration-fast: 0.2s;",
                          "  --vz-duration-slow: 0.3s;", "  --vz-duration-highlight: 6s;",
                          f"  --vz-font-display: {font_stack('display')};", f"  --vz-font-sans: {font_stack('sans')};",
                          f"  --vz-font-mono: {font_stack('mono')};"])
    write("css/vizcraft.css", f"""
/* {HEADER}
   Use: <link rel="stylesheet" href="vizcraft.css"> and class="vz" on <body> (or any container).
   Dark by default; data-theme="light" on <html> or any container switches that subtree to light. */
@import url("https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&family=Inter:wght@400;500;600;700&display=swap");

:root, [data-theme="dark"] {{
{css_vars("dark")}
  color-scheme: dark;
}}
[data-theme="light"] {{
{css_vars("light")}
  color-scheme: light;
}}
:root {{
{shared}
}}
{CSS_COMPONENTS}""")


CSS_COMPONENTS = """
@property --vz-angle { syntax: "<angle>"; initial-value: 0deg; inherits: false; }
@keyframes vz-spin { to { --vz-angle: 360deg; } }
@keyframes vz-breathe { 0%, 100% { box-shadow: var(--vz-glow-active-a); } 50% { box-shadow: var(--vz-glow-active-b); } }

.vz { background: var(--vz-bg); color: var(--vz-text); font-family: var(--vz-font-sans); font-size: 16px; line-height: 1.5; }
.vz *, .vz *::before, .vz *::after { box-sizing: border-box; }
.vz a { color: var(--vz-magenta-text); text-underline-offset: 2px; }
.vz h1, .vz h2, .vz h3 { font-family: var(--vz-font-display); font-weight: 700; }
.vz :focus-visible { outline: 2px solid var(--vz-focus); outline-offset: 3px; }
.vz ::selection { background: var(--vz-magenta-line); }

/* surfaces */
.vz-panel { background: var(--vz-surface-1); border: 1px solid var(--vz-border); border-radius: var(--vz-radius-panel);
  box-shadow: var(--vz-panel-highlight); padding: var(--vz-space-5); -webkit-backdrop-filter: blur(8px); backdrop-filter: blur(8px); }
.vz-card { background: var(--vz-surface-2); border: 1px solid var(--vz-border); border-radius: var(--vz-radius-card); padding: var(--vz-space-4); }

/* the one highlight: active = rotating gradient border + breathing glow */
.vz-active, .vz-tab[aria-selected="true"], .vz-card[aria-current="true"], .vz-nav a[aria-current="page"] {
  --vz-fill: var(--vz-surface-2-solid);
  border: 1.5px solid transparent;
  background: linear-gradient(var(--vz-fill), var(--vz-fill)) padding-box,
    conic-gradient(from var(--vz-angle), var(--vz-magenta-bright), var(--vz-cyan), var(--vz-amber), var(--vz-magenta-bright)) border-box;
  animation: vz-spin var(--vz-duration-highlight) linear infinite, vz-breathe var(--vz-duration-highlight) ease-in-out infinite;
}
.vz-tab[aria-selected="true"], .vz-nav a[aria-current="page"] { --vz-fill: var(--vz-surface-1-solid); }
@media (prefers-reduced-motion: reduce) {
  .vz-active, .vz-tab[aria-selected="true"], .vz-card[aria-current="true"], .vz-nav a[aria-current="page"] {
    animation: none; box-shadow: var(--vz-glow-active-a); }
}

/* section title */
.vz-section-title { margin: 0; font-family: var(--vz-font-display); font-size: 22px; font-weight: 700; letter-spacing: 0.04em;
  text-transform: uppercase; color: var(--vz-magenta-text); }
.vz-underline { width: 48px; height: 3px; border-radius: var(--vz-radius-sm); background: linear-gradient(90deg, var(--vz-magenta-bright), var(--vz-cyan)); }

/* buttons: rounded rectangles, actions only */
.vz-btn { display: inline-flex; align-items: center; justify-content: center; gap: var(--vz-space-2); min-height: 44px;
  padding: 0 20px; border-radius: var(--vz-radius-control); font: 600 14px/1 var(--vz-font-sans); cursor: pointer;
  transition: filter var(--vz-duration-fast) var(--vz-ease), box-shadow var(--vz-duration-fast) var(--vz-ease), background var(--vz-duration-fast) var(--vz-ease); }
.vz-btn-primary { border: 0; color: var(--vz-on-accent); box-shadow: var(--vz-glow-button);
  background: linear-gradient(135deg, var(--vz-magenta-button), var(--vz-magenta) 55%, var(--vz-magenta-deep)); }
.vz-btn-primary:hover { filter: brightness(1.08); }
.vz-btn-secondary { border: 1.5px solid var(--vz-magenta-text); background: transparent; color: var(--vz-magenta-text); }
.vz-btn-secondary:hover { background: var(--vz-magenta-tint); }
.vz-btn:disabled { opacity: 0.4; cursor: not-allowed; box-shadow: none; filter: none; }

/* tabs and nav: pills, filters */
.vz-tabs, .vz-nav, .vz-tags { display: flex; flex-wrap: wrap; gap: var(--vz-space-2); }
.vz-tab { display: inline-flex; align-items: center; gap: 6px; min-height: 40px; padding: 0 16px; border-radius: var(--vz-radius-pill);
  border: 1px solid var(--vz-border); background: transparent; color: var(--vz-text-muted); font: 500 14px/1 var(--vz-font-sans); cursor: pointer; }
.vz-tab[aria-selected="true"] { color: var(--vz-text); font-weight: 600; }
.vz-nav a { display: inline-flex; align-items: center; gap: var(--vz-space-2); min-height: 48px; padding: 0 20px; border-radius: var(--vz-radius-pill);
  background: var(--vz-surface-1); border: 1px solid var(--vz-border); color: var(--vz-text-muted); font: 500 15px/1 var(--vz-font-sans); text-decoration: none; }
.vz-nav a:hover { color: var(--vz-text); }
.vz-nav a[aria-current="page"] { color: var(--vz-text); font-weight: 600; }
.vz-badge { display: inline-block; padding: 2px 7px; border-radius: var(--vz-radius-pill); background: var(--vz-magenta); color: var(--vz-on-accent);
  font: 700 11px/1 var(--vz-font-sans); }
.vz-tab:not([aria-selected="true"]) .vz-badge { background: var(--vz-surface-2); color: var(--vz-text); border: 1px solid var(--vz-border); }
.vz-segment { display: inline-flex; padding: 3px; gap: 2px; border-radius: var(--vz-radius-pill); background: var(--vz-surface-2); border: 1px solid var(--vz-border); }
.vz-segment button { min-height: 36px; min-width: 44px; padding: 0 14px; border: 0; border-radius: var(--vz-radius-pill); background: transparent;
  color: var(--vz-text-muted); font: 600 13px/1 var(--vz-font-sans); cursor: pointer; }
.vz-segment button[aria-pressed="true"] { background: var(--vz-magenta); color: var(--vz-on-accent); }

/* tags: cycle magenta, cyan, green, amber */
.vz-tag { display: inline-flex; align-items: center; padding: 3px 10px; border-radius: var(--vz-radius-pill); font: 500 12px/1.4 var(--vz-font-sans);
  background: var(--vz-magenta-tint); border: 1px solid var(--vz-magenta-line); color: var(--vz-magenta-text); }
.vz-tag--cyan { background: var(--vz-cyan-tint); border-color: var(--vz-cyan-line); color: var(--vz-cyan); }
.vz-tag--green { background: var(--vz-green-tint); border-color: var(--vz-green-line); color: var(--vz-green); }
.vz-tag--amber { background: var(--vz-amber-tint); border-color: var(--vz-amber-line); color: var(--vz-amber); }

/* fields */
.vz-field { display: flex; flex-direction: column; gap: 6px; }
.vz-field label { font: 600 13px/1.3 var(--vz-font-sans); color: var(--vz-text); }
.vz-input { min-height: 44px; padding: 0 14px; border-radius: var(--vz-radius-control); border: 1px solid var(--vz-control-border);
  background: var(--vz-surface-2); color: var(--vz-text); font: 400 15px/1 var(--vz-font-sans); }
.vz-input::placeholder { color: var(--vz-text-faint); }
.vz-input:focus-visible { outline: 2px solid var(--vz-focus); outline-offset: 2px; border-color: transparent; }
.vz-input[aria-invalid="true"] { border-color: var(--vz-negative); }
.vz-field__help { font-size: 12px; color: var(--vz-text-muted); }
.vz-field__error { font-size: 12px; color: var(--vz-negative); }

/* KPI */
.vz-kpi { display: flex; flex-direction: column; gap: var(--vz-space-1); }
.vz-kpi__label { font-size: 12px; font-weight: 500; color: var(--vz-text-muted); }
.vz-kpi__value { font-family: var(--vz-font-display); font-size: 28px; line-height: 1.1; font-weight: 700; color: var(--vz-text); }
.vz-kpi__delta { font-size: 12px; color: var(--vz-text-faint); }
.vz-kpi__delta--up { color: var(--vz-positive); }
.vz-kpi__delta--down { color: var(--vz-negative); }

/* table */
.vz-table { width: 100%; border-collapse: collapse; font: 400 14px/1.4 var(--vz-font-sans); color: var(--vz-text); }
.vz-table th { text-align: left; padding: 10px 12px; font: 600 12px/1.2 var(--vz-font-sans); letter-spacing: .04em; text-transform: uppercase;
  color: var(--vz-text-muted); border-bottom: 1px solid var(--vz-border); }
.vz-table td { padding: 10px 12px; border-bottom: 1px solid var(--vz-border); }
.vz-table .num { text-align: right; font-variant-numeric: tabular-nums; }
.vz-table tbody tr:hover { background: var(--vz-surface-2); }

/* progress */
.vz-progress__track { height: 6px; border-radius: var(--vz-radius-pill); background: var(--vz-surface-2); border: 1px solid var(--vz-border); overflow: hidden; }
.vz-progress__fill { height: 100%; border-radius: var(--vz-radius-pill); background: linear-gradient(90deg, var(--vz-magenta-bright), var(--vz-cyan)); }

/* timeline */
.vz-timeline { list-style: none; margin: 0; padding: 0 0 0 28px; position: relative; display: flex; flex-direction: column; gap: var(--vz-space-5); }
.vz-timeline::before { content: ""; position: absolute; left: 7px; top: 6px; bottom: 6px; width: 2px; border-radius: var(--vz-radius-sm);
  background: linear-gradient(180deg, var(--vz-magenta-bright), var(--vz-cyan)); }
.vz-timeline li { position: relative; }
.vz-timeline li::before { content: ""; position: absolute; left: -28px; top: 4px; width: 16px; height: 16px; border-radius: 50%;
  background: var(--vz-surface-1-solid); border: 2px solid var(--vz-magenta); box-sizing: border-box; }
.vz-timeline li[aria-current="true"]::before { background: var(--vz-magenta-bright); border-color: var(--vz-magenta-bright); }

/* charts */
.vz-legend { display: flex; flex-wrap: wrap; gap: 14px; font-size: 12px; color: var(--vz-text-muted); }
.vz-legend span::before { content: ""; display: inline-block; width: 10px; height: 10px; margin-right: 6px; border-radius: 2px; background: var(--swatch); vertical-align: -1px; }
.vz-s1 { --swatch: var(--vz-data-1); } .vz-s2 { --swatch: var(--vz-data-2); } .vz-s3 { --swatch: var(--vz-data-3); }
.vz-s4 { --swatch: var(--vz-data-4); } .vz-s5 { --swatch: var(--vz-data-5); }
.vz-bar.vz-s1, .vz-bar.vz-s2, .vz-bar.vz-s3, .vz-bar.vz-s4, .vz-bar.vz-s5 { background: var(--swatch); }
.vz-bar { border-radius: 4px 4px 0 0; }
.vz-tooltip { display: inline-flex; flex-direction: column; gap: 6px; min-width: 150px; padding: 10px 12px; border-radius: var(--vz-radius-control);
  background: var(--vz-surface-1-solid); border: 1px solid var(--vz-border); box-shadow: 0 8px 24px rgb(0 0 0 / 0.25); font: 400 12px/1.3 var(--vz-font-sans); color: var(--vz-text); }
"""


# --------------------------------------------------------------------------------------------------- SCSS
def scss():
    def mp(t):
        return ",\n".join(f'    "{kebab(k)}": {v}' for k, v in C[t].items())
    rs = "\n".join(f"$vz-radius-{k}: {v}px !default;" for k, v in R.items())
    write("scss/_vizcraft.scss", f"""
// {HEADER}
// Use: @use "vizcraft" as vz;  then vz.color("magenta-text"), vz.color("surface", light), @include vz.highlight-border;
@use "sass:map";

$vz-themes: (
  "dark": (
{mp("dark")}
  ),
  "light": (
{mp("light")}
  )
) !default;
$vz-data-colors: (
  "dark": ({", ".join(DATA["dark"])}),
  "light": ({", ".join(DATA["light"])})
) !default;
{rs}
$vz-font-display: {font_stack("display")} !default;
$vz-font-sans: {font_stack("sans")} !default;
$vz-font-mono: {font_stack("mono")} !default;

@function color($name, $theme: "dark") {{
  @return map.get(map.get($vz-themes, $theme), $name);
}}

// the brand gradients
@function brand-gradient($theme: "dark", $angle: 90deg) {{
  @return linear-gradient($angle, color("magenta-bright", $theme), color("cyan", $theme));
}}
@function button-gradient($theme: "dark") {{
  @return linear-gradient(135deg, color("magenta-button", $theme), color("magenta", $theme) 55%, color("magenta-deep", $theme));
}}

// a gradient outline on any rounded box (the active-item look, without the rotation)
@mixin highlight-border($fill: color("surface-hi"), $theme: "dark", $width: 1.5px) {{
  border: $width solid transparent;
  background: linear-gradient($fill, $fill) padding-box,
    linear-gradient(135deg, color("magenta-bright", $theme), color("cyan", $theme), color("amber", $theme)) border-box;
}}

@mixin card($theme: "dark") {{
  background: color("surface-hi", $theme);
  border: 1px solid color("border", $theme);
  border-radius: $vz-radius-card;
}}

@mixin panel($theme: "dark") {{
  background: color("surface", $theme);
  border: 1px solid color("border", $theme);
  border-radius: $vz-radius-panel;
}}
""")


# --------------------------------------------------------------------------------------------------- Tailwind
def tailwind():
    names = list(C["dark"])
    cols = ",\n".join(f"          '{kebab(k)}': 'var(--vz-tw-{kebab(k)})'" for k in names)
    data = ",\n".join(f"          'data-{i + 1}': 'var(--vz-data-{i + 1})'" for i in range(len(DATA["dark"])))
    rads = ",\n".join(f"        'vz-{k}': '{v}px'" for k, v in R.items())
    fam = lambda n: "[" + ", ".join(f"'{f}'" for f in FONTS[n]) + "]"
    write("tailwind/vizcraft-preset.js", f"""
// {HEADER}
// Tailwind CSS v3:  module.exports = {{ presets: [require('./vizcraft-preset.js')], ... }}
// Colours are CSS variables, so they follow data-theme="dark" / "light": also load tailwind/vizcraft-vars.css. Classes: bg-vz-bg, text-vz-magenta-text, border-vz-border,
// rounded-vz-card, bg-vz-brand, shadow-vz-glow, font-vz ...
module.exports = {{
  theme: {{
    extend: {{
      colors: {{
        vz: {{
{cols},
{data}
        }}
      }},
      borderRadius: {{
{rads}
      }},
      backgroundImage: {{
        'vz-brand': 'linear-gradient(90deg, var(--vz-tw-magenta-bright), var(--vz-tw-cyan))',
        'vz-button': 'linear-gradient(135deg, var(--vz-tw-magenta-button), var(--vz-tw-magenta) 55%, var(--vz-tw-magenta-deep))'
      }},
      boxShadow: {{
        'vz-glow': '0 0 18px -2px var(--vz-tw-magenta-bright)'
      }},
      fontFamily: {{
        vz: {fam("sans")},
        'vz-display': {fam("display")},
        'vz-mono': {fam("mono")}
      }}
    }}
  }}
}};
""")
    tw_vars = lambda t: "\n".join(f"  --vz-tw-{kebab(k)}: {v};" for k, v in C[t].items()) + "\n" + \
        "\n".join(f"  --vz-data-{i + 1}: {c};" for i, c in enumerate(DATA[t]))
    v4c = "\n".join(f"  --color-vz-{kebab(k)}: var(--vz-tw-{kebab(k)});" for k in names)
    v4d = "\n".join(f"  --color-vz-data-{i + 1}: var(--vz-data-{i + 1});" for i in range(len(DATA["dark"])))
    v4r = "\n".join(f"  --radius-vz-{k}: {v}px;" for k, v in R.items())
    write("tailwind/vizcraft.css", f"""
/* {HEADER}
   Tailwind CSS v4:  @import "tailwindcss";  @import "./vizcraft.css";
   Dark by default; data-theme="light" on any element switches it. Classes: bg-vz-bg, text-vz-magenta-text,
   border-vz-border, rounded-vz-card, bg-vz-brand, shadow-vz-glow, font-vz ... */
:root, [data-theme="dark"] {{
{tw_vars("dark")}
}}
[data-theme="light"] {{
{tw_vars("light")}
}}

@theme inline {{
{v4c}
{v4d}
{v4r}
  --shadow-vz-glow: 0 0 18px -2px var(--vz-tw-magenta-bright);
  --font-vz: {font_stack("sans")};
  --font-vz-display: {font_stack("display")};
  --font-vz-mono: {font_stack("mono")};
}}

@utility bg-vz-brand {{
  background-image: linear-gradient(90deg, var(--vz-tw-magenta-bright), var(--vz-tw-cyan));
}}
@utility bg-vz-button {{
  background-image: linear-gradient(135deg, var(--vz-tw-magenta-button), var(--vz-tw-magenta) 55%, var(--vz-tw-magenta-deep));
}}
""")
    # the v3 preset reads the same --vz-tw-* variables
    write("tailwind/vizcraft-vars.css", f"""
/* {HEADER}
   Tailwind CSS v3: the colour variables the preset points at. Load once, e.g. @import "./vizcraft-vars.css"; */
:root, [data-theme="dark"] {{
{tw_vars("dark")}
}}
[data-theme="light"] {{
{tw_vars("light")}
}}
""")


# --------------------------------------------------------------------------------------------------- Power BI
def powerbi():
    solid = lambda c: {"solid": {"color": c}}
    for t in THEMES:
        c = C[t]
        theme = {
            "name": f"Vizcraft {t.capitalize()}",
            "dataColors": DATA[t],
            "foreground": c["text"], "foregroundNeutralSecondary": c["muted"], "foregroundNeutralTertiary": c["faint"],
            "background": c["surface"], "backgroundLight": c["surfaceHi"], "backgroundNeutral": c["border"],
            "backgroundDark": c["bg"],
            "tableAccent": c["magenta"], "hyperlink": c["magentaText"], "visitedHyperlink": c["magentaDeep"],
            "good": c["positive"], "neutral": c["muted"], "bad": c["negative"],
            "maximum": SEQ[t][-1], "center": SEQ[t][2], "minimum": SEQ[t][0], "null": c["faint"],
            "textClasses": {
                "callout": {"fontSize": 32, "fontFace": "Segoe UI Semibold", "color": c["text"]},
                "title": {"fontSize": 13, "fontFace": "Segoe UI Semibold", "color": c["text"]},
                "header": {"fontSize": 12, "fontFace": "Segoe UI Semibold", "color": c["muted"]},
                "label": {"fontSize": 10, "fontFace": "Segoe UI", "color": c["muted"]},
            },
            "visualStyles": {
                "*": {"*": {
                    "background": [{"show": True, "color": solid(c["surface"]), "transparency": 0}],
                    "border": [{"show": True, "color": solid(c["border"]), "radius": R["card"]}],
                    "dropShadow": [{"show": False}],
                    "title": [{"show": True, "fontColor": solid(c["text"]), "background": solid(c["surface"])}],
                    "visualHeader": [{"background": solid(c["surface"]), "border": solid(c["border"]),
                                      "foreground": solid(c["muted"]), "transparency": 0}],
                    "visualTooltip": [{"titleFontColor": solid(c["muted"]), "valueFontColor": solid(c["text"]),
                                       "background": solid(c["surfaceHi"])}],
                    "categoryAxis": [{"labelColor": solid(c["faint"]), "titleColor": solid(c["muted"]),
                                      "gridlineColor": solid(c["border"])}],
                    "valueAxis": [{"labelColor": solid(c["faint"]), "titleColor": solid(c["muted"]),
                                   "gridlineColor": solid(c["border"])}],
                    "legend": [{"labelColor": solid(c["muted"]), "titleColor": solid(c["muted"])}],
                    "labels": [{"color": solid(c["text"])}],
                }},
                "page": {"*": {
                    "background": [{"color": solid(c["bg"]), "transparency": 0}],
                    "outspace": [{"color": solid(c["bg"]), "transparency": 0}],
                }},
                "tableEx": {"*": {
                    "grid": [{"gridHorizontalColor": solid(c["border"]), "gridVerticalColor": solid(c["border"]),
                              "outlineColor": solid(c["border"]), "rowPadding": 4}],
                    "columnHeaders": [{"fontColor": solid(c["muted"]), "backColor": solid(c["surface"])}],
                    "values": [{"fontColorPrimary": solid(c["text"]), "backColorPrimary": solid(c["surface"]),
                                "fontColorSecondary": solid(c["text"]), "backColorSecondary": solid(c["surfaceHi"])}],
                    "total": [{"fontColor": solid(c["text"]), "backColor": solid(c["surfaceTop"])}],
                }},
                "slicer": {"*": {
                    "items": [{"fontColor": solid(c["text"]), "background": solid(c["surface"])}],
                    "header": [{"fontColor": solid(c["muted"])}],
                }},
                "card": {"*": {
                    "labels": [{"color": solid(c["text"])}],
                    "categoryLabels": [{"color": solid(c["muted"])}],
                }},
                "actionButton": {"*": {
                    "fill": [{"show": True, "fillColor": solid(c["magenta"]), "transparency": 0}],
                    "text": [{"show": True, "fontColor": solid(c["onAccent"])}],
                    "outline": [{"show": False}],
                }},
            },
        }
        write(f"powerbi/Vizcraft-{t.capitalize()}.json", json.dumps(theme, indent=2, ensure_ascii=False) + "\n")


# --------------------------------------------------------------------------------------------------- Jetpack Compose
def compose():
    def obj(t):
        vals = "\n".join(f"    val {pascal(n)} = Color(0xFF{C[t][n][1:]})" for n in C[t])
        data = ", ".join(f"Color(0xFF{x[1:]})" for x in DATA[t])
        seq = ", ".join(f"Color(0xFF{x[1:]})" for x in SEQ[t])
        scheme = "darkColorScheme" if t == "dark" else "lightColorScheme"
        return f"""
/** Vizcraft {t} palette. */
object Vizcraft{pascal(t)} : VizcraftPalette {{
{vals}

    override val data = listOf({data})
    override val sequential = listOf({seq})
    override val brand = Brush.horizontalGradient(listOf(MagentaBright, Cyan))
    override val button = Brush.linearGradient(listOf(MagentaButton, Magenta, MagentaDeep))
    override val highlight = Brush.linearGradient(listOf(MagentaBright, Cyan, Amber))
    override val colors = Colors(Bg, Surface, SurfaceHi, SurfaceTop, Border, Text, Muted, Faint, Magenta, MagentaText, OnAccent, Focus)

    override val scheme = {scheme}(
        primary = Magenta, onPrimary = OnAccent,
        primaryContainer = SurfaceTop, onPrimaryContainer = Text,
        secondary = Cyan, onSecondary = Bg,
        tertiary = Amber, onTertiary = Bg,
        background = Bg, onBackground = Text,
        surface = Surface, onSurface = Text,
        surfaceVariant = SurfaceHi, onSurfaceVariant = Muted,
        surfaceContainerLowest = Bg, surfaceContainerLow = Surface, surfaceContainer = SurfaceHi,
        surfaceContainerHigh = SurfaceHi, surfaceContainerHighest = SurfaceTop,
        outline = ControlBorder, outlineVariant = Border,
        error = Negative, onError = OnAccent,
    )
}}"""
    write("compose/VizcraftTheme.kt", f"""
// {HEADER}
// Jetpack Compose (Material 3). Copy into your app, change the package, wrap your UI in VizcraftTheme {{ }}.
package pl.vizcraft.theme

import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.isSystemInDarkTheme
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.ColorScheme
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Shapes
import androidx.compose.material3.Text
import androidx.compose.material3.darkColorScheme
import androidx.compose.material3.lightColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.runtime.staticCompositionLocalOf
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.alpha
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp

/** The colours a component needs, the same names in both themes. */
data class Colors(
    val bg: Color, val surface: Color, val surfaceHi: Color, val surfaceTop: Color, val border: Color,
    val text: Color, val muted: Color, val faint: Color, val magenta: Color, val magentaText: Color,
    val onAccent: Color, val focus: Color,
)

interface VizcraftPalette {{
    val data: List<Color>
    val sequential: List<Color>
    val brand: Brush
    val button: Brush
    val highlight: Brush
    val colors: Colors
    val scheme: ColorScheme
}}
{obj("dark")}
{obj("light")}

object VizcraftShape {{
    val Sm: Dp = {R["sm"]}.dp
    val Control: Dp = {R["control"]}.dp
    val Card: Dp = {R["card"]}.dp
    val Panel: Dp = {R["panel"]}.dp
}}

val LocalVizcraft = staticCompositionLocalOf<VizcraftPalette> {{ VizcraftDark }}

/** Dark by default, like the site; pass darkTheme = isSystemInDarkTheme() to follow the system. */
@Composable
fun VizcraftTheme(darkTheme: Boolean = true, content: @Composable () -> Unit) {{
    val p = if (darkTheme) VizcraftDark else VizcraftLight
    val shapes = Shapes(
        extraSmall = RoundedCornerShape(VizcraftShape.Control), small = RoundedCornerShape(VizcraftShape.Control),
        medium = RoundedCornerShape(VizcraftShape.Card), large = RoundedCornerShape(VizcraftShape.Panel),
    )
    CompositionLocalProvider(LocalVizcraft provides p) {{
        MaterialTheme(colorScheme = p.scheme, shapes = shapes, content = content)
    }}
}}

/** Primary action: magenta gradient, rounded rectangle, soft glow. */
@Composable
fun PrimaryButton(text: String, enabled: Boolean = true, modifier: Modifier = Modifier, onClick: () -> Unit) {{
    val p = LocalVizcraft.current
    val shape = RoundedCornerShape(VizcraftShape.Control)
    Box(modifier
        .alpha(if (enabled) 1f else 0.4f)
        .shadow(if (enabled) 10.dp else 0.dp, shape, ambientColor = p.colors.magenta, spotColor = p.colors.magenta)
        .clip(shape).background(p.button)
        .clickable(enabled = enabled, onClick = onClick)
        .heightIn(min = 44.dp)
        .padding(horizontal = 20.dp, vertical = 12.dp), contentAlignment = Alignment.Center) {{
        Text(text, color = p.colors.onAccent, fontWeight = FontWeight.SemiBold, fontSize = 14.sp)
    }}
}}

/** Secondary action: magenta outline and label, no fill. */
@Composable
fun SecondaryButton(text: String, enabled: Boolean = true, modifier: Modifier = Modifier, onClick: () -> Unit) {{
    val p = LocalVizcraft.current
    val shape = RoundedCornerShape(VizcraftShape.Control)
    Box(modifier
        .alpha(if (enabled) 1f else 0.4f)
        .clip(shape).border(1.5.dp, p.colors.magentaText, shape)
        .clickable(enabled = enabled, onClick = onClick)
        .heightIn(min = 44.dp)
        .padding(horizontal = 20.dp, vertical = 12.dp), contentAlignment = Alignment.Center) {{
        Text(text, color = p.colors.magentaText, fontWeight = FontWeight.SemiBold, fontSize = 14.sp)
    }}
}}

/** A card; active = gradient outline (the site's highlight, without the rotation). */
@Composable
fun VizcraftCard(active: Boolean = false, modifier: Modifier = Modifier, content: @Composable () -> Unit) {{
    val p = LocalVizcraft.current
    val shape = RoundedCornerShape(VizcraftShape.Card)
    Box(modifier
        .clip(shape)
        .background(p.colors.surfaceHi)
        .then(if (active) Modifier.border(1.5.dp, p.highlight, shape) else Modifier.border(1.dp, p.colors.border, shape))
        .padding(16.dp)) {{ content() }}
}}
""")


# --------------------------------------------------------------------------------------------------- Flutter
def flutter():
    def cls(t):
        vals = "\n".join(f"  static const {n} = Color(0xFF{C[t][n][1:]});" for n in C[t])
        data = ", ".join(f"Color(0xFF{x[1:]})" for x in DATA[t])
        seq = ", ".join(f"Color(0xFF{x[1:]})" for x in SEQ[t])
        return f"""
/// Vizcraft {t} palette.
class Vizcraft{pascal(t)} {{
  Vizcraft{pascal(t)}._();
{vals}

  /// Chart series in fixed order; the last is Other.
  static const data = <Color>[{data}];
  /// Magenta ramp for heatmaps, low to high.
  static const sequential = <Color>[{seq}];
  static const brand = LinearGradient(colors: [magentaBright, cyan]);
  static const button = LinearGradient(begin: Alignment.topLeft, end: Alignment.bottomRight, colors: [magentaButton, magenta, magentaDeep]);
}}"""

    def theme_fn(t):
        P = f"Vizcraft{pascal(t)}"
        return f"""
ThemeData vizcraft{pascal(t)}Theme() {{
  final control = RoundedRectangleBorder(borderRadius: BorderRadius.circular(VizcraftRadius.control));
  const scheme = ColorScheme(
    brightness: Brightness.{t},
    primary: {P}.magenta, onPrimary: {P}.onAccent,
    primaryContainer: {P}.surfaceTop, onPrimaryContainer: {P}.text,
    secondary: {P}.cyan, onSecondary: {P}.bg,
    tertiary: {P}.amber, onTertiary: {P}.bg,
    error: {P}.negative, onError: {P}.onAccent,
    surface: {P}.surface, onSurface: {P}.text, onSurfaceVariant: {P}.muted,
    surfaceContainerLowest: {P}.bg, surfaceContainerLow: {P}.surface,
    surfaceContainer: {P}.surfaceHi, surfaceContainerHigh: {P}.surfaceHi,
    surfaceContainerHighest: {P}.surfaceTop,
    outline: {P}.controlBorder, outlineVariant: {P}.border,
  );
  return ThemeData(
    useMaterial3: true,
    colorScheme: scheme,
    scaffoldBackgroundColor: {P}.bg,
    fontFamily: 'Inter',
    cardTheme: CardThemeData(
      color: {P}.surfaceHi,
      elevation: 0,
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(VizcraftRadius.card),
        side: const BorderSide(color: {P}.border),
      ),
    ),
    filledButtonTheme: FilledButtonThemeData(style: FilledButton.styleFrom(
      backgroundColor: {P}.magenta, foregroundColor: {P}.onAccent, shape: control, minimumSize: const Size(0, 44),
      textStyle: const TextStyle(fontWeight: FontWeight.w600),
    )),
    outlinedButtonTheme: OutlinedButtonThemeData(style: OutlinedButton.styleFrom(
      foregroundColor: {P}.magentaText, side: const BorderSide(color: {P}.magentaText, width: 1.5), shape: control,
      minimumSize: const Size(0, 44),
    )),
    textButtonTheme: TextButtonThemeData(style: TextButton.styleFrom(foregroundColor: {P}.magentaText)),
    inputDecorationTheme: InputDecorationTheme(
      filled: true, fillColor: {P}.surfaceHi,
      hintStyle: const TextStyle(color: {P}.faint),
      border: OutlineInputBorder(borderRadius: BorderRadius.circular(VizcraftRadius.control),
          borderSide: const BorderSide(color: {P}.controlBorder)),
      enabledBorder: OutlineInputBorder(borderRadius: BorderRadius.circular(VizcraftRadius.control),
          borderSide: const BorderSide(color: {P}.controlBorder)),
      focusedBorder: OutlineInputBorder(borderRadius: BorderRadius.circular(VizcraftRadius.control),
          borderSide: const BorderSide(color: {P}.focus, width: 2)),
      errorBorder: OutlineInputBorder(borderRadius: BorderRadius.circular(VizcraftRadius.control),
          borderSide: const BorderSide(color: {P}.negative)),
    ),
    dividerColor: {P}.border,
    sliderTheme: const SliderThemeData(activeTrackColor: {P}.magenta, thumbColor: {P}.magenta,
        inactiveTrackColor: {P}.border),
    progressIndicatorTheme: const ProgressIndicatorThemeData(color: {P}.magentaBright, linearTrackColor: {P}.surfaceHi),
    chipTheme: const ChipThemeData(backgroundColor: {P}.surfaceHi, labelStyle: TextStyle(color: {P}.muted),
        shape: StadiumBorder(side: BorderSide(color: {P}.border))),
    tooltipTheme: TooltipThemeData(decoration: BoxDecoration(color: {P}.surface,
        border: Border.all(color: {P}.border), borderRadius: BorderRadius.circular(VizcraftRadius.control)),
        textStyle: const TextStyle(color: {P}.text)),
  );
}}"""
    write("flutter/vizcraft_theme.dart", f"""
// {HEADER}
// Flutter (Material 3):  MaterialApp(theme: vizcraftLightTheme(), darkTheme: vizcraftDarkTheme(), themeMode: ThemeMode.dark, ...)
import 'package:flutter/material.dart';
{cls("dark")}
{cls("light")}

class VizcraftRadius {{
  VizcraftRadius._();
  static const sm = {R["sm"]}.0;
  static const control = {R["control"]}.0;
  static const card = {R["card"]}.0;
  static const panel = {R["panel"]}.0;
}}
{theme_fn("dark")}
{theme_fn("light")}

/// Primary action: magenta gradient, rounded rectangle, soft glow. Pass the theme's gradient and glow colour.
class PrimaryButton extends StatelessWidget {{
  const PrimaryButton({{super.key, required this.label, this.onPressed, this.dark = true}});
  final String label;
  final VoidCallback? onPressed;
  final bool dark;

  @override
  Widget build(BuildContext context) {{
    final enabled = onPressed != null;
    final glow = dark ? VizcraftDark.magentaBright : VizcraftLight.magentaBright;
    return Opacity(
      opacity: enabled ? 1 : 0.4,
      child: DecoratedBox(
        decoration: BoxDecoration(
          gradient: dark ? VizcraftDark.button : VizcraftLight.button,
          borderRadius: BorderRadius.circular(VizcraftRadius.control),
          boxShadow: enabled ? [BoxShadow(color: glow.withValues(alpha: 0.45), blurRadius: 18)] : null,
        ),
        child: Material(
          type: MaterialType.transparency,
          child: InkWell(
            borderRadius: BorderRadius.circular(VizcraftRadius.control),
            onTap: onPressed,
            child: ConstrainedBox(
              constraints: const BoxConstraints(minHeight: 44),
              child: Padding(
                padding: const EdgeInsets.symmetric(horizontal: 20, vertical: 12),
                child: Text(label, style: const TextStyle(color: Colors.white, fontWeight: FontWeight.w600)),
              ),
            ),
          ),
        ),
      ),
    );
  }}
}}
""")


# --------------------------------------------------------------------------------------------------- Qt
def _qss_rgba(h, a):
    r, g, b = rgb(h)
    return f"rgba({r}, {g}, {b}, {round(a * 255)})"


QSS = """
QWidget { background: @bg@; color: @text@; font-family: "Inter", "Segoe UI", sans-serif; font-size: 10pt;
  selection-background-color: @magenta@; selection-color: #FFFFFF; }
QWidget:disabled { color: @faint@; }
QToolTip { background: @surface@; color: @text@; border: 1px solid @border@; border-radius: 6px; padding: 4px 8px; }

QGroupBox { background: @surface@; border: 1px solid @border@; border-radius: @r:card@px; margin-top: 14px; padding: 12px 10px 10px 10px; }
QGroupBox::title { subcontrol-origin: margin; subcontrol-position: top left; left: 10px; padding: 0 4px; color: @magentaText@; font-weight: bold; }
QFrame[card="true"] { background: @surfaceHi@; border: 1px solid @border@; border-radius: @r:card@px; }
QFrame[card="true"][active="true"] { border: 1.5px solid @magentaBright@; }

QPushButton, QToolButton { background: transparent; color: @magentaText@; border: 1.5px solid @magentaText@; border-radius: @r:control@px;
  padding: 8px 18px; font-weight: 600; min-height: 22px; }
QPushButton:hover, QToolButton:hover { background: @magenta/0.12@; }
QPushButton:pressed, QToolButton:pressed, QPushButton:checked, QToolButton:checked { background: @magenta/0.2@; }
QPushButton:focus { outline: none; border-color: @focus@; }
QPushButton:disabled { color: @faint@; border-color: @border@; background: transparent; }
QPushButton[primary="true"] { color: @onAccent@; border: 0; padding: 9px 20px;
  background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 @magentaButton@, stop:0.55 @magenta@, stop:1 @magentaDeep@); }
QPushButton[primary="true"]:hover { background: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 @magentaBright@, stop:0.55 @magentaButton@, stop:1 @magenta@); }
QPushButton[primary="true"]:focus { border: 2px solid @focus@; }
QPushButton[primary="true"]:disabled { background: @surfaceTop@; color: @faint@; }

QLineEdit, QTextEdit, QPlainTextEdit, QSpinBox, QDoubleSpinBox, QComboBox, QDateEdit, QTimeEdit {
  background: @surfaceHi@; color: @text@; border: 1px solid @controlBorder@; border-radius: @r:control@px; padding: 6px 10px; min-height: 22px; }
QLineEdit:focus, QTextEdit:focus, QPlainTextEdit:focus, QSpinBox:focus, QDoubleSpinBox:focus, QComboBox:focus { border: 2px solid @focus@; }
QLineEdit:disabled, QComboBox:disabled { border-color: @border@; }
QLineEdit[invalid="true"] { border-color: @negative@; }
QComboBox::drop-down { border: 0; width: 26px; }
QComboBox::down-arrow { image: url(vizcraft:chevron-down.svg); width: 12px; height: 8px; }
QComboBox QAbstractItemView { background: @surface@; border: 1px solid @border@; border-radius: @r:control@px; outline: 0;
  selection-background-color: @surfaceTop@; selection-color: @text@; padding: 4px; }

QCheckBox, QRadioButton { spacing: 8px; background: transparent; }
QCheckBox::indicator, QRadioButton::indicator { width: 16px; height: 16px; border: 1px solid @controlBorder@; background: @surfaceHi@; }
QCheckBox::indicator { border-radius: 4px; }
QRadioButton::indicator { border-radius: 8px; }
QCheckBox::indicator:checked { background: @magenta@; border-color: @magenta@; image: url(vizcraft:check.svg); }
QRadioButton::indicator:checked { background: qradialgradient(cx:0.5, cy:0.5, radius:0.5, fx:0.5, fy:0.5, stop:0 #FFFFFF, stop:0.35 #FFFFFF, stop:0.45 @magenta@, stop:1 @magenta@); border-color: @magenta@; }

QSlider { background: transparent; }
QSlider::groove:horizontal { height: 4px; background: @border@; border-radius: 2px; }
QSlider::sub-page:horizontal { background: @magenta@; border-radius: 2px; }
QSlider::handle:horizontal { width: 16px; height: 16px; margin: -6px 0; border-radius: 8px; background: @magentaBright@; border: 3px solid @surface@; }

QProgressBar { background: @surfaceHi@; border: 1px solid @border@; border-radius: 4px; height: 8px; text-align: center; color: transparent; }
QProgressBar::chunk { border-radius: 3px; background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 @magentaBright@, stop:1 @cyan@); }

QTabWidget::pane { background: @surface@; border: 1px solid @border@; border-radius: @r:card@px; top: -1px; }
QTabBar::tab { background: transparent; color: @muted@; padding: 8px 16px; border: 0; border-bottom: 2px solid transparent; }
QTabBar::tab:hover { color: @text@; }
QTabBar::tab:selected { color: @text@; border-bottom: 2px solid @magentaBright@; }

QListView, QTreeView, QTableView, QListWidget, QTreeWidget, QTableWidget {
  background: @surface@; alternate-background-color: @surfaceHi@; border: 1px solid @border@; border-radius: @r:control@px;
  gridline-color: @border@; outline: 0; }
QListView::item, QTreeView::item { padding: 4px; border-radius: 6px; }
QListView::item:hover, QTreeView::item:hover { background: @surfaceHi@; }
QListView::item:selected, QTreeView::item:selected, QTableView::item:selected { background: @surfaceTop@; color: @text@; }
QHeaderView::section { background: @surface@; color: @muted@; border: 0; border-bottom: 1px solid @border@; padding: 6px 8px; font-weight: 600; }

QMenuBar { background: @bg@; }
QMenuBar::item:selected { background: @surfaceHi@; border-radius: 6px; }
QMenu { background: @surface@; border: 1px solid @border@; border-radius: @r:control@px; padding: 4px; }
QMenu::item { padding: 6px 24px 6px 12px; border-radius: 6px; }
QMenu::item:selected { background: @surfaceTop@; }
QMenu::separator { height: 1px; background: @border@; margin: 4px 8px; }

QScrollBar:vertical { background: transparent; width: 10px; margin: 0; }
QScrollBar:horizontal { background: transparent; height: 10px; margin: 0; }
QScrollBar::handle { background: @border@; border-radius: 5px; min-height: 24px; min-width: 24px; }
QScrollBar::handle:hover { background: @controlBorder@; }
QScrollBar::add-line, QScrollBar::sub-line, QScrollBar::add-page, QScrollBar::sub-page { background: none; border: none; width: 0; height: 0; }

QStatusBar { background: @surface@; color: @muted@; }
QLabel[muted="true"] { color: @muted@; background: transparent; }
QLabel[title="true"] { color: @magentaText@; font-weight: bold; background: transparent; }
QLabel { background: transparent; }
"""


def qt_write():
    for t in THEMES:
        write(f"qt/vizcraft-{t}.qss", f"/* {HEADER}\n   Qt Widgets (PySide/PyQt/C++): app.setStyleSheet(open('vizcraft-{t}.qss').read())\n"
              f"   Icons (checkbox tick, combo arrow): QDir.addSearchPath('vizcraft', '<path to>/qt/icons/{t}') first\n"
              "   Extras: btn.setProperty('primary', True) for the gradient button, frame.setProperty('card', True),\n"
              "   label.setProperty('title', True) for a magenta section title */\n" + fill(QSS, t, _qss_rgba))
        write(f"qt/icons/{t}/check.svg", '<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 16 16">'
              '<path d="M3.5 8.5l3 3 6-7" fill="none" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>\n')
        write(f"qt/icons/{t}/chevron-down.svg", '<svg xmlns="http://www.w3.org/2000/svg" width="12" height="8" viewBox="0 0 12 8">'
              f'<path d="M1 1.5l5 5 5-5" fill="none" stroke="{C[t]["muted"]}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>\n')


# --------------------------------------------------------------------------------------------------- WPF
def wpf():
    for t in THEMES:
        cols = "\n".join(f'    <Color x:Key="Vz{pascal(n)}Color">{C[t][n]}</Color>' for n in C[t])
        brushes = "\n".join(f'    <SolidColorBrush x:Key="Vz{pascal(n)}Brush" Color="{{StaticResource Vz{pascal(n)}Color}}"/>' for n in C[t])
        b = grad("button", t)
        br = grad("brand", t)
        hl = grad("highlight", t)
        write(f"wpf/Vizcraft{pascal(t)}.xaml", f"""<!-- {HEADER}
     WPF: add to App.xaml  <ResourceDictionary Source="Vizcraft{pascal(t)}.xaml"/>  (inside Application.Resources /
     ResourceDictionary.MergedDictionaries); swap the file to switch themes. Implicit styles cover Window, Button,
     TextBox, ComboBox, CheckBox, ProgressBar, ToolTip; keyed: VzPrimaryButton, VzCard (Border), VzActiveCard (Border),
     VzToggle (ToggleButton), VzMuted and VzTitle (TextBlock). -->
<ResourceDictionary xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation"
                    xmlns:x="http://schemas.microsoft.com/winfx/2006/xaml">
{cols}
{brushes}
    <LinearGradientBrush x:Key="VzButtonBrush" StartPoint="0,0" EndPoint="1,1">
        <GradientStop Color="{b[0]}" Offset="0"/>
        <GradientStop Color="{b[1]}" Offset="0.55"/>
        <GradientStop Color="{b[2]}" Offset="1"/>
    </LinearGradientBrush>
    <LinearGradientBrush x:Key="VzBrandBrush" StartPoint="0,0.5" EndPoint="1,0.5">
        <GradientStop Color="{br[0]}" Offset="0"/>
        <GradientStop Color="{br[1]}" Offset="1"/>
    </LinearGradientBrush>
    <LinearGradientBrush x:Key="VzHighlightBrush" StartPoint="0,0" EndPoint="1,1">
        <GradientStop Color="{hl[0]}" Offset="0"/>
        <GradientStop Color="{hl[1]}" Offset="0.5"/>
        <GradientStop Color="{hl[2]}" Offset="1"/>
    </LinearGradientBrush>
    <CornerRadius x:Key="VzControlRadius">{R["control"]}</CornerRadius>
    <CornerRadius x:Key="VzCardRadius">{R["card"]}</CornerRadius>
    <CornerRadius x:Key="VzPanelRadius">{R["panel"]}</CornerRadius>
    <FontFamily x:Key="VzFont">Inter, Segoe UI</FontFamily>
    <FontFamily x:Key="VzDisplayFont">Space Grotesk, Segoe UI</FontFamily>
{fill(WPF_STYLES, t, argb)}
</ResourceDictionary>
""")


WPF_STYLES = """
    <Style TargetType="Window">
        <Setter Property="Background" Value="{StaticResource VzBgBrush}"/>
        <Setter Property="Foreground" Value="{StaticResource VzTextBrush}"/>
        <Setter Property="FontFamily" Value="{StaticResource VzFont}"/>
        <Setter Property="FontSize" Value="14"/>
    </Style>
    <Style TargetType="TextBlock">
        <Setter Property="Foreground" Value="{StaticResource VzTextBrush}"/>
    </Style>
    <Style x:Key="VzMuted" TargetType="TextBlock">
        <Setter Property="Foreground" Value="{StaticResource VzMutedBrush}"/>
    </Style>
    <Style x:Key="VzTitle" TargetType="TextBlock">
        <Setter Property="Foreground" Value="{StaticResource VzMagentaTextBrush}"/>
        <Setter Property="FontFamily" Value="{StaticResource VzDisplayFont}"/>
        <Setter Property="FontWeight" Value="Bold"/>
        <Setter Property="FontSize" Value="18"/>
    </Style>
    <Style x:Key="VzCard" TargetType="Border">
        <Setter Property="Background" Value="{StaticResource VzSurfaceHiBrush}"/>
        <Setter Property="BorderBrush" Value="{StaticResource VzBorderBrush}"/>
        <Setter Property="BorderThickness" Value="1"/>
        <Setter Property="CornerRadius" Value="{StaticResource VzCardRadius}"/>
        <Setter Property="Padding" Value="16"/>
    </Style>
    <Style x:Key="VzActiveCard" TargetType="Border" BasedOn="{StaticResource VzCard}">
        <Setter Property="BorderBrush" Value="{StaticResource VzHighlightBrush}"/>
        <Setter Property="BorderThickness" Value="1.5"/>
        <Setter Property="Effect">
            <Setter.Value>
                <DropShadowEffect Color="@magentaBright@" BlurRadius="18" ShadowDepth="0" Opacity="0.35"/>
            </Setter.Value>
        </Setter>
    </Style>

    <!-- secondary by default: magenta outline, no fill -->
    <Style TargetType="Button">
        <Setter Property="Foreground" Value="{StaticResource VzMagentaTextBrush}"/>
        <Setter Property="Background" Value="Transparent"/>
        <Setter Property="BorderBrush" Value="{StaticResource VzMagentaTextBrush}"/>
        <Setter Property="BorderThickness" Value="1.5"/>
        <Setter Property="FontWeight" Value="SemiBold"/>
        <Setter Property="Padding" Value="20,11"/>
        <Setter Property="MinHeight" Value="44"/>
        <Setter Property="Cursor" Value="Hand"/>
        <Setter Property="FocusVisualStyle" Value="{x:Null}"/>
        <Setter Property="Template">
            <Setter.Value>
                <ControlTemplate TargetType="Button">
                    <Border x:Name="bd" Background="{TemplateBinding Background}" BorderBrush="{TemplateBinding BorderBrush}"
                            BorderThickness="{TemplateBinding BorderThickness}" CornerRadius="{StaticResource VzControlRadius}"
                            Padding="{TemplateBinding Padding}" SnapsToDevicePixels="True">
                        <ContentPresenter HorizontalAlignment="Center" VerticalAlignment="Center"/>
                    </Border>
                    <ControlTemplate.Triggers>
                        <Trigger Property="IsMouseOver" Value="True">
                            <Setter TargetName="bd" Property="Background" Value="@magenta/0.12@"/>
                        </Trigger>
                        <Trigger Property="IsPressed" Value="True">
                            <Setter TargetName="bd" Property="Background" Value="@magenta/0.2@"/>
                        </Trigger>
                        <Trigger Property="IsKeyboardFocused" Value="True">
                            <Setter TargetName="bd" Property="BorderBrush" Value="{StaticResource VzFocusBrush}"/>
                        </Trigger>
                        <Trigger Property="IsEnabled" Value="False">
                            <Setter TargetName="bd" Property="Opacity" Value="0.4"/>
                        </Trigger>
                    </ControlTemplate.Triggers>
                </ControlTemplate>
            </Setter.Value>
        </Setter>
    </Style>

    <Style x:Key="VzPrimaryButton" TargetType="Button" BasedOn="{StaticResource {x:Type Button}}">
        <Setter Property="Foreground" Value="{StaticResource VzOnAccentBrush}"/>
        <Setter Property="Template">
            <Setter.Value>
                <ControlTemplate TargetType="Button">
                    <Border x:Name="bd" Background="{StaticResource VzButtonBrush}" CornerRadius="{StaticResource VzControlRadius}"
                            BorderBrush="Transparent" BorderThickness="2" Padding="{TemplateBinding Padding}" SnapsToDevicePixels="True">
                        <Border.Effect>
                            <DropShadowEffect Color="@magentaBright@" BlurRadius="18" ShadowDepth="0" Opacity="0.45"/>
                        </Border.Effect>
                        <ContentPresenter HorizontalAlignment="Center" VerticalAlignment="Center"/>
                    </Border>
                    <ControlTemplate.Triggers>
                        <Trigger Property="IsMouseOver" Value="True">
                            <Setter TargetName="bd" Property="Opacity" Value="0.92"/>
                        </Trigger>
                        <Trigger Property="IsKeyboardFocused" Value="True">
                            <Setter TargetName="bd" Property="BorderBrush" Value="{StaticResource VzFocusBrush}"/>
                        </Trigger>
                        <Trigger Property="IsEnabled" Value="False">
                            <Setter TargetName="bd" Property="Opacity" Value="0.4"/>
                            <Setter TargetName="bd" Property="Effect" Value="{x:Null}"/>
                        </Trigger>
                    </ControlTemplate.Triggers>
                </ControlTemplate>
            </Setter.Value>
        </Setter>
    </Style>

    <!-- a toggle pill (tab, filter): magenta fill when checked -->
    <Style x:Key="VzToggle" TargetType="ToggleButton">
        <Setter Property="Foreground" Value="{StaticResource VzMutedBrush}"/>
        <Setter Property="Background" Value="Transparent"/>
        <Setter Property="BorderBrush" Value="{StaticResource VzBorderBrush}"/>
        <Setter Property="Padding" Value="16,8"/>
        <Setter Property="Cursor" Value="Hand"/>
        <Setter Property="FocusVisualStyle" Value="{x:Null}"/>
        <Setter Property="Template">
            <Setter.Value>
                <ControlTemplate TargetType="ToggleButton">
                    <Border x:Name="bd" Background="{TemplateBinding Background}" BorderThickness="1"
                            BorderBrush="{TemplateBinding BorderBrush}" CornerRadius="999" Padding="{TemplateBinding Padding}">
                        <ContentPresenter HorizontalAlignment="Center" VerticalAlignment="Center"/>
                    </Border>
                    <ControlTemplate.Triggers>
                        <Trigger Property="IsMouseOver" Value="True">
                            <Setter Property="Foreground" Value="{StaticResource VzTextBrush}"/>
                        </Trigger>
                        <Trigger Property="IsChecked" Value="True">
                            <Setter TargetName="bd" Property="Background" Value="{StaticResource VzMagentaBrush}"/>
                            <Setter TargetName="bd" Property="BorderBrush" Value="{StaticResource VzMagentaBrush}"/>
                            <Setter Property="Foreground" Value="{StaticResource VzOnAccentBrush}"/>
                        </Trigger>
                        <Trigger Property="IsKeyboardFocused" Value="True">
                            <Setter TargetName="bd" Property="BorderBrush" Value="{StaticResource VzFocusBrush}"/>
                        </Trigger>
                    </ControlTemplate.Triggers>
                </ControlTemplate>
            </Setter.Value>
        </Setter>
    </Style>

    <Style TargetType="TextBox">
        <Setter Property="Foreground" Value="{StaticResource VzTextBrush}"/>
        <Setter Property="Background" Value="{StaticResource VzSurfaceHiBrush}"/>
        <Setter Property="BorderBrush" Value="{StaticResource VzControlBorderBrush}"/>
        <Setter Property="CaretBrush" Value="{StaticResource VzMagentaTextBrush}"/>
        <Setter Property="SelectionBrush" Value="{StaticResource VzMagentaBrush}"/>
        <Setter Property="BorderThickness" Value="1"/>
        <Setter Property="Padding" Value="10,9"/>
        <Setter Property="Template">
            <Setter.Value>
                <ControlTemplate TargetType="TextBox">
                    <Border x:Name="bd" Background="{TemplateBinding Background}" BorderBrush="{TemplateBinding BorderBrush}"
                            BorderThickness="{TemplateBinding BorderThickness}" CornerRadius="{StaticResource VzControlRadius}">
                        <ScrollViewer x:Name="PART_ContentHost" Margin="{TemplateBinding Padding}"/>
                    </Border>
                    <ControlTemplate.Triggers>
                        <Trigger Property="IsKeyboardFocused" Value="True">
                            <Setter TargetName="bd" Property="BorderBrush" Value="{StaticResource VzFocusBrush}"/>
                            <Setter TargetName="bd" Property="BorderThickness" Value="2"/>
                        </Trigger>
                        <Trigger Property="IsEnabled" Value="False">
                            <Setter Property="Foreground" Value="{StaticResource VzFaintBrush}"/>
                            <Setter TargetName="bd" Property="BorderBrush" Value="{StaticResource VzBorderBrush}"/>
                        </Trigger>
                    </ControlTemplate.Triggers>
                </ControlTemplate>
            </Setter.Value>
        </Setter>
    </Style>

    <Style TargetType="CheckBox">
        <Setter Property="Foreground" Value="{StaticResource VzTextBrush}"/>
        <Setter Property="Template">
            <Setter.Value>
                <ControlTemplate TargetType="CheckBox">
                    <StackPanel Orientation="Horizontal" Background="Transparent">
                        <Border x:Name="box" Width="18" Height="18" CornerRadius="5" BorderThickness="1"
                                BorderBrush="{StaticResource VzControlBorderBrush}" Background="{StaticResource VzSurfaceHiBrush}">
                            <Path x:Name="tick" Data="M3,9 L7,13 L15,4" Stroke="White" StrokeThickness="2" Visibility="Collapsed"/>
                        </Border>
                        <ContentPresenter Margin="8,0,0,0" VerticalAlignment="Center"/>
                    </StackPanel>
                    <ControlTemplate.Triggers>
                        <Trigger Property="IsChecked" Value="True">
                            <Setter TargetName="box" Property="Background" Value="{StaticResource VzMagentaBrush}"/>
                            <Setter TargetName="box" Property="BorderBrush" Value="{StaticResource VzMagentaBrush}"/>
                            <Setter TargetName="tick" Property="Visibility" Value="Visible"/>
                        </Trigger>
                    </ControlTemplate.Triggers>
                </ControlTemplate>
            </Setter.Value>
        </Setter>
    </Style>

    <Style TargetType="ProgressBar">
        <Setter Property="Height" Value="6"/>
        <Setter Property="Foreground" Value="{StaticResource VzBrandBrush}"/>
        <Setter Property="Background" Value="{StaticResource VzSurfaceHiBrush}"/>
        <Setter Property="BorderThickness" Value="0"/>
        <Setter Property="Template">
            <Setter.Value>
                <ControlTemplate TargetType="ProgressBar">
                    <Grid>
                        <Border x:Name="PART_Track" Background="{TemplateBinding Background}" CornerRadius="3"/>
                        <Border x:Name="PART_Indicator" Background="{TemplateBinding Foreground}" CornerRadius="3"
                                HorizontalAlignment="Left"/>
                    </Grid>
                </ControlTemplate>
            </Setter.Value>
        </Setter>
    </Style>

    <Style TargetType="ToolTip">
        <Setter Property="Foreground" Value="{StaticResource VzTextBrush}"/>
        <Setter Property="Background" Value="{StaticResource VzSurfaceBrush}"/>
        <Setter Property="BorderBrush" Value="{StaticResource VzBorderBrush}"/>
        <Setter Property="Padding" Value="8,4"/>
    </Style>

    <Style TargetType="ComboBox">
        <Setter Property="Foreground" Value="{StaticResource VzTextBrush}"/>
        <Setter Property="Background" Value="{StaticResource VzSurfaceHiBrush}"/>
        <Setter Property="BorderBrush" Value="{StaticResource VzControlBorderBrush}"/>
    </Style>
"""


# --------------------------------------------------------------------------------------------------- VS Code
def vscode_theme(t):
    c, a = C[t], rgba_hex
    dark = t == "dark"
    colors = {
        "editor.background": c["bg"], "editor.foreground": c["text"],
        "editor.lineHighlightBackground": c["surface"], "editor.selectionBackground": a(c["magenta"], 0.35 if dark else 0.2),
        "editor.inactiveSelectionBackground": a(c["magenta"], 0.18 if dark else 0.1),
        "editor.findMatchBackground": a(c["amber"], 0.35), "editor.findMatchHighlightBackground": a(c["amber"], 0.18),
        "editorCursor.foreground": c["magentaText"],
        "editorLineNumber.foreground": c["faint"], "editorLineNumber.activeForeground": c["text"],
        "editorIndentGuide.background1": c["border"], "editorIndentGuide.activeBackground1": c["controlBorder"],
        "editorWhitespace.foreground": c["border"], "editorBracketMatch.background": a(c["cyan"], 0.2),
        "editorBracketMatch.border": c["cyan"], "editorWidget.background": c["surface"],
        "editorWidget.border": c["border"], "editorSuggestWidget.background": c["surface"],
        "editorSuggestWidget.selectedBackground": c["surfaceTop"], "editorHoverWidget.background": c["surface"],
        "editorGroupHeader.tabsBackground": c["surface"], "editorError.foreground": c["negative"],
        "editorWarning.foreground": c["amber"], "editorInfo.foreground": c["cyan"],
        "editorGutter.addedBackground": c["positive"], "editorGutter.modifiedBackground": c["amber"],
        "editorGutter.deletedBackground": c["negative"],
        "activityBar.background": c["surface"], "activityBar.foreground": c["text"],
        "activityBar.inactiveForeground": c["faint"], "activityBarBadge.background": c["magenta"],
        "activityBarBadge.foreground": c["onAccent"], "activityBar.activeBorder": c["magentaBright"],
        "sideBar.background": c["surface"], "sideBar.foreground": c["muted"], "sideBar.border": c["border"],
        "sideBarSectionHeader.background": c["surface"], "sideBarTitle.foreground": c["muted"],
        "list.activeSelectionBackground": c["surfaceTop"], "list.activeSelectionForeground": c["text"],
        "list.inactiveSelectionBackground": c["surfaceHi"], "list.hoverBackground": c["surfaceHi"],
        "list.focusOutline": c["focus"], "list.highlightForeground": c["magentaText"],
        "tab.activeBackground": c["bg"], "tab.activeForeground": c["text"], "tab.inactiveBackground": c["surface"],
        "tab.inactiveForeground": c["muted"], "tab.activeBorderTop": c["magentaBright"], "tab.border": c["border"],
        "titleBar.activeBackground": c["surface"], "titleBar.activeForeground": c["text"],
        "titleBar.inactiveBackground": c["surface"], "titleBar.inactiveForeground": c["faint"],
        "statusBar.background": c["surface"], "statusBar.foreground": c["muted"], "statusBar.border": c["border"],
        "statusBar.debuggingBackground": c["magenta"], "statusBar.debuggingForeground": c["onAccent"],
        "statusBarItem.remoteBackground": c["magenta"], "statusBarItem.remoteForeground": c["onAccent"],
        "panel.background": c["bg"], "panel.border": c["border"], "panelTitle.activeBorder": c["magentaBright"],
        "panelTitle.activeForeground": c["text"], "panelTitle.inactiveForeground": c["muted"],
        "terminal.background": c["bg"], "terminal.foreground": c["text"], "terminalCursor.foreground": c["magentaText"],
        "terminal.ansiBlack": c["surfaceTop"] if dark else c["text"], "terminal.ansiRed": c["negative"],
        "terminal.ansiGreen": c["green"], "terminal.ansiYellow": c["amber"], "terminal.ansiBlue": "#58A6FF" if dark else "#0969DA",
        "terminal.ansiMagenta": c["magentaText"], "terminal.ansiCyan": c["cyan"], "terminal.ansiWhite": c["muted"],
        "terminal.ansiBrightBlack": c["faint"], "terminal.ansiBrightRed": "#FFA198" if dark else "#A40E26",
        "terminal.ansiBrightGreen": "#56D364" if dark else "#116329", "terminal.ansiBrightYellow": "#E3B341" if dark else "#7D4E00",
        "terminal.ansiBrightBlue": "#79C0FF" if dark else "#0550AE", "terminal.ansiBrightMagenta": "#F778BA" if dark else "#8F0E4F",
        "terminal.ansiBrightCyan": "#56D4DD" if dark else "#005F6A", "terminal.ansiBrightWhite": c["text"] if dark else c["muted"],
        "input.background": c["surfaceHi"], "input.border": c["controlBorder"], "input.foreground": c["text"],
        "input.placeholderForeground": c["faint"], "inputOption.activeBorder": c["magentaText"],
        "dropdown.background": c["surface"], "dropdown.border": c["border"],
        "button.background": c["magenta"], "button.foreground": c["onAccent"], "button.hoverBackground": c["magentaButton"],
        "button.secondaryBackground": c["surfaceTop"], "button.secondaryForeground": c["text"],
        "focusBorder": c["focus"], "textLink.foreground": c["magentaText"], "textLink.activeForeground": c["cyan"],
        "badge.background": c["magenta"], "badge.foreground": c["onAccent"],
        "progressBar.background": c["magentaBright"], "scrollbarSlider.background": a(c["controlBorder"], 0.35),
        "scrollbarSlider.hoverBackground": a(c["controlBorder"], 0.55), "scrollbarSlider.activeBackground": a(c["controlBorder"], 0.75),
        "menu.background": c["surface"], "menu.selectionBackground": c["surfaceTop"], "menu.border": c["border"],
        "quickInput.background": c["surface"], "quickInputList.focusBackground": c["surfaceTop"],
        "notifications.background": c["surface"], "notificationCenterHeader.background": c["surfaceHi"],
        "peekView.border": c["magentaBright"], "peekViewEditor.background": c["surfaceHi"], "peekViewResult.background": c["surface"],
        "peekViewTitle.background": c["surface"], "gitDecoration.modifiedResourceForeground": c["amber"],
        "gitDecoration.untrackedResourceForeground": c["green"], "gitDecoration.deletedResourceForeground": c["negative"],
        "gitDecoration.ignoredResourceForeground": c["faint"], "breadcrumb.foreground": c["muted"],
        "breadcrumb.focusForeground": c["text"], "widget.shadow": "#00000066" if dark else "#1F232826",
        "selection.background": a(c["magenta"], 0.4),
        "diffEditor.insertedTextBackground": a(c["green"], 0.15), "diffEditor.removedTextBackground": a(c["negative"], 0.15),
    }
    d = DATA[t]
    tok = lambda scope, color, style=None: {"scope": scope, "settings": {"foreground": color, **({"fontStyle": style} if style else {})}}
    tokens = [
        tok(["comment", "punctuation.definition.comment"], c["faint"], "italic"),
        tok(["keyword", "storage.type", "storage.modifier", "keyword.control", "keyword.operator.new"], c["magentaText"]),
        tok(["string", "string.quoted", "string.template"], c["cyan"]),
        tok(["constant.numeric", "constant.language", "constant.character", "support.constant"], c["amber"]),
        tok(["entity.name.function", "support.function", "meta.function-call"], "#D2A8FF" if dark else "#8250DF"),
        tok(["entity.name.type", "entity.name.class", "support.type", "support.class", "entity.other.inherited-class"], c["green"]),
        tok(["variable", "variable.other", "meta.definition.variable"], c["text"]),
        tok(["variable.parameter"], c["text"], "italic"),
        tok(["variable.language", "variable.language.this", "variable.language.self"], c["magentaText"], "italic"),
        tok(["entity.name.tag"], c["magentaText"]),
        tok(["entity.other.attribute-name"], c["cyan"], "italic"),
        tok(["punctuation", "meta.brace", "keyword.operator"], c["muted"]),
        tok(["entity.name.namespace", "entity.name.module"], c["amber"]),
        tok(["markup.heading"], c["magentaText"], "bold"),
        tok(["markup.bold"], c["text"], "bold"),
        tok(["markup.italic"], c["text"], "italic"),
        tok(["markup.inline.raw", "markup.fenced_code"], c["cyan"]),
        tok(["markup.underline.link"], c["magentaText"]),
        tok(["invalid"], c["negative"]),
        tok(["support.type.property-name", "meta.object-literal.key"], c["cyan"]),
    ]
    return {"$schema": "vscode://schemas/color-theme", "name": f"Vizcraft {t.capitalize()}", "type": t,
            "colors": colors, "tokenColors": tokens, "semanticHighlighting": True}


def vscode():
    for t in THEMES:
        write(f"vscode/themes/vizcraft-{t}-color-theme.json", json.dumps(vscode_theme(t), indent=2, ensure_ascii=False) + "\n")
    pkg = {"name": "vizcraft-theme", "displayName": "Vizcraft Theme",
           "description": "Night, glass and magenta, in dark and light: the Vizcraft theme.",
           "version": VERSION, "publisher": "vizcraftpl", "license": "Apache-2.0",
           "repository": {"type": "git", "url": "https://github.com/vizcraftpl/vizcraft-theme"},
           "engines": {"vscode": "^1.70.0"}, "categories": ["Themes"],
           "contributes": {"themes": [
               {"label": "Vizcraft Dark", "uiTheme": "vs-dark", "path": "./themes/vizcraft-dark-color-theme.json"},
               {"label": "Vizcraft Light", "uiTheme": "vs", "path": "./themes/vizcraft-light-color-theme.json"}]}}
    write("vscode/package.json", json.dumps(pkg, indent=2) + "\n")


# --------------------------------------------------------------------------------------------------- matplotlib
def matplotlib():
    for t in THEMES:
        cyc = ", ".join(f"'{x[1:]}'" for x in DATA[t][:4])
        s = lambda n: C[t][n][1:]
        write(f"matplotlib/vizcraft-{t}.mplstyle", f"""
# {HEADER}
# matplotlib:  plt.style.use("path/to/vizcraft-{t}.mplstyle")
# Series follow the fixed order magenta, cyan, amber, green; use {DATA[t][4]} for Other.
figure.facecolor: {s("bg")}
figure.edgecolor: {s("bg")}
savefig.facecolor: {s("bg")}
savefig.edgecolor: {s("bg")}
axes.facecolor: {s("surfaceHi")}
axes.edgecolor: {s("border")}
axes.labelcolor: {s("muted")}
axes.titlecolor: {s("text")}
axes.titleweight: semibold
axes.titlelocation: left
axes.grid: True
axes.grid.axis: y
axes.axisbelow: True
axes.spines.top: False
axes.spines.right: False
axes.prop_cycle: cycler('color', [{cyc}])
grid.color: {s("border")}
grid.linewidth: 0.8
xtick.color: {s("faint")}
ytick.color: {s("faint")}
xtick.labelcolor: {s("faint")}
ytick.labelcolor: {s("faint")}
text.color: {s("text")}
legend.facecolor: {s("surface")}
legend.edgecolor: {s("border")}
legend.labelcolor: {s("muted")}
legend.framealpha: 1
patch.edgecolor: {s("surfaceHi")}
lines.linewidth: 2
lines.markersize: 8
image.cmap: magma
font.family: sans-serif
font.sans-serif: Inter, Segoe UI, DejaVu Sans, Arial, sans-serif
""")


# --------------------------------------------------------------------------------------------------- Tk palette
def tk_palette():
    def d(t):
        return "{" + ", ".join(f'"{k}": "{v}"' for k, v in C[t].items()) + "}"
    write("tk/vizcraft_ttk/palette.py", f'''
"""{HEADER}. The palette for vizcraft_ttk's own widgets and your canvases."""
COLORS = {{
    "dark": {d("dark")},
    "light": {d("light")},
}}
DATA = {{"dark": {DATA["dark"]}, "light": {DATA["light"]}}}
SEQUENTIAL = {{"dark": {SEQ["dark"]}, "light": {SEQ["light"]}}}
''')


if __name__ == "__main__":
    css()
    scss()
    tailwind()
    powerbi()
    compose()
    flutter()
    qt_write()
    wpf()
    vscode()
    matplotlib()
    tk_palette()
    if CHECK:
        print("out of date: " + ", ".join(STALE) if STALE else "all generated files match tokens.json")
        sys.exit(1 if STALE else 0)

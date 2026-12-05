"""Builds vizcraft_ttk/tcl/: a Vizcraft-coloured copy of the Sun Valley ttk theme (sv_ttk), as vizcraft-dark and
vizcraft-light.

Sun Valley draws its widgets from a sprite sheet, so the colours live in pixels as well as in the .tcl files.
This recolours both: neutral greys get Vizcraft's cool blue-grey (dark greys strongly, light greys barely, so
text stays readable) and the blue accent becomes magenta. The installed sv_ttk package is not modified.
Re-run after upgrading sv_ttk:   pip install sv-ttk numpy pillow;  python tk/make_tk_theme.py   (made with sv_ttk 2.6.1).
"""
import colorsys
import re
import shutil
from pathlib import Path

import numpy as np
from PIL import Image

try:
    import sv_ttk
    SRC = Path(sv_ttk.__file__).parent
except ImportError:   # sv_ttk imports tkinter; its files are all we need
    import importlib.util
    SRC = Path(importlib.util.find_spec("sv_ttk").origin).parent

OUT = Path(__file__).resolve().parent / "vizcraft_ttk" / "tcl"
MAGENTA_HUE = 330 / 360     # between #E91E8C and #C2185B
# multiplier that turns a grey of lightness L into Vizcraft's blue-grey at that level (#0D1117 is 13:17:23)
TINT = {"dark": np.array([0.74, 0.96, 1.30]), "light": np.array([0.97, 0.99, 1.03])}
ACCENT = {"dark": "#C2185B", "light": "#AD1457"}   # Accent.TButton fills: white text on both passes 4.5:1
SELBG = {"dark": "#AD1457", "light": "#AD1457"}
VMAX = {"dark": 0.76, "light": 0.74}   # cap on the recoloured accent's brightness: white text stays 4.5:1+


def recolor_rgb(rgb: np.ndarray, mode: str) -> np.ndarray:
    """rgb: (..., 3) floats 0..255 -> recoloured."""
    rgb = rgb.astype(np.float64)
    mx, mn = rgb.max(-1), rgb.min(-1)
    sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0)
    out = rgb.copy()

    grey = sat < 0.18
    L = rgb.mean(-1)
    f = (1 - L / 255) ** 2                                   # how much tint: dark = lots, light = almost none
    tinted = np.clip(L[..., None] * TINT[mode], 0, 255)
    g_out = L[..., None] * (1 - f[..., None]) + tinted * f[..., None]
    out[grey] = g_out[grey]

    # blue accents (hue ~170-260 deg) -> magenta, same brightness
    flat = rgb.reshape(-1, 3) / 255
    r, g, b = flat.T
    mxf, mnf = flat.max(1), flat.min(1)
    d = np.maximum(mxf - mnf, 1e-6)
    h = np.where(mxf == r, ((g - b) / d) % 6, np.where(mxf == g, (b - r) / d + 2, (r - g) / d + 4)) / 6
    hsv = np.stack([h, (mxf - mnf) / np.maximum(mxf, 1e-6), mxf], 1).reshape(rgb.shape)
    blue = (~grey) & (hsv[..., 0] > 0.47) & (hsv[..., 0] < 0.72)
    if blue.any():
        s = np.maximum(hsv[..., 1], 0.82)
        v = np.minimum(hsv[..., 2], VMAX[mode])
        mag = np.array([colorsys.hsv_to_rgb(MAGENTA_HUE, si, vi) for si, vi in zip(s[blue], v[blue])]) * 255
        out[blue] = mag
    return np.clip(out, 0, 255)


def recolor_hex(h: str, mode: str) -> str:
    rgb = np.array([[int(h[i:i + 2], 16) for i in (1, 3, 5)]], dtype=float)
    r, g, b = recolor_rgb(rgb, mode)[0].round().astype(int)
    return f"#{r:02x}{g:02x}{b:02x}"


def recolor_text(s: str, mode: str) -> str:
    # lower-case only: sv_ttk writes its colours in lower case; the upper-case ones set in main() stay as they are
    return re.sub(r"#[0-9a-f]{6}\b", lambda m: recolor_hex(m.group(0), mode), s)


def round_corners(tcl: str) -> str:
    """Corner sizes from rounding.prepare() (::vz::rb buttons/fields, ::vz::rc cards; Sun Valley's own
    4/5 px if unset). The inner padding stays as it was, so widgets don't grow."""
    head = ("namespace eval ::vz {\n  if {![info exists rb]} {variable rb 4}\n"
            "  if {![info exists rc]} {variable rc 5}\n}\n")
    tcl = head + tcl
    tcl = tcl.replace("] -border 4 -sticky nsew", "] -border $::vz::rb -padding 4 -sticky nsew")
    tcl = tcl.replace("] -border 5 -sticky nsew", "] -border $::vz::rb -padding 5 -sticky nsew")
    tcl = tcl.replace("] -border 5\n", "] -border $::vz::rb -padding 5\n")          # Combobox.field
    tcl = tcl.replace("image $I(card) -border 10 -padding 4", "image $I(card) -border $::vz::rc -padding 4")
    tcl = tcl.replace("image $I(card) -border 5 -padding 4", "image $I(card) -border $::vz::rc -padding 4")
    tcl = tcl.replace("image $I(card) -border 5 -width 0 -height 0", "image $I(card) -border $::vz::rc -padding 3")
    # rounding.py's images are large (a wide middle keeps Tk's tiling fast); without a minimum size of 1 every
    # widget would be at least as big as its image
    for v in ("$::vz::rb", "$::vz::rc"):
        tcl = tcl.replace(f"-border {v} ", f"-border {v} -width 1 -height 1 ")
    return tcl


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(SRC, OUT, ignore=shutil.ignore_patterns("__pycache__", "*.py", "py.typed"))
    sv = (SRC / "sv.tcl").read_text(encoding="utf-8")
    sv = sv.replace("sun-valley-dark", "vizcraft-dark").replace("sun-valley-light", "vizcraft-light")
    (OUT / "sv.tcl").write_text(sv, encoding="utf-8")   # its colours are per-theme; left as Sun Valley wrote them

    for mode in ("dark", "light"):
        tcl = (SRC / "theme" / f"{mode}.tcl").read_text(encoding="utf-8")
        tcl = re.sub(r'-selbg   "#[0-9a-f]{6}"', f'-selbg   "{SELBG[mode]}"', tcl)
        tcl = re.sub(r'-accent  "#[0-9a-f]{6}"', f'-accent  "{ACCENT[mode]}"', tcl)
        # text on the (now magenta) accent buttons and selected items: white
        tcl = tcl.replace('Accent.TButton -padding {8 2 8 3} -anchor center -foreground "#000000"',
                          'Accent.TButton -padding {8 2 8 3} -anchor center -foreground "#FFFFFF"')
        tcl = tcl.replace('selected "#000000"', 'selected "#FFFFFF"')
        tcl = recolor_text(tcl, mode)                                   # (upper-case hexes above are kept)
        tcl = round_corners(tcl)                                        # see rounding.py
        tcl = tcl.replace(f"sun-valley-{mode}", f"vizcraft-{mode}")
        (OUT / "theme" / f"{mode}.tcl").write_text(tcl, encoding="utf-8")

        im = np.array(Image.open(SRC / "theme" / f"spritesheet_{mode}.png").convert("RGBA"))
        im[..., :3] = recolor_rgb(im[..., :3], mode).round().astype(np.uint8)
        Image.fromarray(im).save(OUT / "theme" / f"spritesheet_{mode}.png")
    print("wrote", OUT)


if __name__ == "__main__":
    main()

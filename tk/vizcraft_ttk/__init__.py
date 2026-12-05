"""Vizcraft theme for Tkinter / ttk, dark and light.

    import tkinter as tk, vizcraft_ttk
    root = tk.Tk()
    vizcraft_ttk.set_theme(root)            # or set_theme(root, "light"); call again to switch

Based on the Sun Valley ttk theme by rdbende (MIT, see NOTICE), recoloured and with rounder corners redrawn at the
display's scale. Needs Tk 8.6+, numpy and Pillow (for the rounded corners; without them the theme still works with
Sun Valley's small corners). Vizcraft styles (see styles.py): Primary.TButton, Secondary.TButton, Card.TFrame,
ActiveCard.TFrame, Pill.TRadiobutton, Segment.TFrame + Segment.TRadiobutton, Tag[.Cyan|.Green|.Amber].TLabel,
the gradient Horizontal.TProgressbar, text styles (Title, Display, Muted, Faint, Card.*), card(parent, active)
and underline(parent).
Sun Valley's own Accent.TButton, Switch.TCheckbutton and Toggle.TButton still work. Inter and Space Grotesk are
bundled in fonts/ and registered for the process. Colours: tokens.json; rebuild tcl/ with tk/make_tk_theme.py.
"""
from pathlib import Path
from tkinter import ttk

from . import styles
from .fonts import load_fonts
from .styles import card, underline

__all__ = ["set_theme", "enable_dpi_awareness", "load_fonts", "card", "underline", "COLORS", "DATA", "SEQUENTIAL",
           "BG", "BRAND"]

HERE = Path(__file__).resolve().parent
TCL = HERE / "tcl" / "sv.tcl"
THEMES = {"dark": "vizcraft-dark", "light": "vizcraft-light"}

# the ttk theme's window backgrounds (its sprites are drawn on them)
BG = {"dark": "#161b23", "light": "#fafafa"}
# the palette (tokens.json, via build.py), for your own canvases and tk widgets
from .palette import COLORS, DATA, SEQUENTIAL  # noqa: E402
BRAND = {m: (COLORS[m]["magentaBright"], COLORS[m]["cyan"]) for m in COLORS}   # gradient stops, left to right


def scale_of(root) -> float:
    """Display scale: 1.0 at 100 %, 2.0 at 200 % (with a DPI-aware process)."""
    return max(1.0, root.winfo_fpixels("1i") / 96)


def set_theme(root, mode: str = "dark", rounded: bool = True) -> None:
    """Loads (once) and switches to vizcraft-dark or vizcraft-light. rounded=False keeps Sun Valley's 4-5 px corners.
    Widgets drawn with images (underline()) keep the theme they were made in; rebuild them after switching."""
    style = ttk.Style(root)
    if not getattr(root, "_vizcraft_ttk_loaded", False):
        families = load_fonts(root)
        scale = scale_of(root)
        rounding = None
        if rounded:
            try:
                from . import rounding   # numpy + Pillow
                rounding.prepare(root, scale)
            except ImportError:
                rounding = None
        root.tk.call("source", str(TCL))
        if rounding is not None:
            for m in THEMES:
                try:
                    rounding.apply(root, scale, m)
                except Exception as e:   # the theme still works, with Sun Valley's small corners
                    print(f"[vizcraft_ttk] rounded corners not applied ({m}): {e}")
        for m, name in THEMES.items():   # the Vizcraft styles, defined in each theme
            style.theme_use(name)
            try:
                styles.apply(root, style, name, m, COLORS[m], scale, families, BG[m])
            except Exception as e:   # Sun Valley's styles still work
                print(f"[vizcraft_ttk] Vizcraft styles not applied ({m}): {e}")
        # Sun Valley answers <<ThemeChanged>> with tk_setPalette, which writes the palette's colours into every
        # widget's -foreground / -background - including ttk labels, where they beat any style. Undo that for
        # labels still holding a palette colour (colours you set yourself are left alone).
        root.bind_class(root.winfo_class(), "<<ThemeChanged>>", lambda e: _unpalette_labels(root), add="+")
        root._vizcraft_ttk_loaded = True
    style.theme_use(THEMES[mode])
    root._vizcraft_mode = mode
    root.configure(background=BG[mode])


def _unpalette_labels(root) -> None:
    palette = {c.lower() for m in ("dark", "light") for c in (
        root.tk.eval(f"set ttk::theme::sv_{m}::colors(-fg)"), root.tk.eval(f"set ttk::theme::sv_{m}::colors(-bg)"))}
    stack = [root]
    while stack:
        w = stack.pop()
        stack.extend(w.winfo_children())
        if w.winfo_class() == "TLabel":
            for opt in ("foreground", "background"):
                if str(w.cget(opt)).lower() in palette:
                    w.configure(**{opt: ""})


def enable_dpi_awareness() -> None:
    """Windows: call before tk.Tk() so the theme is drawn sharp at 125-200 % (otherwise Windows scales a blurry
    100 % window)."""
    try:
        import ctypes
        ctypes.windll.shcore.SetProcessDpiAwareness(2)
    except Exception:
        pass

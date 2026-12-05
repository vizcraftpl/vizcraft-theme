"""Vizcraft theme for Tkinter / ttk, dark and light.

    import tkinter as tk, vizcraft_ttk
    root = tk.Tk()
    vizcraft_ttk.set_theme(root)            # or set_theme(root, "light"); call again to switch

Based on the Sun Valley ttk theme by rdbende (MIT, see NOTICE), recoloured and with rounder corners redrawn at the
display's scale. Needs Tk 8.6+, numpy and Pillow (for the rounded corners; without them the theme still works with
Sun Valley's small corners). Extra styles: Accent.TButton (magenta), Card.TFrame, Switch.TCheckbutton,
Toggle.TButton. Generated colours: see tokens.json; rebuild the tcl/ folder with tk/make_tk_theme.py.
"""
from pathlib import Path
from tkinter import ttk

HERE = Path(__file__).resolve().parent
TCL = HERE / "tcl" / "sv.tcl"
THEMES = {"dark": "vizcraft-dark", "light": "vizcraft-light"}

# the ttk theme's window backgrounds (its sprites are drawn on them)
BG = {"dark": "#161b23", "light": "#fafafa"}
# the palette (tokens.json), for your own canvases and tk widgets
COLORS = {
    "dark": {"bg": "#0D1117", "surface": "#161B22", "surfaceHi": "#1C2128", "surfaceTop": "#262C36", "border": "#30363D", "text": "#E6EDF3", "muted": "#8B949E", "faint": "#828B95", "magenta": "#AD1457", "magentaText": "#F0479F", "magentaBright": "#E91E8C", "cyan": "#00BCD4", "green": "#3FB950", "amber": "#D29922", "focus": "#00BCD4", "positive": "#3FB950", "negative": "#FF7B72"},
    "light": {"bg": "#F6F8FA", "surface": "#FFFFFF", "surfaceHi": "#F6F8FA", "surfaceTop": "#EAEEF2", "border": "#D0D7DE", "text": "#1F2328", "muted": "#59636E", "faint": "#656D76", "magenta": "#AD1457", "magentaText": "#AD1457", "magentaBright": "#C2185B", "cyan": "#007A87", "green": "#1A7F37", "amber": "#9A6700", "focus": "#007A87", "positive": "#1A7F37", "negative": "#CF222E"},
}
BRAND = {m: (COLORS[m]["magentaBright"], COLORS[m]["cyan"]) for m in COLORS}   # gradient stops, left to right


def scale_of(root) -> float:
    """Display scale: 1.0 at 100 %, 2.0 at 200 % (with a DPI-aware process)."""
    return max(1.0, root.winfo_fpixels("1i") / 96)


def set_theme(root, mode: str = "dark", rounded: bool = True) -> None:
    """Loads (once) and switches to vizcraft-dark or vizcraft-light. rounded=False keeps Sun Valley's 4-5 px corners."""
    style = ttk.Style(root)
    if not getattr(root, "_vizcraft_ttk_loaded", False):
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
        root._vizcraft_ttk_loaded = True
    style.theme_use(THEMES[mode])
    root.configure(background=BG[mode])


def enable_dpi_awareness() -> None:
    """Windows: call before tk.Tk() so the theme is drawn sharp at 125-200 % (otherwise Windows scales a blurry
    100 % window)."""
    try:
        import ctypes
        ctypes.windll.shcore.SetProcessDpiAwareness(2)
    except Exception:
        pass

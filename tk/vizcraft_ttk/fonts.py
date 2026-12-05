"""Registers the bundled Inter and Space Grotesk files for this process only (nothing is installed).

Call before creating widgets: vizcraft_ttk.set_theme() does it for you. Returns the families Tk can see afterwards.
Windows: AddFontResourceEx (private). Linux and other X11: fontconfig's application fonts. macOS: Core Text, process
scope. If registration fails the theme falls back to Segoe UI / the system font.
"""
import ctypes
import ctypes.util
import sys
from pathlib import Path
from tkinter import font as tkfont

DIR = Path(__file__).resolve().parent / "fonts"
FILES = sorted(DIR.glob("*.ttf"))


def _windows(paths):
    add = ctypes.windll.gdi32.AddFontResourceExW
    FR_PRIVATE = 0x10
    return sum(bool(add(str(p), FR_PRIVATE, 0)) for p in paths)


def _fontconfig(paths):
    fc = ctypes.CDLL(ctypes.util.find_library("fontconfig") or "libfontconfig.so.1")
    fc.FcConfigGetCurrent.restype = ctypes.c_void_p
    fc.FcConfigAppFontAddFile.argtypes = [ctypes.c_void_p, ctypes.c_char_p]
    cfg = fc.FcConfigGetCurrent()
    return sum(bool(fc.FcConfigAppFontAddFile(cfg, str(p).encode())) for p in paths)


def _macos(paths):
    cf = ctypes.CDLL(ctypes.util.find_library("CoreFoundation"))
    ct = ctypes.CDLL(ctypes.util.find_library("CoreText"))
    cf.CFURLCreateFromFileSystemRepresentation.restype = ctypes.c_void_p
    cf.CFURLCreateFromFileSystemRepresentation.argtypes = [ctypes.c_void_p, ctypes.c_char_p, ctypes.c_long, ctypes.c_bool]
    ct.CTFontManagerRegisterFontsForURL.argtypes = [ctypes.c_void_p, ctypes.c_uint32, ctypes.c_void_p]
    n = 0
    for p in paths:
        b = str(p).encode()
        url = cf.CFURLCreateFromFileSystemRepresentation(None, b, len(b), False)
        n += bool(ct.CTFontManagerRegisterFontsForURL(url, 1, None))   # kCTFontManagerScopeProcess
    return n


def load_fonts(root=None) -> set:
    """Registers the bundled fonts once per process; returns the font families Tk can use."""
    global _done
    if not globals().get("_done"):
        try:
            if sys.platform == "win32":
                _windows(FILES)
            elif sys.platform == "darwin":
                _macos(FILES)
            else:
                _fontconfig(FILES)
        except Exception as e:   # the theme still works with system fonts
            print(f"[vizcraft_ttk] bundled fonts not registered: {e}")
        _done = True
    return set(tkfont.families(root)) if root is not None else set()

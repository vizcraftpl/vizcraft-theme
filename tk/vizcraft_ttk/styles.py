"""Vizcraft's own widget styles on top of the recoloured Sun Valley base: drawn with Pillow from the palette, at the
display's scale, so they stay sharp at 100-200 %.

Styles (dark and light):
  Primary.TButton      magenta gradient, soft glow           Secondary.TButton   magenta outline, no fill
  Card.TFrame          nested card (surfaceHi, 12 px)        ActiveCard.TFrame   gradient outline + glow
                       (make them with card(parent, active=False): it sets the inner padding)
  Pill.TRadiobutton    a tab or filter pill; selected = gradient outline
  Segment.TFrame + Segment.TRadiobutton   EN / PL style switch; selected = magenta
  Tag.TLabel, Tag.Cyan.TLabel, Tag.Green.TLabel, Tag.Amber.TLabel   (Card.Tag.* on cards)
  Horizontal.TProgressbar   brand gradient on a pill track
  Title.TLabel  Display.TLabel  Muted.TLabel  Faint.TLabel  and on cards: Card.TLabel, Card.Muted.TLabel,
  Card.Faint.TLabel, Card.Kpi.TLabel, Card.Positive.TLabel, Card.Negative.TLabel
Plus card(parent, active) and underline(parent) - the 48 px gradient bar under a section title.
Needs numpy and Pillow; without them these styles fall back to flat colours.
"""
import base64
import io

FONT_FALLBACK = {"display": "Segoe UI", "sans": "Segoe UI", "semi": "Segoe UI"}
SS = 4   # supersampling


# ------------------------------------------------------------------------------------------- drawing (Pillow + numpy)
def _hex(h, a=1.0):
    return (int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16), round(a * 255))


def _mix(h, other, t):
    a, b = _hex(h), _hex(other)
    return "#%02X%02X%02X" % tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))


def _gradient(w, h, stops, angle):
    """RGBA array (h, w, 4): colour stops spread evenly along `angle` degrees (0 = left to right)."""
    import numpy as np
    rad = np.deg2rad(angle)
    ys, xs = np.mgrid[0:h, 0:w].astype(np.float32)
    t = xs * np.cos(rad) + ys * np.sin(rad)
    t = (t - t.min()) / max(float(t.max() - t.min()), 1e-6)
    cols = np.array([_hex(c) for c in stops], np.float32)
    pos = np.linspace(0, 1, len(stops))
    out = np.empty((h, w, 4), np.float32)
    for ch in range(4):
        out[..., ch] = np.interp(t, pos, cols[:, ch])
    return out


def _mask(size, box, r):
    from PIL import Image, ImageDraw
    m = Image.new("L", size, 0)
    ImageDraw.Draw(m).rounded_rectangle(box, radius=max(r, 0), fill=255)
    return m


def _paint(canvas, mask, colour=None, grad=None, angle=0, alpha=1.0):
    """Paints colour (hex) or grad (list of hexes) through mask onto canvas (all at SS scale)."""
    import numpy as np
    from PIL import Image
    w, h = canvas.size
    if grad:
        layer = Image.fromarray(_gradient(w, h, grad, angle).round().clip(0, 255).astype(np.uint8), "RGBA")
    else:
        layer = Image.new("RGBA", (w, h), _hex(colour))
    a = np.array(mask, np.float32) * alpha
    la = np.array(layer.getchannel("A"), np.float32) * a / 255
    layer.putalpha(Image.fromarray(la.round().clip(0, 255).astype(np.uint8), "L"))
    canvas.alpha_composite(layer)


def box(w, h, r, *, fill=None, fill_grad=None, fill_angle=135, fill_alpha=1.0, border=None, border_grad=None,
        border_angle=135, border_alpha=1.0, bw=1.0, margin=0, glow=None, ring=None, opacity=1.0):
    """A w x h rounded box (px) inside `margin` px of free space, with optional glow (hex, alpha, blur px) and
    focus ring (hex, width px, offset px). Returns a Pillow RGBA image of (w + 2 margin) x (h + 2 margin)."""
    from PIL import Image, ImageFilter
    W, H, M = (w + 2 * margin) * SS, (h + 2 * margin) * SS, margin * SS
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    outer = (M, M, M + w * SS - 1, M + h * SS - 1)
    if glow:
        colour, a, blur = glow
        g = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        _paint(g, _mask((W, H), outer, r * SS), colour, alpha=a)
        img.alpha_composite(g.filter(ImageFilter.GaussianBlur(blur * SS / 2)))
    if ring:
        colour, rw, off = ring
        o = off * SS
        ring_box = (outer[0] - o - rw * SS, outer[1] - o - rw * SS, outer[2] + o + rw * SS, outer[3] + o + rw * SS)
        inner_box = (outer[0] - o, outer[1] - o, outer[2] + o, outer[3] + o)
        m = _mask((W, H), ring_box, (r + off + rw) * SS)
        hole = _mask((W, H), inner_box, (r + off) * SS)
        from PIL import ImageChops
        _paint(img, ImageChops.subtract(m, hole), colour)
    inset = bw * SS if (border or border_grad) else 0
    inner = (outer[0] + inset, outer[1] + inset, outer[2] - inset, outer[3] - inset)
    if fill or fill_grad:
        _paint(img, _mask((W, H), inner if inset else outer, (r * SS - inset)), fill, fill_grad, fill_angle, fill_alpha)
    if border or border_grad:
        from PIL import ImageChops
        m = ImageChops.subtract(_mask((W, H), outer, r * SS), _mask((W, H), inner, r * SS - inset))
        _paint(img, m, border, border_grad, border_angle, border_alpha)
    img = img.resize((w + 2 * margin, h + 2 * margin), Image.LANCZOS)
    if opacity < 1:
        img.putalpha(img.getchannel("A").point(lambda v: round(v * opacity)))
    return img


def _photo(root, name, pil):
    buf = io.BytesIO()
    pil.save(buf, "PNG")
    root.tk.call("image", "create", "photo", name, "-format", "png", "-data", base64.b64encode(buf.getvalue()).decode())
    return name


# ------------------------------------------------------------------------------------------- the styles
def fonts(root, families):
    """Named fonts used by the styles; also sets Tk's default fonts to Inter when it's available."""
    from tkinter import font as tkfont
    have = lambda f: f in families
    sans = "Inter" if have("Inter") else FONT_FALLBACK["sans"]
    semi = "Inter SemiBold" if have("Inter SemiBold") else sans
    display = "Space Grotesk" if have("Space Grotesk") else FONT_FALLBACK["display"]
    spec = {
        "VzBody": (sans, 10, "normal"), "VzLabel": (semi, 10, "bold" if semi == sans else "normal"),
        "VzCaption": (sans, 9, "normal"), "VzTitle": (display, 15, "bold"), "VzDisplay": (display, 20, "bold"),
        "VzKpi": (display, 22, "bold"),
    }
    out = root.__dict__.get("_vizcraft_fonts")
    if out is None:   # create once and keep the objects: Tk deletes a named font when its creator is collected
        out = {name: tkfont.Font(root, name=name, family=fam, size=size, weight=weight, exists=False)
               for name, (fam, size, weight) in spec.items()}
        root.__dict__["_vizcraft_fonts"] = out
    if have("Inter"):
        for n in ("TkDefaultFont", "TkTextFont", "TkMenuFont", "TkHeadingFont", "TkCaptionFont"):
            try:
                tkfont.nametofont(n, root).configure(family="Inter")
            except Exception:
                pass
    return out


def apply(root, style, theme, mode, C, scale, families, bg=None):
    """Defines the Vizcraft styles in `theme` (call with it in use)."""
    px = lambda v: max(1, round(v * scale))
    f = fonts(root, families)
    bg = bg or style.lookup(".", "background") or C["bg"]   # the ttk window background (BG in __init__)
    on_card = C["surfaceHi"]
    dark = mode == "dark"
    n = lambda key: f"vz_{mode}_{key}"
    keep = root.__dict__.setdefault("_vizcraft_images", [])

    def img(key, pil):
        keep.append(_photo(root, n(key), pil))
        return n(key)

    # text styles
    for name, colour, font_, back in (
        ("Title.TLabel", C["magentaText"], f["VzTitle"], bg), ("Display.TLabel", C["text"], f["VzDisplay"], bg),
        ("Muted.TLabel", C["muted"], f["VzBody"], bg), ("Faint.TLabel", C["faint"], f["VzCaption"], bg),
        ("Card.TLabel", C["text"], f["VzLabel"], on_card), ("Card.Muted.TLabel", C["muted"], f["VzCaption"], on_card),
        ("Card.Faint.TLabel", C["faint"], f["VzCaption"], on_card), ("Card.Kpi.TLabel", C["text"], f["VzKpi"], on_card),
        ("Card.Positive.TLabel", C["positive"], f["VzCaption"], on_card),
        ("Card.Negative.TLabel", C["negative"], f["VzCaption"], on_card),
    ):
        style.configure(name, foreground=colour, font=font_, background=back)

    try:
        import numpy  # noqa: F401
        import PIL  # noqa: F401
    except ImportError:   # flat fallbacks
        style.configure("Primary.TButton", foreground=C["onAccent"], background=C["magenta"], font=f["VzLabel"])
        style.configure("Secondary.TButton", foreground=C["magentaText"], font=f["VzLabel"])
        style.configure("Card.TFrame", background=on_card)
        style.configure("ActiveCard.TFrame", background=on_card)
        return

    # ------------------------------------------------------------------ buttons: rounded rectangles, actions
    BW, BH, R, M = px(220), px(40), px(10), px(8)
    glow_c = C["magentaBright"] if dark else C["magenta"]
    grad = [C["magentaButton"], C["magenta"], C["magentaDeep"]]
    lighter = [_mix(c, "#FFFFFF", 0.1) for c in grad]
    darker = [_mix(c, "#000000", 0.12) for c in grad]
    ring = (C["focus"], px(2), px(2))
    pr = {
        "rest": box(BW, BH, R, fill_grad=grad, margin=M, glow=(glow_c, 0.45, px(10))),
        "hover": box(BW, BH, R, fill_grad=lighter, margin=M, glow=(glow_c, 0.6, px(12))),
        "pressed": box(BW, BH, R, fill_grad=darker, margin=M, glow=(glow_c, 0.35, px(8))),
        "focus": box(BW, BH, R, fill_grad=grad, margin=M, glow=(glow_c, 0.45, px(10)), ring=ring),
        "disabled": box(BW, BH, R, fill_grad=grad, margin=M, opacity=0.4),
    }
    pi = {k: img(f"primary_{k}", v) for k, v in pr.items()}
    style.element_create("Vz.Primary.border", "image", pi["rest"], ("disabled", pi["disabled"]),
                         ("pressed", pi["pressed"]), ("focus", pi["focus"]), ("active", pi["hover"]),
                         border=M + R, sticky="nsew", width=1, height=1, padding=0)
    sc = C["magentaText"]
    se = {
        "rest": box(BW, BH, R, border=sc, bw=1.5 * scale, margin=M),
        "hover": box(BW, BH, R, border=sc, bw=1.5 * scale, fill=C["magenta"], fill_alpha=0.14, margin=M),
        "pressed": box(BW, BH, R, border=sc, bw=1.5 * scale, fill=C["magenta"], fill_alpha=0.24, margin=M),
        "focus": box(BW, BH, R, border=sc, bw=1.5 * scale, margin=M, ring=ring),
        "disabled": box(BW, BH, R, border=C["border"], bw=1.5 * scale, margin=M),
    }
    si = {k: img(f"secondary_{k}", v) for k, v in se.items()}
    style.element_create("Vz.Secondary.border", "image", si["rest"], ("disabled", si["disabled"]),
                         ("pressed", si["pressed"]), ("focus", si["focus"]), ("active", si["hover"]),
                         border=M + R, sticky="nsew", width=1, height=1, padding=0)
    for kind, fg in (("Primary", C["onAccent"]), ("Secondary", C["magentaText"])):
        style.layout(f"{kind}.TButton", [(f"Vz.{kind}.border", {"sticky": "nsew", "children": [
            ("Button.padding", {"sticky": "nsew", "children": [("Button.label", {"sticky": "nsew"})]})]})])
        style.configure(f"{kind}.TButton", foreground=fg, background=bg, font=f["VzLabel"], anchor="center",
                        padding=(M + px(18), M + px(10)))
        style.map(f"{kind}.TButton", foreground=[("disabled", fg if kind == "Primary" else C["faint"])],
                  background=[("active", bg), ("pressed", bg)])

    # ------------------------------------------------------------------ cards
    CW, CH, CR, CM = px(560), px(360), px(12), px(10)
    # the same outer margin as the active card (its glow), so cards side by side line up
    card = img("card", box(CW, CH, CR, fill=on_card, border=C["border"], bw=max(1, scale), margin=CM))
    style.element_create("Vz.Card.border", "image", card, border=CM + CR + px(2), sticky="nsew", width=1, height=1,
                         padding=0)
    style.layout("Card.TFrame", [("Vz.Card.border", {"sticky": "nsew", "children": [
        ("Frame.padding", {"sticky": "nsew"})]})])
    style.configure("Card.TFrame", background=bg)
    hl = [C["magentaBright"], C["cyan"], C["amber"]]
    active = img("card_active", box(CW, CH, CR, fill=on_card, border_grad=hl, border_angle=20, bw=1.5 * scale,
                                    margin=CM, glow=(glow_c, 0.35 if dark else 0.22, px(14))))
    style.element_create("Vz.ActiveCard.border", "image", active, border=CM + CR + px(2), sticky="nsew", width=1,
                         height=1, padding=0)
    style.layout("ActiveCard.TFrame", [("Vz.ActiveCard.border", {"sticky": "nsew", "children": [
        ("Frame.padding", {"sticky": "nsew"})]})])
    style.configure("ActiveCard.TFrame", background=bg)

    # ------------------------------------------------------------------ pills: tabs and filters
    PW, PH, PM = px(220), px(34), px(6)
    PR = PH // 2
    pill = {
        "rest": box(PW, PH, PR, border=C["border"], bw=max(1, scale), margin=PM),
        "hover": box(PW, PH, PR, border=C["controlBorder"], bw=max(1, scale), margin=PM),
        "selected": box(PW, PH, PR, fill=C["surface"], border_grad=hl, border_angle=10, bw=1.5 * scale, margin=PM,
                        glow=(glow_c, 0.3 if dark else 0.18, px(8))),
        "focus": box(PW, PH, PR, border=C["border"], bw=max(1, scale), margin=PM, ring=(C["focus"], px(2), px(1))),
    }
    pli = {k: img(f"pill_{k}", v) for k, v in pill.items()}
    style.element_create("Vz.Pill.border", "image", pli["rest"], ("selected", pli["selected"]),
                         ("focus", pli["focus"]), ("active", pli["hover"]), border=PM + PR, sticky="nsew", width=1, height=1, padding=0)
    style.layout("Pill.TRadiobutton", [("Vz.Pill.border", {"sticky": "nsew", "children": [
        ("Radiobutton.padding", {"sticky": "nsew", "children": [("Radiobutton.label", {"sticky": "nsew"})]})]})])
    style.configure("Pill.TRadiobutton", foreground=C["muted"], background=bg, font=f["VzBody"], anchor="center",
                    padding=(PM + px(14), PM + px(5)))
    style.map("Pill.TRadiobutton", foreground=[("selected", C["text"]), ("active", C["text"])],
              font=[("selected", f["VzLabel"])], background=[("active", bg)])

    # ------------------------------------------------------------------ segmented switch
    SH = px(30)
    track = img("segment_track", box(px(200), SH + px(6), (SH + px(6)) // 2, fill=on_card, border=C["border"],
                                      bw=max(1, scale)))
    style.element_create("Vz.Segment.track", "image", track, border=(SH + px(6)) // 2, sticky="nsew", width=1,
                         height=1, padding=px(3))
    style.layout("Segment.TFrame", [("Vz.Segment.track", {"sticky": "nsew", "children": [
        ("Frame.padding", {"sticky": "nsew"})]})])
    style.configure("Segment.TFrame", background=bg)
    seg_on = img("segment_on", box(px(120), SH, SH // 2, fill=C["magenta"]))
    seg_off = img("segment_off", box(px(120), SH, SH // 2, fill=on_card))
    seg_focus = img("segment_focus", box(px(120), SH, SH // 2, fill=on_card, border=C["focus"], bw=px(2)))
    style.element_create("Vz.Segment.button", "image", seg_off, ("selected", seg_on), ("focus", seg_focus),
                         border=SH // 2, sticky="nsew", width=1, height=1, padding=0)
    style.layout("Segment.TRadiobutton", [("Vz.Segment.button", {"sticky": "nsew", "children": [
        ("Radiobutton.padding", {"sticky": "nsew", "children": [("Radiobutton.label", {"sticky": "nsew"})]})]})])
    style.configure("Segment.TRadiobutton", foreground=C["muted"], background=on_card, font=f["VzLabel"],
                    anchor="center", padding=(px(14), px(6)))
    style.map("Segment.TRadiobutton", foreground=[("selected", C["onAccent"]), ("active", C["text"])],
              background=[("active", on_card)])

    # ------------------------------------------------------------------ tags: magenta, cyan, green, amber
    TH = px(22)
    for accent, suffix in (("magenta", ""), ("cyan", "Cyan."), ("green", "Green."), ("amber", "Amber.")):
        col = C[accent]
        text = C["magentaText"] if accent == "magenta" else col
        tag = img(f"tag_{accent}", box(px(160), TH, TH // 2, fill=col, fill_alpha=0.15 if dark else 0.08,
                                         border=col, border_alpha=0.3, bw=max(1, scale)))
        el = f"Vz.Tag.{accent}"
        style.element_create(el, "image", tag, border=TH // 2, sticky="nsew", width=1, height=1, padding=0)
        for prefix, back in (("", bg), ("Card.", on_card)):
            name = f"{prefix}Tag.{suffix}TLabel"
            style.layout(name, [(el, {"sticky": "nsew", "children": [
                ("Label.padding", {"sticky": "nsew", "children": [("Label.label", {"sticky": "nsew"})]})]})])
            style.configure(name, foreground=text, background=back, font=f["VzCaption"], padding=(px(10), px(3)),
                            anchor="center")

    # ------------------------------------------------------------------ progress bar: brand gradient
    GH, GW = px(8), px(640)
    trough = img("progress_trough", box(GW, GH, GH // 2, fill=on_card, border=C["border"], bw=max(1, scale)))
    pbar = img("progress_bar", box(GW, GH, GH // 2, fill_grad=[C["magentaBright"], C["cyan"]], fill_angle=0))
    style.element_create("Vz.Progressbar.trough", "image", trough, border=GH // 2, sticky="ew", width=1, height=GH,
                         padding=0)
    style.element_create("Vz.Progressbar.pbar", "image", pbar, border=GH // 2, sticky="ns", width=1, height=GH,
                         padding=0)
    style.layout("Horizontal.TProgressbar", [("Vz.Progressbar.trough", {"sticky": "nsew", "children": [
        ("Vz.Progressbar.pbar", {"side": "left", "sticky": "ns"})]})])
    style.configure("Horizontal.TProgressbar", background=bg, thickness=GH)

    root.__dict__.setdefault("_vizcraft_card_padding", {})[mode] = (CM + px(16), CM + px(16))

    # ------------------------------------------------------------------ the section underline image
    root.__dict__.setdefault("_vizcraft_underline", {})[mode] = (
        img("underline", box(px(48), px(3), px(1.5), fill_grad=[C["magentaBright"], C["cyan"]], fill_angle=0)),
        img("underline_card", box(px(48), px(3), px(1.5), fill_grad=[C["magentaBright"], C["cyan"]], fill_angle=0)))


def card(parent, active=False, mode=None, **kw):
    """A Card.TFrame (or ActiveCard.TFrame) with the right inner padding: ttk frames take it only from the widget."""
    from tkinter import ttk
    root = parent.winfo_toplevel()
    mode = mode or getattr(root, "_vizcraft_mode", "dark")
    pad = root.__dict__.get("_vizcraft_card_padding", {}).get(mode, (26, 26))
    kw.setdefault("padding", pad[1] if active else pad[0])
    return ttk.Frame(parent, style="ActiveCard.TFrame" if active else "Card.TFrame", **kw)


def underline(parent, mode=None, on_card=False):
    """The 48 px gradient bar that sits under a section title (a ttk.Label with an image)."""
    from tkinter import ttk
    root = parent.winfo_toplevel()
    mode = mode or getattr(root, "_vizcraft_mode", "dark")
    imgs = root.__dict__.get("_vizcraft_underline", {}).get(mode)
    lbl = ttk.Label(parent, style="Card.TLabel" if on_card else "Muted.TLabel")
    if imgs:
        lbl.configure(image=imgs[1 if on_card else 0], padding=0)
    return lbl

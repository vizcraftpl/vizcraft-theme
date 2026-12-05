"""The Vizcraft ttk theme.   Run:  python tk/demo.py [light]   (needs numpy + Pillow for the Vizcraft styles)"""
import sys
import tkinter as tk
from pathlib import Path
from tkinter import ttk

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vizcraft_ttk  # noqa: E402

MODE = "light" if "light" in sys.argv[1:] else "dark"
vizcraft_ttk.enable_dpi_awareness()
root = tk.Tk()
root.title(f"Vizcraft ttk theme ({MODE})")
vizcraft_ttk.set_theme(root, MODE)
C = vizcraft_ttk.COLORS[MODE]

f = ttk.Frame(root, padding=20)
f.pack(fill="both", expand=True)
f.columnconfigure(0, weight=1)

# header: wordmark + language switch
head = ttk.Frame(f)
head.grid(row=0, column=0, sticky="ew")
ttk.Label(head, text="vizcraft", style="Display.TLabel").pack(side="left")
ttk.Label(head, text=".pl", style="Display.TLabel", foreground=C["cyan"]).pack(side="left")
lang = tk.StringVar(value="EN")
seg = ttk.Frame(head, style="Segment.TFrame")
seg.pack(side="right")
for code in ("EN", "PL"):
    ttk.Radiobutton(seg, text=code, value=code, variable=lang, style="Segment.TRadiobutton").pack(side="left")

# tabs as pills
tab = tk.StringVar(value="Power BI")
tabs = ttk.Frame(f)
tabs.grid(row=1, column=0, sticky="w", pady=(16, 8))
for name in ("Power BI", "Python", "SQL"):
    ttk.Radiobutton(tabs, text=name, value=name, variable=tab, style="Pill.TRadiobutton").pack(side="left", padx=(0, 4))

# section title + gradient underline
ttk.Label(f, text="PROJECTS", style="Title.TLabel").grid(row=2, column=0, sticky="w", pady=(8, 4))
vizcraft_ttk.underline(f).grid(row=3, column=0, sticky="w", pady=(0, 12))

# KPI cards: the active one has the gradient outline
cards = ttk.Frame(f)
cards.grid(row=4, column=0, sticky="ew")
cards.columnconfigure((0, 1), weight=1, uniform="c")
for col, (active, label, value, delta, dstyle) in enumerate((
        (True, "Dashboards", "[NN]", "▲ [x]% vs last year", "Card.Positive.TLabel"),
        (False, "Load time", "[NN]", "▼ [x]% · slower", "Card.Negative.TLabel"))):
    card = vizcraft_ttk.card(cards, active=active)
    card.grid(row=0, column=col, sticky="nsew", padx=(0, 8) if col == 0 else (8, 0))
    ttk.Label(card, text=label, style="Card.Muted.TLabel").pack(anchor="w")
    ttk.Label(card, text=value, style="Card.Kpi.TLabel").pack(anchor="w")
    ttk.Label(card, text=delta, style=dstyle).pack(anchor="w")

# tags, a field and the progress bar
tags = ttk.Frame(f)
tags.grid(row=5, column=0, sticky="w", pady=(14, 10))
for text, style in (("DAX", "Tag.TLabel"), ("Power Query", "Tag.Cyan.TLabel"), ("SQL", "Tag.Green.TLabel"),
                    ("Python", "Tag.Amber.TLabel")):
    ttk.Label(tags, text=text, style=style).pack(side="left", padx=(0, 6))
ttk.Label(f, text="Email", style="Muted.TLabel").grid(row=6, column=0, sticky="w")
email = ttk.Entry(f)
email.insert(0, "name@company.com")
email.grid(row=7, column=0, sticky="ew", pady=(4, 12))
ttk.Progressbar(f, value=65).grid(row=8, column=0, sticky="ew")

# actions
act = ttk.Frame(f)
act.grid(row=9, column=0, sticky="ew", pady=(14, 0))
ttk.Button(act, text="Open portfolio", style="Secondary.TButton").pack(side="left")
ttk.Button(act, text="Cancel", style="Secondary.TButton", state="disabled").pack(side="left", padx=6)
ttk.Button(act, text="Download CV", style="Primary.TButton").pack(side="right")

if "--shot" in sys.argv:   # save a screenshot and quit
    def shot():
        from PIL import ImageGrab
        root.update()
        x, y, w, h = root.winfo_rootx(), root.winfo_rooty(), root.winfo_width(), root.winfo_height()
        ImageGrab.grab((x, y, x + w, y + h), all_screens=True).save(sys.argv[sys.argv.index("--shot") + 1])
        root.destroy()
    root.after(1500, shot)
root.mainloop()

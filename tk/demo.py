"""The Vizcraft ttk theme's widgets.   Run:  python tk/demo.py [light]   (needs numpy + Pillow for rounded corners)"""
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

f = ttk.Frame(root, padding=16)
f.pack(fill="both", expand=True)
head = ttk.Frame(f)
head.grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 10))
ttk.Label(head, text="vizcraft", foreground=C["text"], font=("Space Grotesk", 20, "bold")).pack(side="left")
ttk.Label(head, text=".pl", foreground=C["cyan"], font=("Space Grotesk", 20, "bold")).pack(side="left")

card = ttk.LabelFrame(f, text=" Report ", padding=(12, 8))
card.grid(row=1, column=0, sticky="nsew", padx=(0, 12))
ttk.Label(card, text="Name").grid(row=0, column=0, sticky="w", pady=4)
ttk.Entry(card, width=24).grid(row=0, column=1, sticky="ew", pady=4)
ttk.Label(card, text="Period").grid(row=1, column=0, sticky="w", pady=4)
cb = ttk.Combobox(card, values=("Month", "Quarter", "Year"), state="readonly", width=10)
cb.set("Quarter")
cb.grid(row=1, column=1, sticky="w", pady=4)
ttk.Label(card, text="Sample").grid(row=2, column=0, sticky="w", pady=4)
ttk.Scale(card, from_=0, to=1, value=0.6).grid(row=2, column=1, sticky="ew", pady=4)
kind = tk.StringVar(value="a")
for i, (v, t) in enumerate((("a", "Dashboard"), ("b", "Paginated report"))):
    ttk.Radiobutton(card, text=t, value=v, variable=kind).grid(row=3 + i, column=0, columnspan=2, sticky="w")
pdf, auto = tk.BooleanVar(root, True), tk.BooleanVar(root, True)
ttk.Checkbutton(card, text="Export PDF", variable=pdf).grid(row=5, column=0, columnspan=2, sticky="w", pady=(4, 0))
ttk.Checkbutton(card, text="Refresh daily", style="Switch.TCheckbutton", variable=auto).grid(
    row=6, column=0, columnspan=2, sticky="w")

right = ttk.LabelFrame(f, text=" Datasets ", padding=(12, 8))
right.grid(row=1, column=1, sticky="nsew")
tree = ttk.Treeview(right, show="tree", height=6)
for n in ("sales.parquet", "inventory.csv", "finance.xlsx", "calendar.csv"):
    tree.insert("", "end", text=n)
tree.pack(fill="both", expand=True)
pb = ttk.Progressbar(right, value=65)
pb.pack(fill="x", pady=(10, 0))

act = ttk.Frame(f)
act.grid(row=2, column=0, columnspan=2, sticky="ew", pady=(12, 0))
ttk.Button(act, text="Open…").pack(side="left")
ttk.Button(act, text="Cancel", state="disabled").pack(side="left", padx=8)
ttk.Button(act, text="Publish", style="Accent.TButton").pack(side="right")

if "--shot" in sys.argv:   # save a screenshot and quit
    def shot():
        from PIL import ImageGrab
        root.update()
        x, y, w, h = root.winfo_rootx(), root.winfo_rooty(), root.winfo_width(), root.winfo_height()
        ImageGrab.grab((x, y, x + w, y + h), all_screens=True).save(sys.argv[sys.argv.index("--shot") + 1])
        root.destroy()
    root.after(1500, shot)
root.mainloop()

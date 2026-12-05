"""The Vizcraft matplotlib styles.   Run:  python matplotlib/demo.py [out.png]"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = Path(__file__).resolve().parent
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
series = {"Series 1": [40, 55, 48, 70, 82, 95], "Series 2": [30, 35, 50, 45, 60, 58],
          "Series 3": [20, 28, 25, 34, 30, 41], "Series 4": [12, 15, 22, 18, 26, 24]}
fig = plt.figure(figsize=(12, 3.6))
for i, mode in enumerate(("dark", "light")):
    with plt.style.context(HERE / f"vizcraft-{mode}.mplstyle"):
        ax = fig.add_subplot(1, 4, 2 * i + 1)
        for name, ys in series.items():
            ax.plot(months, ys, label=name)
            ax.annotate(name, (5, ys[-1]), xytext=(6, 0), textcoords="offset points", va="center", fontsize=8,
                        color=plt.rcParams["legend.labelcolor"])
        ax.set_title(f"Line ({mode})")
        ax.set_xlim(-0.3, 6.2)
        ax2 = fig.add_subplot(1, 4, 2 * i + 2)
        x = range(4)
        for j, (name, ys) in enumerate(series.items()):
            ax2.bar([q + j * 0.2 for q in x], ys[:4], width=0.18, label=name)
        ax2.set_xticks([q + 0.3 for q in x], ["Q1", "Q2", "Q3", "Q4"])
        ax2.set_title(f"Columns ({mode})")
        ax2.legend(fontsize=7, loc="upper left")
        fig.patches.append(plt.Rectangle((i / 2, 0), 0.5, 1, transform=fig.transFigure, zorder=-1,
                                         color=plt.rcParams["figure.facecolor"]))
fig.tight_layout()
fig.savefig(sys.argv[1] if len(sys.argv) > 1 else "vizcraft-matplotlib.png", dpi=110)

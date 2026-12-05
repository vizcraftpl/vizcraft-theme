"""The Vizcraft Qt stylesheets on common widgets.   Run:  python qt/demo.py [light]   (pip install PySide6)"""
import sys
from pathlib import Path

from PySide6.QtCore import QDir, Qt
from PySide6.QtWidgets import (QApplication, QCheckBox, QComboBox, QFrame, QGridLayout, QGroupBox, QHBoxLayout,
                               QLabel, QLineEdit, QListWidget, QProgressBar, QPushButton, QRadioButton, QSlider,
                               QVBoxLayout, QWidget)

HERE = Path(__file__).resolve().parent
MODE = "light" if "light" in sys.argv[1:] else "dark"
CYAN = {"dark": "#00BCD4", "light": "#007A87"}[MODE]
app = QApplication(sys.argv)
QDir.addSearchPath("vizcraft", str(HERE / "icons" / MODE))   # the tick and arrow images the stylesheet uses
app.setStyleSheet((HERE / f"vizcraft-{MODE}.qss").read_text(encoding="utf-8"))

w = QWidget()
w.setWindowTitle(f"Vizcraft Qt theme ({MODE})")
root = QVBoxLayout(w)
title = QLabel(f'vizcraft<span style="color:{CYAN}">.pl</span>')
title.setStyleSheet("font-family: 'Space Grotesk'; font-size: 22pt; font-weight: bold;")
root.addWidget(title)

row = QHBoxLayout()
report = QGroupBox("Report")
g = QGridLayout(report)
g.addWidget(QLabel("Name"), 0, 0)
name = QLineEdit()
name.setPlaceholderText("Sales overview")
g.addWidget(name, 0, 1)
g.addWidget(QLabel("Period"), 1, 0)
period = QComboBox()
period.addItems(["Quarter", "Month", "Year"])
g.addWidget(period, 1, 1)
g.addWidget(QLabel("Sample"), 2, 0)
s = QSlider(Qt.Horizontal)
s.setValue(65)
g.addWidget(s, 2, 1)
r1, r2 = QRadioButton("Dashboard"), QRadioButton("Paginated report")
r1.setChecked(True)
g.addWidget(r1, 3, 0, 1, 2)
g.addWidget(r2, 4, 0, 1, 2)
cb = QCheckBox("Export PDF")
cb.setChecked(True)
g.addWidget(cb, 5, 0, 1, 2)
row.addWidget(report)

data = QGroupBox("Datasets")
v = QVBoxLayout(data)
lst = QListWidget()
lst.addItems(["sales.parquet", "inventory.csv", "finance.xlsx", "calendar.csv"])
lst.setCurrentRow(1)
v.addWidget(lst)
kpi = QFrame()
kpi.setProperty("card", True)
kpi.setProperty("active", True)
k = QVBoxLayout(kpi)
lbl = QLabel("Rows loaded")
lbl.setProperty("muted", True)
k.addWidget(lbl)
k.addWidget(QLabel('<span style="font-size:16pt;font-weight:bold">[NN]</span>'))
v.addWidget(kpi)
pb = QProgressBar()
pb.setValue(62)
v.addWidget(pb)
row.addWidget(data)
root.addLayout(row)

act = QHBoxLayout()
act.addWidget(QPushButton("Open…"))
cancel = QPushButton("Cancel")
cancel.setEnabled(False)
act.addWidget(cancel)
act.addStretch()
go = QPushButton("Publish")
go.setProperty("primary", True)
act.addWidget(go)
root.addLayout(act)

w.resize(660, 470)
w.show()
if "--shot" in sys.argv:   # save a screenshot and quit
    app.processEvents()
    w.grab().save(sys.argv[sys.argv.index("--shot") + 1])
    sys.exit(0)
sys.exit(app.exec())

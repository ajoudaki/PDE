"""Plot the finite-width contrast experiment. Run from any directory."""
from collections import defaultdict
import csv
from pathlib import Path

import numpy as np
from reportlab.graphics.charts.lineplots import LinePlot
from reportlab.graphics.shapes import Drawing, Line, String
from reportlab.graphics import renderPDF
from reportlab.lib.colors import HexColor

base = Path(__file__).resolve().parents[2] / "data/generated/euler-three-escape"
output = base / "figures"
output.mkdir(exist_ok=True)
fig = Drawing(525, 300)
fig.add(String(51,273,"Learning opposite labels on nearby inputs",fontSize=16,fontName="Helvetica-Bold"))
fig.add(String(51,251,"Fraction of the requested output difference learned",fontSize=10))
plot = LinePlot()
plot.x, plot.y, plot.width, plot.height = 53, 57, 437, 178
plot.xValueAxis.valueMin, plot.xValueAxis.valueMax = 0,10
plot.xValueAxis.valueSteps = [0,2,4,6,8,10]
plot.xValueAxis.labelTextFormat = lambda x: str(int(2**x))
plot.yValueAxis.valueMin, plot.yValueAxis.valueMax = -.04,1.03
plot.yValueAxis.valueSteps = [0,.25,.5,.75,1]
plot.yValueAxis.labelTextFormat = lambda y: f"{100*y:.0f}%"
plot.yValueAxis.visibleGrid = True
plot.yValueAxis.gridStrokeColor = HexColor("#d7dbde")
colors = ["#286c9b","#be692c","#43356b"]
plot.data = []
for i,(angle,group) in enumerate([("20","delays"),("5","delays"),("1p25","delayed-tail")]):
    observations = defaultdict(list)
    for path in sorted((base/group).glob(f"delay{angle}-*.csv")):
        with path.open() as source:
            for row in csv.DictReader(source):
                t = float(row["time"])
                if row["scale"] == "1" and t >= 1:
                    observations[t].append(float(row["contrast_fraction"]))
    plot.data.append([(np.log2(t),np.median(v)) for t,v in sorted(observations.items())])
    plot.lines[i].strokeColor = HexColor(colors[i])
    plot.lines[i].strokeWidth = 2.2
    left = 310+i*60
    fig.add(Line(left,253,left+12,253,strokeColor=HexColor(colors[i]),strokeWidth=2.2))
    fig.add(String(left+16,250,angle.replace("p",".")+"°",fontSize=8))
fig.add(plot)
fig.add(String(221,29,"Physical time (log scale)",fontSize=10))
fig.add(String(51,9,"Median over four runs at widths 128 and 256. Labels proportional to (0.30, −0.29, 1).",fontSize=8))
renderPDF.drawToFile(fig,str(output/"contrast.pdf"))

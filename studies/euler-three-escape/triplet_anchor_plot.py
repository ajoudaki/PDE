"""Plot the inverse-free snapshot test from the exact Euler node measurements."""
import csv
import sys
from pathlib import Path

import numpy as np
from reportlab.lib.colors import HexColor
from reportlab.pdfgen.canvas import Canvas


COLORS = ["#186487", "#bb5c25", "#527f4b", "#76599a"]


def panel(canvas, left, title, ylim, ticks, bound, series):
    bottom, width, height = 65, 270, 147
    ymin, ymax = ylim

    def position(t, value):
        return left + (t-4)*width/14, bottom + (value-ymin)*height/(ymax-ymin)

    canvas.setFont('Helvetica-Bold', 11)
    canvas.setFillColor(HexColor('#23292f'))
    canvas.drawString(left, bottom + height + 12, title)
    canvas.setFont('Helvetica', 8)
    for tick in ticks:
        x, y = position(4, tick)
        canvas.setStrokeColor(HexColor('#dfdfdf'))
        canvas.line(x, y, x + width, y)
        canvas.drawRightString(x-5, y-3, f'{tick:g}')
    for tick in (4, 6, 8, 10, 12, 14, 16, 18):
        x, y = position(tick, ymin)
        canvas.drawCentredString(x, y-12, str(tick))
    canvas.drawCentredString(left+width/2, bottom-25, 'Physical time')
    for (t, values), color in zip(series, COLORS):
        curve = canvas.beginPath()
        curve.moveTo(*position(t[0], values[0]))
        for at, value in zip(t[1:], values[1:]):
            curve.lineTo(*position(at, value))
        canvas.setStrokeColor(HexColor(color))
        canvas.setLineWidth(1.3)
        canvas.drawPath(curve)
        canvas.setFillColor(HexColor(color))
        canvas.circle(*position(18, values[-1]), 2.2, fill=1, stroke=0)
    x, y = position(18, bound)
    canvas.setStrokeColor(HexColor('#333333'))
    canvas.setFillColor(HexColor('#333333'))
    canvas.setLineWidth(.8)
    canvas.setDash(3, 2)
    canvas.line(x-78, y, x, y)
    canvas.setDash()
    canvas.drawRightString(x-81, y-3, f'target at 18 = {bound:g}')


def main(folder):
    with (folder/'identity-nodes.csv').open() as src:
        groups = {}
        for row in csv.DictReader(src):
            key = int(row['n']), int(row['seed']), float(row['h'])
            groups.setdefault(key, []).append(row)
    canvas = Canvas(str(folder/'identity.pdf'), pagesize=(684, 295), invariant=1)
    canvas.setTitle('Testing six directions from time 2.4 on the original triplet')
    canvas.setFont('Helvetica-Bold', 17)
    canvas.drawString(29, 267, 'Testing six directions from time 2.4')
    canvas.setFont('Helvetica', 9)
    canvas.drawString(29, 249, 'Original triplet, scale one. Each curve is a finite-width run. Both terminal bounds suffice if established in the population.')
    areas, reads = [], []
    for (n, seed, h), rows in groups.items():
        t = [float(row['t']) for row in rows]
        gain = [float(row['min_u']) for row in rows]
        areas.append((t, np.r_[0., h*np.cumsum(gain[:-1])]))
        reads.append((t, [float(row['read']) for row in rows]))
    panel(canvas, 42, 'Accumulated lower bound on gradient gain', (0, 13), [0, 3, 6, 9, 12], 10.5, areas)
    panel(canvas, 382, 'Lower bound on readout feature separation', (.17, .32), [.18, .22, .26, .30], .20, reads)
    for i, ((n, seed, h), color) in enumerate(zip(groups, COLORS)):
        x = 26 + 165*i
        canvas.setStrokeColor(HexColor(color))
        canvas.line(x, 19, x+12, 19)
        canvas.setFillColor(HexColor('#252525'))
        canvas.setFont('Helvetica', 8)
        canvas.drawString(x+15, 16, f'n={n}, seed {seed}, h={h}')
    canvas.save()


if __name__ == '__main__':
    main(Path(sys.argv[1]))

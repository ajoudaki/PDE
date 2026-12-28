"""Replay check, independent update comparison, and plot for the scale-one study."""
import argparse
import csv
from pathlib import Path
import numpy as np
from original_probe import ROOT, run
from triplet_wide import simulate


def read(path):
    return np.genfromtxt(path, names=True, delimiter=',')


def verify():
    # Independent earlier implementation uses raw updates, different matrix layout,
    # and different physical reporting intervals. Compare shared actual nodes.
    direct = {v['k']: v for v in simulate(64, 19, 0.015, 3)}
    hits = []
    for row in run(64, 19, 1, 1, 3):
        if row['k'] in direct:
            hit = direct[row['k']]
            for name in ['f1', 'f2', 'f3', 'rel', 'frozen']:
                np.testing.assert_allclose(hit[name], row[name], rtol=2e-12, atol=2e-13)
            hits.append(row['k'])
    assert len(hits) >= 2 and max(hits) >= 100
    return hits


def report(first, second, out):
    from reportlab.graphics import renderPDF
    from reportlab.graphics.charts.lineplots import LinePlot
    from reportlab.graphics.shapes import Drawing, String
    from reportlab.lib.colors import HexColor
    rows=[]
    series=[]
    for path in sorted(first.glob('[0-9]*.csv')):
        a=read(path)
        b=read(second/path.name)
        for key in a.dtype.names:
            np.testing.assert_array_equal(a[key], b[key])
        def passage(gate):
            return float(b['time'][np.flatnonzero(gate)[0]])
        at12 = b[np.isclose(b['time'],12)][0]
        at18 = b[-1]
        assert at18['time']==18 and np.isfinite(b['window_min'][-1])
        rows.append(dict(n=int(at18['n']),seed=int(at18['seed']),h=at18['h'],
                         pass_hidden=passage(2*b['limit']>b['residual']),
                         pass_total=passage(b['margin']>0),pass_old=passage(b['old_ratio']>1),
                         r12=at12['residual'],g12=at12['read_min'],frozen12=at12['frozen'],
                         gain2_unit=b['read_target'][2]-b['read_target'][0],
                         max_readmin=np.max(b['read_min']),readmin18=at18['read_min'],
                         min_upper_window=at18['window_min'],cos18=at18['cos']))
        if int(at18['seed'])==51 and np.isclose(at18['h'],.03):
            series.append(b)
    assert len(rows)==9
    widest=max(series,key=lambda z: int(z[-1]['n']))
    with (out/'summary.csv').open('w') as f:
        wr=csv.DictWriter(f,fieldnames=list(rows[0]));wr.writeheader();wr.writerows(rows)
    fig=Drawing(660,265)
    for index, title in enumerate(['Loss relative to initialization', 'Smallest feature Gram eigenvalue']):
        x=42+index*325
        fig.add(String(x,241,title,fontSize=13,fontName='Helvetica-Bold'))
        plot=LinePlot()
        plot.x,plot.y,plot.width,plot.height=x,54,269,162
        plot.xValueAxis.valueMin,plot.xValueAxis.valueMax=0,18
        plot.xValueAxis.valueSteps=[0,3,6,9,12,15,18]
        if index==0:
            plot.data=[list(zip(z['time'],np.log10(z['rel']))) for z in series]
            plot.data.append(list(zip(widest['time'],np.log10(widest['frozen']))))
            colors=['#286c9b']*len(series)+['#585858']
            plot.yValueAxis.valueMin,plot.yValueAxis.valueMax=-13,0
            plot.yValueAxis.valueSteps=[-12,-9,-6,-3,0]
            plot.yValueAxis.labelTextFormat=lambda v: '1' if v==0 else '1e%d'%v
            legend='Blue = trained at four widths. Gray = frozen at width 4096.'
        else:
            plot.data=[list(zip(z['time'],z['read_min'])) for z in series]
            plot.data.extend([list(zip(z['time'],z['upper_min'])) for z in series])
            plot.data.append([(4,.9),(18,.9)])
            colors=['#286c9b']*len(series)+['#a45924']*len(series)+['#585858']
            plot.yValueAxis.valueMin,plot.yValueAxis.valueMax=0,1.65
            plot.yValueAxis.valueSteps=[0,.25,.5,.75,1,1.25,1.5]
            legend='Blue: readout. Orange: readout + middle. Gray: 0.9.'
        for j,col in enumerate(colors):
            plot.lines[j].strokeColor=HexColor(col)
            plot.lines[j].strokeWidth=1.1
        fig.add(plot)
        fig.add(String(x+99,28,'Physical time',fontSize=9))
        fig.add(String(x,10,legend,fontSize=8))
    renderPDF.drawToFile(fig,str(out/'trajectory.pdf'))
    print('Verified all original fields in all nine fresh replays.')
    return rows


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('first')
    parser.add_argument('replay')
    args=parser.parse_args()
    print('Independent raw-update shared nodes:',verify())
    report(ROOT/args.first, ROOT/args.replay, ROOT/args.replay)

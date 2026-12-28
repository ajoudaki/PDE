"""Draw the held-out dense trajectories and the conditional Gaussian contrast estimate."""
import json
import sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

def read(path):
    return json.loads(path.read_text())

def line(ax, run, key, **kwargs):
    ax.plot([v['time'] for v in run['samples']], [v[key] for v in run['samples']], **kwargs)

def draw(base, out):
    out.mkdir(exist_ok=False, parents=True)
    plt.rcParams.update({'font.size':10, 'axes.spines.top':False, 'axes.spines.right':False})
    fig, (a,b,c) = plt.subplots(1, 3, figsize=(14, 4.2), constrained_layout=True)
    rows = [r for r in read(base/'first/extend.json') if r['seed']==8191 and r['refinement']==1]
    pure = next(r for r in rows if r['name']=='angular-9' and r['fraction']==1)
    mixed = next(r for r in rows if r['name']=='angular-9' and r['fraction']<1)
    close = next(r for r in rows if r['name']=='curvature-1')
    line(a, pure, 'loss', marker='o', ms=3, label='9 inputs, weak labels', color='#285780')
    line(a, pure, 'frozen', ls='--', label='same, features frozen', color='#648da8')
    line(a, mixed, 'loss', marker='s', ms=3, label='9 inputs, mixed labels',color='#af5b24')
    line(a, close, 'loss', ls=':', label='3 inputs, 1° gaps', color='#392b3a')
    a.set(yscale='log', xlabel='Physical time', ylabel='Fraction of initial loss', title='Held-out adversarial runs')
    a.legend(frameon=False, loc='lower left', fontsize=8)
    rows=[r for r in read(base/'saturation/saturation.json') if r['scale']==128 and r['seed']==701 and r['width']==160]
    for r,color in zip(sorted(rows, key=lambda r:-r['h']), ['#af5b24','#916587','#285780']):
        knots=[s for s in r['samples'] if s['time']<=8]
        b.plot([s['time'] for s in knots], [s['loss'] for s in knots], marker='o',ms=3,label=f"h = {r['h']:.4g}",color=color)
    b.axhline(1/7, ls=':', color='#444444', label='proved large-scale level 1/7')
    b.set(yscale='log', xlabel='Physical time', ylabel='Fraction of initial loss',title='Same three inputs and labels')
    b.legend(frameon=False,fontsize=8,loc='lower left')
    rare=read(base/'rare/rare.json')
    for seed,marker in [(113,'o'),(271,'+')]:
        data=sorted((r for r in rare if r['importance'] and r['seed']==seed), key=lambda r:r['scale'])
        for i,color in enumerate(['#285780','#af5b24']):
            c.plot([r['scale'] for r in data],[r['transverse'][i] for r in data],marker=marker,ms=4,
                   color=color,ls='-' if seed==113 else 'none',label=['weaker contrast','stronger contrast'][i] if seed==113 else None)
    c.set(xscale='log',yscale='log',xlabel='Label scale',ylabel='Readout Gram eigenvalue',title='Population contrasts after step two')
    c.legend(frameon=False, fontsize=8)
    for ax in (a,b,c):
        ax.grid(axis='y',alpha=.2)
    fig.savefig(out/'adversarial-fitting.png',dpi=190)
    plt.close(fig)

if __name__=='__main__':
    draw(Path(sys.argv[1]),Path(sys.argv[2]))

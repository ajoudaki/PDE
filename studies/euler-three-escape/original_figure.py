"""Plot the complete coarse-step example and its two independently checked estimates."""
import numpy as np
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from original_probe import ROOT, X, Y


def figure():
    with np.load(ROOT/'original-prefix'/'screen.npz',allow_pickle=False) as case:
        A=case['A0'].copy()
        W=case['W0'].copy()
    w=np.zeros(6)
    y=4*Y
    eta=1/30
    relative=[]
    for _ in range(491):
        H=np.tanh(A@X)
        U=np.tanh(W@H)
        r=y-w@U/6
        relative.append((r@r)/(y@y))
        b=w[:,None]*(1-U**2)
        c=(W.T@b)*(1-H**2)
        w+=eta*(U@r)
        W+=(eta/6*(b*r))@H.T
        A+=eta*(c*r)@X.T
    pdf=canvas.Canvas(str(ROOT/'original-checks'/'trajectory.pdf'),pagesize=(680,285),invariant=1)
    pdf.setTitle('A verified finite-width trajectory on the original triplet')
    pdf.setFont('Helvetica-Bold',15)
    pdf.drawString(32,259,'Original triplet at width 6, label scale 4 and step 1/20')
    pdf.setFont('Helvetica',10)
    pdf.drawString(32,240,'Training loss as a percentage of its initial value')
    def panel(x,y,w,h,lo,hi,floor,top,yticks,xticks,title):
        xx=lambda k: x+w*(k-lo)/(hi-lo)
        yy=lambda z: y+h*(np.log10(z)-np.log10(floor))/(np.log10(top)-np.log10(floor))
        pdf.setFillColor(HexColor('#1d2935'))
        pdf.setFont('Helvetica-Bold',10)
        pdf.drawString(x,y+h+13,title)
        pdf.setFont('Helvetica',8)
        for z,label in yticks:
            pdf.drawRightString(x-4,yy(z)-2,label)
            pdf.setStrokeColor(HexColor('#d8dce0'))
            pdf.setLineWidth(.5)
            pdf.line(x,yy(z),x+w,yy(z))
        for k in xticks:
            pdf.drawCentredString(xx(k),y-12,str(k))
        pdf.drawCentredString(x+w/2,y-25,'Euler step')
        return xx,yy
    def curve(axes,ks,zs,color,dashed=False):
        xx, yy=axes
        path=pdf.beginPath()
        for i,(k,z) in enumerate(zip(ks,zs)):
            if not i: path.moveTo(xx(k),yy(z))
            else: path.lineTo(xx(k),yy(z))
        pdf.setStrokeColor(HexColor(color))
        pdf.setDash([4,3] if dashed else [])
        pdf.setLineWidth(1.5)
        pdf.drawPath(path)
        pdf.setDash([])
    p=panel(70,60,315,144,0,700,1e-19,1,
            [(1,'100%'),(1e-4,'0.01%'),(1e-8,'10^-6%'),(1e-12,'10^-10%'),(1e-16,'10^-14%')],
            [0,100,200,300,400,490,600,700],'Fitting from zero readout')
    curve(p,range(491),relative,'#176281')
    later=np.arange(490,701)
    bound=(2.092e-6)**2/800*(.971551**(later-490))
    curve(p,later,bound,'#ad471c',True)
    q=panel(455,60,191,144,90,115,1e-4,1e-2,
            [(1e-4,'0.01%'),(.0005,'0.05%'),(.001,'0.1%'),(.005,'0.5%'),(.01,'1%')],
            [90,95,99,103,110,115],'19.08-fold increase in four steps')
    curve(q,range(90,116),relative[90:116],'#176281')
    pdf.setFillColor(HexColor('#ad471c'))
    for k,z in [(99,.00044826985611751835),(103,.008551122294820883)]:
        pdf.circle(q[0](k),q[1](z),2.8,stroke=0,fill=1)
    pdf.setFont('Helvetica',9)
    pdf.setFillColor(HexColor('#176281'))
    pdf.drawString(70,15,'Simulated trajectory (blue)')
    pdf.setFillColor(HexColor('#ad471c'))
    pdf.drawString(200,15,'Proved upper bound (dashes)       Interval-checked losses (dots)')
    pdf.save()


if __name__=='__main__':
    figure()

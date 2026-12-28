"""Tighten the verified step box and enclose the Gauss–Newton term by its sign."""
import subprocess
import sys
from pathlib import Path

from scale_flow_source import replace_once


def main():
    base = Path(__file__).with_name("scale_flow_source.py")
    src = subprocess.check_output([sys.executable, str(base)], text=True)
    changes = [
        ("void coeff(const Coeff&", "bool retain_hessian_only=false;\nCol prediction_derivative;\nvoid coeff(const Coeff&"),
        ("h.r[j]=(k==0?y[j]:I(0))-f*sixth;", """
        h.r[j]=(k==0?y[j]:I(0))-f*sixth;
        if(retain_hessian_only && k==1){
            prediction_derivative[j]=I(0)-h.r[j];
            h.r[j]=I(0);
        }"""),
        ("for(int j=0;j<dim;j++){T[1]={};", """
    // In scaled coordinates, DF=(sum_k r_k D2 f_k - g_k g_k^T)/3, g_k=grad f_k.
    // Evaluate the first term by differentiating the vector field with r fixed.
    std::array<Col,dim> gradients{};
    retain_hessian_only=true;
    for(int j=0;j<dim;j++){T[1]={};"""),
        ("for(int i=0;i<dim;i++)J[i][j]=F[i]*invscale(i);}", """
        gradients[j]=prediction_derivative;
        for(int i=0;i<dim;i++)J[i][j]=F[i]*invscale(i);}
    retain_hessian_only=false;
    // For g=g0+d and alpha=1/64, -gg^T <= -(1-alpha)g0 g0^T + 63||d||^2 I.
    I uncertainty;
    for(const auto& col:gradients)for(const auto& g:col)
        uncertainty=uncertainty+I(g.r)*I(g.r);
    uncertainty=I(63)*third*uncertainty;"""),
        ("I a=(J[i][j]+J[j][i])*I(.5L);", """
            I gram;
            for(int k=0;k<3;k++)
                gram=gram+I(gradients[i][k].m)*I(gradients[j][k].m);
            I a=(J[i][j]+J[j][i])*I(.5L)-I(63.L/64)*third*gram;
            if(i==j) a=a+uncertainty;"""),
        ("Real mu=lognorm(box);", """
        // All exact step points have the form x0 + d*F_average, d in [0,h].
        // F_average lies in F(box) coordinatewise. Its shifted rectangle is convex.
        U[0]=box; Vec velocity; coeff(U,B,0,velocity);
        for(int i=0;i<dim;i++){
            I start=state[i]+I(0,mag(I(error)*scale(i)));
            box[i]=start+I(h/2,h/2)*velocity[i];
        }
        Real mu=lognorm(box);"""),
    ]
    for old, new in changes:
        src = replace_once(src, old, new)
    sys.stdout.write(src)


if __name__ == "__main__":
    main()

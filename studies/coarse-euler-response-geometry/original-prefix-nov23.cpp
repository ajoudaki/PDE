// Analytic range certificate for the original fixed-step population prefix.
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main unused_trained_certificate
#include "trained_certificate.cpp"
#undef main
#pragma GCC diagnostic pop

Ball sq(Ball x) { return x*x; }
Ball positive_norm(V x) { return root(dot(x,x)); }
Ball gram(const V& x,const M& A,const V& z) {
    V Az{}; for(int j=0;j<3;++j) Az[j]=dot(A[j],z);
    return dot(x,Az);
}

void activation_envelope() {
    // Each grid cell uses upper endpoints for a monotone signed sum.
    // Simultaneous reflection and rearrangement reduce to a<=b<=c.
    constexpr int scale=64, left=-2*scale, right=9*scale;
    std::vector<double> t;
    for(int i=left;i<right;++i) t.push_back(th(Ball(double(i+1)/scale)).hi());
    assert((9.-3.*th(Ball(2))).hi()<6.11);
    for(int a=left;a<right;++a) for(int b=a;b<right;++b) {
        for(int c=b;c<right && a+b+c<=5*scale;++c) {
            int s=a+b+c;
            double abs_min=double(std::max({0,s,-s-3}))/scale;
            Ball upper=3.*Ball(t[a-left])+4.*Ball(t[b-left])+5.*Ball(t[c-left]);
            if(upper.hi()<=0) continue;
            assert((sq(upper)-38.-6.*sq(Ball(abs_min))).hi()<0);
        }
    }
}

int main() {
    activation_envelope();
    V r1{}, F1{}, f3{Ball(.0256,1e-15),Ball(.0238,1e-15),Ball(-.0377,1e-15)};
    for(int j=0;j<3;++j){F1[j]=d*dot(G[j],y);r1[j]=y[j]-F1[j];}
    auto bc=integrate<1,3>(16,[&](V z){
        V H=top(z),v{},B{}; for(int i=0;i<3;++i)v[i]=th(H[i]);
        Ball w=d*dot(v,y); for(int i=0;i<3;++i)B[i]=w*r1[i]*(1.-sq(v[i]));
        return array<Ball,1>{gram(B,T,B)};
    });
    // Nine inherited C entries, each error <=5e-6, with each |T_ij|<.4.
    Ball outer=root(bc[0]+Ball(0,1.8e-5));
    Ball q0=root(t+root(sq(u)+sq(v))),qdiff(.030194),b1(.638104);
    Ball e2(.03214),e3(.89999),q3err=Ball(.032754)+3.*Ball(.77,1e-15)*.003176;
    Ball q2=q0+qdiff,delta3=3.*qdiff+q3err,q3=q0+delta3;
    // W4-W0 = d (B1 Q0* + B2 Q2* + B3 Q3*).
    Ball mat4=2.+d*(6.*outer+e2*q2+2.*b1*qdiff+e3*q3+3.*b1*delta3);
    Ball w4(.6312),op3=root(g+root(sq(g13)+sq(g23)))+3.*.039244+.095592;
    Ball true3err=Ball(.04127)+3.*d*(Ball(.000038)+.000218);
    Ball r3center=positive_norm(V{y[0]-f3[0],y[1]-f3[1],y[2]-f3[2]});
    Ball r3up=r3center+true3err,F3up=positive_norm(f3)+true3err;
    Ball energy=dot(y,f3)-root(Ball(50))*true3err-sq(F3up);
    Ball w1=d*root(gram(y,G,y)),w3=3.*w1+.018454;
    Ball feature3=energy/w3;
    Ball substep=(sq(r3up)-d*(2.-d*sq(op3))*sq(feature3))/50.;
    Ball readoutEnergy=2.*d*energy+sq(d*feature3);
    V both{};for(int j=0;j<3;++j) both[j]=y[j]+r1[j];
    Ball trialToTrue=d*(Ball(.000038)*root(g+root(sq(g13)+sq(g23)))+
        .000218*(root(g+root(sq(g13)+sq(g23)))+.039244)+op3*true3err);
    Ball fourthInitial=2.*d*gram(y,G,both)-(.179732+trialToTrue)*root(gram(y,G,y));
    Ball M4=Ball(mat4.hi());
    Ball Y4=root(38.+6.*sq(M4));
    Ball w5=w4*root(1.-d*(2.-3.*d)*sq(Y4)/50.)+d*Y4;
    // |r4 . (f'(H4) * Q4)| <= 9 + 3 ||w4||.
    Ball M5=M4+d*w4*(9.+3.*w4);
    Ball Y5=root(38.+6.*sq(M5));
    Ball L4=sq(1.-w4*Y4/50.); Ball L5=sq(1.-w5*Y5/50.);
    show("B1 Q0* Hilbert-Schmidt norm",outer);
    show("third actual prediction center error majorant",true3err);
    show("third F3 dot r3 lower bound",energy);
    show("fourth actual readout energy increase lower bound",readoutEnergy);
    show("third feature fourth readout loss upper bound",substep);
    show("fourth readout initial signed feature pairing lower bound",fourthInitial);
    show("fourth matrix norm majorant",M4);show("fourth label feature RMS majorant",Y4);
    show("fourth loss fraction lower bound",L4);
    show("fifth readout RMS upper bound",w5);
    show("fifth matrix norm majorant",M5);show("fifth label feature RMS majorant",Y5);
    show("fifth loss fraction lower bound",L5);
    assert(energy.lo()>0 && substep.hi()<1. && L5.lo()>1./3.);
}

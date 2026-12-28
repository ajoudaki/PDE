// Signed conditional-mean tests for the fourth population feature.
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main unused_trained_certificate
#include "trained_certificate.cpp"
#undef main
#pragma GCC diagnostic pop

Ball square(Ball x) { return x*x; }
Ball cube(Ball x) { return x*x*x; }
int main() {
    V r1{},twice{};
    for(int j=0;j<3;++j){r1[j]=y[j]-d*dot(G[j],y);twice[j]=y[j]+r1[j];}
    auto out=integrate<6,3>(32,[&](V z){
        V h=top(z),v{}; Ball gate;
        for(int j=0;j<3;++j){v[j]=th(h[j]);gate=gate+(1.-square(v[j]))/3.;}
        Ball signal=dot(v,y),second=2.*d*dot(v,twice);
        array<Ball,6> ans{};
        for(int i=0;i<2;++i){
            Ball s=i==0?signal:signal*gate;
            ans[3*i]=second*s;ans[3*i+1]=square(s);ans[3*i+2]=square(cube(s));
        }
        return ans;
    });
    Ball rho=Ball(.859596,1e-15)+15.*Ball(.77,1e-15)*Ball(.003176,1e-16);
    V f4{Ball(.0396,1e-15),Ball(.0422,1e-15),Ball(-.0679,1e-15)};
    for(int i=0;i<2;++i) {
        const Ball c=i==0?Ball(7)/20.:Ball(1)/2.;
        Ball m=out[3*i]+Ball(0,2e-9);
        Ball sn=root(out[3*i+1]+Ball(0,2e-9)),six=root(out[3*i+2]+Ball(0,4.e-5));
        Ball trueSignal=m-Ball(.1855,1e-15)*sn,trialSignal=m-Ball(.179732,1e-15)*sn;
        Ball lowerSlope=1./root(1.+2.*square(rho));
        Ball truePair=c*lowerSlope*trueSignal-cube(c)*Ball(.6312,1e-15)*six/3.;
        
        Ball weightedSlope=1./root(1.+(Ball(5)/6.)*square(rho));
        Ball signedTrue=c*weightedSlope*trueSignal-cube(c)*Ball(.6312,1e-15)*six/3.;
        Ball signedTrial=c*weightedSlope*trialSignal-cube(c)*Ball(.6255,1e-15)*six/3.;
        Ball upperPair=c*Ball(.6312,1e-15)*sn;
        Ball lossUpper=1.-(24.*signedTrue-3.*square(upperPair))/50.;
        Ball lossLower=1.+24.*signedTrue/50.;
        Ball badDefect=(12.*signedTrial+dot(f4,y))/root(Ball(50));
        Ball hiddenGap=root(square(root(3.*t)+6.*Ball(.039244,1e-15)+c*root(Ball(3))*sn)+square(rho));
        Ball geometric=root(square(3.*c*sn)+3.*square(rho));
        std::cout<<(i==0?"initial label direction":"old transpose query direction")<<"\n";
        show("signal RMS",sn);show("signal cubed RMS",six);
        show("actual fourth readout signed moment lower bound",trueSignal);
        show("per-example signed conditional pairing lower bound",truePair);
        show("adverse alternative loss lower bound",lossLower);
        show("favorable alternative loss upper bound",lossUpper);
        show("adverse alternative trial defect lower bound",badDefect);
        show("fourth hidden discrepancy majorant",hiddenGap);show("fourth signed preactivation norm majorant",geometric);
        assert(trueSignal.lo()>0 && hiddenGap.hi()<2.26 && geometric.hi()<2.28638);
    }
}

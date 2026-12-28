// Reuses the two enclosed initial expectations and their error analysis.
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main original_trained_certificate
#include "trained_certificate.cpp"
#undef main
#pragma GCC diagnostic pop

int main() {
    V r{};
    for (int j=0; j<3; ++j) r[j]=y[j]-d*dot(G[j],y);
    auto first=integrate<18,3>(16,[&](V z) {
        V h=top(z),v{},c{},b{};
        for (int i=0; i<3; ++i) {
            v[i]=th(h[i]);
            c[i]=1.-v[i]*v[i];
        }
        Ball w=d*dot(v,y);
        array<Ball,18> out{};
        for (int i=0; i<3; ++i) b[i]=w*r[i]*c[i];
        for (int i=0; i<3; ++i) for (int j=0; j<3; ++j) {
            out[3*i+j]=b[i]*b[j];
            out[9+3*i+j]=r[j]*c[j]*(d*y[i]*c[i]-(i==j?2.*w*v[i]:Ball()));
        }
        return out;
    });
    M C{},deriv{};
    Ball rank_norm;
    for (int i=0; i<3; ++i) for (int j=0; j<3; ++j) {
        C[i][j]=first[3*i+j]+Ball(0,5e-6);
        deriv[i][j]=first[9+3*i+j]+Ball(0,5e-6);
        rank_norm=rank_norm+C[i][j]*T[j][i];
    }
    auto result=integrate<1,2>(256,[&](V z) {
        V p{z[0],z[1],x6*z[0]+x8*z[1]},q{},c{},mu{};
        for (int i=0; i<3; ++i) {
            q[i]=th(p[i]);
            c[i]=1.-q[i]*q[i];
        }
        for (int j=0; j<3; ++j) for (int i=0; i<3; ++i) mu[j]=mu[j]+q[i]*deriv[i][j];
        Ball value;
        for (int i=0; i<3; ++i) for (int j=0; j<3; ++j) {
            value=value+k[i][j]*c[i]*c[j]*(mu[i]*mu[j]+C[i][j]);
        }
        return array<Ball,1>{value*d*d};
    });
    // Each normal cell has length 1/16. Bound its mass and the
    // center-to-cell variation of the scalar initial readout.
    std::array<Ball,256> coord{},mass{},axis{};
    Ball sd=root(t), ca=u/sd, cb=v/sd, cc=root(t-ca*ca-cb*cb);
    assert(d.hi()*(std::max(3.*sd.hi(),5.*ca.hi())
           +std::max(4.*sd.hi(),5.*cb.hi())+5.*cc.hi())<.8);
    for (int i=0; i<256; ++i) {
        coord[i]=Ball(2*i-255)/32.;
        double near=std::max(0.,std::abs(coord[i].c)-1./32.);
        mass[i]=Ball(expneg(near*near/2.),1e-12)*Ball(.3989422804014327,1e-15)/16.;
        axis[i]=th(sd*coord[i]);
    }
    Ball tail_square;
    for (int i=128; i<256; ++i) {
        Ball outer;
        for (int j=0; j<256; ++j) {
            Ball inner, base=3.*axis[i]+4.*axis[j];
            Ball shift=ca*coord[i]+cb*coord[j];
            for (int l=0; l<256; ++l) {
                Ball center=d*(base-5.*th(shift+cc*coord[l]));
                Ball excess(std::max(0.,center.mag()+.02500000001-.37999999999));
                inner=inner+mass[l]*excess*excess;
            }
            outer=outer+mass[j]*inner;
        }
        tail_square=tail_square+2.*mass[i]*outer;
    }
    show("upper integration bound for threshold 0.38 RMS excess",root(tail_square+Ball(2e-14)));
    show("initial middle gradient HS norm", root(rank_norm));
    show("first hidden input displacement norm",root(result[0]+Ball(0,1e-9)));
}

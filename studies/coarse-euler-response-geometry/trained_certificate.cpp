// Deterministic enclosure at d=3/20. Compile as described in trained-proof.md.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <limits>
#include <vector>
using std::array;
static_assert(std::numeric_limits<double>::is_iec559);
struct Ball {
    double c, r;
    Ball(double center=0., double radius=0.) : c(center), r(radius) {}
    double lo() const { return c-r-1e-14*(std::abs(c)+r)-1e-300; }
    double hi() const { return c+r+1e-14*(std::abs(c)+r)+1e-300; }
    double mag() const { return std::max(std::abs(lo()),std::abs(hi())); }
};
Ball ball(double c,double r) {return {c,r+1e-14*(std::abs(c)+r)+1e-300};}
Ball operator+(Ball a,Ball b) {return ball(a.c+b.c,a.r+b.r);}
Ball operator-(Ball a,Ball b) {return a+Ball(-b.c,b.r);}
Ball operator*(Ball a,Ball b) {
    return ball(a.c*b.c,std::abs(a.c)*b.r+a.r*(std::abs(b.c)+b.r));
}
Ball reciprocal(Ball x) {
    assert(std::abs(x.c)>x.r);
    return ball(1/x.c,(x.r/std::abs(x.c))/(std::abs(x.c)-x.r));
}
Ball operator/(Ball a,Ball b) {return a*reciprocal(b);}
Ball root(Ball a) {
    assert(a.lo()>0);
    double mid=std::sqrt(a.c);
    return ball(mid,a.r/(mid+std::sqrt(a.lo())));
}
// exp(-x), 0 <= x <= 40. Taylor on [-5/8,0] and six squarings.
double expneg(double x) {
    assert(x>=0 && x<=40.);
    double z=-x/64., v=1.;
    for(int k=16;k>=1;--k) v=1.+z*v/k;
    for(int k=0;k<6;++k) v*=v;
    return v;
}
double tanh_center(double x) {
    if(std::abs(x)>=20.) return std::copysign(1.,x);
    double e=expneg(2*std::abs(x));
    return std::copysign((1-e)/(1+e),x);
}
Ball th(Ball x) {return ball(tanh_center(x.c),x.r+2e-12);}
using V=array<Ball,3>; using M=array<V,3>;
const Ball d=Ball(3)/20., x6=Ball(3)/5., x8=Ball(4)/5.;
const V y={3.,4.,-5.};
const M k={V{1.,0.,x6},V{0.,1.,x8},V{x6,x8,1.}};
const Ball t(.3942944904,.00000000011), u(.2252221535,.00000000011), v(.3063267364,.00000000011);
const M T={V{t,0.,u},V{0.,t,v},V{u,v,t}};
const Ball g(.2364504105,.00000000011), g13(.1324533320,.00000000021), g23(.1815527096,.00000000021);
const M G={V{g,0.,g13},V{0.,g,g23},V{g13,g23,g}};
Ball dot(const V&a,const V&b) {return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
V top(const V&z) {
    static const Ball s=root(t), a=u/s,b=v/s, c=root(t-a*a-b*b);
    return {s*z[0],s*z[1],a*z[0]+b*z[1]+c*z[2]};
}
V tsolve(V b) {
    Ball third=(b[2]-(u*b[0]+v*b[1])/t)/(t-(u*u+v*v)/t);
    return {(b[0]-u*third)/t,(b[1]-v*third)/t,third};
}
struct Node {Ball x,w;};
std::vector<Node> rule(int panels) {
    // P8 roots and the weights 2/((1-x*x)*P8'(x)^2).
    const double a[]={.1834346424956498,.5255324099163290,.7966664774136267,.9602898564975363};
    const double w[]={.3626837833783620,.3137066458778873,.2223810344533745,.1012285362903763};
    std::vector<Node> nodes;
    for(int i=0;i<panels;i++) for(int j=0;j<4;j++) for(int sign:{-1,1}) {
        Ball x=-8.+(Ball(2*i+1)+Ball(sign*a[j],2e-15))*(Ball(8)/panels);
        Ball exponent=x*x*.5;
        // Center may exceed 32 by node uncertainty only. |(exp(-x))'|<=1.
        Ball density=ball(expneg(std::abs(exponent.c)),exponent.r+1e-12)*Ball(.3989422804014327,1e-15);
        nodes.push_back({x,density*Ball(w[j],2e-15)*(Ball(8)/panels)});
    }
    return nodes;
}
template<size_t N,int dim,class F>
array<Ball,N> integrate(int panels,F evaluate) {
    auto nodes=rule(panels); array<Ball,N> total{};
    // All observables here are even under simultaneous reflection.
    for(auto i:nodes) if(i.x.c>0) {
        array<Ball,N> outer{};
        for(auto j:nodes) {
            array<Ball,N> inner{};
            if constexpr(dim==3) {
                for(auto k:nodes) {
                    auto values=evaluate(V{i.x,j.x,k.x});
                    for(size_t l=0;l<N;++l) inner[l]=inner[l]+k.w*values[l];
                }
            } else inner=evaluate(V{i.x,j.x,0.});
            for(size_t l=0;l<N;++l) outer[l]=outer[l]+j.w*inner[l];
        }
        for(size_t l=0;l<N;++l) total[l]=total[l]+2.*i.w*outer[l];
    }
    return total;
}
using Coeff=array<int,9>;
array<Coeff,8> derivatives() {
    array<Coeff,8> p{};p[0][1]=1;
    for(int i=0;i<7;++i) for(int j=1;j<=i+1;++j){
        p[i+1][j-1]+=j*p[i][j];p[i+1][j+1]-=j*p[i][j];
    }
    return p;
}
Ball deriv(int n,Ball tval) {
    static auto p=derivatives();
    Ball sq=tval*tval, value=p[n][n+1];
    for(int i=n-1;i>=0;i-=2) value=value*sq+p[n][i];
    return n%2 ? value : value*tval;
}
Ball smooth(int n,Ball tv,Ball variance) {
    Ball ans=deriv(n+6,tv)/48.;
    ans=ans*variance+deriv(n+4,tv)/8.;
    ans=ans*variance+deriv(n+2,tv)/2.;
    return ans*variance+deriv(n,tv);
}
void show(const char* label,Ball b) {
    std::cout<<label<<" ["<<std::setprecision(14)<<b.lo()<<", "<<b.hi()<<"]\n";
}
int main(){
    V r{},yr{};
    for(int i=0;i<3;++i) {r[i]=y[i]-d*dot(G[i],y);yr[i]=y[i]+r[i];}
    auto initial=integrate<18,3>(16,[&](V z){
        auto h=top(z);V tv{},s{},b{};
        for(int i=0;i<3;i++){tv[i]=th(h[i]);s[i]=1.-tv[i]*tv[i];}
        Ball w=d*dot(tv,y);array<Ball,18> out{};
        for(int i=0;i<3;i++) b[i]=w*r[i]*s[i];
        for(int i=0;i<3;i++) for(int j=0;j<3;j++){
            out[3*i+j]=b[i]*b[j];
            out[9+3*i+j]=r[j]*s[j]*(d*y[i]*s[i]-(i==j?2.*w*tv[i]:Ball()));
        }
        return out;
    });
    M D{}, A{};
    for(int i=0;i<3;i++)for(int j=0;j<3;j++){
        D[i][j]=initial[3*i+j]+Ball(0,5e-6);
        A[i][j]=initial[9+3*i+j]+Ball(0,5e-6);
    }
    for(int j=0;j<3;j++){
        Ball norm;for(int i=0;i<3;i++) norm=norm+A[i][j].mag();
        assert(norm.hi()<6.);
        for(int mask=0;mask<8;mask++){
            Ball vs;for(int i=0;i<3;i++)for(int a=0;a<3;a++)
                if((mask&(1<<i))&&(mask&(1<<a))) vs=vs+k[i][j]*D[i][a]*k[a][j]*d*d;
            assert(vs.hi()<.07*.07);
        }
        assert(D[j][j].hi()<.22);
    }
    auto lower=integrate<21,2>(256,[&](V z){
        V p={z[0],z[1],x6*z[0]+x8*z[1]},q{},s{},qm{};
        for(int i=0;i<3;i++){q[i]=th(p[i]);s[i]=1.-q[i]*q[i];}
        for(int i=0;i<3;i++)for(int a=0;a<3;a++)qm[i]=qm[i]+q[a]*A[a][i];
        array<Ball,21> out{};
        for(int j=0;j<3;j++){
            V l{};for(int i=0;i<3;i++)l[i]=s[i]*k[i][j];
            Ball mu=p[j]+d*dot(l,qm),variance;
            for(int i=0;i<3;i++)variance=variance+l[i]*dot(D[i],l);
            variance=d*d*variance;
            Ball tv=th(mu), mean=smooth(0,tv,variance), prime=smooth(1,tv,variance);
            for(int i=0;i<3;i++){out[3*i+j]=q[i]*(mean-q[j]);out[9+3*i+j]=d*l[i]*prime;}
            out[18+j]=1.-prime-2.*q[j]*mean+q[j]*q[j];
        }
        return out;
    });
    M tc{},coef{}; V var{},wn{},frozen{};
    for(int j=0;j<3;j++){
        V dc{};
        for(int i=0;i<3;i++){
            dc[i]=lower[3*i+j]+Ball(0,1.1e-6);
            coef[i][j]=d*(T[i][j]+dc[i])+lower[9+3*i+j]+Ball(0,1.1e-6);
        }
        auto sol=tsolve(dc);Ball tc_size,coef_size;
        for(int i=0;i<3;i++){
            tc[i][j]=sol[i];tc_size=tc_size+sol[i].mag();
            coef_size=coef_size+(r[i]*coef[i][j]).mag();
        }
        assert(tc_size.hi()<.1 && coef_size.hi()<1.4);
        var[j]=lower[18+j]+Ball(0,4.e-6)-dot(dc,sol);
        assert(var[j].hi()>0);
        wn[j]=dot(G[j],yr);frozen[j]=d*wn[j];
    }
    show("max allowed readout RMS",d*root(dot(wn,yr)));
    Ball readout_rms=d*root(dot(wn,yr));
    auto result=integrate<3,3>(32,[&](V z){
        auto h=top(z);V tv{},b{},out{};
        for(int i=0;i<3;i++)tv[i]=th(h[i]);
        Ball w=d*dot(tv,y),w2=d*dot(tv,yr);
        for(int i=0;i<3;i++)b[i]=w*r[i]*(1.-tv[i]*tv[i]);
        for(int j=0;j<3;j++){
            Ball mu=h[j];for(int i=0;i<3;i++)mu=mu+h[i]*tc[i][j]+b[i]*coef[i][j];
            out[j]=w2*th(mu);
        }
        return out;
    });
    Ball loss,baseline;
    for(int j=0;j<3;j++){
        Ball pred=result[j]+Ball(0,3e-5)+Ball(0,(readout_rms*.4*var[j].hi()).hi());
        show("trained coordinate",pred);
        loss=loss+(y[j]-pred)*(y[j]-pred)/50.;
        baseline=baseline+(y[j]-frozen[j])*(y[j]-frozen[j])/50.;
    }
    show("trained loss",loss);show("frozen loss",baseline);
    assert(loss.hi()<baseline.lo());
}

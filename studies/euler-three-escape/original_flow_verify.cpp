// Validated trajectory for the 6-wide original triplet. Build instructions in original_flow.md.
#include <algorithm>
#include <array>
#include <cmath>
#include <cfloat>
#include <cfenv>
#include <cstdio>
#include <cstdlib>
#include <stdexcept>
#include <utility>

#ifdef __FAST_MATH__
#error The interval inflation bounds require ordinary IEEE floating-point evaluation.
#endif
static_assert(LDBL_MANT_DIG==64 && LDBL_MAX_EXP==16384 && DBL_MANT_DIG==53,
              "This verifier targets binary64 and x86 extended precision.");
using Real=long double;
constexpr int n=6, dim=54, ord=10;
constexpr Real eps=8*LDBL_EPSILON;
extern "C" {
// Linux x86-64 ABI of libmpfr.so.6. Intervals use RNDD=3 and RNDU=2.
struct Mp {long prec; int sign; long exponent; unsigned long *data;};
void mpfr_init2(Mp*,long); int mpfr_set_ld(Mp*,Real,int);
Real mpfr_get_ld(const Mp*,int); int mpfr_tanh(Mp*,const Mp*,int);
int mpfr_exp(Mp*,const Mp*,int); void mpfr_clear(Mp*);
void dsyev_(char*,char*,int*,double*,int*,double*,double*,int*,int*);
void dpotrf_(char*,int*,double*,int*,int*);
}
Real trans(Real x,int mode,bool exponential=false){
    static Mp a,b; static bool init=false;
    if(!init){mpfr_init2(&a,128);mpfr_init2(&b,128);init=true;}
    mpfr_set_ld(&a,x,0);
    if(exponential)mpfr_exp(&b,&a,mode);else mpfr_tanh(&b,&a,mode);
    return mpfr_get_ld(&b,mode);
}
// Midpoint-radius intervals. eps exceeds seven full long-double machine epsilons.
struct I {
    Real m=0,r=0;
    I()=default; I(Real x):m(x){}
    I(Real x,Real y):m(x),r(y){}
};
Real mag(I x){return (std::abs(x.m)+x.r)*(1+eps)+1e-3500L;}
I operator+(I a,I b){Real m=a.m+b.m;return {m,(a.r+b.r+eps*std::abs(m))*(1+eps)+1e-3500L};}
I operator-(I a,I b){return a+I(-b.m,b.r);}
I operator*(I a,I b){Real m=a.m*b.m;return {m,(std::abs(a.m)*b.r+std::abs(b.m)*a.r+a.r*b.r+eps*std::abs(m))*(1+eps)+1e-3500L};}
I inverse_integer(int k){Real m=1.L/k;return {m,eps*std::abs(m)};}
I tanhf(I x){
    Real lo=trans(std::nextafter(x.m-x.r,-INFINITY),3);
    Real hi=trans(std::nextafter(x.m+x.r,INFINITY),2);
    Real mid=(lo+hi)/2;
    return {mid,std::max(hi-mid,mid-lo)*(1+eps)+eps*std::abs(mid)+1e-3500L};
}
using Vec=std::array<I,dim>;
using Col=std::array<I,3>;
using Grid=std::array<Col,n>;
struct Layer {Grid p,u,du,z,v,dv,q,b;Col r;};
const Col y{12,16,-20};
I X(int i,int j){return j==0 ? I(i==0): j==1 ? I(i==1):I(i==0?3:4)*inverse_integer(5);}
int ia(int i,int k){return 2*i+k;}
int iw(int i,int j){return 2*n+i*n+j;}
int io(int i){return dim-n+i;}
const I sixth=inverse_integer(6), third=inverse_integer(3);

using Coeff=std::array<Vec,ord+1>;
using Hist=std::array<Layer,ord+1>;
// Coefficient k of F(T); layer coefficients up to k-1 have already been evaluated.
void coeff(const Coeff& T,Hist& H,int k,Vec& update){
    Layer& h=H[k]; const Vec& t=T[k];
    for(int j=0;j<3;j++)for(int i=0;i<n;i++){
        h.p[i][j]=t[ia(i,0)]*X(0,j)+t[ia(i,1)]*X(1,j);
        if(!k) h.u[i][j]=tanhf(h.p[i][j]);
        else{ I a;for(int l=1;l<=k;l++)a=a+I(l)*H[l].p[i][j]*H[k-l].du[i][j]; h.u[i][j]=a*inverse_integer(k);}
        I a(k==0);for(int l=0;l<=k;l++)a=a-H[l].u[i][j]*H[k-l].u[i][j];h.du[i][j]=a;
    }
    for(int j=0;j<3;j++)for(int i=0;i<n;i++){
        I z;for(int l=0;l<=k;l++)for(int g=0;g<n;g++)z=z+T[l][iw(i,g)]*H[k-l].u[g][j];h.z[i][j]=z;
        if(!k)h.v[i][j]=tanhf(z);else{I a;for(int l=1;l<=k;l++)a=a+I(l)*H[l].z[i][j]*H[k-l].dv[i][j];h.v[i][j]=a*inverse_integer(k);}
        I a(k==0);for(int l=0;l<=k;l++)a=a-H[l].v[i][j]*H[k-l].v[i][j];h.dv[i][j]=a;
        I q;for(int l=0;l<=k;l++)q=q+T[l][io(i)]*H[k-l].dv[i][j];h.q[i][j]=q;
    }
    for(int j=0;j<3;j++){
        I f;for(int i=0;i<n;i++)for(int l=0;l<=k;l++)f=f+T[l][io(i)]*H[k-l].v[i][j];
        h.r[j]=(k==0?y[j]:I(0))-f*sixth;
    }
    for(int i=0;i<n;i++)for(int j=0;j<3;j++){
        I b;for(int l=0;l<=k;l++)for(int g=0;g<n;g++)b=b+T[l][iw(g,i)]*H[k-l].q[g][j];h.b[i][j]=b;
    }
    for(int i=0;i<n;i++){
        for(int g=0;g<2;g++){
            I a;
            for(int j=0;j<3;j++)for(int l=0;l<=k;l++)for(int m=0;m<=k-l;m++)
                a=a+H[l].b[i][j]*H[m].du[i][j]*H[k-l-m].r[j]*X(g,j);
            update[ia(i,g)]=a*third;
        }
        for(int g=0;g<n;g++){
            I a;
            for(int j=0;j<3;j++)for(int l=0;l<=k;l++)for(int m=0;m<=k-l;m++)
                a=a+H[l].q[i][j]*H[m].r[j]*H[k-l-m].u[g][j];
            update[iw(i,g)]=a*third*sixth;
        }
        I a;for(int j=0;j<3;j++)for(int l=0;l<=k;l++)a=a+H[l].v[i][j]*H[k-l].r[j];
        update[io(i)]=a*third;
    }
}
void series(const Vec& initial,Coeff& T,Hist& H,int order){
    T[0]=initial;
    for(int k=0;k<order;k++){Vec F;coeff(T,H,k,F);for(int i=0;i<dim;i++)T[k+1][i]=F[i]*inverse_integer(k+1);}
}
I scale(int i){return i>=2*n&&i<dim-n?I(1):I(std::sqrt(6.L),eps*3);}
I invscale(int i){return i>=2*n&&i<dim-n?I(1):I(1/std::sqrt(6.L),eps);}
// Bound the maximum symmetric-part eigenvalue throughout a convex coordinate
// box. LAPACK proposes a factor; its residual is checked explicitly below.
Real lognorm(const Vec& box){
    Coeff T{};Hist H{};Vec F;T[0]=box;coeff(T,H,0,F);
    std::array<std::array<I,dim>,dim> J{};double A[dim*dim];
    for(int j=0;j<dim;j++){T[1]={};T[1][j]=scale(j);coeff(T,H,1,F);
        for(int i=0;i<dim;i++)J[i][j]=F[i]*invscale(i);}
    Real er=0;
    for(int i=0;i<dim;i++){
        I row;
        for(int j=0;j<dim;j++){
            I a=(J[i][j]+J[j][i])*I(.5L);
            A[i+j*dim]=static_cast<double>(a.m);
            row=row+I(a.r)+I(std::abs(a.m-static_cast<Real>(A[i+j*dim])));
        }er=std::max(er,mag(row));
    }
    double c[dim*dim],eig[dim],work[8*dim];std::copy(A,A+dim*dim,c);
    int nref=dim,ld=dim,lwork=8*dim,info;char vec='N',low='L';
    dsyev_(&vec,&low,&nref,c,&ld,eig,work,&lwork,&info);if(info)throw std::runtime_error("eigensolve");
    double lam=eig[dim-1]+1e-6*(1+std::abs(eig[dim-1]));
    for(int j=0;j<dim;j++)for(int i=0;i<dim;i++)c[i+j*dim]=(i==j?lam:0)-A[i+j*dim];
    dpotrf_(&low,&nref,c,&ld,&info);if(info)throw std::runtime_error("chol");
    Real cert=0;
    for(int i=0;i<dim;i++){
        Real rowsum=0;
        for(int j=0;j<dim;j++){
            Real q=(i==j?lam:0.L)-static_cast<Real>(A[i+j*dim]),abs_sum=std::abs(q);
            for(int k=0;k<=std::min(i,j);k++){Real p=static_cast<Real>(c[i+k*dim])*c[j+k*dim];q-=p;abs_sum+=std::abs(p);}
            rowsum+=std::abs(q)+eps*dim*abs_sum+1e-3500L;
        }cert=std::max(cert,rowsum*(1+eps*dim));
    }
    return mag(I(lam)+I(er)+I(cert));
}
int main(int argc,char**argv){
    if(argc<3 || std::fegetround()!=FE_TONEAREST)return 2;
    int nsteps=std::atoi(argv[1]);Real h=std::strtold(argv[2],nullptr); bool adaptive=argc>3;
    Vec state{};for(auto& x:state){double v;if(std::scanf("%lf",&v)!=1)return 2;x=I(v);}
    Real error=1e-14L, t=0, L=0;
    for(int k=0;k<nsteps;k++){
        if(adaptive){if(t>=48)break; h=t<3?1.L/2048:(t<7?1.L/1024:1.L/256);}
        Coeff T{},U{};Hist H{},B{};series(state,T,H,ord);
        // Enclose both exact flows across the step by the integral equation.
        Vec box=state;
        for(int i=0;i<dim;i++)box[i].r=mag(scale(i))*error+1.5L*h*mag(T[1][i])+1e-14L;
        bool ok=false;
        for(int it=0;it<20;it++){
            U[0]=box;Vec F;coeff(U,B,0,F);ok=true;
            for(int i=0;i<dim;i++){
                Real target=mag(I(error)*scale(i)+I(h)*I(mag(F[i])));
                if(target>box[i].r){box[i].r=target*1.3L+1e-17L;ok=false;}
            }
            if(ok)break;
        }
        if(!ok){std::fprintf(stderr,"failed box %d\n",k);return 3;}
        Real mu=lognorm(box);series(box,U,B,ord);
        // Horner evaluation of orders 0..9 plus the enclosed tenth-order remainder.
        I e2;
        for(int i=0;i<dim;i++){
            I poly=T[ord-1][i];for(int l=ord-2;l>=0;l--)poly=poly*I(h)+T[l][i];
            I tail=U[ord][i];for(int l=0;l<ord;l++)tail=tail*I(h);
            I nxt=poly+tail;state[i]=I(nxt.m);
            I ei=I(nxt.r)*invscale(i);e2=e2+ei*ei;
        }
        Real local=std::sqrt(mag(e2))*(1+eps);
        error=mag(I(trans(mag(I(mu)*I(h)),2,true))*I(error)+I(local));
        t+=h;L+=h*mu;
        if(!std::isfinite(error)||error>0.1L){std::fprintf(stderr,"escaped %d t=%Lg e=%Lg mu=%Lg local=%Lg\n",k,t,error,mu,local);return 4;}
        if((k+1)%512==0||k+1==nsteps||t==48) {std::printf("t=%.8Lf e=%.8Le L=%.6Lf pubmu=%.5Lf local=%.3Le\n",t,error,L,mu,local);std::fflush(stdout);}
    }
    if(adaptive && t!=48){std::fprintf(stderr,"incomplete integration\n");return 5;}
    // Sylvester's criterion verifies the readout singular-value margin at the center.
    Coeff T{};Hist H{};Vec F;T[0]=state;coeff(T,H,0,F);I G[3][3]{};
    for(int j=0;j<3;j++)for(int k=0;k<3;k++){
        I a;for(int i=0;i<n;i++)a=a+H[0].v[i][j]*H[0].v[i][k];
        G[j][k]=a*sixth-(j==k?inverse_integer(100):I(0));
    }
    I m1=G[0][0], m2=m1*G[1][1]-G[0][1]*G[1][0];
    I m3=m2*G[2][2]+G[0][1]*G[1][2]*G[2][0]+G[0][2]*G[1][0]*G[2][1]
         -G[0][2]*G[1][1]*G[2][0]-G[0][0]*G[1][2]*G[2][1];
    I b2;for(int i=0;i<n;i++)for(int j=0;j<n;j++)b2=b2+state[iw(i,j)]*state[iw(i,j)];
    Real B=std::sqrt(mag(b2))*(1+eps);
    T[0]=state; for(int i=0;i<dim;i++)T[0][i].r=mag(I(error)*scale(i));
    coeff(T,H,0,F);I delta2;
    for(int j=0;j<3;j++)delta2=delta2+I(mag(H[0].r[j]))*I(mag(H[0].r[j]));
    Real delta=std::sqrt(mag(delta2))*(1+eps);
    I radius=inverse_integer(500);
    I sig=I(1)*inverse_integer(10)-I(1.733L)*(I(1)+I(B))*radius;
    I slack=(radius-I(error))*sig-I(2)*I(delta);
    std::printf("final t=%.9Lf e_upper=%.12Le delta_upper=%.12Le Wfro_upper=%.12Le\n",t,error,delta,B);
    std::printf("leading_minors_of_G_minus_I_over_100 lower %.9Le %.9Le %.9Le\n",m1.m-m1.r,m2.m-m2.r,m3.m-m3.r);
    std::printf("tail_radius=0.002 sigma_lower=%.9Le slack_lower=%.9Le\n",sig.m-sig.r,slack.m-slack.r);
    if(!(m1.m>m1.r && m2.m>m2.r && m3.m>m3.r && sig.m>sig.r && slack.m>slack.r))return 6;
    std::puts("PASS");
}

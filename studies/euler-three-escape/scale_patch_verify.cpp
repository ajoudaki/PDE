// Use the arithmetic and certified tanh implementation of the flow verifier.
#define main original_flow_verify_main
#include "original_flow_verify.cpp"
#undef main

// The center is a binary64 vector promoted exactly to extended precision.
// The rational coordinates of the moving unit input are evaluated at dyadic
// cell midpoints; throughout each cell the input has speed at most two.
I reciprocal_positive(I x) {
    Real low=std::nextafter(x.m-x.r,-INFINITY);
    Real high=std::nextafter(x.m+x.r,INFINITY);
    if(!(low>0)) throw std::runtime_error("reciprocal domain");
    low=std::nextafter(1/low,INFINITY);
    high=std::nextafter(1/high,-INFINITY);
    Real center=(high+low)/2;
    return {center,mag(I(std::max(low-center,center-high)))};
}

Real norm_upper(I squares) {
    return std::nextafter(std::sqrt(mag(squares)),INFINITY);
}

bool gram_test(const Grid& v, Real sigma) {
    I g[3][3];
    for(int j=0;j<3;j++)for(int k=0;k<3;k++){
        I sum;
        for(int i=0;i<n;i++) sum=sum+v[i][j]*v[i][k];
        g[j][k]=sum*sixth-(j==k?I(sigma)*I(sigma):I(0));
    }
    I m1=g[0][0], m2=m1*g[1][1]-g[0][1]*g[1][0];
    I det=m2*g[2][2]+g[0][1]*g[1][2]*g[2][0]+g[0][2]*g[1][0]*g[2][1]
           -g[0][2]*g[1][1]*g[2][0]-g[0][0]*g[1][2]*g[2][1];
    return m1.m>m1.r && m2.m>m2.r && det.m>det.r;
}

Real lower_singular(const Vec& state, Real u) {
    I a(u), inv=reciprocal_positive(I(1)+a*a);
    I x=(I(1)-a*a)*inv, z=I(2)*a*inv;
    Grid first{},v{};
    for(int i=0;i<n;i++){
        first[i][0]=tanhf(state[ia(i,0)]);
        first[i][1]=tanhf(state[ia(i,1)]);
        first[i][2]=tanhf(state[ia(i,0)]*x+state[ia(i,1)]*z);
    }
    for(int i=0;i<n;i++)for(int j=0;j<3;j++){
        I sum;
        for(int k=0;k<n;k++) sum=sum+state[iw(i,k)]*first[k][j];
        v[i][j]=tanhf(sum);
    }
    unsigned low=0, high=1<<24;
    while(high-low>1){
        unsigned mid=(low+high)/2;
        if(gram_test(v,std::ldexp(Real(mid),-24))) low=mid; else high=mid;
    }
    return std::ldexp(Real(low),-24);
}

int main() {
    if(std::fegetround()!=FE_TONEAREST) return 2;
    Vec state{};
    for(I& entry:state){
        double v;
        if(std::scanf("%lf",&v)!=1 || !std::isfinite(v)) return 2;
        entry=I(v);
    }
    I asum,wsum;
    for(int i=0;i<2*n;i++) asum=asum+state[i]*state[i];
    for(int i=2*n;i<dim-n;i++) wsum=wsum+state[i]*state[i];
    for(int i=dim-n;i<dim;i++) if(state[i].m!=0) return 2;
    Real A=norm_upper(asum), W=norm_upper(wsum);
    // K bounds movement of the normalized second-feature matrix in the
    // metric. C bounds its derivative with respect to the unit-input parameter.
    Real K=norm_upper(I(3)*(I(1)+I(W)*I(W)));
    Real C=mag(I(2)*I(W)*I(A)*invscale(0));
    std::printf("A_fro_upper=%.12Le W_fro_upper=%.12Le K_upper=%.12Le C_upper=%.12Le\n",A,W,K,C);
    for(int j:{3,4,5,0}){
        int cells=j?256:1;
        Real half=j?std::ldexp(1.L,-j):0, cellhalf=half/cells, rank=1;
        for(int i=0;i<cells;i++){
            Real u=.5L-half+(2*i+1)*cellhalf;
            rank=std::min(rank,lower_singular(state,u));
        }
        I at_start=I(rank)-I(C)*I(cellhalf);
        Real low=std::floor(std::ldexp(at_start.m-at_start.r,20))*0x1p-20L;
        I rounding_check=at_start-I(low);
        if(rounding_check.m<=rounding_check.r) low-=0x1p-20L;
        if(!(low>0)) {std::printf("j=%d INCONCLUSIVE\n",j);continue;}
        // Quantize constants to get standalone decimal/hex rational bounds.
        Real radius=std::floor(std::ldexp(low/(2*K),24))*0x1p-24L;
        I sigma=I(low)-I(K)*I(radius);
        I cap=(I(radius)-I(0x1p-40L))*sigma;
        // Compare against 1.02 sqrt(50) s, upper bounded by 7.22 s.
        Real s=std::floor(std::ldexp((cap.m-cap.r)/7.22L,28))*0x1p-28L;
        I gap=cap-I(722)*inverse_integer(100)*I(s);
        bool pass=gap.m>gap.r && s>0 && sigma.m>sigma.r;
        std::printf("j=%d cells=%d sigma_initial=%La radius=%La s_max=%La numerator_over_2^28=%lld margin_lower=%.8Le %s\n",j,cells,low,radius,s,(long long)std::ldexp(s,28),gap.m-gap.r,pass?"PASS":"INCONCLUSIVE");
        if(!pass) return 3;
    }
}

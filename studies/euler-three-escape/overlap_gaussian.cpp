// Verified width-first cross moments from the first hidden update at h=3/100.
// Build from the repository root using the command in overlap_gaussian.md.
#define main original_flow_verifier_main
#include "original_flow_verify.cpp"
#undef main

namespace overlap {
using Row = std::array<I,3>;
using Mat = std::array<Row,3>;
using Tensor = std::array<Mat,3>;
const Row d{3,4,-5};
const I eta=inverse_integer(50), t=eta*eta;
const I rho3=I(3)*inverse_integer(5), rho4=I(4)*inverse_integer(5);
const Mat input_gram{{Row{1,0,rho3},Row{0,1,rho4},Row{rho3,rho4,1}}};
constexpr int radius=54, count=2*radius+1;
constexpr Real step=3.L/16;

I inflate(I a,Real rad) {return a+I(0,rad);}
I from_ends(Real lo,Real hi) {
    Real mid=(lo+hi)/2;
    return {mid,std::max(mid-lo,hi-mid)*(1+eps)+eps*std::abs(mid)+1e-3500L};
}
I divide(I a,I b) {
    Real lo=std::nextafter(b.m-b.r,-INFINITY), hi=std::nextafter(b.m+b.r,INFINITY);
    if (!(lo>0)) throw std::runtime_error("nonpositive denominator");
    return a*from_ends(std::nextafter(1/hi,-INFINITY),std::nextafter(1/lo,INFINITY));
}
I root(I a) {
    Real lo=std::max(0.L,std::nextafter(a.m-a.r,-INFINITY));
    Real hi=std::nextafter(a.m+a.r,INFINITY);
    if(!(hi>=lo)) throw std::runtime_error("square root");
    return from_ends(std::nextafter(std::sqrt(lo),-INFINITY),std::nextafter(std::sqrt(hi),INFINITY));
}
I dot(const Row& a,const Row& b) {
    I value;
    for(int j=0;j<3;j++) value=value+a[j]*b[j];
    return value;
}
I quadratic(const Row& a,const Mat& M) {
    Row Ma;
    for(int j=0;j<3;j++) Ma[j]=dot(M[j],a);
    return dot(a,Ma);
}
I minimum_eigenvalue(const Mat& M, const Row& trial){
    // Prove a lower bound via positive leading minors of M-lambda*I.
    // Every update of lo verifies positivity; hi need not bound an eigenvalue.
    Real lo=0,hi=1;
    bool passed=false;
    for(int k=0;k<36;k++){
        Real mid=(lo+hi)/2;
        Mat v=M;
        for(int a=0;a<3;a++) v[a][a]=v[a][a]-I(mid);
        I minor=v[0][0]*v[1][1]-v[0][1]*v[1][0];
        I det=minor*v[2][2] + v[0][1]*v[1][2]*v[2][0]
              + v[0][2]*v[1][0]*v[2][1]-v[0][2]*v[1][1]*v[2][0]
              - v[0][0]*v[1][2]*v[2][1];
        if(v[0][0].m>v[0][0].r && minor.m>minor.r && det.m>det.r){lo=mid;passed=true;}
        else hi=mid;
    }
    if(!passed) throw std::runtime_error("no positive eigenvalue lower bound");
    I quotient=divide(quadratic(trial,M),dot(trial,trial));
    return from_ends(lo,mag(quotient));
}
struct Grid1 {
    std::array<Real,count> x{};
    std::array<I,count> p{};
    Grid1() {
        I total;
        for(int k=0;k<count;k++){
            x[k]=(k-radius)*step;
            Real arg=-x[k]*x[k]/2;
            p[k]=from_ends(trans(arg,3,true),trans(arg,2,true));
            total=total+p[k];
        }
        for(I& v:p) v=divide(v,total);
    }
};
// Uniform deterministic discretization error is < 4e-10 times the
// supremum on any one-coordinate strip. See the accompanying derivation.
I integral(I quadrature,Real strip_bound){return inflate(quadrature,5e-10L*strip_bound);}
void show(const char* name,int i,int j,I value){
    // Decimal printing gets a separate 2e-12 cushion at each endpoint.
    std::printf("%s,%d,%d,%.12Lf,%.12Lf\n",name,i+1,j+1,
                value.m-value.r-2e-12L,value.m+value.r+2e-12L);
}

int run(){
    if(std::fegetround()!=FE_TONEAREST) return 2;
    Grid1 grid;
    Mat Q{}, K{}, R{}, B{}, gate_upper{}, v_gateprime{}, gate_lower{};
    Tensor v_gate_u{};
    const auto lower_grid=[&](auto func){
        for(int i=0;i<count;i++) for(int j=0;j<count;j++){
            Row H{tanhf(I(grid.x[i])),tanhf(I(grid.x[j])),
                  tanhf(rho3*I(grid.x[i])+rho4*I(grid.x[j]))};
            Row gate;
            for(int a=0;a<3;a++) gate[a]=I(1)-H[a]*H[a];
            func(H,gate,grid.p[i]*grid.p[j]);
        }
    };
    lower_grid([&](const Row& H,const Row& g,I p){
        for(int a=0;a<3;a++) for(int b=0;b<3;b++){
            Q[a][b]=Q[a][b]+p*H[a]*H[b];
            gate_lower[a][b]=gate_lower[a][b]+p*g[a]*g[b];
        }
    });
    for(int a=0;a<3;a++) for(int b=0;b<3;b++){
        Q[a][b]=integral(Q[a][b],1);
        gate_lower[a][b]=integral(gate_lower[a][b],4);
    }
    // Equal variances, and independence of the first two initial features.
    Q[1][0]=Q[0][1]=I(0);
    Q[1][1]=Q[2][2]=Q[0][0];
    const I s=root(Q[0][0]), c1=divide(Q[2][0],s), c2=divide(Q[2][1],s);
    I rem=Q[2][2]-c1*c1-c2*c2;
    if(!(rem.m>rem.r)) throw std::runtime_error("initial covariance");
    const I c3=root(rem);
    for(I c:{s,c1,c2,c3}) if(mag(c)>1) throw std::runtime_error("analytic strip");
    for(int i=0;i<count;i++) for(int j=0;j<count;j++){
        Row V{tanhf(s*I(grid.x[i])),tanhf(s*I(grid.x[j])),I(0)};
        I base=c1*I(grid.x[i])+c2*I(grid.x[j]), pij=grid.p[i]*grid.p[j];
        for(int k=0;k<count;k++){
            V[2]=tanhf(base+c3*I(grid.x[k]));
            I A=dot(d,V), p=pij*grid.p[k];
            Row g,gp,U;
            for(int a=0;a<3;a++){
                g[a]=I(1)-V[a]*V[a]; gp[a]=I(-2)*V[a]*g[a]; U[a]=A*g[a];
            }
            for(int a=0;a<3;a++) for(int b=0;b<3;b++){
                K[a][b]=K[a][b]+p*V[a]*V[b];
                R[a][b]=R[a][b]+p*U[a]*U[b];
                I gates=g[a]*g[b];
                gate_upper[a][b]=gate_upper[a][b]+p*gates;
                v_gateprime[a][b]=v_gateprime[a][b]+p*V[a]*gp[b];
                B[a][b]=B[a][b]+p*(d[a]*gates+(a==b?A*gp[b]:I(0)));
                for(int l=0;l<3;l++)
                    v_gate_u[a][b][l]=v_gate_u[a][b][l]+p*V[a]*g[b]*U[l];
            }
        }
    }
    Row Kd, residual;
    for(int a=0;a<3;a++) for(int b=0;b<3;b++){
        K[a][b]=integral(K[a][b],1); R[a][b]=integral(R[a][b],576);
        B[a][b]=integral(B[a][b],68);
        if(mag(B[a][b])>4) throw std::runtime_error("B strip bound");
        gate_upper[a][b]=integral(gate_upper[a][b],4);
        v_gateprime[a][b]=integral(v_gateprime[a][b],4);
        for(I& value:v_gate_u[a][b]) value=integral(value,48);
    }
    for(int a=0;a<3;a++){Kd[a]=dot(K[a],d); residual[a]=d[a]-eta*Kd[a];}
    Real residual_l1=mag(I(mag(residual[0]))+I(mag(residual[1]))+I(mag(residual[2])));
    if(residual_l1>13) throw std::runtime_error("residual strip bound");
    for(auto& row:R) for(I entry:row) if(mag(entry)>1) throw std::runtime_error("R strip bound");

    Mat first{}, initial_first{}; Row D2{}; I lower_mean_launch,lower_noise_launch,middle_launch;
    for(int a=0;a<3;a++) for(int b=0;b<3;b++)
        middle_launch=middle_launch+d[a]*d[b]*Q[a][b]*R[a][b];
    lower_grid([&](const Row& H,const Row& g,I p){
        Row m{};
        for(int a=0;a<3;a++) for(int b=0;b<3;b++) m[a]=m[a]+H[b]*B[b][a];
        for(int a=0;a<3;a++){
            Row c,initial_c;
            for(int b=0;b<3;b++){
                I factor=p*d[a]*d[b]*input_gram[a][b]*g[a]*g[b];
                lower_mean_launch=lower_mean_launch+factor*m[a]*m[b];
                lower_noise_launch=lower_noise_launch+factor*R[a][b];
                c[b]=input_gram[a][b]*residual[b]*g[b];
                initial_c[b]=input_gram[a][b]*d[b]*g[b];
            }
            I mean=dot(c,m);
            I initial_mean=dot(initial_c,m);
            D2[a]=D2[a]+p*(mean*mean+quadratic(c,R));
            for(int j=0;j<3;j++){
                first[a][j]=first[a][j]+p*g[a]*H[j]*mean;
                initial_first[a][j]=initial_first[a][j]+p*g[a]*H[j]*initial_mean;
            }
        }
    });
    lower_mean_launch=integral(lower_mean_launch,82944);
    lower_noise_launch=integral(lower_noise_launch,576);
    Mat dC{}, L{}, dV{}, Hb{}, Vb{}, bb{}, initial_L{}, launch{};
    for(int a=0;a<3;a++){
        D2[a]=integral(D2[a],98100); // (26*12)^2 + 26^2
        I D=root(D2[a]);
        for(int j=0;j<3;j++){
            first[a][j]=integral(first[a][j],624);
            initial_first[a][j]=integral(initial_first[a][j],576);
            dC[a][j]=inflate(t*first[a][j],mag(I(.5L)*t*t*D2[a]));
            Hb[j][a]=Q[a][j]+dC[a][j];
            I gated=inflate(gate_lower[a][j],mag(t*D));
            L[a][j]=t*residual[j]*(Hb[j][a]+input_gram[a][j]*gated);
            initial_L[a][j]=d[j]*(Q[a][j]+input_gram[a][j]*gate_lower[a][j]);
        }
    }
    Real readout_bound=0;
    for(int j=0;j<3;j++) readout_bound=mag(I(readout_bound)+I(mag(d[j]+residual[j])));
    I dV_norm_bound,delta_trace;
    for(int a=0;a<3;a++){
        I delta=t*root(D2[a])+root(quadratic(L[a],R));
        delta_trace=delta_trace+delta*delta;
        dV_norm_bound=dV_norm_bound+I(mag(d[a]))*delta;
        for(int i=0;i<3;i++){
            I linear=dC[a][i]*gate_upper[i][a]+dC[a][a]*v_gateprime[i][a]+dot(L[a],v_gate_u[i][a]);
            dV[i][a]=inflate(linear,mag(I(.5L)*delta*delta));
            launch[i][a]=initial_first[a][i]*gate_upper[i][a]
                         +initial_first[a][a]*v_gateprime[i][a]+dot(initial_L[a],v_gate_u[i][a]);
            Vb[i][a]=K[i][a]+dV[i][a];
            I stationary=I(2)*R[i][a];
            for(int j=0;j<3;j++) stationary=stationary-eta*Kd[j]*v_gate_u[j][a][i];
            bb[i][a]=t*inflate(stationary,mag(I(readout_bound)*root(R[i][i])*delta));
        }
    }
    std::puts("quantity,initial_column,trained_column,lower,upper");
    for(int i=0;i<3;i++) for(int j=0;j<3;j++){
        show("H1_H2",i,j,Hb[i][j]); show("V1_V2",i,j,Vb[i][j]);
        show("b1_b2",i,j,bb[i][j]); show("V1_deltaV",i,j,dV[i][j]);
        show("V_cross_launch",i,j,launch[i][j]);
    }
    show("target_cross_change",0,0,quadratic(d,dV));
    show("target_frozen_gram",0,0,quadratic(d,K));
    I lower_gram=quadratic(d,K)+I(2)*quadratic(d,dV);
    show("target_inverse_free_gram",0,0,lower_gram);
    show("target_trained_gram",0,0,lower_gram+from_ends(0,mag(dV_norm_bound*dV_norm_bound)));
    show("uniform_launch_coefficient",0,0,middle_launch+lower_mean_launch+lower_noise_launch);
    show("launch_train",0,0,middle_launch);
    show("launch_transpose_mean",0,0,lower_mean_launch);
    show("launch_transpose_noise",0,0,lower_noise_launch);
    Mat Lv,Ltot,S1,middle0;
    for(int a=0;a<3;a++) for(int b=0;b<3;b++){
        Lv[a][b]=K[a][b]+dV[a][b]+dV[b][a];
        middle0[a][b]=Q[a][b]*R[a][b];
        I initial_middle=t*middle0[a][b];
        S1[a][b]=K[a][b]+initial_middle;
        Ltot[a][b]=Lv[a][b]+Hb[a][b]*bb[a][b]+Hb[b][a]*bb[b][a]-initial_middle;
    }
    Row trial{K[0][2],K[1][2],I(0)-root(K[0][2]*K[0][2]+K[1][2]*K[1][2])};
    show("initial_readout_eigengap",0,0,I(0)-trial[2]);
    show("weakest_gram_launch",0,0,divide(I(2)*quadratic(trial,launch),dot(trial,trial)));
    show("weakest_middle_launch",0,0,divide(quadratic(trial,middle0),dot(trial,trial)));
    I lambda_Lv=minimum_eigenvalue(Lv,trial);
    show("lambda_min_initial_G",0,0,minimum_eigenvalue(K,trial));
    show("lambda_min_trained_G",0,0,lambda_Lv+from_ends(0,mag(delta_trace)));
    show("lambda_min_initial_U1",0,0,minimum_eigenvalue(S1,trial));
    show("lambda_min_trained_L",0,0,minimum_eigenvalue(Ltot,trial));
    return 0;
}
}
int main(){return overlap::run();}

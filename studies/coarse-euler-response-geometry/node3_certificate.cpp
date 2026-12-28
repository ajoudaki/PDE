// Third-node trial defect. Uses the ball, quadrature, and two-step definitions
// from trained_certificate.cpp; the source integrand also records four moments.
// C++ gives main an implicit return. The renamed, unused upstream entry
// point has the same body and is excluded from the calculation.
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main trained_two_step_main
#include "trained_certificate.cpp"
#undef main
#pragma GCC diagnostic pop

Ball upper_root(Ball b) {
    return root(Ball(std::max(1e-100,b.hi())));
}
Ball norm_upper(const V& x) {
    Ball v;
    for(auto z:x) v=v+Ball(z.mag())*Ball(z.mag());
    return upper_root(v);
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
    auto lower=integrate<31,2>(256,[&](V z){
        V p={z[0],z[1],x6*z[0]+x8*z[1]},q{},s{},qm{};
        for(int i=0;i<3;i++){q[i]=th(p[i]);s[i]=1.-q[i]*q[i];}
        for(int i=0;i<3;i++)for(int a=0;a<3;a++)qm[i]=qm[i]+q[a]*A[a][i];
        array<Ball,31> out{};
        for(int j=0;j<3;j++){
            V l{};for(int i=0;i<3;i++)l[i]=s[i]*k[i][j];
            Ball mu=p[j]+d*dot(l,qm),variance;
            for(int i=0;i<3;i++)variance=variance+l[i]*dot(D[i],l);
            variance=d*d*variance;
            Ball tv=th(mu), mean=smooth(0,tv,variance), prime=smooth(1,tv,variance);
            for(int i=0;i<3;i++){out[3*i+j]=q[i]*(mean-q[j]);out[9+3*i+j]=d*l[i]*prime;}
            out[18+j]=1.-prime-2.*q[j]*mean+q[j]*q[j];
            Ball shift=d*dot(l,qm), shift2=shift*shift;
            Ball cross=d*dot(l,D[j]), uj=qm[j], uj2=uj*uj;
            out[21+j]=shift2*shift2+6.*shift2*variance+3.*variance*variance;
            out[24+j]=shift2*(uj2+D[j][j])+variance*(uj2+D[j][j])
                     +4.*shift*uj*cross+2.*cross*cross;
            out[27+j]=shift2+variance;
        }
        V signed_rank{};
        for(int i=0;i<3;++i) signed_rank[i]=s[i]*dot(q,D[i]);
        for(int j=0;j<3;++j){
            Ball val=dot(signed_rank,k[j]);
            out[30]=out[30]+val*val;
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
    // Conditional mean and variance of delta h = h2-h0 on a target row.
    auto target=integrate<9,3>(32,[&](V z){
        auto h=top(z);V tv{},b{};array<Ball,9> out{};
        for(int i=0;i<3;i++) tv[i]=th(h[i]);
        Ball w=d*dot(tv,y);
        for(int i=0;i<3;i++) b[i]=w*r[i]*(1.-tv[i]*tv[i]);
        for(int j=0;j<3;j++){
            Ball m;
            for(int i=0;i<3;++i) m=m+h[i]*tc[i][j]+b[i]*coef[i][j];
            Ball m2=m*m;
            out[j]=m2+var[j];
            out[3+j]=m2*m2+6.*m2*var[j]+3.*var[j]*var[j];
            out[6+j]=w*w*(m2+var[j]);
        }
        return out;
    });
    Ball dnorm2;
    for(int j=0;j<3;++j) dnorm2=dnorm2+D[j][j];
    Ball b1=upper_root(dnorm2);
    Ball q0=upper_root(t+upper_root(u*u+v*v));
    Ball v0=upper_root(g+upper_root(g13*g13+g23*g23));
    V f1{}, g_f1{}, two_res{}, trial_diff{}, bdiff{}, p4{}, product{}, p2{}, qr{}, h2{}, h4{}, rank_d{};
    const V f2={Ball(.0153,1e-15),Ball(.0128,1e-15),Ball(-.0197,1e-15)};
    const V trial1={Ball(.0071,1e-15),Ball(.0057,1e-15),Ball(-.0088,1e-15)};
    const V trial3={Ball(.0256,1e-15),Ball(.0238,1e-15),Ball(-.0377,1e-15)};
    const V prediction2={Ball(.015252695,.000082156),Ball(.012843115,.000091026),Ball(-.01969186,.000102491)};
    V gy{};for(int i=0;i<3;++i) {gy[i]=dot(G[i],y);f1[i]=d*gy[i];}
    for(int i=0;i<3;++i) g_f1[i]=dot(G[i],f1);
    Ball diff_w=d*upper_root(dot(f1,g_f1)), w1=d*upper_root(dot(y,gy));
    V center{};
    for(int j=0;j<3;++j){
        p4[j]=upper_root(lower[21+j]+Ball(0,1e-9));
        product[j]=Ball(.77,1e-15)*upper_root(lower[24+j]+Ball(0,1e-9));
        p2[j]=upper_root(lower[27+j]+Ball(0,1e-9));
        qr[j]=upper_root(lower[18+j]+Ball(0,4e-6));
        h2[j]=upper_root(target[j]+Ball(0,1e-8));
        h4[j]=upper_root(target[3+j]+Ball(0,1e-8));
        Ball wh=upper_root(target[6+j]+Ball(0,1e-8));
        two_res[j]=y[j]-f2[j];
        trial_diff[j]=1.5*f1[j]-trial1[j]-f2[j];
        Ball true_r2=y[j]-prediction2[j];
        bdiff[j]=true_r2.mag()*diff_w+2.*(true_r2-r[j]).mag()*w1
                 +2.*r[j].mag()*Ball(.77,1e-15)*wh;
        Ball col;
        for(int i=0;i<3;++i) col=col+D[i][j].mag();
        rank_d[j]=col*p2[j];
        center[j]=1.5*(3.*prediction2[j]-2.*frozen[j])-trial3[j];
    }
    Ball b_error=norm_upper(bdiff), p_terms=norm_upper(product);
    Ball rank_norm=upper_root(lower[30]+Ball(0,1e-9))+2.*Ball(.77,1e-15)*norm_upper(rank_d);
    Ball p_error=d*2.*(2.*p_terms+2.*b_error)+2.*d*d*rank_norm+2.*d*d*q0*b1*b_error;
    Ball q_error=p_error+3.*Ball(.77,1e-15)*norm_upper(p4);
    Ball q_delta=norm_upper(qr), h_delta=norm_upper(h2);
    Ball q2=q0+q_delta, q3=q0+3.*q_delta+q_error;
    Ball h_error=2.*q_error+3.*d*b1*q0*(q_error+2.*q_delta)
                +d*(b_error*q2+2.*b1*q_delta)*q3;
    Ball v3=v0+3.*h_delta+h_error;
    Ball w_error=d*(h_delta*norm_upper(two_res)+v0*norm_upper(trial_diff));
    Ball residual=norm_upper(center)+1.5*readout_rms*(h_error+3.*Ball(.77,1e-15)*norm_upper(h4))
                 +v3*w_error;
    show("RMS first preactivation increment fourth moment vector bound",norm_upper(p4));
    show("RMS first activation increment bound",q_delta);
    show("RMS second preactivation increment bound",h_delta);
    show("RMS second preactivation increment fourth moment vector bound",norm_upper(h4));
    show("RMS weighted derivative product bound",p_terms);
    show("RMS signed D term bound",rank_norm);
    show("RMS initial backward block bound",b1);
    show("RMS third trial feature operator bound",v3);
    V residual3{},fourth_diff{};
    for(int i=0;i<3;++i) {
        residual3[i]=y[i]-trial3[i];
        fourth_diff[i]=2.*f1[i]-trial1[i]-f2[i]-trial3[i];
    }
    Ball fourth_w=d*(h_delta*norm_upper(two_res)+(3.*h_delta+h_error)*norm_upper(residual3)
                     +v0*norm_upper(fourth_diff));
    show("fourth trial unsigned readout upper estimate",fourth_w);
    show("cost of fourth trial estimator even with initial feature operator norm",v0*fourth_w);
    show("RMS b2-2b1 bound",b_error);
    show("first-layer preactivation second difference bound",p_error);
    show("first activation second difference bound",q_error);
    show("second preactivation second difference bound",h_error);
    show("third trial readout deviation bound",w_error);
    show("third trial signed center norm bound",norm_upper(center));
    show("upper bound on norm of D3",residual);
    assert(residual.hi()<.131);
}

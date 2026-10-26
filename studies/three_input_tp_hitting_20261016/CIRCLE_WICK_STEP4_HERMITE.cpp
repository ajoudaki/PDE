// Exact conditional Gaussian/Hermite contraction for lower population step 4.
// See WICK_STEP4_DESIGN.md. All polynomial arithmetic uses long double.
#include <algorithm>
#include <array>
#include <atomic>
#include <chrono>
#include <cmath>
#include <cstddef>
#include <vector>

using Real = long double;
using Powers = std::array<int, 3>;
struct ProductTerm { int first, second, output; Real coefficient; };

struct HermiteTables {
    std::vector<Powers> powers;
    std::array<Real, 84> factorial{};
    std::vector<ProductTerm> square, low_product;
    int linear[3]{};
    static int fact(int n) { int v=1; for(int i=2;i<=n;++i) v*=i; return v; }
    static int choose(int n,int k) { return fact(n)/(fact(k)*fact(n-k)); }
    int index(Powers a) const {
        for(int i=0;i<84;++i) if(powers[i]==a) return i;
        return -1;
    }
    HermiteTables() {
        for(int degree=0;degree<=6;++degree)
            for(int i=0;i<=degree;++i)
                for(int j=0;j<=degree-i;++j)
                    powers.push_back({i,j,degree-i-j});
        for(int a=0;a<84;++a)
            factorial[a]=fact(powers[a][0])*fact(powers[a][1])*fact(powers[a][2]);
        for(int k=0;k<3;++k) { Powers p{}; p[k]=1; linear[k]=index(p); }
        for(int a=0;a<20;++a) for(int b=0;b<20;++b) {
            const auto &p=powers[a], &q=powers[b];
            for(int i=0;i<=std::min(p[0],q[0]);++i)
            for(int j=0;j<=std::min(p[1],q[1]);++j)
            for(int k=0;k<=std::min(p[2],q[2]);++k) {
                Powers contraction{i,j,k}, output{};
                Real coefficient=1;
                for(int axis=0;axis<3;++axis) {
                    int c=contraction[axis];
                    coefficient*=choose(p[axis],c)*choose(q[axis],c)*fact(c);
                    output[axis]=p[axis]+q[axis]-2*c;
                }
                int at=index(output);
                if(a<=b) square.push_back({a,b,at,coefficient*(a==b?1:2)});
                if(at<10) low_product.push_back({a,b,at,coefficient});
            }
        }
    }
};

struct Parameters {
    const Real *xroot, *R1, *R2, *R3, *alpha, *beta, *D30, *D32;
    Real kappa2, kappa3;
    const Real *root_u, *coefficient_uv, *root_v, *coefficient_uw;
    const Real *coefficient_vw, *root_w, *innovation_w;
    explicit Parameters(const Real *p) {
        xroot=p; p+=6; R1=p;p+=9; R2=p;p+=9; R3=p;p+=9;
        alpha=p;p+=9; beta=p;p+=9; D30=p;p+=9; D32=p;p+=9;
        kappa2=*p++; kappa3=*p++;
        root_u=p;p+=9; coefficient_uv=p;p+=9; root_v=p;p+=9;
        coefficient_uw=p;p+=9; coefficient_vw=p;p+=9; root_w=p;p+=9;
        innovation_w=p;
    }
};

static inline Real dot3(const Real *a,const Real *b) {
    return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
}

// Coefficients of (mean_a+linear_a.e)*(mean_b+linear_b.e), degree <=2.
static inline void affine_product(Real mean_a,const Real *linear_a,
                                  Real mean_b,const Real *linear_b,
                                  Real *out,const HermiteTables &table) {
    out[0]=mean_a*mean_b+dot3(linear_a,linear_b);
    for(int i=1;i<10;++i) {
        auto p=table.powers[i];
        if(p[0]+p[1]+p[2]==1) {
            int axis=p[0]?0:(p[1]?1:2);
            out[i]=mean_a*linear_b[axis]+mean_b*linear_a[axis];
        } else {
            int first=-1,second=-1;
            for(int axis=0;axis<3;++axis) for(int j=0;j<p[axis];++j)
                if(first<0) first=axis; else second=axis;
            out[i]=linear_a[first]*linear_b[second];
            if(first!=second) out[i]+=linear_a[second]*linear_b[first];
        }
    }
}

// Output blocks: cross04[9], cross24[9], cross34[9], covariance44[9],
// E[xi_U Q^2][9], E[xi_V Q^2][9], E[xi_W Q^2][9].
// Matrix cross/score blocks have source/history row and new-output column.
static void node_contract(const Real *xi_x,const Real *xi_u,
                          const Parameters &p,const HermiteTables &table,Real *out) {
    Real X[3]{}, U[3]{}, Vmean[3]{}, Wmean[3]{}, P[3]{}, e2[3]{}, e0[3]{};
    for(int a=0;a<3;++a) {
        X[a]=p.xroot[2*a]*xi_x[0]+p.xroot[2*a+1]*xi_x[1];
        U[a]=dot3(p.root_u+3*a,xi_u);
        for(int k=0;k<3;++k) {
            Vmean[a]+=p.coefficient_uv[3*k+a]*xi_u[k];
            Wmean[a]+=p.coefficient_uw[3*k+a]*xi_u[k];
        }
    }
    Real first[3]{};
    for(int b=0;b<3;++b) {
        Real e1=0;
        for(int c=0;c<3;++c) e1+=p.alpha[3*b+c]*X[c]*X[c]/3;
        first[b]=X[b]*(U[b]+e1);
    }
    for(int a=0;a<3;++a) P[a]=X[a]+dot3(p.R1+3*a,first);
    for(int b=0;b<3;++b) for(int c=0;c<3;++c) {
        e2[b]+=p.beta[3*b+c]*X[c]*X[c]/3;
        e0[b]+=(p.D30[3*b+c]*X[c]*X[c]+p.D32[3*b+c]*P[c]*P[c])/3;
    }
    Real mean3[3]{}, linear3[3][3]{};
    for(int a=0;a<3;++a) {
        mean3[a]=P[a];
        for(int b=0;b<3;++b) {
            mean3[a]+=p.R2[3*a+b]*P[b]*(Vmean[b]+e2[b]+p.kappa2*P[b]*P[b]);
            for(int k=0;k<3;++k)
                linear3[a][k]+=p.R2[3*a+b]*P[b]*p.root_v[3*b+k];
        }
    }
    // H<=3 coefficients of conditional mean Q=P4. The newest innovation is W.
    Real mean4[3][20]{};
    for(int a=0;a<3;++a) {
        mean4[a][0]=mean3[a];
        for(int k=0;k<3;++k) mean4[a][table.linear[k]]=linear3[a][k];
    }
    for(int b=0;b<3;++b) {
        Real linear_w[3]{};
        for(int k=0;k<3;++k) linear_w[k]=p.coefficient_vw[3*k+b];
        Real product[10]{};
        affine_product(mean3[b],linear3[b],Wmean[b]+e0[b],linear_w,product,table);
        Real sigma=dot3(linear3[b],linear3[b]);
        Real cubic[20]{};
        cubic[0]=mean3[b]*mean3[b]*mean3[b]+3*mean3[b]*sigma;
        for(int i=1;i<20;++i) {
            auto power=table.powers[i];
            int degree=power[0]+power[1]+power[2];
            Real monomial=1;
            for(int k=0;k<3;++k) for(int j=0;j<power[k];++j) monomial*=linear3[b][k];
            if(degree==1) cubic[i]=3*(mean3[b]*mean3[b]+sigma)*monomial;
            else if(degree==2) cubic[i]=6*mean3[b]*monomial/table.factorial[i];
            else cubic[i]=6*monomial/table.factorial[i];
        }
        for(int a=0;a<3;++a) for(int i=0;i<20;++i)
            mean4[a][i]+=p.R3[3*a+b]*(p.kappa3*cubic[i]+(i<10?product[i]:0));
    }
    Real p3products[3][3][10]{};
    for(int a=0;a<3;++a) for(int b=0;b<3;++b)
        affine_product(mean3[a],linear3[a],mean3[b],linear3[b],p3products[a][b],table);
    Real variance4[3][3][10]{};
    for(int a=0;a<3;++a) for(int b=a;b<3;++b) {
        for(int i=0;i<3;++i) for(int j=0;j<3;++j) {
            Real coefficient=p.R3[3*a+i]*p.R3[3*b+j]*p.innovation_w[3*i+j];
            for(int k=0;k<10;++k) variance4[a][b][k]+=coefficient*p3products[i][j][k];
        }
        if(a!=b) for(int k=0;k<10;++k) variance4[b][a][k]=variance4[a][b][k];
    }
    Real square4[3][84]{};
    for(const auto &term:table.square) for(int a=0;a<3;++a)
        square4[a][term.output]+=term.coefficient*mean4[a][term.first]*mean4[a][term.second];
    Real second[3]{};
    for(int a=0;a<3;++a) second[a]=square4[a][0]+variance4[a][a][0];
    for(int b=0;b<3;++b) for(int a=0;a<3;++a) {
        out[3*b+a]=X[b]*X[b]*second[a]/3;
        out[9+3*b+a]=P[b]*P[b]*second[a]/3;
        Real value=0;
        for(int k=0;k<10;++k)
            value+=table.factorial[k]*p3products[b][b][k]*(square4[a][k]+variance4[a][a][k]);
        out[18+3*b+a]=value/3;
        out[36+3*b+a]=xi_u[b]*second[a];
        out[45+3*b+a]=square4[a][table.linear[b]]+variance4[a][a][table.linear[b]];
        // Conditional E[xi_W,b Q_a^2]=2 E[m_a (R3 diag(P3) root_W)_ab].
        Real affine_constant=0,affine_linear[3]{};
        for(int j=0;j<3;++j) {
            Real coefficient=p.R3[3*a+j]*p.root_w[3*j+b];
            affine_constant+=coefficient*mean3[j];
            for(int k=0;k<3;++k) affine_linear[k]+=coefficient*linear3[j][k];
        }
        value=mean4[a][0]*affine_constant;
        for(int k=0;k<3;++k) value+=mean4[a][table.linear[k]]*affine_linear[k];
        out[54+3*b+a]=2*value;
    }
    for(int a=0;a<3;++a) for(int b=a;b<3;++b) {
        Real mixed[10]{};
        if(a==b) for(int k=0;k<10;++k) mixed[k]=square4[a][k];
        else for(const auto &term:table.low_product)
            mixed[term.output]+=term.coefficient*mean4[a][term.first]*mean4[b][term.second];
        Real value=0;
        for(int k=0;k<84;++k) value+=table.factorial[k]*square4[a][k]*square4[b][k];
        for(int k=0;k<10;++k) {
            value+=table.factorial[k]*(square4[a][k]*variance4[b][b][k]
                   +square4[b][k]*variance4[a][a][k]+4*mixed[k]*variance4[a][b][k]
                   +variance4[a][a][k]*variance4[b][b][k]
                   +2*variance4[a][b][k]*variance4[a][b][k]);
        }
        out[27+3*a+b]=out[27+3*b+a]=value/3;
    }
}

extern "C" int lower4_real_size() { return sizeof(Real); }
extern "C" void lower4_table_counts(int *counts) {
    HermiteTables table;
    counts[0]=static_cast<int>(table.square.size());
    counts[1]=static_cast<int>(table.low_product.size());
}
extern "C" void lower4_node(const Real *parameters,const Real *xi_x,const Real *xi_u,Real *out) {
    Parameters p(parameters); HermiteTables table;
    node_contract(xi_x,xi_u,p,table,out);
}

// Return 1 only when all requested nodes completed, 0 at the hard wall gate.
// A shorter explicit node prefix is a profiler, not an exact full integral.
extern "C" int lower4_integrate(const Real *parameters,int nx,int nu,
                                const Real *nodes_x,const Real *weights_x,
                                const Real *nodes_u,const Real *weights_u,
                                long long requested_nodes,double max_seconds,
                                int threads,Real *out,long long *visited,double *seconds) {
    Parameters p(parameters); HermiteTables table;
    const auto start=std::chrono::steady_clock::now();
    std::atomic<long long> next{0}, completed{0};
    std::atomic<bool> stopped{false};
    for(int i=0;i<63;++i) out[i]=0;
    #pragma omp parallel num_threads(threads)
    {
        Real sum[63]{};
        long long local_count=0;
        while(!stopped.load(std::memory_order_relaxed)) {
            long long begin=next.fetch_add(128,std::memory_order_relaxed);
            if(begin>=requested_nodes) break;
            double elapsed=std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count();
            if(max_seconds>0 && elapsed>=max_seconds) { stopped.store(true); break; }
            long long end=std::min(begin+128,requested_nodes);
            for(long long flat=begin;flat<end;++flat) {
                long long index=flat;
                int u2=index%nu;index/=nu;
                int u1=index%nu;index/=nu;
                int u0=index%nu;index/=nu;
                int x1=index%nx;index/=nx;
                int x0=static_cast<int>(index);
                Real xi_x[2]{nodes_x[x0],nodes_x[x1]};
                Real xi_u[3]{nodes_u[u0],nodes_u[u1],nodes_u[u2]};
                Real weight=weights_x[x0]*weights_x[x1]*weights_u[u0]*weights_u[u1]*weights_u[u2];
                Real values[63]{};
                node_contract(xi_x,xi_u,p,table,values);
                for(int k=0;k<63;++k) sum[k]+=weight*values[k];
                ++local_count;
            }
        }
        #pragma omp critical
        {
            for(int i=0;i<63;++i) out[i]+=sum[i];
        }
        completed.fetch_add(local_count,std::memory_order_relaxed);
    }
    *visited=completed.load();
    *seconds=std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count();
    return *visited==requested_nodes?1:0;
}

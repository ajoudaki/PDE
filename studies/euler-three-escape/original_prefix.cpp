// Directed MPFR intervals for the six-by-six original Euler prefix.
// Minimal C declarations use MPFR's public ABI for the local LP64 build,
// where mpfr_prec_t and mpfr_exp_t are long and mp_limb_t is unsigned long.
#include <algorithm>
#include <array>
#include <cstdlib>
#include <iostream>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

extern "C" {
struct mpfr_cell { long prec; int sign; long exp; unsigned long* limbs; };
void mpfr_init2(mpfr_cell*, long);
void mpfr_clear(mpfr_cell*);
int mpfr_set(mpfr_cell*, const mpfr_cell*, int);
int mpfr_set_si(mpfr_cell*, long, int);
int mpfr_set_str(mpfr_cell*, const char*, int, int);
int mpfr_add(mpfr_cell*, const mpfr_cell*, const mpfr_cell*, int);
int mpfr_sub(mpfr_cell*, const mpfr_cell*, const mpfr_cell*, int);
int mpfr_mul(mpfr_cell*, const mpfr_cell*, const mpfr_cell*, int);
int mpfr_div(mpfr_cell*, const mpfr_cell*, const mpfr_cell*, int);
int mpfr_tanh(mpfr_cell*, const mpfr_cell*, int);
int mpfr_cmp(const mpfr_cell*, const mpfr_cell*);
int mpfr_cmp_si(const mpfr_cell*, long);
int mpfr_number_p(const mpfr_cell*);
void mpfr_swap(mpfr_cell*, mpfr_cell*);
char* mpfr_get_str(char*, long*, int, size_t, const mpfr_cell*, int);
void mpfr_free_str(char*);
}

static long precision;
constexpr int nearest=0, up=2, down=3;

struct Real {
    mpfr_cell x;
    Real() { mpfr_init2(&x,precision); mpfr_set_si(&x,0,nearest); }
    Real(const Real& o) : Real() { mpfr_set(&x,&o.x,nearest); }
    Real(Real&& o) noexcept : Real() { mpfr_swap(&x,&o.x); }
    ~Real() { mpfr_clear(&x); }
    Real& operator=(Real o) { mpfr_swap(&x,&o.x); return *this; }
};
struct I {
    Real lo,hi;
    I() = default;
    explicit I(long k) { mpfr_set_si(&lo.x,k,nearest); mpfr_set_si(&hi.x,k,nearest); }
    explicit I(const std::string& v) {
        if (mpfr_set_str(&lo.x,v.c_str(),10,down) || mpfr_set_str(&hi.x,v.c_str(),10,up))
            throw std::runtime_error("bad input decimal");
    }
};
I operator+(const I& a,const I& b) {
    I c;
    mpfr_add(&c.lo.x,&a.lo.x,&b.lo.x,down);
    mpfr_add(&c.hi.x,&a.hi.x,&b.hi.x,up);
    return c;
}
I operator-(const I& a,const I& b) {
    I c;
    mpfr_sub(&c.lo.x,&a.lo.x,&b.hi.x,down);
    mpfr_sub(&c.hi.x,&a.hi.x,&b.lo.x,up);
    return c;
}
I operator*(const I& a,const I& b) {
    I c;
    Real low,high;
    bool first=true;
    for (auto aa:{&a.lo.x,&a.hi.x}) for (auto bb:{&b.lo.x,&b.hi.x}) {
        mpfr_mul(&low.x,aa,bb,down);
        mpfr_mul(&high.x,aa,bb,up);
        if(first || mpfr_cmp(&low.x,&c.lo.x)<0) mpfr_set(&c.lo.x,&low.x,down);
        if(first || mpfr_cmp(&high.x,&c.hi.x)>0) mpfr_set(&c.hi.x,&high.x,up);
        first=false;
    }
    return c;
}
I divide_positive(const I& a,long k) {
    I b(k),c;
    if(k<=0) throw std::runtime_error("invalid positive divisor");
    mpfr_div(&c.lo.x,&a.lo.x,&b.lo.x,down);
    mpfr_div(&c.hi.x,&a.hi.x,&b.hi.x,up);
    return c;
}
I tanh(const I& a) {
    I c;
    mpfr_tanh(&c.lo.x,&a.lo.x,down);
    mpfr_tanh(&c.hi.x,&a.hi.x,up);
    return c;
}
std::string text_endpoint(const Real& a,int rd) {
    if (!mpfr_number_p(&a.x)) throw std::runtime_error("non-finite propagated endpoint");
    long exponent;
    char* s=mpfr_get_str(nullptr,&exponent,10,75,&a.x,rd);
    std::string m(s); mpfr_free_str(s);
    const auto digits = static_cast<long>(m.size()) - (m[0]=='-');
    return m+"e"+std::to_string(exponent-digits);
}
void emit(const I& a) { std::cout <<text_endpoint(a.lo,down)<<" "<<text_endpoint(a.hi,up)<<"\n"; }

int main(int argc,char** argv) {
    if(argc!=4) return 2;
    precision=std::stol(argv[1]);
    const int digits=std::stoi(argv[2]);
    const int h_digits=std::stoi(argv[3]);
    if(precision<128||digits<1||h_digits<2) return 2;
    constexpr int n=6;
    int steps,hden,s;
    std::cin>>steps>>hden>>s;
    if(steps<0 || hden<=0 || s<=0) return 2;
    const I rad("1e-"+std::to_string(digits));
    auto input=[&]() {
        std::string str; std::cin>>str;
        if(!std::cin) throw std::runtime_error("missing input");
        I center(str),box;
        box.lo=(center-rad).lo; box.hi=(center+rad).hi;
        return box;
    };
    using Layer=std::array<std::array<I,3>,n>;
    std::array<std::array<I,2>,n> A;
    std::array<std::array<I,n>,n> W;
    std::array<I,n> w;
    for(auto& row:A) for(auto& entry:row) entry=input();
    for(auto& row:W) for(auto& entry:row) entry=input();
    const I x3=divide_positive(I(3),5), x4=divide_positive(I(4),5);
    const I hradius("1e-"+std::to_string(h_digits)), hcenter=divide_positive(I(1),hden);
    I h;
    h.lo=(hcenter-hradius).lo; h.hi=(hcenter+hradius).hi;
    if(mpfr_cmp_si(&h.lo.x,0)<=0) throw std::runtime_error("nonpositive step");
    const I eta=divide_positive(I(2)*h,3), eta_over_n=divide_positive(eta,n), one(1);
    for(int k=0;k<steps;k++) {
        Layer H,Z,U,b,c;
        std::array<I,3> r={I(3*s),I(4*s),I(-5*s)};
        for(int i=0;i<n;i++) {
            H[i][0]=tanh(A[i][0]);
            H[i][1]=tanh(A[i][1]);
            H[i][2]=tanh(x3*A[i][0]+x4*A[i][1]);
        }
        for(int j=0;j<n;j++) for(int t=0;t<3;t++) {
            for(int i=0;i<n;i++) Z[j][t]=Z[j][t]+W[j][i]*H[i][t];
            U[j][t]=tanh(Z[j][t]);
            r[t]=r[t]-divide_positive(w[j]*U[j][t],n);
            b[j][t]=w[j]*(one-U[j][t]*U[j][t]);
        }
        for(int i=0;i<n;i++) for(int t=0;t<3;t++)
            for(int j=0;j<n;j++) c[i][t]=c[i][t]+W[j][i]*b[j][t];
        for(int i=0;i<n;i++) {
            std::array<I,3> a;
            for(int t=0;t<3;t++) a[t]=c[i][t]*(one-H[i][t]*H[i][t])*r[t];
            A[i][0]=A[i][0]+eta*(a[0]+x3*a[2]);
            A[i][1]=A[i][1]+eta*(a[1]+x4*a[2]);
        }
        for(int j=0;j<n;j++) {
            I dw;
            for(int t=0;t<3;t++) dw=dw+U[j][t]*r[t];
            w[j]=w[j]+eta*dw;
            for(int i=0;i<n;i++) {
                I dwji;
                for(int t=0;t<3;t++) dwji=dwji+b[j][t]*r[t]*H[i][t];
                W[j][i]=W[j][i]+eta_over_n*dwji;
            }
        }
        I spread=A[0][0]-A[0][0];
        if(!mpfr_number_p(&spread.hi.x)||mpfr_cmp_si(&spread.hi.x,1)>0)
            throw std::runtime_error("wrapping requires higher precision or a smaller box");
    }
    for(auto& row:A) for(auto& entry:row) emit(entry);
    for(auto& row:W) for(auto& entry:row) emit(entry);
    for(auto& entry:w) emit(entry);
}

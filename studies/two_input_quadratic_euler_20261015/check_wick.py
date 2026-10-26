from fractions import Fraction as F
from functools import lru_cache

def add(*ps):
    out={}
    for p in ps:
        for k,v in p.items(): out[k]=out.get(k,0)+v
    return {k:v for k,v in out.items() if v}
def scale(p,a): return {k:v*a for k,v in p.items() if v*a}
def mul(p,q):
    out={}
    for a,x in p.items():
        for b,y in q.items():
            k=tuple(i+j for i,j in zip(a,b));out[k]=out.get(k,0)+x*y
    return {k:v for k,v in out.items() if v}
def var(n,i):
    k=[0]*n;k[i]=1;return {tuple(k):F(1)}
def const(n,a): return {(0,)*n:F(a)} if a else {}
def mm(A,B):return [[sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
def inv(A):
    d=A[0][0]*A[1][1]-A[0][1]*A[1][0]
    return [[A[1][1]/d,-A[0][1]/d],[-A[1][0]/d,A[0][0]/d]]
def expect(p,cov):
    @lru_cache(None)
    def moment(k):
        if not any(k):return F(1)
        if sum(k)%2:return F(0)
        i=next(i for i,a in enumerate(k) if a)
        a=list(k);a[i]-=1;result=F(0)
        for j,count in enumerate(a):
            if count and cov[i][j]:
                b=a.copy();b[j]-=1
                result+=count*cov[i][j]*moment(tuple(b))
        return result
    out={}
    for k,a in p.items():
        m=moment(k[:-1]);out[(k[-1],)]=out.get((k[-1],),0)+a*m
    return {k:v for k,v in out.items() if v}
def lift(p,n):return {(0,)*(n-1)+k:v for k,v in p.items()}

def calculate(c,s):
    q=(1+2*c*c)/3;v=[1,s];Q=[[F(1),q],[q,F(1)]];C=[[F(1),c],[c,F(1)]]
    M=[[2+F(2,3)*s,F(4,3)*q],[F(4,3)*s*q,F(2,3)+2*s]]
    if s==1:R=[[F(16,3)*(2+3*q*q),F(16,3)*q*(4+q*q)],[F(16,3)*q*(4+q*q),F(16,3)*(2+3*q*q)]]
    else:R=[[F(16,3)*(1-q*q)*Q[i][j] for j in range(2)] for i in range(2)]
    cov=[[F(0) for j in range(4)] for i in range(4)]
    for i in range(2):
        for j in range(2):cov[i][j]=C[i][j];cov[i+2][j+2]=3*R[i][j]
    U=[var(5,i) for i in range(2)];Zeta=[var(5,2+i) for i in range(2)];t=var(5,4)
    K=[mul(u,u) for u in U]
    A=[add(*(scale(K[i],M[i][a]) for i in range(2)),Zeta[a]) for a in range(2)]
    g=[scale(add(*(scale(mul(U[a],A[a]),v[a]*C[a][b]) for a in range(2))),F(2,3)) for b in range(2)]
    Up=[add(U[b],mul(t,g[b])) for b in range(2)];Kp=[mul(z,z) for z in Up]
    V=[[scale(expect(mul(K[i],Kp[j]),cov),F(1,3)) for j in range(2)] for i in range(2)]
    J=[[scale(expect(mul(Zeta[i],Kp[j]),cov),F(1,3)) for j in range(2)] for i in range(2)]
    G=[[scale(expect(mul(Kp[i],Kp[j]),cov),F(1,3)) for j in range(2)] for i in range(2)]
    Qi=inv(Q);Ri=inv(R)
    S=[[add(G[i][j],scale(add(*(scale(mul(V[a][i],V[b][j]),Qi[a][b]) for a in range(2) for b in range(2))),-1)) for j in range(2)] for i in range(2)]
    z=[var(3,i) for i in range(2)];tau=var(3,2)
    B=add(mul(z[0],z[0]),scale(mul(z[1],z[1]),s));D=[scale(mul(B,za),F(2,3)) for za in z]
    mu=[]
    for b in range(2):
        terms=[scale(mul(lift(V[a][b],3),z[k]),Qi[a][k]) for a in range(2) for k in range(2)]
        terms += [scale(mul(lift(J[a][b],3),D[k]),Ri[a][k]) for a in range(2) for k in range(2)]
        terms += [scale(mul(mul(tau,lift(V[a][b],3)),D[a]),v[a]) for a in range(2)]
        mu.append(add(*terms))
    Phi=scale(expect(mul(B,add(mul(mu[0],mu[0]),scale(mul(mu[1],mu[1]),s),lift(add(S[0][0],scale(S[1][1],s)),3))),Q),F(1,6))
    da_pol=scale(add(*(scale(mul(mul(U[a],U[b]),mul(A[a],A[b])),v[a]*v[b]*C[a][b]) for a in range(2) for b in range(2))),F(2,9))
    da=expect(da_pol,cov)[(0,)];dw=sum(v[a]*v[b]*Q[a][b]*R[a][b]/2 for a in range(2) for b in range(2))
    lam=1+s*(1+2*q*q)/3
    assert Phi[(0,)]==lam
    assert Phi[(1,)]==da+dw
    assert all((0,) not in S[i][j] for i in range(2) for j in range(2))
    assert all((0,) not in J[i][j] for i in range(2) for j in range(2))
    assert all(V[i][j][(0,)]==Q[i][j] for i in range(2) for j in range(2))
    assert max(k[0] for k in Phi)<=6
    out={'c':str(c),'s':s,'lambda':str(lam),'Phi_prime_0':str(Phi[(1,)]),'DA_energy':str(da),'DW_energy':str(dw),'Phi_degree':max(k[0] for k in Phi)}
    if c==0:out['Phi_coefficients']=[str(Phi.get((i,),0)) for i in range(7)]
    print(out)
for c in [F(0),F(1,2),F(-1,2),F(4,5),F(-4,5)]:
    for s in [-1,1]:calculate(c,s)

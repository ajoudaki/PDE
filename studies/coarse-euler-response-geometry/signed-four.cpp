// Joint signed moments for a trial at the fourth node. Uses the arithmetic,
// quadrature and mathematical definitions in trained_certificate.cpp.
#pragma GCC diagnostic push
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main unused_trained_certificate
#include "trained_certificate.cpp"
#undef main
#pragma GCC diagnostic pop

Ball up(Ball a) { return Ball(std::max(0.,a.hi())); }
Ball usqrt(Ball a) { return root(Ball(std::max(1e-100,a.hi()))); }
Ball vnorm(V a) { return usqrt(dot(a,a)); }
Ball colmax(const M& a) {
    double out=0;
    for(int j=0;j<3;j++){
        Ball s; for(int i=0;i<3;i++)s=s+a[i][j].mag();
        out=std::max(out,s.hi());
    }
    return Ball(out);
}
const Ball L(.77,1e-15);
const V f1={Ball(.0071,1e-15),Ball(.0057,1e-15),Ball(-.0088,1e-15)};
const V f2={Ball(.0153,1e-15),Ball(.0128,1e-15),Ball(-.0197,1e-15)};
const V f3={Ball(.0256,1e-15),Ball(.0238,1e-15),Ball(-.0377,1e-15)};
const V f4={Ball(.0396,1e-15),Ball(.0422,1e-15),Ball(-.0679,1e-15)};
const V F2={Ball(.015252695,.000082156),Ball(.012843115,.000091026),Ball(-.01969186,.000102491)};
int main(){
  V r{},F1{},r2{},r3{},R{},Rprime{};
  for(int i=0;i<3;i++){
    F1[i]=d*dot(G[i],y); r[i]=y[i]-F1[i];r2[i]=y[i]-f2[i];r3[i]=y[i]-f3[i];
    R[i]=4.*y[i]-f1[i]-f2[i]-f3[i];Rprime[i]=r2[i]+3.*r3[i];
  }
  auto first=integrate<18,3>(16,[&](V z){
      V h=top(z),tv{},s{},b{};array<Ball,18> o{};
      for(int i=0;i<3;i++){tv[i]=th(h[i]);s[i]=1.-tv[i]*tv[i];}
      Ball w=d*dot(tv,y);
      for(int i=0;i<3;i++)b[i]=w*r[i]*s[i];
      for(int i=0;i<3;i++)for(int j=0;j<3;j++){
          o[3*i+j]=b[i]*b[j];
          o[9+3*i+j]=r[j]*s[j]*(d*y[i]*s[i]-(i==j?2.*w*tv[i]:Ball()));
      }
      return o;
  });
  M C{},Mback{};
  for(int i=0;i<3;i++)for(int j=0;j<3;j++){
      C[i][j]=first[3*i+j]+Ball(0,5e-6);Mback[i][j]=first[9+3*i+j]+Ball(0,5e-6);
  }
  auto lower=integrate<47,2>(256,[&](V z){
      V p={z[0],z[1],x6*z[0]+x8*z[1]},q{},c{},u{},mean{},linear{};
      M rows{},linearS{},cross{};array<Ball,47> out{};
      for(int i=0;i<3;i++){q[i]=th(p[i]);c[i]=1.-q[i]*q[i];}
      for(int i=0;i<3;i++)for(int j=0;j<3;j++)u[j]=u[j]+q[i]*Mback[i][j];
      for(int j=0;j<3;j++){
          V ell{};for(int i=0;i<3;i++)ell[i]=c[i]*k[i][j];
          mean[j]=d*dot(ell,u);linear[j]=c[j]*mean[j];
          Ball var;for(int i=0;i<3;i++)var=var+ell[i]*dot(ell,C[i]);
          var=d*d*var;
          Ball tv=th(p[j]+mean[j]), sm=smooth(0,tv,var), pr=smooth(1,tv,var);
          for(int i=0;i<3;i++){
              out[3*i+j]=q[i]*(sm-q[j]);out[9+3*i+j]=d*ell[i]*pr;
              out[18+3*i+j]=q[i]*linear[j];rows[j][i]=d*c[j]*ell[i];linearS[j][i]=d*ell[i];cross[j][i]=d*dot(ell,C[i]);
          }
          // Sixth moment for a centered-Gaussian shift of the backward input.
          Ball m=u[j]*u[j],v=C[j][j];out[36+j]=m*m*m+15.*m*m*v+45.*m*v*v+15.*v*v*v;
          out[39+j]=mean[j]*mean[j]+var;
          out[44+j]=1.-pr-2.*q[j]*sm+q[j]*q[j];
          Ball s2=mean[j]*mean[j], s3=mean[j]*(s2+3.*var), s4=s2*s2+6.*s2*var+3.*var*var;
          out[43]=out[43]+s4*(m+v)+8.*u[j]*cross[j][j]*s3+12.*cross[j][j]*cross[j][j]*(s2+var);
      }
      for(int i=0;i<3;i++)for(int j=0;j<3;j++){
          Ball v=linear[i]*linear[j];
          for(int a=0;a<3;a++)v=v+rows[i][a]*dot(C[a],rows[j]);
          out[27+3*i+j]=v;
          Ball ss=dot(linearS[i],cross[j]);
          Ball joint=(mean[i]*u[i]+cross[i][i])*(mean[j]*u[j]+cross[j][j])
             +mean[i]*mean[j]*C[i][j]+mean[i]*u[j]*cross[j][i]
             +u[i]*mean[j]*cross[i][j]+u[i]*u[j]*ss+ss*C[i][j]+cross[i][j]*cross[j][i];
          out[42]=out[42]+4.*q[i]*c[i]*q[j]*c[j]*dot(k[i],k[j])*joint;
      }
      return out;
  });
  M tc{},coef{},linCross{},gamma{};V nu{};
  for(int j=0;j<3;j++){
      V dc{};for(int i=0;i<3;i++){
          dc[i]=lower[3*i+j]+Ball(0,1.1e-6);
          coef[i][j]=d*(T[i][j]+dc[i])+lower[9+3*i+j]+Ball(0,1.1e-6);
          linCross[i][j]=lower[18+3*i+j]+Ball(0,1e-9);
      }
      auto sol=tsolve(dc);nu[j]=lower[44+j]+Ball(0,4e-6)-dot(dc,sol);for(int i=0;i<3;i++)tc[i][j]=sol[i];
  }
  for(int i=0;i<3;i++)for(int j=0;j<3;j++){
      Ball v=lower[27+3*i+j]+Ball(0,1e-9);
      for(int a=0;a<3;a++){
          v=v-tc[a][i]*linCross[a][j]-linCross[a][i]*tc[a][j];
          for(int b=0;b<3;b++)v=v+tc[a][i]*T[a][b]*tc[b][j];
      }
      gamma[i][j]=v;
  }
  for(int i=0;i<3;i++) {
      assert(nu[i].hi()<.01);
      for(int j=0;j<3;j++)assert(gamma[i][j].mag()<.01);
  }
  auto target=integrate<22,3>(32,[&](V z){
      V h=top(z),v{},c{},b{},m{},linear{},a{},u{};
      array<Ball,22> o{};
      for(int i=0;i<3;i++){v[i]=th(h[i]);c[i]=1.-v[i]*v[i];}
      Ball w=d*dot(v,y);
      for(int i=0;i<3;i++)b[i]=w*r[i]*c[i];
      for(int j=0;j<3;j++){
          for(int i=0;i<3;i++)m[j]=m[j]+h[i]*tc[i][j]+b[i]*coef[i][j];
          linear[j]=c[j]*m[j];a[j]=d*c[j]*Rprime[j];u[j]=d*c[j]*(y[j]-F2[j]);
      }
      Ball readout=d*(dot(v,R)+dot(linear,Rprime)), wdiff;
      for(int i=0;i<3;i++)wdiff=wdiff+d*(linear[i]*(y[i]-F2[i])-v[i]*(F1[i]+F2[i]));
      o[3]=readout*readout;o[4]=wdiff*wdiff;
      for(int j=0;j<3;j++){
          o[j]=readout*(v[j]+6.*linear[j])+6.*c[j]*dot(gamma[j],a);
          o[3]=o[3]+a[j]*dot(gamma[j],a);o[4]=o[4]+u[j]*dot(gamma[j],u);
          o[5+j]=w*w*(m[j]*m[j]+nu[j]);
          o[9]=o[9]+(v[j]+6.*linear[j])*(v[j]+6.*linear[j])+36.*c[j]*c[j]*gamma[j][j];
      }
      Ball w2=w*w;o[8]=w2*w2*w2;
      Ball frozenTwo;
      V v3coef{};
      for(int i=0;i<3;i++){frozenTwo=frozenTwo+d*v[i]*(y[i]+r[i]);v3coef[i]=d*c[i]*r2[i];}
      Ball a3=0,avar=0,a3var=0;
      for(int i=0;i<3;i++){
          a3=a3+d*(v[i]*(3.*y[i]-f1[i]-f2[i])+linear[i]*r2[i]);
          avar=avar+a[i]*dot(gamma[i],a);
          a3var=a3var+v3coef[i]*dot(gamma[i],v3coef);
      }
      for(int i=0;i<3;i++){
          o[11+i]=v[i]*(readout-2.*frozenTwo);
          Ball rtrue=y[i]-F2[i],aa=(frozenTwo*rtrue-2.*w*r[i])*c[i];
          Ball bb=-2.*frozenTwo*rtrue*v[i]*c[i],cc=aa+bb*m[i];
          o[20]=o[20]+cc*cc+bb*bb*nu[i];
          Ball m2=m[i]*m[i];
          o[21]=o[21]+frozenTwo*frozenTwo*rtrue*rtrue*(m2*m2+6.*m2*nu[i]+3.*nu[i]*nu[i]);
          o[15+i]=a3*(v[i]+3.*linear[i])+3.*c[i]*dot(gamma[i],v3coef);
      }
      o[14]=(readout-2.*frozenTwo)*(readout-2.*frozenTwo)+avar;
      o[18]=a3*a3+a3var;
      Ball a2=readout*readout,a4=a2*a2+6.*a2*avar+3.*avar*avar;
      Ball a6=a2*a2*a2+15.*a2*a2*avar+45.*a2*avar*avar+15.*avar*avar*avar;
      o[19]=(Ball(59)/343.)*1.+(Ball(2211)/1372.)*(a2+avar)+(Ball(-425)/343.)*a4+(Ball(625)/1372.)*a6;
      o[10]=w2;
      return o;
  });
  // Previously enclosed normalized row norms, rounded upward.
  Ball per,qer,her,dq(.030194),hs(.039244);
  Ball s4(.003176),z4(.001897),P(.029240),J(.044077),b1(.638104),b2err(.045652);
  Ball q0=usqrt(t+usqrt(u*u+v*v)),v0=usqrt(g+usqrt(g13*g13+g23*g23));
  Ball e2=usqrt(target[20]+Ball(0,1e-7))+usqrt(target[21]+Ball(0,1e-7));
  Ball pgate=usqrt(lower[42]+Ball(0,1e-9))+2.*usqrt(lower[43]+Ball(0,1e-9));
  Ball outerNormSq;
  for(int i=0;i<3;i++)for(int j=0;j<3;j++)outerNormSq=outerNormSq+C[i][j]*T[j][i];
  Ball outer=usqrt(outerNormSq);
  per=2.*d*pgate+4.*d*e2+2.*d*d*J+2.*d*d*q0*b1*e2;
  qer=per+3.*L*s4;
  her=2.*qer+3.*d*outer*(qer+2.*dq)
     +d*(e2*(q0+dq)+2.*b1*dq)*(q0+3.*dq+qer);
  show("second backward block minus 2b1 RMS bound",e2);
  show("signed third source-gate RMS bound",pgate);
  show("third source, improved bound",per);
  show("third target, improved bound",her);
  Ball fdv=L*(s4+z4)/2.; // V2-V0-f'(H) zstar.
  Ball aerr=d*(vnorm(Rprime)*fdv+vnorm(r3)*(her+3.*L*z4));
  Ball arms=usqrt(target[3]+Ball(0,1e-6));
  Ball w3diff=usqrt(target[4]+Ball(0,1e-6))+d*vnorm(r2)*fdv+d*Ball(.0003)*fdv;
  V frozen_charge{},center3{};
  for(int i=0;i<3;i++){frozen_charge[i]=target[11+i]+Ball(0,1e-6);center3[i]=target[15+i]+Ball(0,1e-6)-f3[i];}
  Ball a3rms=usqrt(target[18]+Ball(0,1e-6));
  Ball newD3=vnorm(center3)+a3rms*(her+4.5*L*z4+1.5*L*s4)
        +(.949238)*d*vnorm(r2)*fdv;
  Ball a4minus=usqrt(target[14]+Ball(0,1e-6))+aerr;
  show("signed reference feature projection of fourth readout discrepancy",vnorm(frozen_charge)+v0*aerr);
  show("fourth trial readout minus 2w2 RMS bound",a4minus);
  show("third-node signed trial defect bound",newD3);
  Ball w4gap=aerr+d*(v0*.000038+(v0+hs)*.000218+(v0+3.*hs+her)*(newD3+.00012));
  show("actual fourth readout minus affine trial RMS",w4gap);
  show("actual fourth readout RMS",arms+w4gap);
  assert(newD3.hi()<.04127 && (arms+w4gap).hi()<.6312);
  Ball w1=usqrt(target[10]+Ball(0,1e-8));
  V bweighted{},dr3{},predcenter{};
  for(int j=0;j<3;j++){
      dr3[j]=F1[j]-f3[j];
      predcenter[j]=target[j]+Ball(0,1e-6)-f4[j];
      bweighted[j]=r[j]*usqrt(target[5+j]+Ball(0,1e-8));
  }
  // Norm of (|X|-t)_+ using its sixth moment and (x-1)_+^2 <= 16 x^6/729.
  Ball wt(.26,1e-15),ut(1.55,1e-15);
  Ball wtTail=usqrt((16./729.)*(target[8]+Ball(0,1e-10)))/(wt*wt);
  Ball usix,ssq;
  for(int i=0;i<3;i++){
      usix=usix+lower[36+i]+Ball(0,1e-8);ssq=ssq+lower[39+i]+Ball(0,1e-9);
  }
  Ball uTail=usqrt((16./729.)*usix)/(ut*ut);
  Ball b3err=(vnorm(r3)+newD3+.00012)*w3diff+3.*w1*(vnorm(dr3)+newD3+.00012)
      +3.*(3.*L*vnorm(bweighted)+5.*wt*L*her+vnorm(r)*wtTail);
  Ball source3=3.*P+ut*L*per+uTail;
  Ball rank3=J+2.*L*colmax(C)*(3.*usqrt(ssq)+per);
  // W3 association with B3: Q0 B1* B3 + Q2 B2* B3.
  Ball q2=q0+dq,q3=q0+3.*dq+qer;
  Ball rank_error=2.*(q0*b1*b3err+q2*b2err*(3.*b1+b3err)
                    +2.*q2*b1*b3err+6.*dq*b1*b1);
  Ball p4err=per+2.*d*(3.*source3+2.*b3err)+d*d*(9.*rank3+rank_error);
  Ball q4err=p4err+15.*L*s4, q4=q0+6.*dq+q4err;
  Ball h4err=2.*q4err+6.*d*outer*(q4err+5.*dq)
      +d*(b2err*q2+2.*b1*dq+b3err*q3+3.*b1*(3.*dq+qer))*q4;
  Ball v4err=h4err+18.*L*z4+3.*L*s4;
  Ball vs=usqrt(target[9]+Ball(0,1e-6));
  Ball D4=vnorm(predcenter)+v4err*arms+std::min(std::sqrt(3.)+1e-10,(vs+v4err).hi())*aerr;
  V universal{};for(int j=0;j<3;j++)universal[j]=arms+aerr+f4[j].mag();
  show("weighted initial derivative size",vnorm(bweighted));
  show("initial readout excess",wtTail);
  show("initial backward excess",uTail);
  show("backward six normalized moment",usix);
  show("signed rank3 size",rank3);
  show("source3 term",source3);
  show("signed affine trial readout RMS",arms);
  show("signed affine prediction minus f4",vnorm(predcenter));
  show("third true readout minus 3w1 RMS majorant",w3diff);
  show("fourth true trial readout remainder majorant",aerr);
  show("b3 minus 3b1 RMS majorant",b3err);
  show("fourth source deviation RMS majorant",p4err);
  show("fourth feature RMS deviation majorant",v4err);
  show("fourth defect using feature extrapolation",D4);
  show("fourth defect using feature saturation",vnorm(universal));
  show("E abs readout by polynomial majorant before integration allowance",target[19]);
  V absbound{};
  for(int i=0;i<3;i++)absbound[i]=up(target[19]+Ball(0,.01))+aerr+f4[i].mag();
  show("fourth defect using absolute signed trial and activation saturation",vnorm(absbound));
}

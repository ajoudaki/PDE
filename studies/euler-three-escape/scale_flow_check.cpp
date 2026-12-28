// Compile with -I pointing to the freshly generated tight.cpp.
#pragma GCC diagnostic push
// Renaming the unused executable entry point disables its implicit return of zero.
#pragma GCC diagnostic ignored "-Wreturn-type"
#define main trajectory_main
#include "tight.cpp"
#undef main
#pragma GCC diagnostic pop

int main() {
    y={30,40,-50};
    Vec center{};
    for (auto& entry:center) {
        double value;
        if (std::scanf("%lf",&value)!=1) return 2;
        entry=I(value);
    }
    int checked=0;
    for (int test=0;test<2;test++) {
        // The second point exercises both hidden layers with nonzero readout.
        if (test) for (int i=0;i<n;i++) center[io(i)]=I((i-2)*3);
        Coeff state{};
        Hist hist{};
        Vec full_column;
        state[0]=center;
        coeff(state,hist,0,full_column);
        std::array<Vec,dim> direct{}, partial{};
        std::array<Col,dim> gradient{};
        for (int j=0;j<dim;j++) {
            state[1]={};
            state[1][j]=scale(j);
            retain_hessian_only=false;
            coeff(state,hist,1,direct[j]);
            retain_hessian_only=true;
            coeff(state,hist,1,partial[j]);
            gradient[j]=prediction_derivative;
        }
        retain_hessian_only=false;
        for (int i=0;i<dim;i++) for (int j=0;j<dim;j++) {
            I gram;
            for (int k=0;k<3;k++) gram=gram+gradient[i][k]*gradient[j][k];
            I difference=(partial[j][i]-direct[j][i])*invscale(i)-gram*third;
            if (!(std::abs(difference.m)<=difference.r)) return 3;
            checked++;
        }
    }
    std::printf("PASS %d direct Jacobian entry intervals overlap the Hessian and gradient decomposition\n",checked);
}

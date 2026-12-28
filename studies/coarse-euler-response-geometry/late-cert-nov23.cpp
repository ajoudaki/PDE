// Body included in the same translation unit after the verified two-step
// coefficients tc, coef and var, residual r, and initial Gram G are formed.
auto cross = integrate<10,3>(32,[&](V z) {
    auto h = top(z);
    V first{}, backward{}, second{};
    for (int i=0; i<3; ++i) first[i] = th(h[i]);
    Ball w1 = d * dot(first,y);
    for (int i=0; i<3; ++i)
        backward[i] = w1*r[i]*(1. - first[i]*first[i]);
    for (int j=0; j<3; ++j) {
        Ball mu = h[j];
        for (int i=0; i<3; ++i) mu = mu+h[i]*tc[i][j]+backward[i]*coef[i][j];
        second[j] = th(mu);
    }
    array<Ball,10> moments{};
    for (int i=0; i<3; ++i)
        for (int j=0; j<3; ++j) moments[3*i+j] = first[i]*second[j];
    moments[9] = dot(first,y)*(dot(second,y)-dot(first,y));
    return moments;
});
Ball center_error_sq, initial_contrast_sq, weighted_variance;
for (int j=0; j<3; ++j) {
    assert(var[j].hi()>0.);
    weighted_variance = weighted_variance + y[j].mag()*var[j].hi();
    initial_contrast_sq = initial_contrast_sq + y[j]*dot(G[j],y);
}
for (int i=0; i<3; ++i) {
    for (int j=0; j<3; ++j) {
        Ball smoothing = Ball(.4,1e-15)*root(G[i][i])*var[j].hi();
        Ball gram = cross[3*i+j]+Ball(0.,1e-5)+Ball(0.,smoothing.hi());
        long long integer_center = std::llround(100000.*gram.c);
        Ball center = Ball(integer_center)/100000.;
        Ball radius = (gram-center).mag();
        center_error_sq = center_error_sq+radius*radius;
        std::cout<<"row "<<i<<" column "<<j<<" center integer "<<integer_center<<" ";
        show("true interval",gram);
    }
}
// The new signed contrast integrand is bounded by 1152 on the same strip.
Ball contrast_smoothing = Ball(.4,1e-15)*root(initial_contrast_sq)*weighted_variance;
Ball signed_change = cross[9]+Ball(0.,.0014)+Ball(0.,contrast_smoothing.hi());
show("cross matrix enclosure radius",root(center_error_sq));
show("signed target change",signed_change);
show("initial target feature norm squared",initial_contrast_sq);
show("lower bound expression for trained target norm squared",initial_contrast_sq+2.*signed_change);

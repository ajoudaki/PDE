"""Emit a scale-parameterized edition of the frozen trajectory verifier."""
import hashlib
import sys
from pathlib import Path


def replace_once(source, old, new):
    if source.count(old) != 1:
        raise ValueError(f"The frozen verifier has changed at {old!r}")
    return source.replace(old, new)


def main():
    path = Path(__file__).with_name("original_flow_verify.cpp")
    frozen = path.read_bytes()
    digest = hashlib.sha256(frozen).hexdigest()
    if digest != '754578c4a09e38cda4955fbbccd389111fa9fea8a075eea3f9fb503e8f12626f':
        raise ValueError(f'The frozen base verifier has changed: {digest}')
    src = frozen.decode('utf-8')
    for old, new in [
        ("const Col y{12,16,-20};", "Col y;"),
        ("if(argc<3 ||", "if(argc!=4 ||"),
        ("int nsteps=std::atoi(argv[1]);Real h=std::strtold(argv[2],nullptr); bool adaptive=argc>3;", """
    int s=std::atoi(argv[1]), refine=std::atoi(argv[2]), end=std::atoi(argv[3]);
    if ((s!=1 && s!=10) || refine<0 || refine>3 || end<1 || end>160) return 2;
    y={3*s,4*s,-5*s};
    const int nsteps=160000;
    const int gram_denom=s==1?256:100;
    Real h=0;
    std::printf("scale=%d refinement=%d end=%d\\n",s,refine,end);"""),
        ("if(adaptive){if(t>=48)break; h=t<3?1.L/2048:(t<7?1.L/1024:1.L/256);}", """
        if(t>=end) break;
        int exponent=s==1 ? (t<10?7:6) : (t<2?11:(t<7?10:9));
        h=std::ldexp(1.L,-(exponent+refine));"""),
        ("(k+1)%512==0||k+1==nsteps||t==48","(k+1)%256==0||k+1==nsteps||t==end"),
        ("if(adaptive && t!=48)", "if(t!=end)"),
        ("inverse_integer(100):I(0)", "inverse_integer(gram_denom):I(0)"),
        ("inverse_integer(10)-I(1.733L)", "inverse_integer(s==1?16:10)-I(1.733L)"),
        ("leading_minors_of_G_minus_I_over_100", "leading_minors_after_gram_shift")
    ]:
        src = replace_once(src, old, new)
    sys.stdout.write(src)


if __name__ == "__main__":
    main()

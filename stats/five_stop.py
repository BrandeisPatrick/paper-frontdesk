"""Version 9: where should we stop after the plain prompt? Chance that a framework with 80% fewer false answers is called better,
by the plain prompt's share of false answers over all 640 questions. Also: how often two equal frameworks swap places on 160 questions. No AI call."""
import numpy as np
from five_power import run
for o in (.015,.02,.025,.03,.04):
    a0,a1=o*640/400,o
    r=run(a0,a0*.2,5,0),run(a1,a1*.2,5,1); h=run(a0,a0*.5,5,0),run(a1,a1*.5,5,1)
    print(f"plain prompt {o:.1%} of all 640: 80% fewer -> all four {r[0][1]:.0%} / {r[1][1]:.0%}; half as many -> {h[0][1]:.0%} / {h[1][1]:.0%}")
rng=np.random.default_rng(9)
x,y=rng.binomial(640,.05,20000)/640,rng.binomial(640,.05,20000)/640; s,t=rng.binomial(160,.05,20000),rng.binomial(160,.05,20000)
print("two equal frameworks at 5%: order on 160 questions tied or opposite to the order on 640 in",f"{np.mean(np.sign(x-y)!=np.sign(s-t)):.0%}")

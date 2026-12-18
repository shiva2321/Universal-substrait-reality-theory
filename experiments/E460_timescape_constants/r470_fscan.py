import numpy as np
src=open('r469_grain_growth_entropy.py').read().split("for ub in (True,False):")[0]
exec(src)
from scipy.optimize import minimize
base=minimize(lambda p: chi2_all(p[0],p[1],make('C',0)),[0.32,0.67],method='Nelder-Mead').fun
for sh in ('A','B'):
    out=[]
    for f in ([-0.4,-0.2,-0.1,0.0,0.1,0.2,0.4] if sh=='A' else [-0.04,-0.02,-0.01,0,0.01,0.02,0.04]):
        o=minimize(lambda p: chi2_all(p[0],p[1],make(sh,f)),[0.32,0.67],method='Nelder-Mead'); out.append((f,round(o.fun-base,2)))
    print(sh,out)

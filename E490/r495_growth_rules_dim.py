"""r495: do simple causal-set growth rules produce a 4D-like poset? Rules (new element e, past = closure of chosen parents):
 TP  : transitive percolation (each old element is a direct parent w.p. p)
 FM  : pick m parents uniformly from the current maximal elements (frontier)
 FQ  : each maximal element is a parent w.p. q
 RW  : pick m parents uniformly among the last W elements (recency window)
Measures: Myrheim-Meyer d (ordering fraction), height, and d_MM of sub-intervals of different size (scale consistency),
and d_MM of first half vs second half of growth (homogeneity). numpy+numba."""
import numpy as np, sys
from math import gamma
from scipy.optimize import brentq
def f_of_d(d): return gamma(d+1)*gamma(d/2)/(4*gamma(1.5*d))
def dmm(f):
    if f<=f_of_d(30.): return 30.
    if f>=0.4999: return 1.
    return brentq(lambda d:f_of_d(d)-f,1.0001,30)
def grow(rule,N,par,rng):
    past=np.zeros((N,N),bool)         # past[i,j]: j precedes i
    maxl=[]                           # current maximal elements
    ismax=np.zeros(N,bool)
    for i in range(N):
        if i==0: ismax[0]=True; continue
        idx=np.flatnonzero(ismax[:i])
        if rule=='TP':
            p=np.flatnonzero(rng.random(i)<par['p'])
        elif rule=='FM':
            p=rng.choice(idx,size=min(par['m'],len(idx)),replace=False)
        elif rule=='FQ':
            p=idx[rng.random(len(idx))<par['q']]
        elif rule=='RW':
            lo=max(0,i-par['W']); p=lo+rng.choice(i-lo,size=min(par['m'],i-lo),replace=False)
        for q in p:
            past[i]|=past[q]; past[i,q]=True
        ismax[p]=False; ismax[:i][past[i,:i]]=False; ismax[i]=True
    return past
def height(past):
    N=len(past); h=np.zeros(N,int)
    for i in range(N):
        pj=np.flatnonzero(past[i,:i])
        h[i]=h[pj].max()+1 if len(pj) else 0
    return h.max()+1
def ordfrac(past,idx):
    sub=past[np.ix_(idx,idx)]; n=len(idx)
    return sub.sum()/(n*(n-1)/2)
def interval_dims(past,rng,sizes=((20,60),(60,200),(200,600)),tries=60):
    N=len(past); out=[]
    fut=past.T
    for lo,hi in sizes:
        ds=[]
        for _ in range(tries*5):
            a=rng.integers(0,N//3); cands=np.flatnonzero(fut[a])
            if len(cands)<5: continue
            b=rng.choice(cands); I=np.flatnonzero(fut[a]&past[b]); I=np.concatenate([[a],I,[b]])
            if lo<=len(I)<=hi: ds.append(dmm(ordfrac(past,I)))
            if len(ds)>=tries//2: break
        out.append((np.mean(ds) if ds else np.nan,len(ds)))
    return out
if __name__=="__main__":
    N=int(sys.argv[1]) if len(sys.argv)>1 else 1500
    rng=np.random.default_rng(1)
    cfgs=[('TP',dict(p=0.02)),('TP',dict(p=0.005)),
          ('FM',dict(m=1)),('FM',dict(m=2)),('FM',dict(m=3)),('FM',dict(m=5)),('FM',dict(m=8)),
          ('FQ',dict(q=0.05)),('FQ',dict(q=0.15)),('FQ',dict(q=0.4)),
          ('RW',dict(m=2,W=30)),('RW',dict(m=3,W=60)),('RW',dict(m=4,W=100)),('RW',dict(m=6,W=200))]
    print("N=%d"%N)
    print("%-3s %-14s %6s %6s %7s | d_MM(first half) d_MM(second half) | interval d_MM at n=20-60,60-200,200-600"%("rule","params","d_MM","height","N^(1/d)"))
    for rule,par in cfgs:
        past=grow(rule,N,par,rng)
        f=ordfrac(past,np.arange(N)); d=dmm(f); h=height(past)
        f1=ordfrac(past,np.arange(N//2)); f2=ordfrac(past,np.arange(N//2,N))
        iv=interval_dims(past,rng)
        print("%-3s %-14s %6.2f %6d %7.1f | %5.2f %5.2f | %s"%(rule,str(par),d,h,N**(1/d),dmm(f1),dmm(f2),
              "  ".join("%.2f(%d)"%x for x in iv)),flush=True)

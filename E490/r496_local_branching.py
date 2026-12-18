"""r496: 'local branching' growth: new element e picks one seed s; with prob b s is a RECENT INTERIOR element (branch, frontier grows),
else s is a random frontier element; then adds each frontier 'cousin' of s (frontier element sharing a parent/child-link with s) w.p. q.
Graph-local, no geometry typed in. Same measures as r495 (imports its helpers)."""
import numpy as np, sys
sys.path.insert(0,'.')
from r495_growth_rules_dim import dmm,ordfrac,height,interval_dims
def grow_lb(N,b,q,W,rng):
    past=np.zeros((N,N),bool); ismax=np.zeros(N,bool); ismax[0]=True
    parents=[[] for _ in range(N)]; children=[[] for _ in range(N)]
    for i in range(1,N):
        fr=np.flatnonzero(ismax[:i])
        if rng.random()<b and i>5:
            lo=max(0,i-W); c=np.flatnonzero(~ismax[lo:i])+lo
            s=rng.choice(c) if len(c) else rng.choice(fr)
        else: s=rng.choice(fr)
        P={s}
        # frontier cousins: frontier elements that share a parent with s
        cous=set()
        for pr in parents[s]:
            for ch in children[pr]:
                if ismax[ch] and ch!=s: cous.add(ch)
        for t in cous:
            if rng.random()<q: P.add(t)
        for p in P:
            past[i]|=past[p]; past[i,p]=True; parents[i].append(p); children[p].append(i)
        for p in P: ismax[p]=False
        ismax[i]=True
    return past
if __name__=="__main__":
    N=int(sys.argv[1]); rng=np.random.default_rng(2)
    print("N=%d  b q W | d_MM height | halves | interval d_MM (20-60,60-200,200-600)"%N)
    for b in (0.3,0.6,0.9):
        for q in (0.0,0.3,0.7):
            for W in (50,300):
                past=grow_lb(N,b,q,W,rng)
                d=dmm(ordfrac(past,np.arange(N))); h=height(past)
                d1=dmm(ordfrac(past,np.arange(N//2))); d2=dmm(ordfrac(past,np.arange(N//2,N)))
                iv=interval_dims(past,rng,tries=40)
                print("b=%.1f q=%.1f W=%3d | %5.2f %5d | %5.2f %5.2f | %s"%(b,q,W,d,h,d1,d2,"  ".join("%.2f(%d)"%x for x in iv)),flush=True)

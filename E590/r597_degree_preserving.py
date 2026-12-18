# r597: degree-preserving relax: pick edges (u,a),(v,b) with v a neighbour-of-neighbour of u; swap to (u,v),(a,b)
# only if triangle count rises. Degrees fixed => no hubs. Growth attaches locally. Dimension vs k.
import numpy as np, random, sys
sys.path.insert(0,'.')
from r595_grow_relax import dim
def tri(adj,u,x): return len(adj[u]&adj[x])
def run(N,k,rel,seed):
    rng=random.Random(seed); adj=[set() for _ in range(N)]
    for i in range(1,k+2):
        for j in range(i): adj[i].add(j); adj[j].add(i)
    n=k+2
    def relax():
        u=rng.randrange(n); 
        if not adj[u]: return
        a=rng.choice(tuple(adj[u])); m=rng.choice(tuple(adj[a]))
        if m==u: return
        # v = a neighbour of m's... choose v among neighbours of a (neighbour-of-neighbour of u), partner b among v's neighbours
        v=m
        if v in adj[u] or not adj[v]: return
        b=rng.choice(tuple(adj[v]))
        if b==u or b==a or b in adj[a] or a==v: return
        # swap (u,a),(v,b) -> (u,v),(a,b)
        before=tri(adj,u,a)+tri(adj,v,b); 
        adj[u].discard(a);adj[a].discard(u);adj[v].discard(b);adj[b].discard(v)
        adj[u].add(v);adj[v].add(u);adj[a].add(b);adj[b].add(a)
        after=tri(adj,u,v)+tri(adj,a,b)
        if after<=before:  # revert
            adj[u].discard(v);adj[v].discard(u);adj[a].discard(b);adj[b].discard(a)
            adj[u].add(a);adj[a].add(u);adj[v].add(b);adj[b].add(v)
    while n<N:
        a=rng.randrange(n); tg={a}; fr=list(adj[a])
        while len(tg)<k and fr: tg.add(fr.pop(rng.randrange(len(fr))))
        while len(tg)<k: tg.add(rng.randrange(n))
        for t in tg: adj[n].add(t); adj[t].add(n)
        n+=1
        for _ in range(rel): relax()
    for _ in range(rel*N): relax()
    return adj
N=int(sys.argv[1])
for k in (2,3,4,6):
    for rel in (5,30):
        ds=[];Ls=[]
        for s in range(2):
            a=run(N,k,rel,s); d,L=dim(a,N,rng=random.Random(s)); ds.append(d); Ls.append(L)
        print(f"k={k} rel={rel:3d} d={np.nanmean(ds):5.2f} rmax={np.mean(Ls):.0f}",flush=True)

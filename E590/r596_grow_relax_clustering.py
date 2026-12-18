# r596: same alternation but RELAX drops u's LEAST-clustered edge (fewest common neighbours) and
# closes a triangle (u - neighbour-of-neighbour). A clustering/curvature flow; graph-only.
import numpy as np, random, sys
sys.path.insert(0,'.')
from r595_grow_relax import dim
def run(N,k,rel,seed):
    rng=random.Random(seed); adj=[set() for _ in range(N)]
    for i in range(1,k+2):
        for j in range(i): adj[i].add(j); adj[j].add(i)
    n=k+2
    def relax(u):
        if len(adj[u])<2: return
        v=rng.choice(tuple(adj[u]))
        nb=[w for w in adj[v] if w!=u and w not in adj[u]]
        if not nb: return
        w=rng.choice(nb)
        cn={x:len(adj[u]&adj[x]) for x in adj[u]}
        old=min(cn,key=lambda x:(cn[x],rng.random()))
        if len(adj[old])<=1 or cn[old]>=len(adj[u]&adj[w]): return   # only if it increases clustering
        adj[u].discard(old); adj[old].discard(u); adj[u].add(w); adj[w].add(u)
    while n<N:
        a=rng.randrange(n); tg={a}; fr=list(adj[a])
        while len(tg)<k and fr: tg.add(fr.pop(rng.randrange(len(fr))))
        while len(tg)<k: tg.add(rng.randrange(n))
        for t in tg: adj[n].add(t); adj[t].add(n)
        n+=1
        for _ in range(rel): relax(rng.randrange(n))
    for _ in range(rel*N//2): relax(rng.randrange(N))   # final relaxation pass
    return adj
N=int(sys.argv[1])
for k in (3,4,6,8):
    for rel in (5,20):
        ds=[];Ls=[]
        for s in range(2):
            a=run(N,k,rel,s); d,L=dim(a,N,rng=random.Random(s)); ds.append(d); Ls.append(L)
        print(f"k={k} rel={rel:3d} d={np.nanmean(ds):5.2f} rmax={np.mean(Ls):.0f}",flush=True)

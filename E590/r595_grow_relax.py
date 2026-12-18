# r595: Vedic lead r576. Alternating GROW (add node, attach to k nodes) and RELAX (triadic rewire:
# a node drops a random edge and links to a neighbour-of-neighbour). Graph-only, no embedding.
# Question: does the ball-growth dimension settle on one value independent of k and relax rate?
import numpy as np, random, sys
from collections import deque
def dim(adj,N,nsrc=40,rng=None):
    # fit N(r)~r^d on ball volumes, r range where ball<0.15N, average over sources
    import math
    srcs=rng.sample(range(N),nsrc); vols=[]
    for s in srcs:
        dist={s:0}; q=deque([s]); cnt=[1]
        while q:
            u=q.popleft()
            for v in adj[u]:
                if v not in dist:
                    dist[v]=dist[u]+1; q.append(v)
        mx=max(dist.values()); c=np.zeros(mx+1)
        for d in dist.values(): c[d]+=1
        vols.append(np.cumsum(c))
    L=min(len(v) for v in vols); V=np.mean([v[:L] for v in vols],axis=0)
    r=np.arange(L); m=(V<0.15*N)&(r>=2)
    if m.sum()<3: return float('nan'),L
    return np.polyfit(np.log(r[m]),np.log(V[m]),1)[0],L
def run(N,k,rel,mode,seed):
    rng=random.Random(seed); adj=[set() for _ in range(N)]
    for i in range(1,k+2):
        for j in range(i): adj[i].add(j); adj[j].add(i)
    n=k+2
    while n<N:
        # grow: attach to random existing node + (k-1) of its neighbourhood (local) or fully random
        if mode=='local':
            a=rng.randrange(n); tg={a}
            frontier=list(adj[a])
            while len(tg)<k and frontier:
                tg.add(frontier.pop(rng.randrange(len(frontier))))
            while len(tg)<k: tg.add(rng.randrange(n))
        else:
            tg=set(rng.sample(range(n),min(k,n)))
        for t in tg: adj[n].add(t); adj[t].add(n)
        n+=1
        for _ in range(rel):                      # relax steps per grow step
            u=rng.randrange(n)
            if len(adj[u])<2: continue
            v=rng.choice(tuple(adj[u]))
            nb=[w for w in adj[v] if w!=u and w not in adj[u]]
            if not nb: continue
            w=rng.choice(nb)
            old=rng.choice(tuple(adj[u]))            # drop a random edge of u (keeps edge count)
            if len(adj[old])<=1 or old==v: continue
            adj[u].discard(old); adj[old].discard(u); adj[u].add(w); adj[w].add(u)
    return adj
if __name__=="__main__":
    N=int(sys.argv[1]) if len(sys.argv)>1 else 3000
    print("N=%d  columns: mode k relax/grow -> dim (mean over 3 seeds), max radius"%N)
    for mode in ('random','local'):
        for k in (2,3,4,6):
            for rel in (0,2,10,40):
                ds=[];Ls=[]
                for s in range(3):
                    a=run(N,k,rel,mode,s); d,L=dim(a,N,rng=random.Random(s)); ds.append(d);Ls.append(L)
                print(f"{mode:6s} k={k} rel={rel:3d}  d={np.nanmean(ds):5.2f} +-{np.nanstd(ds):4.2f}  rmax={np.mean(Ls):.0f}",flush=True)

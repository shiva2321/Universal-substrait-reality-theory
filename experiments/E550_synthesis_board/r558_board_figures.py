import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np, math, textwrap
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
G,R,B,Y,GR="#d9f2e0","#fbdada","#dce9fb","#fff1c4","#eeeeee"
fig=plt.figure(figsize=(22,13.5),dpi=100); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,22); ax.set_ylim(0,13.5); ax.axis("off")
ax.text(11,13.1,"Reality_Theory board: the four open problems (2026-12-16)",ha="center",fontsize=22,weight="bold")
ax.text(11,12.7,"green = firm / works   red = wall (fails or typed in)   blue = numbers   yellow = cross-link.   Entry numbers (E..) point to project results.   Verdict: NONE of the four is solved.",ha="center",fontsize=11.5)
def box(x,y,w,h,t,c,fs=9.2,wrap=44,bold=False):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.02,rounding_size=0.08",fc=c,ec="#555",lw=1))
    ax.text(x+0.1,y+h-0.1,"\n".join(textwrap.fill(s,wrap) for s in t.split("\n")),va="top",ha="left",fontsize=fs,weight="bold" if bold else None)
cols=[(0.3,"1  Electron mass and 3 families","NOT SOLVED: why light is known, the number is not"),
      (5.8,"2  Why vacuum P = -energy","CONDITIONAL: follows from grain creation, creation is an input"),
      (11.3,"3  Dark matter and a0","NOT SOLVED: a0 = cH0/2pi stays typed in"),
      (16.8,"4  3+1 D, left-handed force, strengths","NOT SOLVED: chirality partly, rest typed in")]
data={
0:[("WORKS",G,"Light electron possible: protected zero mode, m = M0 e^(-M0 d); 51.5 e-folds to Planck, 14.5 at 1 TeV (E290).\nKoide = circulant with u^2=2, fits to 1.5e-5 (E260)."),
   ("WALLS",R,"Confined-energy Compton wall (E271): knots, loops, strain, bags all too big or no mass.\nHierarchy only moved into one number M0*d (E290).\nNo integer layer ratio within 3 sigma, 17:9 is 3.5 sigma off (E510).\nWhy u^2=2: no principle, 16.5 bits of tuning; 2026 papers (e.g. arXiv 2606.10060) also find no mechanism."),
   ("NUMBERS",B,"ln(M_Pl/m): e 51.53, mu 46.20, tau 43.37.\ngaps 5.332, 2.822; ratio 1.889.\nKoide u^2=2, phase ~2/9.")],
1:[("WORKS",G,"P = -dE/dV. If E = eps N and V = l N (grains created) then P = -rho exactly (E500).\nTrapped-energy bag needs this vacuum-like pressure: M = 4BV, weight = inertia (E190-193), 99.9% of everyday mass."),
   ("WALLS",R,"Medium that is only stretched (A) sits at P ~ 0 (-0.007 rho). Zero-point sum gives w = +1.5, never -1.\nB gets it from Lorentz invariance + counting: both inputs.\nCausal-set stress estimator too noisy to confirm.\nLambda: size = age^2 (coincidence), timing = const + small noise only (E255, E300)."),
   ("NUMBERS",B,"w: stretched -0.007, zero-point +1.5, creation -1 (exact).\nLambda x sqrt(V) = 0.72.")],
2:[("WORKS",G,"RAR with a0 = cH0/2pi fits 2696 SPARC points, 0.133 dex, 0.92 x (E370, E530).\nDM as medium superfluid alive as a model, 4-5 constants (E390)."),
   ("WALLS",R,"No rule gives cH0/2pi: horizon routes give cH0, 2 pi cH0, cH0/6 (E400, E530).\nCMB still needs CDM-like part (peak ratio 0.51 vs 0.98).\nClusters short x1.3-2. B noise must be global.\nWide binaries 2026: Newton favoured over MOND boost, ~2.5 sigma against MOND (arXiv 2602.24035)."),
   ("NUMBERS",B,"a0 1.06-1.2e-10; cH0/2pi = 1.04-1.13e-10 (H0 67-73).\nrho(a0)/rho(Lambda) = 1/(12 pi^2 OmegaL) = 1.2%.\nLambda-type rule differs by x1.21.")],
3:[("WORKS",G,"Chiral mode is robust: edge hand is topological, survives disorder (E520).\nOne light cone for photon + fermion on random 3D mesh: speed ratio 0.983 and closing (E490).\n1/alpha at the grain 33/49/53, all weak (E330s)."),
   ("WALLS",R,"No growth rule gives 4D: chains, thin layers, or drifting dimension (E470, E491). 3+1 typed in.\nLeft-ONLY force needs an orientation input; causal set is mirror-blind; wall route needs a 4th space direction (E520).\nNc=3 not forced by anomalies. No coupling derived; alpha = 2 free numbers."),
   ("NUMBERS",B,"1/alpha_grain 33, 49, 53.\ngravity (m_p/M_Pl)^2 = 6e-39 costs ~5 bits.\neps_R = 5.5e3 (m/M)^2 (toy).")]}
for i,(x,t,v) in enumerate(cols):
    ax.add_patch(FancyBboxPatch((x,11.2),5.1,1.25,boxstyle="round,pad=0.02",fc="#333",ec="#333"))
    ax.text(x+2.6,12.08,"\n".join(textwrap.wrap(t,30)),color="w",ha="center",va="center",fontsize=14,weight="bold")
    ax.text(x+2.6,11.5,"\n".join(textwrap.wrap(v,48)),color="#ffd966",ha="center",va="center",fontsize=9.5,weight="bold")
    hs=[1.6,2.2,1.15]; y=11.1
    for (lab,c,txt),h in zip(data[i],hs):
        y-=h; box(x,y,5.1,h-0.08,lab+": "+txt,c,fs=9.6,wrap=58); y-=0.05
# cross links
ax.text(0.3,6.1,"Cross-links found (yellow) and what the numbers say",fontsize=14,weight="bold")
links=[("A  One wall pair does three jobs (problems 1+4).  The same exp(-0.8 D) that makes the electron light gives the left-only coupling; right-handed leak eps_R = K (m/M)^2, K=5.5e3 from the toy. NEW (r556): the leak is 1.2e7 times bigger for the tau than the electron; tau Michel data (|g_RR|<0.17) then needs wall scale M > 0.1-2.5 TeV. Cost: a 4th (hidden) direction. STATUS: consistent, not a derivation, toy prefactor."),
       ("B  The hidden direction is shared (problems 1+4).  E290 needs a layered hidden direction (18 layers clean at 1 TeV, ~46 random, 64 at Planck); E520 needs a 4th direction for the wall; E491 growth gives layered worlds. Maybe one object. UNTESTED: E491's layers are time-layers (chains), not a spatial direction."),
       ("C  One cosmic length (problems 2+3).  Lambda size, a0 and rho(a0)/rho(L) all come from c/H0. New (r557): 3 undetermined numbers remain (OmegaL, 2 pi, 0.72), a0 cannot separate cH0/2pi from cH_Lambda/2pi (x1.21 vs data spread x1.13). It lowers the count, derives nothing."),
       ("D  51.5 vs 53.0 (problems 1+4)?  ln(M_Pl/m_e)=51.5 and 1/alpha_grain=53.0 look alike. r555: a near-equal pair among 4 such logs happens 32% of the time (1.6 bits). KILLED as a clue."),
       ("E  Creation medium (problems 2+4).  Creation gives P=-rho (B) but a causal set cannot tell left from right (needs orientation); A has a rest frame for orientation but P=0. Each side pays a different bill; no winner.")]
y=5.75
for t in links:
    h=0.95; box(0.3,y-h,21.4,h,t,Y,fs=10,wrap=190); y-=h+0.06
fig.savefig("board_fig1.png"); print("ok")

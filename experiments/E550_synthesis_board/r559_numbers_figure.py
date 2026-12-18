import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
m={'e':0.511e-3,'mu':0.105658,'tau':1.77693}; K=5.5e3
M=np.logspace(2,5,200)
fig,ax=plt.subplots(1,2,figsize=(14,5.2),dpi=110)
for k,c in zip(m,['C0','C1','C3']): ax[0].loglog(M,K*(m[k]/M)**2,color=c,label=k)
ax[0].axhline(0.17**2,ls='--',color='k'); ax[0].text(120,0.035,"tau data: |g_RR|<0.17 (weight 0.029)",fontsize=9)
ax[0].axhline(0.17,ls=':',color='gray'); ax[0].text(120,0.2,"amplitude reading 0.17",fontsize=9,color='gray')
ax[0].fill_between(M,K*10*(m['tau']/M)**2,K/10*(m['tau']/M)**2,color='C3',alpha=.15)
ax[0].set_xlabel("wall scale M (GeV)"); ax[0].set_ylabel("right-handed leak eps_R = K (m/M)^2"); ax[0].set_ylim(1e-16,1); ax[0].legend()
ax[0].set_title("Left-only force leak per lepton (toy K=5.5e3, band x10)")
names=["ln(L_H/l_P)","1/alpha_grain","ln(M_Pl/m_e)","ln(M_Pl/m_p)"]; v=[140.3,53.02,51.53,44.01]
ax[1].barh(names[::-1],v[::-1],color=['C2','C0','C3','C1'][::-1]); ax[1].set_title("Big log numbers: 51.5 vs 53.0 matches by chance 32% of the time (r555)")
for i,x in enumerate(v[::-1]): ax[1].text(x+1,i,f"{x:.1f}",va='center')
plt.tight_layout(); plt.savefig("board_fig2.png")

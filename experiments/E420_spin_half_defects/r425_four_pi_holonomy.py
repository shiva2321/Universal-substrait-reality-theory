"""r425: smallest toy for spin-1/2 from a defect: 4 pi periodicity (Z2 holonomy of rotation loops).
Config space of a spatially rotated hedgehog/frame = SO(3), pi_1 = Z2. A wavefunction on it may be double valued
(Finkelstein-Rubinstein). We test: (a) lift sign of loops, (b) deformation invariance, (c) belt trick (4pi loop contracts).
numpy only."""
import numpy as np
rng=np.random.default_rng(1)
def rot_to_quat(R):
    t=np.trace(R); w=np.sqrt(max(1+t,0))/2
    if w>1e-6:
        return np.array([w,(R[2,1]-R[1,2])/(4*w),(R[0,2]-R[2,0])/(4*w),(R[1,0]-R[0,1])/(4*w)])
    i=np.argmax(np.diag(R)); j,k=(i+1)%3,(i+2)%3
    q=np.zeros(4); s=np.sqrt(max(R[i,i]-R[j,j]-R[k,k]+1,0))/2
    q[1+i]=s; q[0]=(R[k,j]-R[j,k])/(4*s); q[1+j]=(R[j,i]+R[i,j])/(4*s); q[1+k]=(R[k,i]+R[i,k])/(4*s); return q
def quat_to_rot(q):
    w,x,y,z=q/np.linalg.norm(q)
    return np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
def expm_axis(v):
    a=np.linalg.norm(v)
    if a<1e-14: return np.eye(3)
    n=v/a; K=np.array([[0,-n[2],n[1]],[n[2],0,-n[0]],[-n[1],n[0],0]])
    return np.eye(3)+np.sin(a)*K+(1-np.cos(a))*K@K
def lift_sign(Rs):
    """continuous SU(2) lift of a closed SO(3) path; return q_end . q_start (+1 trivial class, -1 nontrivial)"""
    q0=rot_to_quat(Rs[0]); prev=q0; 
    for R in Rs[1:]:
        q=rot_to_quat(R)
        if q@prev<0: q=-q
        prev=q
    return float(np.sign(prev@q0)), prev@q0
N=4000
# (a) rotation about z by 2 pi k
for k in (1,2,3,4):
    Rs=[expm_axis(np.array([0,0,th])) for th in np.linspace(0,2*np.pi*k,N*k+1)]
    print(f"rotation loop {k}x2pi: closed in SO(3) err={np.abs(Rs[-1]-Rs[0]).max():.1e}, lift sign={lift_sign(Rs)[0]:+.0f}")
# (b) random smooth closed loops in SO(3) = exp(Fourier series in Lie algebra) composed with Rz(2 pi m t)
bad=0; counts={+1:0,-1:0}
for trial in range(300):
    m=rng.integers(0,4); t=np.linspace(0,1,N+1)
    A=rng.normal(size=(3,4))*0.4; B=rng.normal(size=(3,4))*0.4
    def v(tt): return sum(A[:,n]*np.cos(2*np.pi*(n+1)*tt)+B[:,n]*np.sin(2*np.pi*(n+1)*tt) for n in range(4))
    # closed loop: Rz(2 pi m t) * exp(v(t)-v(0)) (v-v0 vanishes at t=0,1)
    Rs=[expm_axis(np.array([0,0,2*np.pi*m*tt]))@expm_axis(v(tt)-v(0)) for tt in t]
    s,_=lift_sign(Rs); counts[int(s)]+=1
    if s!=(-1)**m: bad+=1
print("random closed loops: class matches parity of winding m in",300-bad,"of 300",counts)
# (c) belt trick: 4 pi loop q(t)=(cos t,0,0,sin t) -> contract on S3 latitude circles, project to SO(3), check each loop closes
print("belt trick: homotopy s: 4pi rotation loop -> constant; loop closure error and max angle swept")
for alpha in np.linspace(np.pi/2,0,7):
    ts=np.linspace(0,2*np.pi,N+1)
    Rs=[quat_to_rot(np.array([np.cos(alpha),np.sin(alpha)*np.cos(t),0,np.sin(alpha)*np.sin(t)])) for t in ts]
    ang=max(np.arccos(np.clip((np.trace(R)-1)/2,-1,1)) for R in Rs[::50])
    print(f"  alpha={alpha:.3f}  closure err={np.abs(Rs[-1]-Rs[0]).max():.1e}  lift sign={lift_sign(Rs)[0]:+.0f}  max rotation angle={ang:.3f}")
print("2 pi loop (lift is a half great circle, endpoints antipodal) cannot be contracted: sign -1 is invariant under all deformations tested in (b).")

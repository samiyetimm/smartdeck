"""Rev D: X alt ucu uzun dil (L 150, b28, t8/10/12) ile X zayıf eksen Ncr düşüşü (2B kademeli kiriş FE, pim-pim, □50/44/38×2,5, t_cor). TAHMİN: çatal dönme tutması yok sayıldı."""
import numpy as np
from scipy.linalg import eigh
E=210000.
def Ib(b,t): t=(t-0.04)*0.9/0.95; return (b**4-(b-2*t)**4)/12
def ncr(segs):  # segs: [(L, EI)] pinned-pinned, 2D beam FE, geometric stiffness
    els=[]
    for L,I in segs:
        n=max(2,int(L/20)); els+= [(L/n,I)]*n
    N=len(els)+1; K=np.zeros((2*N,2*N)); G=np.zeros_like(K)
    for e,(l,I) in enumerate(els):
        k=E*I/l**3*np.array([[12,6*l,-12,6*l],[6*l,4*l*l,-6*l,2*l*l],[-12,-6*l,12,-6*l],[6*l,2*l*l,-6*l,4*l*l]])
        g=1/(30*l)*np.array([[36,3*l,-36,3*l],[3*l,4*l*l,-3*l,-l*l],[-36,-3*l,36,-3*l],[3*l,-l*l,-3*l,4*l*l]])
        ix=[2*e,2*e+1,2*e+2,2*e+3]; K[np.ix_(ix,ix)]+=k; G[np.ix_(ix,ix)]+=g
    fr=[i for i in range(2*N) if i not in (0,2*(N-1))]
    w=eigh(K[np.ix_(fr,fr)],G[np.ix_(fr,fr)],eigvals_only=True); return w[w>0].min()
L=1778.; ov=150.
def boru(Ltube):
    Ls=(Ltube+2*ov)/3
    return [(Ls-ov,Ib(50,2.5)),(ov,Ib(44,2.5)),(Ls-2*ov,Ib(44,2.5)),(ov,Ib(38,2.5)),(Ls-ov,Ib(38,2.5))]
n0=ncr(boru(L))
print("Ncr tüp (50/44/38, pim-pim) kN",n0/1e3)
for t in (8,10,12):
    for Ld in (150,):
        Iw=28*t**3/12
        n1=ncr([(Ld,Iw)]+boru(L-Ld))
        print(f"dil t{t} b28 L{Ld}: zayıf eksen Ncr {n1/1e3:.1f} kN oran {n1/n0:.3f}")

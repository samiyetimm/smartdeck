"""SD-BK-03 Manşonlu bacak kulağı (kaynaklı alt grup; A ve B ORTAK) — dikme rev B □70. Kerem KARAR 2026-12-02 (M-1).
= SD-BK-03-1 yarım manşon (soğuk büküm L 73×73×3, ri 4 eş merkez, boy 180; S350GD+Z275)
+ SD-BK-03-2 kulak plakası 37 (çıkıntı) × 60 (z) × 4, Ø10,5 +0,1/0 ×2 (S355MC), +x yüzünde bacak çatalı (pim z 150).
X alt kulağı A'da 2 × SD-BK-03-2 aynı plaka (+y yüzü, pim z 50, SD-DA-00 kaynak grubunda); B'de SD-BK-05 kaçık kutu çatal.
Gerekçe: Deniz v1.3 (analiz/sonuclar/v13_ozet.md): 2 mm boru yüzü X kulağı 0,94, bacak kulağı 1,33 < 2; kaynak 1,61.
Yarım manşon borunun +x ve +y (iç) yüzlerine oturur; A'da L kılıf SD-DA-01, B'de SD-BK-04 ile uç uca kaynakla kapalı
halka → kulak kuvveti 3 mm halkanın dört yüzüne yayılır. Delik manşon yüzünden 19 = boru yüzünden 22 (rev A pivotu), kenar 18.
Parça koordinatı = montaj (A köşesi): boru x,y ∈ [0,70]; manşon dış köşesi (73,73), z ∈ [10,190];
çatal plakaları eksen x/y = 35 etrafında iç açıklık 52 (plaka 5–9 ve 61–65)."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _ortak import P, AG, KAYNAKLI, olc

NO = "SD-BK-03"
MANSON_RENK = (0.66, 0.70, 0.74)


def yarim_manson(L=None, renk=MANSON_RENK, ad="SD-BK-03-1"):
    """L profil, dış köşe (A,A), kanatlar −x ve −y yönünde (boru +x/+y yüzlerini sarar)."""
    L = P.BK3_L if L is None else L
    pr, S, sab = AG.L_profil(P.BK3_A, P.BK3_T, P.DK_RO)
    a = AG.kalin_sac(pr, S, sab, 0.0, L, [], P.BK3_T, [], False, hs=8.0, hz=10.0, ad=ad, renk=renk)
    return a.dondur(AG.Rz(np.pi)).tasi((P.BK3_A, P.BK3_A, 0.0))


def kulak(renk=KAYNAKLI, kayma=0.0):
    """plaka yerel: x = çıkıntı [0,37], y = yükseklik [0,60], z = kalınlık [0,4]; delik (19, 30).
    kayma > 0: rev D X alt kulağı SD-BK-03-3 (çıkıntı 37 + kayma, delik 19 + kayma)."""
    ad = "SD-BK-03-2" if kayma == 0 else "SD-BK-03-3"
    return AG.plaka(P.BK3_KULAK_C + kayma, P.BK3_KULAK_H, P.BK2_T,
                    [(P.BK2_E - P.BK3_T + kayma, P.BK3_KULAK_H / 2, P.BK2_D, 8.0)], 6.0, 6.0, ad, renk)


def kulak_x():
    """iki kulak plakasının x aralıkları (eksen boru ekseni, iç açıklık 52)."""
    c = P.DK1_B / 2; a = 52.0 / 2
    return [(c - a - P.BK2_T, c - a), (c + a, c + a + P.BK2_T)]


RXK = np.array([[0, 0, 1.0], [1, 0, 0], [0, 1, 0]])   # X kulağı: (cx, hy, tz) -> (x=tz, y=cx, z=hy), +y yüzünde
RBK = np.array([[1.0, 0, 0], [0, 0, 1], [0, 1, 0]])   # bacak kulağı: (cx, hy, tz) -> (x=cx, y=tz, z=hy), +x yüzünde


def x_kulaklari():
    """A dikmesi X alt çatalı: 2 × SD-BK-03-2, +y manşon yüzünde (y = 73), pim z 50."""
    zk = P.Z_KULAK_X - P.BK3_KULAK_H / 2
    ad = "SD-BK-03-2" if P.X_ALT_KAYMA == 0 else "SD-BK-03-3"
    return {f"{ad} X#{i+1}": kulak(kayma=P.X_ALT_KAYMA).dondur(RXK).tasi((x0, P.BK3_A, zk)) for i, (x0, x1) in enumerate(kulak_x())}


def gruplar():
    """SD-BK-03 alt grubu, montaj koordinatında (manşon z 10–190 + bacak çatalı)."""
    zb = P.Z_KULAK_BACAK - P.BK3_KULAK_H / 2
    p = {"SD-BK-03-1": yarim_manson().tasi((0, 0, P.BK3_Z0))}
    for i, (y0, y1) in enumerate(kulak_x()):
        p[f"SD-BK-03-2 B#{i+1}"] = kulak().dondur(RBK).tasi((P.BK3_A, y0, zb))
    return p


def ag():
    return AG.birlestir(list(gruplar().values()), NO)


if __name__ == "__main__":
    g = gruplar()
    for k, v in g.items():
        assert AG.kontrol(v)["manifold"] and AG.hacim(v) > 0, k
    r = olc(ag(), NO)
    for k, v in g.items():
        print(k, round(AG.hacim(v) * P.RHO, 4), "kg")

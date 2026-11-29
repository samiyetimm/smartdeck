"""SD-PM-01 Tutsak dikme pimi Ø14 h11, C45+N (TAHMİN) + SD-PM-02 yay gövdesi + çekme halkası.
TAHMİN ölçüler (Kerem onayı bekliyor), düzen: pim ucu dikme x=0 dış yüzüne gömme (çıkıntı 0),
yay gövdesi +x iç yüzüne kaynaklı, halka gövde ucunda; çekme yönü +x, strok 62 (iç boru +x duvarını boşaltır).
Yay SD-PM-03 gövde içinde (görünmez, modellenmedi). Parça koordinatı: pim ekseni x, montaj z/y ofseti montajda.
gövde x ∈ [0,160], baş x ∈ [160,165], yaka x ∈ [64,70]; yay gövdesi x ∈ [60,147], kapak [147,150]."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _ortak import P, AG, PIM, GALV_KOYU, olc

NO = "SD-PM-01"
RY = AG.Ry(np.pi / 2)  # z ekseni -> x ekseni


def _x(a, x0):
    return a.dondur(RY).tasi((x0, 0, 0))


def ag_pim(renk=PIM, cekili=0.0):
    """cekili: +x yönünde çekme miktarı (0 = takılı, PM1_STROK = serbest)."""
    g = _x(AG.silindir(P.PM1_D / 2, P.PM1_L, 32, NO, renk, nz=8), 0.0)
    yaka = _x(AG.silindir(P.PM1_YAKA_D / 2, P.PM1_YAKA_L, 32, NO + " yaka", renk), P.PM1_YAKA_X)
    bas = _x(AG.silindir(P.PM1_BAS_D / 2, P.PM1_BAS_L, 32, NO + " baş", renk), P.PM1_L)
    R = P.HALKA_IC_D / 2 + P.HALKA_TEL_D / 2
    halka = AG.simit(R, P.HALKA_TEL_D / 2, 48, 12, "halka", (0.80, 0.16, 0.12))
    halka = halka.dondur(AG.Rx(np.pi / 2))  # x-z düzleminde
    halka = halka.tasi((P.PM1_L + P.PM1_BAS_L + R - 2.0, 0, 0))
    return [a.tasi((cekili, 0, 0)) for a in (g, yaka, bas, halka)]


def _yuv_boru(dd, ic, L, ad, renk, n=40):
    r = dd / 2

    def profil(s):
        a = s / r; nn = np.array([np.cos(a), np.sin(a)]); return r * nn, nn
    S = 2 * np.pi * r
    return AG.kalin_sac(profil, S, list(np.linspace(0, S, n + 1)), 0.0, L, [], (dd - ic) / 2, [], True,
                        hs=S / n, hz=max(L / 4, 3), ad=ad, renk=renk)


def ag_govde(renk=GALV_KOYU):
    b = _x(_yuv_boru(P.PM2_DD, P.PM2_ID, P.PM2_L, "SD-PM-02", renk), 60.0)
    k = _x(_yuv_boru(P.PM2_DD, P.PM2_KAPAK_ID, P.PM2_KAPAK_T, "SD-PM-02 kapak", renk), 60.0 + P.PM2_L)
    return [b, k]


if __name__ == "__main__":
    olc(AG.birlestir(ag_pim()[:3]), NO)
    olc(AG.birlestir(ag_govde()), "SD-PM-02")

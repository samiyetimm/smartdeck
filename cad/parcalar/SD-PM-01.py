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
    b = _x(_yuv_boru(P.PM2_DD, P.PM2_ID, P.PM2_L, "SD-PM-02", renk), P.PM2_X0)
    k = _x(_yuv_boru(P.PM2_DD, P.PM2_KAPAK_ID, P.PM2_KAPAK_T, "SD-PM-02 kapak", renk), P.PM2_X0 + P.PM2_L)
    return [b, k]


def ag_yay(cekili=0.0, renk=(0.20, 0.35, 0.65), m=8, ns=36):
    """SD-PM-03 basma yayı (helis tel, kapalı uçlu katı ağ): yaka arka yüzü (x = YAKA_X + YAKA_L + cekili) ile
    kapak iç yüzü (x = PM2_X0 + PM2_L) arasında. TAHMİN ölçüler (parametreler PM3_*)."""
    x0 = P.PM1_YAKA_X + P.PM1_YAKA_L + cekili; x1 = P.PM2_X0 + P.PM2_L
    r = P.PM3_TEL_D / 2; R = P.PM3_ORT_D / 2 - 0.0
    n = P.PM3_SARIM * ns + 1
    th = np.linspace(0, 2 * np.pi * P.PM3_SARIM, n)
    x = np.linspace(x0 + r, x1 - r, n)
    C = np.column_stack([x, R * np.cos(th), R * np.sin(th)])
    Tg = np.gradient(C, axis=0); Tg /= np.linalg.norm(Tg, axis=1)[:, None]
    N1 = np.column_stack([np.zeros(n), np.cos(th), np.sin(th)])
    N1 -= (N1 * Tg).sum(1)[:, None] * Tg; N1 /= np.linalg.norm(N1, axis=1)[:, None]
    N2 = np.cross(Tg, N1)
    ph = np.linspace(0, 2 * np.pi, m, endpoint=False)
    V = (C[:, None, :] + r * (np.cos(ph)[None, :, None] * N1[:, None, :] + np.sin(ph)[None, :, None] * N2[:, None, :])).reshape(-1, 3)
    T = []
    for i in range(n - 1):
        for j in range(m):
            a = i * m + j; b = i * m + (j + 1) % m; c = a + m; d = b + m
            T += [(a, b, d), (a, d, c)]
    V = np.vstack([V, C[0], C[-1]]); c0, c1 = len(V) - 2, len(V) - 1
    for j in range(m):
        T.append((c0, (j + 1) % m, j)); T.append((c1, (n - 1) * m + j, (n - 1) * m + (j + 1) % m))
    a = AG.Ag(V, np.array(T), "SD-PM-03", renk)
    if AG.hacim(a) < 0:
        a.T = a.T[:, ::-1]
    return a


if __name__ == "__main__":
    if P.DIKME_REV != "A":
        y = ag_yay(); print("SD-PM-03", AG.kontrol(y), round(AG.hacim(y) * P.RHO * 1000, 1), "g")
    olc(AG.birlestir(ag_pim()[:3]), NO)
    olc(AG.birlestir(ag_govde()), "SD-PM-02")

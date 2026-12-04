"""B dikmesi rev B teknik resim seti (A3, ISO) — yedek yol (FreeCAD TechDraw yok, STEP YOK).
Sayfalar: 1 SD-DB-00 rev B kaynaklı grup (montaj resmi, balon, parça listesi) · 2 SD-BK-05 kaçık kutu çatal (kaynaklı alt grup)
· 3 SD-BK-04 düz yarım manşon.
Görünüşler B'nin GERÇEK konumunda (y aynası): ön görünüş −y'den (A tarafından) bakış, u = x; sol görünüş −x'ten, u = y_l;
üst görünüş/kesit +z'den, v = −y_l. Burada y_l = 800 − y (B köşesinden A'ya doğru) = parça scriptlerindeki yerel y.
Ölçüler cad/parametreler.py (DIKME_REV = "B"); kütleler modelden (montaj_revB.sd_db_00).
Çalıştır: python3 cad/resim_revB_DB.py -> cad/cikti/V2/revB/resim/SD-DB-00_revB_teknik_resim.pdf (+ PNG)
"""
import os, sys
import numpy as np
CAD = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CAD); sys.path.insert(0, os.path.join(CAD, "parcalar"))
import parametreler as P
import ag as AG
from resim import Sayfa, donustur, kare_kesit, PdfPages
from _ortak import RESIM
import montaj_revB as MB
from resim_revB import rect, notlar, L_kesit, kaynak_sembol, f, ISO13715, STEP_NOTU, antet as _antet

TARIH = "2026-12-03"
KONTROL = os.environ.get("SD_KONTROL_DB", "K. Yıldız")   # Kerem Yıldız kalite kapısı 2026-12-03 (ofis KARAR, R-1…R-3, G-1…G-3)
KG = {}


def kutle(no):
    if not KG:
        db = MB.sd_db_00()
        h = lambda *ks: sum(AG.hacim(db[k]) for k in ks) * P.RHO
        b5 = [k for k in db if k.startswith("SD-BK-05")]
        KG.update({"SD-DK-01": h("SD-DK-01"), "SD-BK-04": h("SD-BK-04"), "SD-AY-01": h("SD-AY-01"),
                   "SD-BK-03": h("SD-BK-03-1", "SD-BK-03-2 B#1", "SD-BK-03-2 B#2"), "SD-BK-05": h(*b5),
                   "SD-PM-02": h("SD-PM-02", "SD-PM-02 kapak"), "SD-DB-00": h(*db.keys()),
                   "SD-BK-03-2": h("SD-BK-03-2 B#1")})
        for k in b5:
            KG[k] = h(k)
    return KG[no]


def kgs(no):
    return f"{kutle(no):.3f} kg".replace(".", ",")


def antet(S, d, s, n):
    d = dict(d); d.setdefault("tarih", TARIH); d.setdefault("kontrol", KONTROL)
    _antet(S, d, s, n)


# B kaçık kutu çatal plakaları (yerel x, y_l, z) — parcalar/SD-BK-05.py ile aynı kaynak
(A0, A1), (B0, B1) = P.BK5_X                      # 57–61, 113–117
YK, YM, KT, T4 = P.BK5_KANAT_Y0, P.BK3_A, P.BK5_KAPAK_T, P.BK2_T   # 17, 73, 4, 4
Z0, Z1 = P.Z_KULAK_X - 30.0, P.Z_KULAK_X + 30.0  # 20, 80
YP = P.DK1_B + P.BK2_E                             # 92
R5 = P.BK2_D / 2
KUTU = {  # ad: (x0, x1, y0, y1)  (z Z0…Z1; kapaklar ayrı)
    "1": (A0, A1, YM, YM + P.BK3_KULAK_C), "2": (B0, B1, YK, YM + P.BK3_KULAK_C), "3": (A1, B0, YM, YM + T4),
    "4": (YM, YM + T4, YK, YM), "6": (YM + T4, B0, YK, YK + T4)}
KAPAK = (YM + T4, B0, YK, YM)


def bk05_on(S, T, gizli_delik=True):
    """Ön görünüş (A tarafından, −y bakış): u = x, v = z."""
    for k in ("1", "2"):
        x0, x1 = KUTU[k][:2]; rect(S, T, x0, Z0, x1, Z1)
        if gizli_delik:
            for zz in (P.Z_KULAK_X - R5, P.Z_KULAK_X + R5):
                S.cizgi([T(x0, zz), T(x1, zz)], "gizli")
    S.cizgi([T(A1, Z0), T(B0, Z0)], "kalin"); S.cizgi([T(A1, Z1), T(B0, Z1)], "kalin")      # sırt
    rect(S, T, KAPAK[0], Z0 - KT, KAPAK[1], Z0); rect(S, T, KAPAK[0], Z1, KAPAK[1], Z1 + KT)


def bk05_sol(S, T):
    """Sol görünüş (−x'ten): u = y_l, v = z. Görünen: iç plaka yüzü (delik), kanat, kapak uçları."""
    y1 = YM + P.BK3_KULAK_C
    rect(S, T, YK, Z0, y1, Z1); S.cizgi([T(YM, Z0), T(YM, Z1)], "kalin")
    rect(S, T, YK, Z0 - KT, YM, Z0); rect(S, T, YK, Z1, YM, Z1 + KT)
    S.daire(T(YP, P.Z_KULAK_X), R5 * T.k)


def bk05_kesit(S, T, kesit=True):
    """z = 50 yatay kesit: u = x, v = −y_l. Plakalar 1, 2 delikte (y_l 92 ± 5,25) kesik."""
    for k, (x0, x1, y0, y1) in KUTU.items():
        parcalar = [(y0, y1)]
        if k in ("1", "2"):
            parcalar = [(y0, YP - R5), (YP + R5, y1)]
        for (ya, yb) in parcalar:
            q = [T(x0, -ya), T(x1, -ya), T(x1, -yb), T(x0, -yb)]
            if kesit:
                S.dolu(q, renk="black")
            S.cizgi(q, "kalin", kapali=True)


def _T(o, k, ayna=False):
    t = donustur(o, k, ayna); t.k = k
    return t


# =====================================================================================================
def sayfa_DB00(pdf, sayfa_no, toplam):
    S = Sayfa(); S.cerceve()
    b, L = P.DK1_B, P.DK1_L; z0 = P.DK1_Z0; zp = MB.Z_PIM
    A, mt, mz0, mL = P.BK3_A, P.BK3_T, P.BK3_Z0, P.BK3_L
    kc, kh = P.BK3_KULAK_C, P.BK3_KULAK_H
    zx, zb = P.Z_KULAK_X, P.Z_KULAK_BACAK
    gx = P.PM2_X0; gL = P.PM2_L + P.PM2_KAPAK_T; gr = P.PM2_DD / 2
    k = 1 / 5
    ZK1, ZK2, BOS = 330.0, 870.0, 40.0

    def zm(z):
        return z if z <= ZK1 else (z - ZK2 + ZK1 + BOS)

    def kirik_dikdortgen(T, x0, x1, za, zb_, tip="kalin"):
        for xx in (x0, x1):
            S.cizgi([T(xx, zm(za)), T(xx, ZK1)], tip); S.cizgi([T(xx, ZK1 + BOS), T(xx, zm(zb_))], tip)
        S.cizgi([T(x0, zm(za)), T(x1, zm(za))], tip); S.cizgi([T(x0, zm(zb_)), T(x1, zm(zb_))], tip)

    def kirik_cizgisi(T, x0, x1):
        for zz in (ZK1, ZK1 + BOS):
            xs = np.linspace(x0 - 3, x1 + 3, 9)
            ys = zz + np.array([0, 0, 0, 6, -6, 0, 0, 0, 0]) * 0.5
            S.cizgi([T(x, y) for x, y in zip(xs, ys)], "ince")

    # ================= Ön görünüş 1:5 (A tarafından, −y'den bakış; u = x, v = z), kırık
    T = _T((50, 170), k)
    kirik_dikdortgen(T, 0, b, max(z0, mz0 + mL), z0 + L)
    rect(S, T, -mt, mz0, 0, mz0 + mL); rect(S, T, 0, mz0, A, mz0 + mL)          # SD-BK-04 x kanadı + SD-BK-03-1 +y kanadı
    S.cizgi([T(0, 0), T(P.AY1_X, 0), T(P.AY1_X, P.AY1_T), T(A, P.AY1_T)], "kalin")
    S.cizgi([T(0, P.AY1_T), T(0, mz0)], "kalin"); S.cizgi([T(b, P.AY1_T), T(b, mz0)], "kalin")
    rect(S, T, A, zb - kh / 2, A + kc, zb + kh / 2); S.daire(T(b + P.BK2_E, zb), P.BK2_D / 2 * k)
    bk05_on(S, T, gizli_delik=False)
    rect(S, T, gx, zm(zp) - gr, gx + gL, zm(zp) + gr)
    kirik_cizgisi(T, -mt, b)
    S.eksen(T(-8, zm(zp)), T(gx + gL + 8, zm(zp))); S.eksen(T(b / 2, -10), T(b / 2, zm(z0 + L) + 10))
    S.eksen(T(A0 - 6, zx), T(B1 + 6, zx))
    S.olcu(T(gx + gL, 0), T(gx + gL, zm(z0 + L)), -40, "953", yon="dusey")
    S.olcu(T(gx + gL, 0), T(gx + gL, zm(zp)), -31, "908 ±0,5", yon="dusey")
    S.olcu(T(gx + gL, 0), T(gx + gL, mz0 + mL), -22, "190", yon="dusey")
    S.olcu(T(0, 0), T(P.AY1_X, 0), -8, "100", yon="yatay")
    S.olcu(T(0, zm(z0 + L)), T(gx + gL, zm(z0 + L)), 6, f(gx + gL), yon="yatay")
    S.yazi((T(-40, 0)[0], T(0, zm(z0 + L))[1] + 17), "Ön görünüş 1:5 (kırık, A tarafından)", 3.3, kalin=True)
    S.daire(T(60, 95), 17, "ince"); S.yazi(T(60, 95) + np.array([13, 12]), "D", 5, kalin=True)
    S.daire(T(110, zm(zp)), 11, "ince"); S.yazi(T(110, zm(zp)) + np.array([8, 8]), "E", 5, kalin=True)
    S.kesit_izi(T(-30, zx), T(B1 + 30, zx), "F", (0, -1))
    S.balon(T(b / 2, zm(zp) - 40), T(b / 2, zm(zp) - 40) + np.array([-26, -4]), 1)
    S.balon(T(-1.5, 120), T(-1.5, 120) + np.array([-18, 6]), 2)
    S.balon(T(90, 1.5), T(90, 1.5) + np.array([-36, -12]), 3)
    S.balon(T(A + 20, zb + 20), T(A + 20, zb) + np.array([10, 22]), 4)
    S.balon(T(B1, Z1 - 10), T(B1, Z1) + np.array([16, 6]), 5)
    S.balon(T(gx + 60, zm(zp) - gr), T(gx + 60, zm(zp)) + np.array([14, -14]), 6)

    # ================= Sol görünüş 1:5 (−x'ten; ön görünüşün SAĞINDA): u = y_l, v = z
    T2 = _T((168, 170), k)
    kirik_dikdortgen(T2, 0, b, max(z0, mz0 + mL), z0 + L)
    rect(S, T2, -mt, mz0, b, mz0 + mL); rect(S, T2, b, mz0, A, mz0 + mL)          # SD-BK-04 x kanadı önde, BK-03-1 kenarı
    S.cizgi([T2(0, 0), T2(P.AY1_Y, 0), T2(P.AY1_Y, P.AY1_T), T2(A, P.AY1_T)], "kalin")
    S.cizgi([T2(0, P.AY1_T), T2(0, mz0)], "kalin"); S.cizgi([T2(b, P.AY1_T), T2(b, mz0)], "kalin")
    rect(S, T2, YM, Z0, YM + P.BK3_KULAK_C, Z1); S.daire(T2(YP, zx), R5 * k)
    S.daire(T2(b / 2, zm(zp)), P.PM1_D / 2 * k)
    kirik_cizgisi(T2, -mt, b)
    S.eksen(T2(-8, zm(zp)), T2(b + 8, zm(zp))); S.eksen(T2(b / 2, -10), T2(b / 2, zm(z0 + L) + 10))
    S.olcu(T2(YM + kc, 0), T2(YM + kc, zx), -8, "50 ±0,5", yon="dusey")
    S.olcu(T2(0, 0), T2(P.AY1_Y, 0), -8, "80", yon="yatay")
    S.olcu(T2(-mt, zm(z0 + L)), T2(YM + kc, zm(z0 + L)), 4, "113", yon="yatay")
    S.olcu(T2(-mt, zm(z0 + L)), T2(b / 2, zm(z0 + L)), 11, "38", yon="yatay")
    S.yazi((T2(-mt, 0)[0] - 4, T2(0, zm(z0 + L))[1] + 17), "Sol görünüş 1:5 (kırık)", 3.3, kalin=True)

    # ================= Üst görünüş 1:5 (ön görünüşün ALTINDA): u = x, v = −y_l
    T3 = _T((50, 132), k)
    dis, ic = kare_kesit(b, P.DK_RO, P.DK1_T)
    S.cizgi([T3(p[0] + b / 2, -(p[1] + b / 2)) for p in dis], "kalin", kapali=True)
    S.cizgi([T3(p[0] + b / 2, -(p[1] + b / 2)) for p in ic], "kalin", kapali=True)
    S.cizgi([T3(-mt + u, -(-mt + v)) for u, v in L_kesit(A, mt, P.DK_RO)], "kalin", kapali=True)     # SD-BK-04
    S.cizgi([T3(A - u, -(A - v)) for u, v in L_kesit(A, mt, P.DK_RO)], "kalin", kapali=True)         # SD-BK-03-1
    for (y0, y1) in MB.BK3.kulak_x():
        rect(S, T3, A, -y0, A + kc, -y1)
    x0k, x1k, y0k, y1k = KAPAK; rect(S, T3, x0k, -y0k, x1k, -y1k)
    for kk in ("1", "2", "3"):
        x0, x1, y0, y1 = KUTU[kk]; rect(S, T3, x0, -y0, x1, -y1)
    S.cizgi([T3(A, -P.AY1_Y), T3(P.AY1_X, -P.AY1_Y), T3(P.AY1_X, -A)], "gizli")
    rect(S, T3, gx, -(b / 2 - gr), gx + gL, -(b / 2 + gr))
    S.eksen(T3(b / 2, 6), T3(b / 2, -(A + kc + 6))); S.eksen(T3(-8, -b / 2), T3(gx + gL + 6, -b / 2))
    S.olcu(T3(-mt, mt), T3(A, mt), 5, "76", yon="yatay")
    S.yazi((T3(-40, 0)[0], T3(0, -(YM + kc))[1] - 9), "Üst görünüş 1:5 (A aşağıda)", 3.3, kalin=True)

    # ================= Kesit F–F 1:2 (z = 50): halka (SD-BK-04 dış + SD-BK-03-1 iç) + SD-BK-05
    T4 = _T((132, 138), 1 / 2)
    pol_b = np.vstack([dis + b / 2, (dis + b / 2)[:1], (ic + b / 2)[:1], (ic + b / 2)[::-1]])
    S.dolu([T4(p[0] + b / 2, -(p[1] + b / 2)) for p in dis], renk="black"); S.dolu([T4(p[0] + b / 2, -(p[1] + b / 2)) for p in ic], renk="white", z=1.5)
    S.cizgi([T4(p[0] + b / 2, -(p[1] + b / 2)) for p in dis], "kalin", kapali=True)
    S.cizgi([T4(p[0] + b / 2, -(p[1] + b / 2)) for p in ic], "kalin", kapali=True)
    pk = [T4(-mt + u, -(-mt + v)) for u, v in L_kesit(A, mt, P.DK_RO)]; S.dolu(pk, renk="black", z=1.7); S.cizgi(pk, "kalin", kapali=True)
    pm = [T4(A - u, -(A - v)) for u, v in L_kesit(A, mt, P.DK_RO)]; S.dolu(pm, renk="black", z=1.7); S.cizgi(pm, "kalin", kapali=True)
    bk05_kesit(S, T4)
    S.eksen(T4(A0 - 8, -YP), T4(B1 + 8, -YP)); S.eksen(T4(b / 2, 8), T4(b / 2, -(YM + kc + 6)))
    S.olcu(T4(A1, -(YM + kc)), T4(B0, -(YM + kc)), -8, "52 +0,5/0", yon="yatay")
    S.olcu(T4(A0, -(YM + kc)), T4(B1, -(YM + kc)), -16, "60", yon="yatay")
    S.olcu(T4(0, mt), T4(A0, mt), 6, "57 ±0,3", yon="yatay")
    S.olcu(T4(B1, -YM), T4(B1, -YP), -6, "19 ±0,2", yon="dusey")
    S.olcu(T4(B1, 0), T4(B1, -YM), -22, "73", yon="dusey")
    S.olcu(T4(B1, -YP), T4(B1, -(YM + kc)), -14, "18", yon="dusey")
    S.olcu(T4(-mt, 0), T4(-mt, -YK), 8, "17", yon="dusey")
    S.kilavuz(T4(-mt, -40), T4(-25, 10), "SD-BK-03-1 t3 (dış)", h=2.4)
    S.kilavuz(T4(A - 1.5, -30), T4(A + 12, -8), "SD-BK-03-1 t3 (iç)", h=2.4)
    S.yazi((T4(-10, 0)[0], T4(0, 0)[1] + 19), "Kesit F–F 1:2 (z = 50) · kol-2 düzlemi x 62–112", 3.3, kalin=True)

    # ================= Detay D 1:2 (ayak, ön görünüş z 0…220)
    T5 = _T((250, 92), 1 / 2)
    S.cizgi([T5(-mt, mz0), T5(-mt, mz0 + mL), T5(A, mz0 + mL), T5(A, mz0), T5(-mt, mz0)], "kalin")
    S.cizgi([T5(0, mz0), T5(0, mz0 + mL)], "kalin")
    S.cizgi([T5(0, mz0 + mL), T5(0, 220)], "kalin"); S.cizgi([T5(b, mz0 + mL), T5(b, 220)], "kalin")
    S.cizgi([T5(0, 0), T5(P.AY1_X, 0), T5(P.AY1_X, P.AY1_T), T5(A, P.AY1_T)], "kalin")
    S.cizgi([T5(0, P.AY1_T), T5(0, mz0)], "kalin"); S.cizgi([T5(b, P.AY1_T), T5(b, mz0)], "kalin")
    rect(S, T5, A, zb - kh / 2, A + kc, zb + kh / 2); S.daire(T5(b + P.BK2_E, zb), P.BK2_D / 4)
    bk05_on(S, T5)
    S.cizgi([T5(-10, 220), T5(-mt, 220), T5(20, 226), T5(30, 214), T5(b + 6, 220)], "ince")
    S.eksen(T5(b + P.BK2_E - 14, zb), T5(b + P.BK2_E + 14, zb)); S.eksen(T5(b + P.BK2_E, zb - 14), T5(b + P.BK2_E, zb + 14))
    S.eksen(T5(A0 - 6, zx), T5(B1 + 6, zx))
    S.olcu(T5(B1, Z0 - KT), T5(B1, Z1 + KT), -5, "68", yon="dusey")
    S.olcu(T5(B1, Z0), T5(B1, Z1), -13, "60", yon="dusey")
    S.olcu(T5(A0, Z1 + KT), T5(B1, Z1 + KT), 4, "60", yon="yatay")
    S.olcu(T5(KAPAK[0], Z1 + KT), T5(KAPAK[1], Z1 + KT), 11, "36", yon="yatay")
    S.olcu(T5(-mt, 0), T5(-mt, zb), 24, "150 ±0,5", yon="dusey")
    S.olcu(T5(-mt, 0), T5(-mt, zx), 14, "50 ±0,5", yon="dusey")
    S.olcu(T5(-mt, 0), T5(-mt, Z0 - KT), 6, "16", yon="dusey")
    S.olcu(T5(b, zb + kh / 2), T5(A + kc, zb + kh / 2), 6, "40", yon="yatay")
    kaynak_sembol(S, T5(A + 10, zb - kh / 2), T5(A + 64, 118), "a2", "kulak–manşon 2 yüz")
    kaynak_sembol(S, T5(B1, Z1 - 6), T5(B1 + 40, 30), "a3", "SD-BK-05 → manşon (4 dikiş)")
    kaynak_sembol(S, T5(A, P.AY1_T), T5(A + 70, -24), "a1,5", "boru–plaka çevre")
    kaynak_sembol(S, T5(A, mz0 + mL), T5(A + 40, 175), "a1,5", "manşon–boru üst+alt")
    S.yazi((T5(10, 0)[0], T5(0, 220)[1] + 10), "Detay D 1:2", 3.5, kalin=True)

    # ================= Detay E 1:2 (pim bölgesi, ön görünüş, z = 908) — A ile aynı
    T6 = _T((300, 208), 1 / 2)
    r = P.DK1_DELIK_D / 2
    S.cizgi([T6(0, -34), T6(0, 34)], "kalin"); S.cizgi([T6(b, -34), T6(b, -gr)], "kalin"); S.cizgi([T6(b, gr), T6(b, 34)], "kalin")
    for zz in (-34, 34):
        S.cizgi([T6(-4, zz), T6(b + 4, zz)], "ince")
    rect(S, T6, gx, -gr, gx + P.PM2_L, gr); rect(S, T6, gx + P.PM2_L, -gr, gx + gL, gr)
    for zz in (-r, r):
        S.cizgi([T6(0, zz), T6(P.DK1_T, zz)], "gizli"); S.cizgi([T6(b - P.DK1_T, zz), T6(b, zz)], "gizli")
    S.cizgi([T6(0, -8), T6(P.PM1_L + P.PM1_BAS_L, -8), T6(P.PM1_L + P.PM1_BAS_L, 8), T6(0, 8)], "ince")
    S.eksen(T6(-8, 0), T6(P.PM1_L + 30, 0)); S.eksen(T6(b / 2, -38), T6(b / 2, 38))
    S.olcu(T6(gx, gr), T6(gx + gL, gr), 6, f(gL), yon="yatay")
    S.olcu(T6(0, 34), T6(b, 34), 5, "70", yon="yatay")
    S.olcu(T6(gx + gL, -gr), T6(gx + gL, gr), -8, "Ø32", yon="dusey")
    xy0 = P.PM1_YAKA_X; xy1 = xy0 + P.PM1_YAKA_L
    rect(S, T6, xy0, -P.PM1_YAKA_D / 2, xy1, P.PM1_YAKA_D / 2, "ince")
    ry = P.PM3_ORT_D / 2; xs = np.linspace(xy1, gx + P.PM2_L, 2 * P.PM3_SARIM + 1)
    S.cizgi([T6(x_, ry * (1 if i % 2 else -1)) for i, x_ in enumerate(xs)], "ince")
    S.yazi((T6(10, 0)[0], T6(0, -42)[1]), "ince çizgi: pim Ø16 h11, yaka Ø24, yay SD-PM-03 (Ø2 tel, 9 sarım)", 2.1)
    S.yazi((T6(-4, 0)[0], T6(0, 60)[1]), "Detay E 1:2 (z = 908, A ile aynı)", 3.5, kalin=True)

    # ================= parça listesi + notlar
    S.tablo(232, 284, [("No", 7), ("Parça no", 21), ("Ad", 72), ("Ad.", 8), ("Malzeme", 29), ("kg/ad", 12)],
            [["1", "SD-DK-01", "Dikme dış boru □70×2 L950 rev B", "1", "S350GD+Z275", f(round(kutle('SD-DK-01'), 3))],
             ["2", "SD-BK-03-1", "Yarım manşon L73×73×3 L180, kulaksız", "1", "S350GD+Z275", f(round(kutle('SD-BK-04'), 3))],
             ["3", "SD-AY-01", "Taban plakası 100×80×3 rev B", "1", "S350GD+Z275", f(round(kutle('SD-AY-01'), 3))],
             ["4", "SD-BK-03", "Manşonlu bacak kulağı (03-1 + 2×03-2)", "1", "bkz. SD-BK-03", f(round(kutle('SD-BK-03'), 3))],
             ["5", "SD-BK-05", "Kaçık kutu çatal (kaynaklı, 6 plaka)", "1", "S355MC t4", f(round(kutle('SD-BK-05'), 3))],
             ["6", "SD-PM-02", "Yay gövdesi Ø32×2,5 L100 + kapak", "1", "E235 (TAHMİN)", f(round(kutle('SD-PM-02'), 3))]],
            baslik=f"Parça listesi — SD-DB-00 rev B toplam {kgs('SD-DB-00')} (modelden)", h=2.4, sh=5.0)
    notlar(S, 22, 66, [
        "1. Kaynak MAG, EN ISO 5817 C. Boru dikişleri a1,5; halka alın dikişleri, kulak–manşon a2; SD-BK-05 → manşon a3 (TAHMİN, Deniz).",
        "2. z = 0: taban plakası alt yüzü. B GERÇEK konumda çizildi (SD-DA-00'ın y aynası): ön görünüş A tarafından (−y) bakış.",
        "3. B'de L kılıf YOK (B kayar): halka = SD-BK-03-1 kulaksız (dış yüzler) + SD-BK-03 içindeki 03-1 (iç), z 10–190. (SD-BK-04 iptal, a1.8)",
        "4. KRİTİK teleskop ve kademe yuvası: SD-DA-00 rev B not 3–4 ile aynı (EN 10305-5 özel, çap boşluğu 0,10…1,90;",
        "    z 908 ±0,5, Ø16,5 +0,2/0; Z275 ile min ≈ 0,02 → prototipte kayma kontrolü T-14.6/5).",
        "5. KRİTİK X kol-2 çatalı (SD-BK-05): delikler eş eksen Ø0,2, z 50 ±0,5, y_l 92 ±0,3; iç açıklık 52 +0,5/0.",
        "    x_max 117 (SD-BK-05), yay gövdesi 173, halka 227 (R-8). Alt kapak z 16 ≥ 0 (B kayarken tahtaya değmez).",
        "6. Pim SD-PM-01 Ø16 h11, yay SD-PM-03 ve iç boru SD-DK-02 ayrı parça (gruba dahil değil). SD-BK-05 (S355MC, kaplamasız)",
        "    kaynak sonrası Zn-zengin boya. Kesitlerde ince et dolu siyah (ISO 128-50). " + ISO13715,
        "7. Belirtilmeyen tol. ISO 2768-mK. " + STEP_NOTU], h=2.2)
    antet(S, {"no": "SD-DB-00", "ad": "B dikmesi kaynaklı grup", "ek": "□70, Ø16 pim, SD-BK-03-1 halka, SD-BK-05 kaçık çatal",
              "malzeme": "bkz. parça listesi", "yuzey": "Z275 + kaynakta Zn rötuş", "kutle": kgs("SD-DB-00"),
              "olcek": "1:5 (1:2)", "tip": "Montaj resmi (kaynaklı)"}, sayfa_no, toplam)
    S.kaydet(pdf, os.path.join(RESIM, "SD-DB-00_revB.png"))


# =====================================================================================================
def sayfa_BK05(pdf, sayfa_no, toplam):
    S = Sayfa(); S.cerceve()
    zx = P.Z_KULAK_X; y1 = YM + P.BK3_KULAK_C
    # ---- Ön görünüş 1:1 (A tarafından, −y bakış): u = x, v = z  (x 57 → kağıt 90)
    T = _T((-10, 174), 1)
    bk05_on(S, T)
    S.cizgi([T(YM, Z0 - KT - 14), T(YM, Z1 + KT + 4)], "eksen")
    S.yazi(T(YM - 2, Z0 - KT - 16), "manşon +x yüzü", 2.2, ha="right")
    S.eksen(T(A0 - 8, zx), T(B1 + 8, zx))
    S.olcu(T(A0, Z1 + KT), T(B1, Z1 + KT), 12, "60 ±0,3", yon="yatay")
    S.olcu(T(A1, Z1 + KT), T(B0, Z1 + KT), 5, "52 +0,5/0", yon="yatay")
    S.olcu(T(B1, Z0 - KT), T(B1, Z1 + KT), -16, "68", yon="dusey")
    S.olcu(T(B1, Z0), T(B1, Z1), -8, "60 ±0,3", yon="dusey")
    S.olcu(T(KAPAK[0], Z0 - KT), T(KAPAK[1], Z0 - KT), -6, "36", yon="yatay")
    S.olcu(T(KAPAK[1], Z0 - KT), T(B1, Z0 - KT), -6, "4", yon="yatay")
    S.yazi((T(A0, 0)[0] - 10, T(0, Z1 + KT)[1] + 22), "Ön görünüş 1:1 (A tarafından)", 3.5, kalin=True)
    S.kesit_izi(T(A0 - 22, zx), T(B1 + 26, zx), "F", (0, -1))
    for no, (p, d) in {1: ((A0 + 2, Z1 - 8), (-20, 8)), 2: ((B1 - 2, Z0 + 10), (14, -8)), 3: ((90, 30), (-40, -6)),
                       5: ((105, Z0 - 2), (25, -12))}.items():
        S.balon(T(*p), T(*p) + np.array(d), no)
    # ---- Sol görünüş 1:1 (−x'ten, ön görünüşün SAĞINDA): u = y_l
    T2 = _T((120, 174), 1)
    bk05_sol(S, T2)
    S.eksen(T2(YP - 9, zx), T2(YP + 9, zx)); S.eksen(T2(YP, zx - 9), T2(YP, zx + 9))
    S.olcu(T2(YK, Z1 + KT), T2(y1, Z1 + KT), 12, "93 ±0,3", yon="yatay")
    S.olcu(T2(YK, Z1 + KT), T2(YM, Z1 + KT), 5, "56", yon="yatay")
    S.olcu(T2(YM, Z0), T2(YP, Z0), -6, "19 ±0,2", yon="yatay")
    S.olcu(T2(YP, Z0), T2(y1, Z0), -6, "18", yon="yatay")
    S.olcu(T2(y1, Z0), T2(y1, zx), -8, "30 ±0,2", yon="dusey")
    S.cap(T2(YP, zx), R5, "2× Ø10,5 +0,1/0", aci=-140, uzun=16, h=2.6)
    S.yazi((T2(YK, 0)[0], T2(0, Z1 + KT)[1] + 22), "Sol görünüş 1:1", 3.5, kalin=True)
    # ---- Kesit F–F 1:1 (z = 50; ön görünüşün ALTINDA, +z'den bakış): u = x, v = −y_l
    T3 = _T((223, 217), 1)
    bk05_kesit(S, T3)
    S.eksen(T3(A0 - 8, -YP), T3(B1 + 8, -YP))
    S.olcu(T3(B1, -YK), T3(B1, -y1), -14, "93", yon="dusey")
    S.olcu(T3(B1, -YK), T3(B1, -YM), -6, "56", yon="dusey")
    S.olcu(T3(A0, -YM), T3(A0, -y1), 8, "37", yon="dusey")
    S.olcu(T3(YM, -YK), T3(B0, -YK), 6, "40", yon="yatay")
    S.olcu(T3(A0, -y1), T3(YM, -y1), -14, "16", yon="yatay")
    S.olcu(T3(A1, -y1), T3(B0, -y1), -6, "52 +0,5/0", yon="yatay")
    S.kilavuz(T3(A1 + 20, -(YM + 2)), T3(A1 + 30, -(YM + 14)), "3 sırt t4", h=2.4)
    S.kilavuz(T3(YM + 2, -45), T3(YM + 18, -48), "4 kanat t4", h=2.4)
    S.kilavuz(T3(95, -(YK + 2)), T3(105, -8), "6 uç plakası t4", h=2.4)
    S.yazi((T3(A0, 0)[0] - 10, T3(0, -y1)[1] - 27), "Kesit F–F 1:1 (z = 50)", 3.5, kalin=True)
    # ---- SD-BK-05-2 dış plaka 1:1 (kesim ölçüsü)
    T4 = _T((135, 80), 1)
    w = y1 - YK
    rect(S, T4, 0, 0, w, 60); S.daire(T4(YP - YK, 30), R5)
    S.eksen(T4(YP - YK - 9, 30), T4(YP - YK + 9, 30)); S.eksen(T4(YP - YK, 21), T4(YP - YK, 39))
    S.olcu(T4(0, 60), T4(w, 60), 6, "93 ±0,3", yon="yatay"); S.olcu(T4(0, 0), T4(0, 60), 7, "60 ±0,3", yon="dusey")
    S.olcu(T4(0, 0), T4(YP - YK, 0), -7, "75 ±0,2", yon="yatay"); S.olcu(T4(w, 0), T4(w, 30), -7, "30 ±0,2", yon="dusey")
    S.cap(T4(YP - YK, 30), R5, "Ø10,5 +0,1/0", aci=130, uzun=14, h=2.6)
    S.yazi((T4(0, 0)[0], T4(0, 60)[1] + 14), "SD-BK-05-2 dış plaka 1:1 (t 4)", 3.3, kalin=True)
    # ---- tablolar
    pl = lambda n: f(round(kutle(n), 3))
    S.tablo(232, 284, [("No", 7), ("Parça no", 20), ("Ad", 50), ("Kesim (mm)", 34), ("Ad.", 7), ("Mlz.", 16), ("kg/ad", 11)],
            [["1", "SD-BK-03-2", "İç plaka (= bacak kulak pl.)", "37×60×4 Ø10,5", "1", "S355MC", pl("SD-BK-05-1 iç plaka")],
             ["2", "SD-BK-05-2", "Dış plaka", "93×60×4 Ø10,5", "1", "S355MC", pl("SD-BK-05-2 dış plaka")],
             ["3", "SD-BK-05-3", "Sırt", "52×60×4", "1", "S355MC", pl("SD-BK-05-3 sırt")],
             ["4", "SD-BK-05-4", "Kanat", "56×60×4", "1", "S355MC", pl("SD-BK-05-4 kanat")],
             ["5", "SD-BK-05-5", "Kapak", "36×56×4", "2", "S355MC", pl("SD-BK-05-5 kapak alt")],
             ["6", "SD-BK-05-6", "Uç plakası", "36×60×4", "1", "S355MC", pl("SD-BK-05-6 uç plakası")]],
            baslik=f"Parça listesi — SD-BK-05 toplam {kgs('SD-BK-05')} (modelden)", h=2.3, sh=4.8)
    S.tablo(22, 150, [("Delik", 11), ("Plaka", 11), ("y_l", 15), ("z", 15), ("Ø", 21), ("Eksen", 12)],
            [["D1", "1", "92 ±0,3", "50 ±0,5", "10,5 +0,1/0", "x"], ["D2", "2", "92 ±0,3", "50 ±0,5", "10,5 +0,1/0", "x"]],
            baslik="Delik tablosu (montaj koordinatı)", h=2.3, sh=4.8)
    notlar(S, 22, 66, [
        "1. Kerem Yıldız KARAR 2026-12-02: X kol-2 kaçık düzlemi (x 62–112) için manşona kaynaklı kapalı kutu çatal;",
        "    krank ve pim konsolu RED. Yalnız B dikmesi (SD-DB-00) alt ucu; y_l = 800 − y, manşon dış köşesi (73, 73).",
        "2. Kaynak MAG, EN ISO 5817 C: plakalar arası köşe a3 (t4); kutu → SD-BK-03-1 (+x, +y yüzü) a3 çevre (TAHMİN, Deniz).",
        "3. KRİTİK: D1–D2 eş eksen Ø0,2 (kaynaktan SONRA birlikte delme/raybalama önerisi); iç açıklık 52 +0,5/0 (kol □50).",
        "4. Plaka 1 = SD-BK-03-2 (Kerem KARAR b, ortak parça). Kaçıklık: ≈ 0,4 kN·m burulma + 0,32 kN·m eğilme → dikmeye.",
        "5. Kesitte ince et dolu siyah (ISO 128-50). " + ISO13715 + " Belirtilmeyen tol. ISO 2768-mK.",
        "6. " + STEP_NOTU], h=2.2)
    antet(S, {"no": "SD-BK-05", "ad": "Kaçık kutu çatal (X kol-2)", "ek": "kaynaklı alt grup, 7 plaka · yalnız B dikmesi",
              "malzeme": "S355MC sac t4 (EN 10149-2)", "yuzey": "Zn-zengin boya (TAHMİN)",
              "kutle": kgs("SD-BK-05"), "olcek": "1:1", "tip": "Parça resmi (kaynaklı)", "rev": "A"}, sayfa_no, toplam)
    S.kaydet(pdf, os.path.join(RESIM, "SD-BK-05.png"))


# =====================================================================================================
def sayfa_BK04(pdf, sayfa_no, toplam):
    S = Sayfa(); S.cerceve()
    A, mt, mL = P.BK3_A, P.BK3_T, P.BK3_L
    # ön görünüş 1:2 (x-kanadına dıştan bakış): u = y_l (−3…70 → 0…73), v = z (0…180)
    T = _T((50, 120), 1 / 2)
    rect(S, T, 0, 0, A, mL); S.cizgi([T(mt, 0), T(mt, mL)], "ince"); S.cizgi([T(mt + P.DK_RO, 0), T(mt + P.DK_RO, mL)], "ince")
    S.eksen(T(A / 2, -6), T(A / 2, mL + 6))
    S.olcu(T(0, 0), T(0, mL), 10, "180 ±0,5", yon="dusey"); S.olcu(T(0, 0), T(A, 0), -8, "73 ±0,5", yon="yatay")
    S.yazi((T(0, 0)[0], T(0, mL)[1] + 14), "Ön görünüş 1:2", 3.5, kalin=True)
    S.kesit_izi(T(-14, mL / 2), T(A + 14, mL / 2), "A", (0, -1))
    # sol görünüş 1:2
    T2 = _T((128, 120), 1 / 2)
    rect(S, T2, 0, 0, A, mL); S.cizgi([T2(A - mt, 0), T2(A - mt, mL)], "ince"); S.cizgi([T2(A - mt - P.DK_RO, 0), T2(A - mt - P.DK_RO, mL)], "ince")
    S.olcu(T2(0, 0), T2(A, 0), -8, "73 ±0,5", yon="yatay")
    S.yazi((T2(0, 0)[0], T2(0, mL)[1] + 14), "Sol görünüş 1:2", 3.5, kalin=True)
    # üst görünüş / kesit 1:1
    T3 = _T((230, 130), 1)
    pl = [T3(u, v) for u, v in L_kesit(A, mt, P.DK_RO)]
    S.tara(pl); S.cizgi(pl, "kalin", kapali=True)
    S.cizgi([T3(mt, mt), T3(mt + P.DK1_B, mt), T3(mt + P.DK1_B, mt + P.DK1_B), T3(mt, mt + P.DK1_B)], "gizli")
    S.yazi(T3(25, 35), "boru □70 izi (gizli)", 2.6)
    S.olcu(T3(0, 0), T3(A, 0), -8, "73 ±0,5", yon="yatay"); S.olcu(T3(0, 0), T3(0, A), 8, "73 ±0,5", yon="dusey")
    S.olcu(T3(A, 0), T3(A, mt), -6, "3", yon="dusey")
    S.kilavuz(T3(mt + P.DK_RO * 0.3, mt + P.DK_RO * 0.3), T3(30, 20), "ri 4 / R_dış 7 (boru R4 eş merkez)", h=2.6)
    S.yazi((T3(0, 0)[0], T3(0, 0)[1] - 20), "Kesit A–A 1:1 (her z; = üst görünüş)", 3.5, kalin=True)
    S.tablo(232, 284, [("No", 8), ("Parça no", 22), ("Ad", 62), ("Ad.", 8), ("Malzeme", 30), ("kg/ad", 13)],
            [["1", "SD-BK-03-1", "Yarım manşon L73×73×3, L180", "1", "S350GD+Z275", f(round(kutle('SD-BK-04'), 3))]],
            baslik=f"SD-BK-03-1 — {kgs('SD-BK-04')} (modelden)", h=2.4, sh=5.0)
    notlar(S, 22, 66, [
        "1. Soğuk büküm (abkant) L73×73×3, ri 4 (= boru dış R4 eş merkez), S350GD+Z275 sac (EN 10346). Delik yok.",
        "2. A ve B ortak: A/B'de SD-BK-03 içinde 1'er (iç yüzler, kulaklı); B'de ayrıca 1 adet KULAKSIZ, borunun DIŞ yüzlerine",
        "    (x = 0 ve y = 800), z 10–190; iki yarım manşon uç uca alın dikişi a2 (2×) → kapalı halka.",
        "3. Kerem KARAR 2026-12-03 (a1.8): SD-BK-04 numarası İPTAL → bu parça; parça çeşidi −1.",
        "4. Kesim uçları dik ≤ 0,5. Dış yüz çıkıntısı 3 ≤ 8 (§14.3-7). " + ISO13715,
        "5. Belirtilmeyen tol. ISO 2768-mK. " + STEP_NOTU], h=2.2)
    antet(S, {"no": "SD-BK-03-1", "ad": "Yarım manşon L73×73×3 L180", "ek": "A ve B ortak (B'de 1 adet kulaksız; A/B'de SD-BK-03 içinde 1'er)",
              "malzeme": "S350GD+Z275 (EN 10346)", "yuzey": "Z275, kesimde Zn rötuş", "kutle": kgs("SD-BK-04"),
              "olcek": "1:2 (1:1)", "tip": "Parça resmi", "rev": "A"}, sayfa_no, toplam)
    S.kaydet(pdf, os.path.join(RESIM, "SD-BK-03-1.png"))


if __name__ == "__main__":
    assert P.SET_REV == "B", "Bu rev B/2026-12-04 resim seti: rev C geometrisiyle karışmasın → SD_SET_REV=B ile çalıştır (Emre 2026-12-05)"
    os.makedirs(RESIM, exist_ok=True)
    yol = os.path.join(RESIM, "SD-DB-00_revB_teknik_resim.pdf")
    N = 3
    with PdfPages(yol) as pdf:
        sayfa_DB00(pdf, 1, N)
        sayfa_BK05(pdf, 2, N)
        sayfa_BK04(pdf, 3, N)
        d = pdf.infodict(); d["Title"] = "SD-DB-00 B dikmesi teknik resim seti rev B"; d["Author"] = "E. Kaya (SmartDeck)"
    print(yol, {k: round(v, 3) for k, v in KG.items()})

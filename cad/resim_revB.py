"""Dikme rev B teknik resim seti (A3, ISO) — yedek yol (FreeCAD TechDraw yok, STEP YOK).
Sayfalar: 1 SD-DA-00 rev B kaynaklı grup (montaj resmi, balon, parça listesi) · 2 SD-DK-01 rev B · 3 SD-DK-02 rev B ·
4 SD-BK-03 manşonlu bacak kulağı (SD-BK-03-1 + SD-BK-03-2) · 5 SD-DA-01 rev B L kılıf.
SD-DK-01/02 ve SD-DA-01 sayfaları rev A çizim kodundan (resim_SD-DA-00.py) rev B ölçüleriyle türetilir (metin yamaları
assert ile denetlenir). Ölçüler cad/parametreler.py (DIKME_REV = "B"); kütleler modelden.
Çalıştır: python3 cad/resim_revB.py -> cad/cikti/V2/revB/resim/SD-DA-00_revB_teknik_resim.pdf (+ PNG)
"""
import os, sys, types
import numpy as np
CAD = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CAD); sys.path.insert(0, os.path.join(CAD, "parcalar"))
import parametreler as P
assert P.DIKME_REV == "B"
import ag as AG
from resim import Sayfa, donustur, kare_kesit, PdfPages
from _ortak import yukle, RESIM
import montaj_revB as MB

TARIH = "2026-12-02"
STEP_NOTU = "STEP YOK: build123d/OCP kurulamadı; model numpy katı ağ (STL), resim matplotlib."
KONTROL = os.environ.get("SD_KONTROL", "K. Yıldız")   # Kerem Yıldız kalite kapısı 2026-12-02 (ofis KARAR), rev B seti
ISO13715 = "Keskin kenarlar ISO 13715 −0,3…−0,5 kırık (çapaksız)."
KG = {}


def kutle(no):
    if not KG:
        da = MB.sd_da_00()
        h = lambda k: AG.hacim(da[k]) * P.RHO
        KG.update({"SD-DK-01": h("SD-DK-01"), "SD-DA-01": h("SD-DA-01"), "SD-AY-01": h("SD-AY-01"),
                   "SD-BK-03-1": h("SD-BK-03-1"), "SD-BK-03-2": h("SD-BK-03-2 X#1"),
                   "SD-PM-02": h("SD-PM-02") + h("SD-PM-02 kapak"),
                   "SD-DK-02": AG.hacim(yukle("SD-DK-02").ag(renkli=False)) * P.RHO,
                   "SD-DA-00": sum(AG.hacim(v) for v in da.values()) * P.RHO})
        KG["SD-BK-03"] = KG["SD-BK-03-1"] + 2 * KG["SD-BK-03-2"]
    return KG[no]


def kgs(no):
    return f"{kutle(no):.3f} kg".replace(".", ",")


def f(x):
    s = f"{x:.2f}".rstrip("0").rstrip(".")
    return s.replace(".", ",")


def rect(S, T, x0, y0, x1, y1, tip="kalin"):
    S.cizgi([T(x0, y0), T(x1, y0), T(x1, y1), T(x0, y1)], tip, kapali=True)


def notlar(S, x, y, satirlar, h=2.3, baslik="Notlar"):
    S.yazi((x, y), baslik, 3.0, kalin=True)
    for i, s in enumerate(satirlar):
        S.yazi((x, y - 4.0 * (i + 1)), s, h)


def L_kesit(a, t, ri, n=10):
    """L profil kesit çokgeni: dış köşe (0,0), kanatlar +u ve +v."""
    ro = ri + t
    th = np.linspace(np.pi, 1.5 * np.pi, n)
    dis = np.vstack([[[0, a]], np.column_stack([ro + ro * np.cos(th), ro + ro * np.sin(th)]), [[a, 0]]])
    ic = np.vstack([[[t, a]], np.column_stack([ro + ri * np.cos(th), ro + ri * np.sin(th)]), [[a, t]]])
    return np.vstack([dis, ic[::-1]])


def kaynak_sembol(S, p, q, a, s, h=2.4):
    p = np.asarray(p, float); q = np.asarray(q, float)
    S.cizgi([p, q], "ince"); S.ok(p, p - q)
    L = max(30, len(s) * h * 0.55 + 16)
    S.cizgi([q, q + [L, 0]], "ince")
    S.cizgi([[q[0] + 9, q[1]], [q[0] + 13, q[1]], [q[0] + 9, q[1] + 4]], "ince", kapali=True)
    S.yazi((q[0] + 0.5, q[1] + 0.8), a, 2.6); S.yazi((q[0] + 14, q[1] + 0.8), s, h)


_ANTET0 = Sayfa.antet


def _antet_revB(self, a):
    a = dict(a); a["ref"] = "V2 · şartname v1.4 · a1.7"; a.setdefault("onay", "— (Sami)")
    return _ANTET0(self, a)


Sayfa.antet = _antet_revB


def antet(S, d, sayfa_no, toplam):
    a = {"rev": "B", "tarih": TARIH, "kontrol": KONTROL, "onay": "— (Sami)", "durum": "denetim bekliyor",
         "ref": "V2 · şartname v1.4 · a1.7", "sayfa": f"{sayfa_no}/{toplam}"}
    a.update(d); S.antet(a)


# =====================================================================================================
def sayfa_DA00(pdf, sayfa_no, toplam):
    S = Sayfa(); S.cerceve()
    b, L = P.DK1_B, P.DK1_L; z0 = P.DK1_Z0; zp = MB.Z_PIM; ta = P.DA1_T
    A, mt, mz0, mL = P.BK3_A, P.BK3_T, P.BK3_Z0, P.BK3_L
    kc, kh, kt = P.BK3_KULAK_C, P.BK3_KULAK_H, P.BK2_T
    zx, zb = P.Z_KULAK_X, P.Z_KULAK_BACAK
    gx = P.PM2_X0; gL = P.PM2_L + P.PM2_KAPAK_T; gr = P.PM2_DD / 2
    k = 1 / 5
    ZK1, ZK2, BOS = 330.0, 870.0, 40.0

    def zm(z):
        return z if z <= ZK1 else (z - ZK2 + ZK1 + BOS)

    def kirik_dikdortgen(T, x0, x1, za, zb_, tip="kalin"):
        for xx in (x0, x1):
            if zb_ <= ZK1 or za >= ZK2:
                S.cizgi([T(xx, zm(za)), T(xx, zm(zb_))], tip)
            else:
                S.cizgi([T(xx, zm(za)), T(xx, ZK1)], tip); S.cizgi([T(xx, ZK1 + BOS), T(xx, zm(zb_))], tip)
        S.cizgi([T(x0, zm(za)), T(x1, zm(za))], tip); S.cizgi([T(x0, zm(zb_)), T(x1, zm(zb_))], tip)

    def kirik_cizgisi(T, x0, x1):
        for zz in (ZK1, ZK1 + BOS):
            xs = np.linspace(x0 - 3, x1 + 3, 9)
            ys = zz + np.array([0, 0, 0, 6, -6, 0, 0, 0, 0]) * 0.5
            S.cizgi([T(x, y) for x, y in zip(xs, ys)], "ince")

    # ================= Ön görünüş 1:5 (−y'den bakış), kırık: u = x, v = z
    T = donustur((55, 170), k)
    kirik_dikdortgen(T, 0, b, z0, z0 + L)
    S.cizgi([T(-ta, 0), T(-ta, zm(P.DA1_L)), T(b, zm(P.DA1_L))], "kalin")                       # L kılıf (ön kanat)
    S.cizgi([T(0, 0), T(P.AY1_X, 0), T(P.AY1_X, P.AY1_T), T(b + mt, P.AY1_T)], "kalin")         # taban plakası
    rect(S, T, b, mz0, A, mz0 + mL)                                                              # manşon +x kanadı
    rect(S, T, A, zb - kh / 2, A + kc, zb + kh / 2)                                              # bacak çatalı
    S.daire(T(b + P.BK2_E, zb), P.BK2_D / 2 * k)
    rect(S, T, gx, zm(zp) - gr, gx + gL, zm(zp) + gr)                                            # yay gövdesi
    kirik_cizgisi(T, -ta, b)
    S.eksen(T(-8, zm(zp)), T(gx + gL + 8, zm(zp))); S.eksen(T(b / 2, -10), T(b / 2, zm(z0 + L) + 10))
    S.olcu(T(gx + gL, 0), T(gx + gL, zm(z0 + L)), -40, "953", yon="dusey")
    S.olcu(T(gx + gL, 0), T(gx + gL, zm(zp)), -31, "908 ±0,5", yon="dusey")
    S.olcu(T(gx + gL, 0), T(gx + gL, zm(P.DA1_L)), -22, "300", yon="dusey")
    S.olcu(T(gx + gL, 0), T(gx + gL, mz0 + mL), -13, "190", yon="dusey")
    S.olcu(T(0, 0), T(P.AY1_X, 0), -8, "100", yon="yatay")
    S.olcu(T(0, zm(z0 + L)), T(gx + gL, zm(z0 + L)), 6, f(gx + gL), yon="yatay")
    S.yazi((T(-40, 0)[0], T(0, zm(z0 + L))[1] + 17), "Ön görünüş 1:5 (kırık)", 3.3, kalin=True)
    S.daire(T(50, 95), 15, "ince"); S.yazi(T(50, 95) + np.array([11, 11]), "D", 5, kalin=True)
    S.daire(T(110, zm(zp)), 11, "ince"); S.yazi(T(110, zm(zp)) + np.array([8, 8]), "E", 5, kalin=True)
    S.kesit_izi(T(-30, zx), T(b + 70, zx), "F", (0, 1))
    S.balon(T(b / 2, zm(zp) - 40), T(b / 2, zm(zp) - 40) + np.array([-26, -4]), 1)
    S.balon(T(-1.5, 250), T(-1.5, 250) + np.array([-20, 0]), 2)
    S.balon(T(85, 1.5), T(85, 1.5) + np.array([-36, -12]), 3)
    S.balon(T(A + 20, zb + 20), T(A + 20, zb) + np.array([10, 22]), 4)
    S.balon(T(gx + 60, zm(zp) - gr), T(gx + 60, zm(zp)) + np.array([14, -14]), 6)

    # ================= Sol görünüş 1:5 (−x'ten, ön görünüşün SAĞINDA): u = −y
    T2 = donustur((172, 170), k, ayna_x=True)
    kirik_dikdortgen(T2, 0, b, z0, z0 + L)
    S.cizgi([T2(-ta, 0), T2(-ta, zm(P.DA1_L)), T2(b, zm(P.DA1_L))], "kalin")
    rect(S, T2, b, mz0, A, mz0 + mL)
    rect(S, T2, A, zx - kh / 2, A + kc, zx + kh / 2)
    S.daire(T2(b + P.BK2_E, zx), P.BK2_D / 2 * k)
    S.cizgi([T2(0, 0), T2(P.AY1_Y, 0), T2(P.AY1_Y, P.AY1_T), T2(A, P.AY1_T)], "kalin")
    S.daire(T2(b / 2, zm(zp)), P.PM1_D / 2 * k)
    kirik_cizgisi(T2, -ta, b)
    S.eksen(T2(-8, zm(zp)), T2(b + 8, zm(zp))); S.eksen(T2(b / 2, -10), T2(b / 2, zm(z0 + L) + 10))
    S.olcu(T2(A + kc, 0), T2(A + kc, zx), 6, "50 ±0,5", yon="dusey")
    S.olcu(T2(P.AY1_Y, 0), T2(0, 0), -8, "80", yon="yatay")
    S.olcu(T2(0, zm(z0 + L)), T2(b / 2, zm(z0 + L)), 4, "35", yon="yatay")
    S.yazi((T2(A + kc, 0)[0] - 2, T2(0, zm(z0 + L))[1] + 17), "Sol görünüş 1:5 (kırık)", 3.5, kalin=True)
    S.balon(T2(A + kc - 4, zx + 18), T2(A + kc, zx) + np.array([-4, 30]), 5)

    # ================= Üst görünüş 1:5 (ön görünüşün ALTINDA)
    T3 = donustur((55, 128), k)
    dis, ic = kare_kesit(b, P.DK_RO, P.DK1_T)
    S.cizgi([T3(*(p + b / 2)) for p in dis], "kalin", kapali=True); S.cizgi([T3(*(p + b / 2)) for p in ic], "kalin", kapali=True)
    pl = L_kesit(P.DA1_A, ta, P.DK_RO)
    S.cizgi([T3(-ta + u, -ta + v) for u, v in pl], "kalin", kapali=True)
    S.cizgi([T3(A - u, A - v) for u, v in L_kesit(A, mt, P.DK_RO)], "kalin", kapali=True)
    for (x0_, x1_) in MB.BK3.kulak_x():
        rect(S, T3, x0_, A, x1_, A + kc)                    # X çatalı (+y)
        rect(S, T3, A, x0_, A + kc, x1_)                    # bacak çatalı (+x)
    S.cizgi([T3(A, P.AY1_Y), T3(P.AY1_X, P.AY1_Y), T3(P.AY1_X, A)], "gizli")
    rect(S, T3, gx, b / 2 - gr, gx + gL, b / 2 + gr)
    S.eksen(T3(b / 2, -8), T3(b / 2, A + kc + 6)); S.eksen(T3(-8, b / 2), T3(gx + gL + 6, b / 2))
    S.olcu(T3(-ta, -ta), T3(b, -ta), -5, "73", yon="yatay")
    S.olcu(T3(A, -ta), T3(A + kc, -ta), -5, "37", yon="yatay")
    S.yazi((T3(-40, 0)[0], T3(0, -75)[1]), "Üst görünüş 1:5", 3.5, kalin=True)

    # ================= Kesit F–F 1:2 (z = 50, yatay kesit; halka L kılıf + yarım manşon)
    T4 = donustur((140, 88), 1 / 2)
    pol_b = np.vstack([dis + b / 2, (dis + b / 2)[:1], (ic + b / 2)[:1], (ic + b / 2)[::-1]])
    S.tara([T4(*p) for p in pol_b]); S.cizgi([T4(*(p + b / 2)) for p in dis], "kalin", kapali=True)
    S.cizgi([T4(*(p + b / 2)) for p in ic], "kalin", kapali=True)
    pk = [T4(-ta + u, -ta + v) for u, v in pl]; S.tara(pk, aci=-45); S.cizgi(pk, "kalin", kapali=True)
    pm = [T4(A - u, A - v) for u, v in L_kesit(A, mt, P.DK_RO)]; S.tara(pm, aci=-45); S.cizgi(pm, "kalin", kapali=True)
    for (x0_, x1_) in MB.BK3.kulak_x():
        q = [T4(x0_, A), T4(x1_, A), T4(x1_, A + kc), T4(x0_, A + kc)]; S.tara(q, aci=45); S.cizgi(q, "kalin", kapali=True)
        S.cizgi([T4(x0_, b + P.BK2_E - P.BK2_D / 2), T4(x1_, b + P.BK2_E - P.BK2_D / 2)], "ince")
        S.cizgi([T4(x0_, b + P.BK2_E + P.BK2_D / 2), T4(x1_, b + P.BK2_E + P.BK2_D / 2)], "ince")
    rect(S, T4, A, 5, A + kc, 9, "gizli"); rect(S, T4, A, 61, A + kc, 65, "gizli")
    S.eksen(T4(-10, b + P.BK2_E), T4(b + 10, b + P.BK2_E)); S.eksen(T4(b / 2, -10), T4(b / 2, A + kc + 6))
    S.olcu(T4(5, A + kc), T4(65, A + kc), 6, "60", yon="yatay")
    S.olcu(T4(9, A + kc), T4(61, A + kc), 12, "52 +0,5/0", yon="yatay")
    S.olcu(T4(b, b), T4(b, b + P.BK2_E), -20, "22 ±0,3", yon="dusey")
    S.olcu(T4(-ta, -ta), T4(-ta, A), 8, "76", yon="dusey")
    S.kilavuz(T4(A - 1.5, 30), T4(A + 8, 18), "SD-BK-03-1 t3", h=2.4)
    S.kilavuz(T4(-1.5, 30), T4(-20, 12), "SD-DA-01 t3", h=2.4)
    S.kilavuz(T4(A - 0.5, 0), T4(A + 10, -14), "alın dikişi a2 (2×, halka)", h=2.4)
    S.yazi((T4(-10, 0)[0], T4(0, -3)[1] - 11), "Kesit F–F 1:2 (z = 50)", 3.5, kalin=True)

    # ================= Detay D 1:2 (ayak, ön görünüş z 0…220)
    T5 = donustur((240, 88), 1 / 2)
    S.cizgi([T5(-ta, 220), T5(-ta, 0)], "kalin"); S.cizgi([T5(b, mz0 + mL), T5(b, 220)], "gizli")
    S.cizgi([T5(0, 0), T5(P.AY1_X, 0), T5(P.AY1_X, P.AY1_T), T5(A, P.AY1_T)], "kalin")
    S.cizgi([T5(0, z0), T5(0, 220)], "gizli")
    rect(S, T5, b, mz0, A, mz0 + mL)
    rect(S, T5, A, zb - kh / 2, A + kc, zb + kh / 2)
    S.daire(T5(b + P.BK2_E, zb), P.BK2_D / 4)
    rect(S, T5, 61, zx - kh / 2, 65, zx + kh / 2, "gizli"); rect(S, T5, 5, zx - kh / 2, 9, zx + kh / 2, "gizli")
    S.cizgi([T5(-10, 220), T5(-ta, 220), T5(20, 226), T5(30, 214), T5(b + 6, 220)], "ince")
    S.eksen(T5(b + P.BK2_E - 14, zb), T5(b + P.BK2_E + 14, zb)); S.eksen(T5(b + P.BK2_E, zb - 14), T5(b + P.BK2_E, zb + 14))
    S.eksen(T5(-6, zx), T5(b + 6, zx))
    S.olcu(T5(b, zb + kh / 2), T5(b + P.BK2_E, zb + kh / 2), 6, "22", yon="yatay")
    S.olcu(T5(b, zb + kh / 2), T5(A + kc, zb + kh / 2), 13, "40", yon="yatay")
    S.olcu(T5(A + kc, zb - kh / 2), T5(A + kc, zb + kh / 2), -5, "60", yon="dusey")
    S.olcu(T5(A, 0), T5(A, mz0), -22, "10", yon="dusey")
    S.olcu(T5(-ta, 0), T5(-ta, zb), 22, "150 ±0,5", yon="dusey")
    S.olcu(T5(-ta, 0), T5(-ta, zx), 10, "50 ±0,5", yon="dusey")
    S.cap(T5(b + P.BK2_E, zb), P.BK2_D / 4, "Ø10,5 +0,1/0", aci=-62, uzun=24)
    kaynak_sembol(S, T5(A + 10, zb - kh / 2), T5(A + 70, 80), "a2", "kulak–manşon 2 yüz")
    kaynak_sembol(S, T5(A, mz0 + mL), T5(A + 60, 172), "a1,5", "manşon–boru üst+alt")
    kaynak_sembol(S, T5(A, P.AY1_T), T5(A + 70, -30), "a1,5", "boru–plaka çevre")
    kaynak_sembol(S, T5(-ta, 200), T5(-70, 236), "a1,5", "L–boru 2×300")
    S.yazi((T5(40, 0)[0], T5(0, 220)[1] + 10), "Detay D 1:2", 3.5, kalin=True)

    # ================= Detay E 1:2 (pim bölgesi, ön görünüş, z = 908)
    T6 = donustur((300, 198), 1 / 2)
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
    rect(S, T6, xy0, -P.PM1_YAKA_D / 2, xy1, P.PM1_YAKA_D / 2, "ince")                   # yaka (pim üstünde)
    ry = P.PM3_ORT_D / 2; xs = np.linspace(xy1, gx + P.PM2_L, 2 * P.PM3_SARIM + 1)
    S.cizgi([T6(x_, ry * (1 if i % 2 else -1)) for i, x_ in enumerate(xs)], "ince")         # yay SD-PM-03 (sembolik helis)
    S.yazi((T6(-8, 0)[0], T6(0, -28)[1]), "ince çizgi: pim Ø16 h11, yaka Ø24, yay SD-PM-03 (Ø2 tel, 9 sarım)", 2.1)
    S.yazi((T6(-4, 0)[0], T6(0, 60)[1]), "Detay E 1:2 (z = 908)", 3.5, kalin=True)

    # ================= parça listesi
    S.tablo(232, 284, [("No", 7), ("Parça no", 21), ("Ad", 72), ("Ad.", 8), ("Malzeme", 29), ("kg/ad", 12)],
            [["1", "SD-DK-01", "Dikme dış boru □70×2 L950 rev B", "1", "S350GD+Z275", f(round(kutle('SD-DK-01'), 3))],
             ["2", "SD-DA-01", "L kılıf L73×73×3 L300 rev B", "1", "S350GD+Z275", f(round(kutle('SD-DA-01'), 3))],
             ["3", "SD-AY-01", "Taban plakası 100×80×3 rev B", "1", "S350GD+Z275", f(round(kutle('SD-AY-01'), 3))],
             ["4", "SD-BK-03", "Manşonlu bacak kulağı (03-1 + 2×03-2)", "1", "bkz. resim 4", f(round(kutle('SD-BK-03'), 3))],
             ["5", "SD-BK-03-2", "Kulak plakası 37×60×4 (X çatalı)", "2", "S355MC", f(round(kutle('SD-BK-03-2'), 3))],
             ["6", "SD-PM-02", "Yay gövdesi Ø32×2,5 L100 + kapak", "1", "E235 (TAHMİN)", f(round(kutle('SD-PM-02'), 3))]],
            baslik=f"Parça listesi — SD-DA-00 rev B toplam {kgs('SD-DA-00')} (modelden)", h=2.4, sh=5.0)
    notlar(S, 22, 66, [
        "1. Kaynak MAG, EN ISO 5817 C. Boru dikişleri a1,5; halka alın/köşe dikişleri ve kulak–manşon a2 (t 3–4). Zn-zengin boya rötuşu.",
        "2. z referansı: taban plakası alt yüzü = alt palet üst tahta yüzü (z = 0). Dış boru alt ucu z = 3.",
        "3. KRİTİK teleskop: SD-DK-01 / SD-DK-02 EN 10305-5 özel sipariş, b ±0,25, t ±%10, doğrusallık ≤ 0,5/1000 (TAHMİN);",
        "    çap boşluğu 0,10…1,90, Z275 kaplama ile min ≈ 0,02 → prototipte H1000 ↔ H1750 elle kayma kontrolü (T-14.6/5).",
        "4. Kademe yuvası z = 908 ±0,5, Ø16,5 +0,2/0; yay gövdesi delik ekseniyle eş eksen (Ø0,3).",
        "    Pim SD-PM-01 Ø16 h11, yay SD-PM-03 ve iç boru SD-DK-02 ayrı parça (gruba dahil değil).",
        "5. Halka: L kılıf (dış) + SD-BK-03-1 (iç) uç uca, kapalı; dış yüz çıkıntısı 3 ≤ 8 (§14.3-7).",
        "    x_max: yay gövdesi 173, halka 227 (R-8 köşe istisnası). Rev A (□60, Ø14, SD-BK-02) v1.3 ile geçersiz.",
        "6. " + ISO13715,
        "7. Belirtilmeyen tol. ISO 2768-mK. " + STEP_NOTU], h=2.2)
    antet(S, {"no": "SD-DA-00", "ad": "A dikmesi kaynaklı grup", "ek": "□70, Ø16 pim, manşonlu kulak · montaj koordinatı",
              "malzeme": "bkz. parça listesi", "yuzey": "Z275 + kaynakta Zn rötuş", "kutle": kgs("SD-DA-00"),
              "olcek": "1:5 (1:2)", "tip": "Montaj resmi (kaynaklı)"}, sayfa_no, toplam)
    S.kaydet(pdf, os.path.join(RESIM, "SD-DA-00_revB.png"))


# =====================================================================================================
def sayfa_BK03(pdf, sayfa_no, toplam):
    S = Sayfa(); S.cerceve()
    A, mt, mL = P.BK3_A, P.BK3_T, P.BK3_L
    kc, kh, kt, d, e = P.BK3_KULAK_C, P.BK3_KULAK_H, P.BK2_T, P.BK2_D, P.BK2_E - P.BK3_T
    zb = P.Z_KULAK_BACAK - P.BK3_Z0          # parça z (manşon alt ucu = 0): 140
    kx = MB.BK3.kulak_x()                     # [(5,9),(61,65)]
    # --- Ön görünüş 1:2 (+x yüzüne bakış, −x yönünde; u = y, v = z) — bacak çatalı görünür
    T = donustur((40, 120), 1 / 2)
    rect(S, T, 0, 0, A, mL); S.cizgi([T(A - mt, 0), T(A - mt, mL)], "ince")
    S.cizgi([T(A - mt - P.DK_RO, 0), T(A - mt - P.DK_RO, mL)], "ince")
    for (y0, y1) in kx:
        rect(S, T, y0, zb - kh / 2, y1, zb + kh / 2)
    S.eksen(T(-6, zb), T(A + 6, zb)); S.eksen(T(35, -6), T(35, mL + 6))
    S.olcu(T(0, 0), T(0, mL), 10, "180 ±0,5", yon="dusey")
    S.olcu(T(A, 0), T(A, zb), -10, "140 ±0,3", yon="dusey")
    S.olcu(T(0, 0), T(A, 0), -8, "73 ±0,5", yon="yatay")
    S.olcu(T(5, mL), T(9, mL), 6, "", yon="yatay")
    S.olcu(T(9, mL), T(61, mL), 6, "52 +0,5/0", yon="yatay")
    S.olcu(T(0, mL), T(35, mL), 14, "35 ±0,3", yon="yatay")
    S.yazi((T(0, 0)[0], T(0, mL)[1] + 24), "Ön görünüş 1:2", 3.5, kalin=True)
    S.kesit_izi(T(-14, zb), T(A + 14, zb), "G", (0, -1))
    # --- Sol görünüş 1:2 (ön görünüşün SAĞINDA; bakış −y'den +y'ye, u = x): bacak plakası yüzden, delik görünür
    T2 = donustur((118, 120), 1 / 2)
    rect(S, T2, 0, 0, A, mL); S.cizgi([T2(A - mt, 0), T2(A - mt, mL)], "ince")
    rect(S, T2, A, zb - kh / 2, A + kc, zb + kh / 2); S.daire(T2(A + e, zb), d / 4)
    S.eksen(T2(A + e - 8, zb), T2(A + e + 8, zb)); S.eksen(T2(A + e, zb - 8), T2(A + e, zb + 8))
    S.olcu(T2(A, zb + kh / 2), T2(A + kc, zb + kh / 2), 6, "37", yon="yatay")
    S.olcu(T2(A, zb + kh / 2), T2(A + e, zb + kh / 2), 13, "19 ±0,2", yon="yatay")
    S.olcu(T2(A + kc, zb - kh / 2), T2(A + kc, zb + kh / 2), -6, "60", yon="dusey")
    S.olcu(T2(0, 0), T2(A, 0), -8, "73 ±0,5", yon="yatay")
    S.yazi((T2(0, 0)[0], T2(0, 0)[1] - 17), "Delik 2× Ø10,5 +0,1/0 eş eksen (bkz. SD-BK-03-2)", 2.4)
    kaynak_sembol(S, T2(A + 6, zb - kh / 2), T2(A + 30, 40), "a2", "kulak–manşon 2 yüz × 60")
    S.yazi((T2(0, 0)[0], T2(0, mL)[1] + 24), "Sol görünüş 1:2", 3.5, kalin=True)
    # --- Kesit G–G 1:1 (z = 140): L kesit + kulaklar (parça yerleşimi: dış köşe (73,73))
    T3 = donustur((212, 150), 1)
    pl = [T3(A - u, A - v) for u, v in L_kesit(A, mt, P.DK_RO)]
    S.tara(pl, aci=-45); S.cizgi(pl, "kalin", kapali=True)
    for (y0, y1) in kx:
        q = [T3(A, y0), T3(A + kc, y0), T3(A + kc, y1), T3(A, y1)]; S.tara(q, aci=45); S.cizgi(q, "kalin", kapali=True)
    S.cizgi([T3(0, 0), T3(P.DK1_B, 0), T3(P.DK1_B, P.DK1_B - mt)], "gizli")
    S.yazi(T3(10, 30), "boru □70 izi (gizli)", 2.6)
    S.olcu(T3(0, A), T3(A, A), 8, "73 ±0,5", yon="yatay")
    S.olcu(T3(A + kc, kx[0][0]), T3(A + kc, kx[0][1]), -6, "4", yon="dusey")
    S.olcu(T3(A + kc, kx[0][1]), T3(A + kc, kx[1][0]), -14, "52 +0,5/0", yon="dusey")
    S.olcu(T3(A, A - mt), T3(A, A), -5, "3", yon="dusey")
    S.kilavuz(T3(A - mt - P.DK_RO * 0.3, A - mt - P.DK_RO * 0.3), T3(A - 30, A - 25), "ri 4 / R_dış 7 (boru R4 eş merkez)", h=2.6)
    S.yazi((T3(10, 0)[0], T3(0, 0)[1] - 14), "Kesit G–G 1:1 (z = 140)", 3.5, kalin=True)
    # --- SD-BK-03-2 plaka detayı 1:1
    T4 = donustur((350, 150), 1)
    rect(S, T4, 0, 0, kc, kh); S.daire(T4(e, kh / 2), d / 2)
    S.eksen(T4(e - 9, kh / 2), T4(e + 9, kh / 2)); S.eksen(T4(e, kh / 2 - 9), T4(e, kh / 2 + 9))
    S.olcu(T4(0, kh), T4(kc, kh), 6, "37 ±0,3", yon="yatay"); S.olcu(T4(0, 0), T4(0, kh), 8, "60 ±0,3", yon="dusey")
    S.olcu(T4(0, 0), T4(e, 0), -7, "19 ±0,2", yon="yatay"); S.olcu(T4(kc, 0), T4(kc, kh / 2), -7, "30 ±0,2", yon="dusey")
    S.cap(T4(e, kh / 2), d / 2, "Ø10,5 +0,1/0", aci=35, uzun=14, h=2.6)
    rect(S, T4, kc + 8, 0, kc + 8 + kt, kh); S.olcu(T4(kc + 8, 0), T4(kc + 8 + kt, 0), -7, "4 ±0,2", yon="yatay")
    S.kilavuz(T4(0, kh * 0.2), T4(-4, -20), "kaynak kenarı (manşona)", h=2.4)
    S.yazi((T4(0, 0)[0], T4(0, kh)[1] + 14), "SD-BK-03-2 plaka 1:1", 3.3, kalin=True)
    # --- tablo + notlar
    S.tablo(232, 284, [("No", 8), ("Parça no", 22), ("Ad", 58), ("Ad.", 8), ("Malzeme", 34), ("kg/ad", 13)],
            [["1", "SD-BK-03-1", "Yarım manşon L73×3, L180", "1", "S350GD+Z275", f(round(kutle('SD-BK-03-1'), 3))],
             ["2", "SD-BK-03-2", "Kulak plakası 37×60×4, Ø10,5", "2", "S355MC", f(round(kutle('SD-BK-03-2'), 3))]],
            baslik=f"Parça listesi — SD-BK-03 toplam {kgs('SD-BK-03')} (modelden)", h=2.4, sh=5.0)
    notlar(S, 22, 70, [
        "1. Kerem Yıldız KARAR 2026-12-02 (M-1): 2 mm boru yüzü kulak kuvvetini taşımıyor (Deniz v1.3: X 0,94, bacak 1,33, kaynak 1,61).",
        "    Yarım manşon borunun iç yüzlerine (+x, +y) oturur; A'da L kılıf SD-DA-01, B'de SD-BK-04 ile kapalı halka (alın dikişi a2).",
        "2. A ve B'de ORTAK (B'de y aynası konumunda). X alt çatalı: A'da 2× SD-BK-03-2 (+y yüzü, z 50); B'de SD-BK-05 kaçık kutu çatal.",
        "3. Montajda manşon z = 10…190, bacak pimi z = 150; delik boru yüzünden 22 (= 3 + 19), kenar 18 ≥ 1,2·d0 = 12,6.",
        "4. Profil: S350GD+Z275 saçtan abkant (soğuk büküm), L kılıf ile aynı profil (L73×73×3, tek stok).",
        "    " + ISO13715 + " Ön görünüş: +x yüzüne bakış (−x yönünde).",
        "5. Dayanım el hesabı (Kerem, TAHMİN): boru yüzü X ≈ 2,7, bacak ≈ 3,9; kaynak ≈ 3,2 — Deniz doğrulaması bekliyor.",
        "6. Belirtilmeyen tol. ISO 2768-mK. " + STEP_NOTU], h=2.2)
    antet(S, {"no": "SD-BK-03", "ad": "Manşonlu bacak kulağı", "ek": "kaynaklı alt grup: SD-BK-03-1 + 2× SD-BK-03-2 · A ve B ortak",
              "malzeme": "bkz. parça listesi", "yuzey": "Z275 + kaynakta Zn rötuş", "kutle": kgs("SD-BK-03"),
              "olcek": "1:2 (1:1)", "tip": "Parça resmi (kaynaklı)", "rev": "A"}, sayfa_no, toplam)
    S.kaydet(pdf, os.path.join(RESIM, "SD-BK-03.png"))


# =====================================================================================================
def _revA_modulu():
    """resim_SD-DA-00.py kaynağını rev B metinleriyle yamalayıp modül olarak yükler (her yama tam bir kez bulunmalı)."""
    src = open(os.path.join(CAD, "resim_SD-DA-00.py"), encoding="utf-8").read()
    src = src.split('if __name__ == "__main__":')[0]
    Y = [  # (eski, yeni, beklenen adet)
        ('"60", yon="yatay"', '"70", yon="yatay"', 2),
        ('"60 ±0,25"', '"70 ±0,25"', 2),
        ('"Ø14,5", yon', '"Ø16,5", yon', 1),
        ('"t 2,0 ±0,2"', '"t 2,0 ±%10"', 1),
        ('"30 ±0,2", yon="yatay"', '"35 ±0,2", yon="yatay"', 1),
        ('"2× Ø14,5 +0,2/0 eş eksen"', '"2× Ø16,5 +0,2/0 eş eksen"', 1),
        ('["H1", "−x", "0", "30 ±0,2", "905 ±0,2", "14,5 +0,2/0"]', '["H1", "−x", "0", "35 ±0,2", "905 ±0,2", "16,5 +0,2/0"]', 1),
        ('["H2", "+x", "60", "30 ±0,2", "905 ±0,2", "14,5 +0,2/0"]', '["H2", "+x", "70", "35 ±0,2", "905 ±0,2", "16,5 +0,2/0"]', 1),
        ('"2. Dış ölçü ±0,25, et −%10 (EN 10305-5, TAHMİN — tedarikçi teyidi); köşe dış R 1,6t–2,4t (EN 10219-2).",',
         '"2. EN 10305-5 özel sipariş: dış ölçü ±0,25, et ±%10, doğrusallık ≤ 0,5/1000 (TAHMİN, tedarikçi teyidi); R 1,6t–2,4t.",', 1),
        ('"3. Kritik: iç ölçü 56,0 → SD-DK-02 ile çap boşluğu 0,10…1,90 (δ_max 1,9 §13.8). İki delik eş eksenli, konum ±0,2.",',
         '"3. KRİTİK: iç ölçü 66,0 → SD-DK-02 ile çap boşluğu 0,10…1,90 (Z275 ile min ≈ 0,02; prototipte kayma kontrolü T-14.6/5).",\n'
         '        "   İki delik eş eksenli, konum ±0,2; e1 45 ≥ 1,2·d0 = 19,8.",', 1),
        ('"4. Kesim uçları dik (≤ 0,5), çapaksız; kesim ve delik kenarları Zn-zengin boya ile rötuş.",',
         '"4. Kesim uçları dik (≤ 0,5); kesim ve delik kenarları Zn-zengin boya rötuşu.",\n        "   ' + ISO13715 + '",', 1),
        ('"ek": "□60×60×2,0 – L950 · A ve B ortak",', '"ek": "□70×70×2,0 – L950 · A/B ortak · Ø16,5 yuva", "rev": "B", "tarih": TARIH, "kontrol": KONTROL,', 1),
        # DK-02
        ('"55", yon="yatay"', '"65", yon="yatay"', 1),
        ('"55 ±0,25"', '"65 ±0,25"', 2),
        ('"t 2,0 ±0,2 ; R4 dış / r2 iç"', '"t 2,0 ±%10 ; R4 dış / r2 iç"', 1),
        ('baslik="Delik tablosu 7×2 Ø14,5 +0,2/0"', 'baslik="Delik tablosu 7×2 Ø16,5 +0,2/0"', 1),
        ('"±x yüzleri, y = 27,5 ±0,2.', '"±x yüzleri, y = 32,5 ±0,2.', 1),
        ('T3 = donustur((180, 125), 2)', 'T3 = donustur((190, 150), 1)', 1),
        ('"3. Kritik: dış ölçü 55 ±0,25 → SD-DK-01 ile çap boşluğu 0,10…1,90. Alt uç mesafesi 155 ≥ e1 45.",',
         '"3. KRİTİK: dış ölçü 65 ±0,25, et ±%10, doğrusallık ≤ 0,5/1000 (EN 10305-5 özel, TAHMİN) → çap boşluğu 0,10…1,90;",\n'
         '        "   Z275 ile min ≈ 0,02 → prototipte H1000 ↔ H1750 elle kayma kontrolü (T-14.6/5). Alt uç mesafesi 155 ≥ e1 45.",', 1),
        ('"4. Delik kenarları çapaksız 0,3×45° pah (parmak koruma, Z. Çelik). Belirtilmeyen tol. ISO 2768-mK.",',
         '"4. Delik kenarları çapaksız 0,3×45° pah (Z. Çelik). Belirtilmeyen tol. ISO 2768-mK.",\n        "   ' + ISO13715 + '",', 1),
        ('"ek": "□55×55×2,0 – L997 · 7 kademe, renk kodlu · A ve B ortak",',
         '"ek": "□65×65×2,0 – L997 · 7 kademe Ø16,5 · A/B ortak", "rev": "B", "tarih": TARIH, "kontrol": KONTROL,', 1),
        # DA-01
        ('"65 ±0,5"', '"73 ±0,5"', 3),
        ('"3. BOM\'daki 50×50×3 değil 65×65×3 (Kerem KARAR 2026-11-30); kütle farkı +%26 (0,70 → model).",',
         '"3. Rev B: L73×73×3 (Kerem KARAR 2026-12-02; SD-BK-03-1 ile aynı profil);",\n               "   A\'da yarım manşonla z 10–190 kapalı halka (alın dikişi a2).",\n'
         '               "   ' + ISO13715 + '",', 1),
        ('"ek": "L65×65×3 – L300 · yalnız A dikmesi",', '"ek": "L73×73×3 – L300 · yalnız A dikmesi · rev B", "rev": "B", "tarih": TARIH,', 1),
    ]
    Y += [
        ('"kontrol": "K. Yıldız", "sayfa"', '"kontrol": KONTROL, "sayfa"', 3),
        ('T3 = donustur((168, 140), 2)', 'T3 = donustur((178, 165), 1)', 1),
        ('"Kesit A–A 2:1"', '"Kesit A–A 1:1"', 1),
        ('"Kesit B–B 2:1 (delik dışında)"', '"Kesit B–B 1:1 (delik dışında)"', 1),
        ('"olcek": "1:5 / 2:1"', '"olcek": "1:5 / 1:1"', 1),
        ('"olcek": "1:5 (2:1)"', '"olcek": "1:5 (1:1)"', 1),
    ]
    for eski, yeni, n in Y:
        c = src.count(eski)
        assert c == n, (eski, c, n)
        src = src.replace(eski, yeni)
    # antet kontrol alanı: DA-01 sayfasında kontrol K. Yıldız (rev A kapısı) yerine KONTROL
    src = src.replace('ant["kontrol"] = "K. Yıldız"', 'ant["kontrol"] = KONTROL')
    # rev A dosya adlarıyla çakışmasın: kaydet çağrılarında RESIM zaten revB/resim
    m = types.ModuleType("resim_revA_yamali")
    m.__dict__.update({"__file__": os.path.join(CAD, "resim_SD-DA-00.py")})
    exec(compile(src, "resim_SD-DA-00.py (rev B yaması)", "exec"), m.__dict__)
    m.TARIH = TARIH; m.KONTROL = KONTROL
    return m


if __name__ == "__main__":
    assert P.SET_REV == "B", "Bu rev B/2026-12-04 resim seti: rev C geometrisiyle karışmasın → SD_SET_REV=B ile çalıştır (Emre 2026-12-05)"
    os.makedirs(RESIM, exist_ok=True)
    yol = os.path.join(RESIM, "SD-DA-00_revB_teknik_resim.pdf")
    RA = _revA_modulu()
    N = 5
    with PdfPages(yol) as pdf:
        sayfa_DA00(pdf, 1, N)
        RA.sayfa_DK01(pdf, 2, N)
        RA.sayfa_DK02(pdf, 3, N)
        sayfa_BK03(pdf, 4, N)
        RA.sayfa_kucuk(pdf, 5, N, "SD-DA-01")
        d = pdf.infodict(); d["Title"] = "SD-DA-00 A dikmesi teknik resim seti rev B"; d["Author"] = "E. Kaya (SmartDeck)"
    print(yol, {k: round(v, 3) for k, v in KG.items()})

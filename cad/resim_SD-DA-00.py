"""SD-DA-00 A dikmesi teknik resim seti (A3, ISO) — yedek yol (FreeCAD TechDraw yok, STEP yok).
Sayfalar: 1 SD-DA-00 kaynaklı grup (montaj resmi, balon, parça listesi) · 2 SD-DK-01 dış boru ·
3 SD-DK-02 iç boru · 4 SD-DA-01 L kılıf · 5 SD-AY-01 taban plakası · 6 SD-BK-02 çatal kulak · 7 SD-PM-02 yay gövdesi.
Tüm ölçüler cad/parametreler.py'den. Kütleler modelden (cad/cikti/V2/stl/*_olcum.json yeniden hesaplanır).
Çalıştır: python3 cad/resim_SD-DA-00.py -> cad/cikti/V2/resim/SD-DA-00_teknik_resim.pdf (+ PNG önizleme)
"""
import os, sys
import numpy as np
CAD = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CAD); sys.path.insert(0, os.path.join(CAD, "parcalar"))
import parametreler as P
import ag as AG
from resim import Sayfa, donustur, kare_kesit, PdfPages
from _ortak import yukle, RESIM
import montaj as M

TARIH = "2026-11-30"
STEP_NOTU = "STEP YOK: build123d/OCP kurulamadı; model numpy katı ağ (STL), resim matplotlib."
KG = {}


def kutle(no):
    if not KG:
        da = M.sd_da_00()
        KG["SD-DK-01"] = AG.hacim(da["SD-DK-01"]) * P.RHO
        KG["SD-DA-01"] = AG.hacim(da["SD-DA-01"]) * P.RHO
        KG["SD-AY-01"] = AG.hacim(da["SD-AY-01"]) * P.RHO
        KG["SD-BK-02"] = AG.hacim(da["SD-BK-02 X-1"]) * P.RHO
        KG["SD-PM-02"] = (AG.hacim(da["SD-PM-02"]) + AG.hacim(da["SD-PM-02 kapak"])) * P.RHO
        KG["SD-DK-02"] = AG.hacim(yukle("SD-DK-02").ag(renkli=False)) * P.RHO
        KG["SD-DA-00"] = sum(AG.hacim(v) for v in da.values()) * P.RHO
    return KG[no]


def kgs(no):
    return f"{kutle(no):.3f} kg".replace(".", ",")


def f(x):
    """sayı biçimi: virgül ondalık, gereksiz sıfırsız."""
    s = f"{x:.2f}".rstrip("0").rstrip(".")
    return s.replace(".", ",")


def rect(S, T, x0, y0, x1, y1, tip="kalin"):
    S.cizgi([T(x0, y0), T(x1, y0), T(x1, y1), T(x0, y1)], tip, kapali=True)


def notlar(S, x, y, satirlar, h=2.5, baslik="Notlar"):
    S.yazi((x, y), baslik, 3.0, kalin=True)
    for i, s in enumerate(satirlar):
        S.yazi((x, y - 4.2 * (i + 1)), s, h)


# =====================================================================================================
def sayfa_DK01(pdf, sayfa_no, toplam):
    S = Sayfa(); S.cerceve()
    b, t, L, ro = P.DK1_B, P.DK1_T, P.DK1_L, P.DK_RO
    zh, dh = P.DK1_DELIK_Z, P.DK1_DELIK_D
    # --- ön görünüş 1:5 (−y'den bakış): u = x, v = z
    T = donustur((62, 74), 1 / 5)
    rect(S, T, 0, 0, b, L)
    for xx in (ro, b - ro):
        S.cizgi([T(xx, 0), T(xx, L)], "ince")
    for x0, x1 in ((0, t), (b - t, b)):
        for zz in (zh - dh / 2, zh + dh / 2):
            S.cizgi([T(x0, zz), T(x1, zz)], "gizli")
    S.eksen(T(-6, zh), T(b + 6, zh)); S.eksen(T(b / 2, -8), T(b / 2, L + 8))
    S.yazi((T(b / 2, 0)[0], T(0, L)[1] + 12), "Ön görünüş 1:5", 3.5, ha="center", kalin=True)
    S.olcu(T(0, 0), T(0, L), 10, f"{f(L)} ±0,8", yon="dusey")
    S.olcu(T(b, 0), T(b, zh), -10, f"{f(zh)} ±0,2", yon="dusey")
    S.olcu(T(b, zh), T(b, L), -10, f"{f(L - zh)}", yon="dusey")
    S.olcu(T(0, 0), T(b, 0), -7, "60", yon="yatay")
    S.kesit_izi(T(-16, zh), T(b + 16, zh), "A", (0, -1))
    # --- sol görünüş 1:5 (−x'ten bakış, ön görünüşün SAĞINDA): u = −y
    T2 = donustur((132, 74), 1 / 5, ayna_x=True)
    rect(S, T2, 0, 0, b, L)
    for yy in (ro, b - ro):
        S.cizgi([T2(yy, 0), T2(yy, L)], "ince")
    S.daire(T2(b / 2, zh), dh / 2 / 5)
    S.eksen(T2(-6, zh), T2(b + 6, zh)); S.eksen(T2(b / 2, -8), T2(b / 2, L + 8))
    S.yazi((T2(b / 2, 0)[0], T2(0, L)[1] + 12), "Sol görünüş 1:5", 3.5, ha="center", kalin=True)
    S.daire(T2(b / 2, zh), 9, "ince"); S.yazi(T2(b / 2, zh) + np.array([7, 7]), "C", 5, kalin=True)
    # --- kesit A–A 2:1 (z = 905 yatay kesit, üstten bakış; delik x-duvarlarında kesit boşluğu)
    T3 = donustur((168, 140), 2)
    dis, ic = kare_kesit(b, ro, t)
    dis = dis + b / 2; ic = ic + b / 2
    ya, yb = b / 2 - dh / 2, b / 2 + dh / 2
    for alt in (True, False):
        def zincir(p):
            a_ = np.arctan2(p[:, 1] - b / 2, p[:, 0] - b / 2)
            if alt:
                a_ = np.where(a_ > 0, a_ - 2 * np.pi, a_); return p[np.argsort(-a_)]
            return p[np.argsort(a_)]
        cd = zincir(dis[(dis[:, 1] <= ya) if alt else (dis[:, 1] >= yb)])
        ci = zincir(ic[(ic[:, 1] <= ya) if alt else (ic[:, 1] >= yb)])
        yk = ya if alt else yb
        pol = np.vstack([[b, yk], cd, [0, yk], [t, yk], ci[::-1], [b - t, yk]])
        S.tara([T3(*p) for p in pol]); S.cizgi([T3(*p) for p in pol], "kalin", kapali=True)
    S.eksen(T3(-8, b / 2), T3(b + 8, b / 2)); S.eksen(T3(b / 2, -8), T3(b / 2, b + 4))
    S.yazi((T3(b / 2, 0)[0], T3(0, b)[1] + 16), "Kesit A–A 2:1", 3.5, ha="center", kalin=True)
    S.olcu(T3(0, 0), T3(b, 0), -10, "60 ±0,25", yon="yatay")
    S.olcu(T3(0, 0), T3(0, b), 10, "60 ±0,25", yon="dusey")
    S.olcu(T3(0, ya), T3(0, yb), 26, "Ø14,5", yon="dusey")
    S.olcu(T3(b, b), T3(b, b - t), -6, "2", yon="dusey")
    S.kilavuz(T3(b - t / 2, b - 16), T3(b + 6, b - 30), "t 2,0 ±0,2", h=3.0)
    c = np.array(T3(b - ro, ro)); S.kilavuz(c + np.array([ro * 2 * 0.707, -ro * 2 * 0.707]),
                                             c + np.array([14, -16]), "R4 dış / r2 iç", h=3.0)
    # --- detay C 2:1 (sol görünüş, delik bölgesi)
    T4 = donustur((392, 140), 1, ayna_x=True)
    z0d = zh - 50
    def TD(u, v):
        return T4(u, v - z0d)
    S.cizgi([TD(0, z0d), TD(0, L), TD(b, L), TD(b, z0d)], "kalin")
    xs = np.linspace(-3, b + 3, 9); ys = z0d + np.array([0, 0, 0, 2, -2, 0, 0, 0, 0])
    S.cizgi([TD(x_, y_) for x_, y_ in zip(xs, ys)], "ince")
    for yy in (ro, b - ro):
        S.cizgi([TD(yy, z0d), TD(yy, L)], "ince")
    S.daire(TD(b / 2, zh), dh / 2)
    S.eksen(TD(-6, zh), TD(b + 6, zh)); S.eksen(TD(b / 2, z0d + 4), TD(b / 2, L + 6))
    S.olcu(TD(0, zh), TD(0, L), -6, "45 ±0,2", yon="dusey")
    S.olcu(TD(b, L), TD(b / 2, L), 8, "30 ±0,2", yon="yatay")
    S.cap(TD(b / 2, zh), dh / 2, "2× Ø14,5 +0,2/0 eş eksen", aci=-120, uzun=22, h=3.0)
    S.yazi((TD(b / 2, 0)[0], TD(0, L)[1] + 16), "Detay C 1:1", 3.5, ha="center", kalin=True)
    S.yazi((TD(b, 0)[0] - 6, TD(0, z0d)[1] - 8), "delik kenarı çapaksız, 0,3×45° pah", 2.6)
    # --- delik tablosu
    S.tablo(150, 112, [("Delik", 13), ("Yüz", 9), ("x", 9), ("y", 16), ("z", 18), ("Ø", 23)],
            [["H1", "−x", "0", "30 ±0,2", "905 ±0,2", "14,5 +0,2/0"],
             ["H2", "+x", "60", "30 ±0,2", "905 ±0,2", "14,5 +0,2/0"]],
            baslik="Delik tablosu (alt uç z = 0)", h=2.6, sh=5.4)
    notlar(S, 25, 58, [
        "1. Malzeme: S350GD+Z275 (EN 10346, Sendzimir), boru EN 10305-5, iç dikiş kazınmış. Sıcak daldırma YASAK (şartname §13.7).",
        "2. Dış ölçü ±0,25, et −%10 (EN 10305-5, TAHMİN — tedarikçi teyidi); köşe dış R 1,6t–2,4t (EN 10219-2).",
        "3. Kritik: iç ölçü 56,0 → SD-DK-02 ile çap boşluğu 0,10…1,90 (δ_max 1,9 §13.8). İki delik eş eksenli, konum ±0,2.",
        "4. Kesim uçları dik (≤ 0,5), çapaksız; kesim ve delik kenarları Zn-zengin boya ile rötuş.",
        "5. Belirtilmeyen toleranslar ISO 2768-mK. A ve B dikmesinde ortak parça (SD-DA-00, SD-DB-00).",
        "6. " + STEP_NOTU], h=2.3)
    S.antet({"no": "SD-DK-01", "ad": "Dikme dış boru", "ek": "□60×60×2,0 – L950 · A ve B ortak",
             "malzeme": "S350GD+Z275 (EN 10346)", "yuzey": "Sendzimir Z275 + kesimde rötuş",
             "kutle": kgs("SD-DK-01"), "olcek": "1:5 / 2:1", "kontrol": "K. Yıldız", "sayfa": f"{sayfa_no}/{toplam}",
             "tip": "Parça resmi", "durum": "denetim bekliyor"})
    S.kaydet(pdf, os.path.join(RESIM, "SD-DK-01.png"))


# =====================================================================================================
def sayfa_DK02(pdf, sayfa_no, toplam):
    S = Sayfa(); S.cerceve()
    b, t, L, ro = P.DK2_B, P.DK2_T, P.DK2_L, P.DK_RO
    dh = P.DK1_DELIK_D
    zs = [L - u for u in P.DK2_DELIK_UST]
    T = donustur((62, 72), 1 / 5)
    rect(S, T, 0, 0, b, L)
    for xx in (ro, b - ro):
        S.cizgi([T(xx, 0), T(xx, L)], "ince")
    for zz in zs:
        for x0, x1 in ((0, t), (b - t, b)):
            for z_ in (zz - dh / 2, zz + dh / 2):
                S.cizgi([T(x0, z_), T(x1, z_)], "gizli")
        S.eksen(T(-4, zz), T(b + 4, zz))
    S.eksen(T(b / 2, -8), T(b / 2, L + 8))
    S.kesit_izi(T(-16, 500), T(b + 16, 500), "B", (0, -1))
    S.yazi((T(b / 2, 0)[0], T(0, L)[1] + 6), "Ön görünüş 1:5", 3.5, ha="center", kalin=True)
    S.olcu(T(0, 0), T(0, L), 10, f"{f(L)} ±0,8", yon="dusey")
    S.olcu(T(0, 0), T(b, 0), -6, "55", yon="yatay")
    # sol görünüş 1:5 delikler + renk bantları
    T2 = donustur((130, 72), 1 / 5, ayna_x=True)
    rect(S, T2, 0, 0, b, L)
    for k, zz in enumerate(zs):
        S.daire(T2(b / 2, zz), dh / 2 / 5, z=4)
        if k == 6:
            S.daire(T2(b / 2, zz), dh / 2 / 5 + 0.15, "ince", z=5); S.ax.lines[-1].set_color("white")
        S.eksen(T2(-4, zz), T2(b + 4, zz))
        # renk bandı 20 mm (ince çizgi sınırları) + RAL notu
        S.cizgi([T2(0, zz - 10), T2(b, zz - 10)], "ince"); S.cizgi([T2(0, zz + 10), T2(b, zz + 10)], "ince")
        S.dolu([T2(0, zz - 10), T2(b, zz - 10), T2(b, zz + 10), T2(0, zz + 10)], P.RAL_HEX[k], z=1)
    S.eksen(T2(b / 2, -8), T2(b / 2, L + 8))
    S.yazi((T2(b / 2, 0)[0], T2(0, L)[1] + 6), "Sol görünüş 1:5", 3.5, ha="center", kalin=True)
    # zincir ölçüler: üst uçtan 92, sonra 6×125 (birikimsiz: her biri üst uçtan) — ordinat ölçü
    for k, zz in enumerate(zs):
        S.olcu(T2(0, L), T2(0, zz), -14 - 0 * k, "", yon="dusey") if False else None
    x_ord = T2(0, 0)[0] + 14
    S.cizgi([T2(0, L), (x_ord + 2, T2(0, L)[1])], "ince")
    S.yazi((x_ord + 3, T2(0, L)[1] - 1), "0", 3.0)
    for k, zz in enumerate(zs):
        p = T2(0, zz); S.cizgi([p, (x_ord + 2, p[1])], "ince")
        S.yazi((x_ord + 3, p[1] - 1), f"{f(L - zz)}", 3.0)
    # kesit 2:1
    T3 = donustur((180, 125), 2)
    dis, ic = kare_kesit(b, ro, t)
    dis = dis + b / 2; ic = ic + b / 2
    pol = np.vstack([dis, dis[:1], ic[:1], ic[::-1]])
    S.tara([T3(*p) for p in pol]); S.cizgi([T3(*p) for p in dis], "kalin", kapali=True)
    S.cizgi([T3(*p) for p in ic], "kalin", kapali=True)
    S.eksen(T3(-8, b / 2), T3(b + 8, b / 2)); S.eksen(T3(b / 2, -8), T3(b / 2, b + 8))
    S.olcu(T3(0, 0), T3(b, 0), -10, "55 ±0,25", yon="yatay")
    S.olcu(T3(0, 0), T3(0, b), 10, "55 ±0,25", yon="dusey")
    S.kilavuz(T3(b - t / 2, b / 2 - 12), T3(b + 8, b / 2 - 30), "t 2,0 ±0,2 ; R4 dış / r2 iç", h=3.0)
    S.yazi((T3(b / 2, 0)[0], T3(0, b)[1] + 6), "Kesit B–B 2:1 (delik dışında)", 3.5, ha="center", kalin=True)
    y = S.tablo(300, 284, [("k", 6), ("üstten", 14), ("z parça", 15), ("H", 13), ("RAL", 11), ("renk", 17)],
                [[str(k), f(u), f(L - u), f(M.H_kademe(k)), P.RAL_NO[k], P.RENKLER[k]] for k, u in enumerate(P.DK2_DELIK_UST)],
                baslik="Delik tablosu 7×2 Ø14,5 +0,2/0", h=2.5, sh=5.2)
    notlar(S, 300, y - 6, ["±x yüzleri, y = 27,5 ±0,2. Ordinat ölçüler üst uçtan.", "Adım 125 ±0,1 (birikimsiz), her delik üst uçtan ±0,2.",
                           "Renk bandı 20 mm, delik ekseninde ortalı, 4 yüz",
                           "(RAL, şartname §3.3; sRGB önizleme TAHMİN).",
                           "H = iç boru üst ucu z (montaj, şartname §2)."], h=2.4, baslik="Kademe")
    notlar(S, 25, 58, [
        "1. Malzeme S350GD+Z275 (EN 10346, Sendzimir), boru EN 10305-5, iç/dış dikiş kazınmış. Sıcak daldırma YASAK.",
        "2. L 997 (Kerem Yıldız KARAR 2026-11-30): H1000'de alt uç taban plakasına oturur (sert dayama, ikinci emniyet).",
        "3. Kritik: dış ölçü 55 ±0,25 → SD-DK-01 ile çap boşluğu 0,10…1,90. Alt uç mesafesi 155 ≥ e1 45.",
        "4. Delik kenarları çapaksız 0,3×45° pah (parmak koruma, Z. Çelik). Belirtilmeyen tol. ISO 2768-mK.",
        "5. " + STEP_NOTU], h=2.3)
    S.antet({"no": "SD-DK-02", "ad": "Dikme iç boru", "ek": "□55×55×2,0 – L997 · 7 kademe, renk kodlu · A ve B ortak",
             "malzeme": "S350GD+Z275 (EN 10346)", "yuzey": "Z275 + RAL bant (toz boya/etiket)",
             "kutle": kgs("SD-DK-02"), "olcek": "1:5 (2:1)", "kontrol": "K. Yıldız", "sayfa": f"{sayfa_no}/{toplam}",
             "tip": "Parça resmi", "durum": "denetim bekliyor"})
    S.kaydet(pdf, os.path.join(RESIM, "SD-DK-02.png"))


# =====================================================================================================
def sayfa_DA00(pdf, sayfa_no, toplam):
    S = Sayfa(); S.cerceve()
    b, L = P.DK1_B, P.DK1_L; z0 = P.DK1_Z0; zp = M.Z_PIM; ta = P.DA1_T
    k = 1 / 5
    ZK1, ZK2, BOS = 330.0, 870.0, 40.0     # kırık görünüş: z 330…870 arası çıkarıldı (kağıtta 8 mm)

    def zm(z):
        return z if z <= ZK1 else (z - ZK2 + ZK1 + BOS)

    def kirik_dikdortgen(T, x0, x1, za, zb, tip="kalin"):
        """dikey kenarlar kırık bölgede kesilir."""
        for xx in (x0, x1):
            if zb <= ZK1 or za >= ZK2:
                S.cizgi([T(xx, zm(za)), T(xx, zm(zb))], tip)
            else:
                S.cizgi([T(xx, zm(za)), T(xx, ZK1)], tip); S.cizgi([T(xx, ZK1 + BOS), T(xx, zm(zb))], tip)
        S.cizgi([T(x0, zm(za)), T(x1, zm(za))], tip); S.cizgi([T(x0, zm(zb)), T(x1, zm(zb))], tip)

    def kirik_cizgisi(T, x0, x1):
        for zz in (ZK1, ZK1 + BOS):
            xs = np.linspace(x0 - 3, x1 + 3, 9)
            ys = zz + np.array([0, 0, 0, 6, -6, 0, 0, 0, 0]) * 0.5
            S.cizgi([T(x, y) for x, y in zip(xs, ys)], "ince")

    # ================= Ön görünüş 1:5 (−y'den), kırık
    T = donustur((75, 168), k)
    kirik_dikdortgen(T, 0, b, z0, z0 + L)
    S.cizgi([T(-ta, 0), T(-ta, zm(P.DA1_L)), T(P.DA1_A - ta, zm(P.DA1_L)), T(P.DA1_A - ta, 0)], "kalin")
    S.cizgi([T(0, 0), T(P.AY1_X, 0), T(P.AY1_X, P.AY1_T), T(P.DA1_A - ta, P.AY1_T)], "kalin")
    rect(S, T, b, P.Z_KULAK_BACAK - 20, b + 40, P.Z_KULAK_BACAK + 20)
    S.daire(T(b + P.BK2_E, P.Z_KULAK_BACAK), P.BK2_D / 2 * k)
    rect(S, T, 60, zm(zp) - 14, 150, zm(zp) + 14)
    kirik_cizgisi(T, -ta, b)
    S.eksen(T(-8, zm(zp)), T(158, zm(zp))); S.eksen(T(b / 2, -10), T(b / 2, zm(z0 + L) + 10))
    S.olcu(T(150, 0), T(150, zm(z0 + L)), -38, "953", yon="dusey")
    S.olcu(T(150, 0), T(150, zm(P.DA1_L)), -22, "300", yon="dusey")
    S.olcu(T(150, 0), T(150, zm(zp)), -30, "908 ±0,5", yon="dusey")
    S.olcu(T(150, 0), T(150, P.Z_KULAK_BACAK), -14, "150", yon="dusey")
    S.olcu(T(0, 0), T(P.AY1_X, 0), -8, "100", yon="yatay")
    S.gorunus_adi((T(50, 0)[0], T(0, -110)[1] + 0), "")
    S.yazi((T(-40, 0)[0], T(0, zm(z0 + L))[1] + 14), "Ön görünüş 1:5 (kırık)", 3.5, kalin=True)
    S.daire(T(45, 120), 13, "ince"); S.yazi(T(45, 120) + np.array([9, 9]), "D", 5, kalin=True)
    S.daire(T(100, zm(zp)), 9, "ince"); S.yazi(T(100, zm(zp)) + np.array([7, 6]), "E", 5, kalin=True)
    # balonlar
    S.balon(T(b / 2, zm(zp) - 30), T(b / 2, zm(zp) - 30) + np.array([-28, -4]), 1)
    S.balon(T(10, 260), T(10, 260) + np.array([-24, 0]), 2)
    S.balon(T(85, 1.5), T(85, 1.5) + np.array([-40, -12]), 3)
    S.balon(T(b + 6, P.Z_KULAK_BACAK - 14), T(b + 6, P.Z_KULAK_BACAK) + np.array([-46, -8]), 4)
    S.balon(T(70, zm(zp) + 10), T(70, zm(zp)) + np.array([-28, 14]), 5)

    # ================= Sol görünüş 1:5 (−x'ten, ön görünüşün sağında), kırık
    T2 = donustur((185, 168), k, ayna_x=True)
    kirik_dikdortgen(T2, 0, b, z0, z0 + L)
    S.cizgi([T2(-ta, 0), T2(-ta, zm(P.DA1_L)), T2(P.DA1_A - ta, zm(P.DA1_L)), T2(P.DA1_A - ta, 0)], "kalin")
    rect(S, T2, b, P.Z_KULAK_X - 20, b + 40, P.Z_KULAK_X + 20)
    S.daire(T2(b + P.BK2_E, P.Z_KULAK_X), P.BK2_D / 2 * k)
    S.cizgi([T2(0, 0), T2(P.AY1_Y, 0), T2(P.AY1_Y, P.AY1_T), T2(P.DA1_A - ta, P.AY1_T)], "kalin")
    S.daire(T2(b / 2, zm(zp)), 7.25 * k)          # pim ucu (gömme), x=0 yüzünde görünür
    kirik_cizgisi(T2, -ta, b)
    S.eksen(T2(-8, zm(zp)), T2(b + 8, zm(zp))); S.eksen(T2(b / 2, -10), T2(b / 2, zm(z0 + L) + 10))
    S.olcu(T2(b + 40, 0), T2(b + 40, P.Z_KULAK_X), -7, "100", yon="dusey")
    S.olcu(T2(P.AY1_Y, 0), T2(0, 0), -8, "80", yon="yatay")
    S.olcu(T2(0, zm(z0 + L)), T2(b / 2, zm(z0 + L)), 4, "30", yon="yatay")
    S.yazi((T2(b + 40, 0)[0] - 2, T2(0, zm(z0 + L))[1] + 14), "Sol görünüş 1:5 (kırık)", 3.5, kalin=True)

    # ================= Üst görünüş 1:5 (ön görünüşün ALTINDA, birinci açı)
    T3 = donustur((75, 128), k)
    dis, ic = kare_kesit(b, P.DK_RO, P.DK1_T)
    S.cizgi([T3(*(p + b / 2)) for p in dis], "kalin", kapali=True); S.cizgi([T3(*(p + b / 2)) for p in ic], "kalin", kapali=True)
    S.cizgi([T3(-ta, P.DA1_A - ta), T3(-ta, -ta), T3(P.DA1_A - ta, -ta)], "kalin")
    S.cizgi([T3(0, b + 2), T3(0, P.DA1_A - ta), T3(-ta, P.DA1_A - ta)], "kalin")
    S.cizgi([T3(P.DA1_A - ta, -ta), T3(P.DA1_A - ta, 0)], "kalin")
    S.cizgi([T3(b + 2, 0), T3(P.AY1_X, 0), T3(P.AY1_X, P.AY1_Y), T3(b, P.AY1_Y)], "kalin")
    S.cizgi([T3(0, b), T3(0, P.AY1_Y)], "ince")
    for (x0_, y0_, x1_, y1_) in ((b, 0, b + 40, P.BK2_T), (b, b - P.BK2_T, b + 40, b),
                                 (0, b, P.BK2_T, b + 40), (b - P.BK2_T, b, b, b + 40)):
        rect(S, T3, x0_, y0_, x1_, y1_)
    rect(S, T3, 60, b / 2 - 14, 150, b / 2 + 14)
    S.eksen(T3(b / 2, -8), T3(b / 2, b + 48)); S.eksen(T3(-8, b / 2), T3(158, b / 2))
    S.olcu(T3(-ta, -ta), T3(P.DA1_A - ta, -ta), -5, "65", yon="yatay")
    S.olcu(T3(0, b), T3(0, b + 40), 8, "40", yon="dusey")
    S.yazi((T3(-40, 0)[0], T3(0, -62)[1]), "Üst görünüş 1:5", 3.5, kalin=True)

    # ================= Detay D 1:2 (ayak, ön görünüş)
    T4 = donustur((232, 92), 1 / 2)
    S.cizgi([T4(-ta, 220), T4(-ta, 0)], "kalin"); S.cizgi([T4(P.DA1_A - ta, 0), T4(P.DA1_A - ta, 220)], "kalin")
    S.cizgi([T4(0, 0), T4(P.AY1_X, 0), T4(P.AY1_X, P.AY1_T), T4(P.DA1_A - ta, P.AY1_T)], "kalin")
    S.cizgi([T4(0, z0), T4(0, 220)], "gizli")
    S.cizgi([T4(b, z0), T4(b, P.Z_KULAK_BACAK - 20)], "gizli"); S.cizgi([T4(b, P.Z_KULAK_BACAK + 20), T4(b, 220)], "gizli")
    S.cizgi([T4(-10, 220), T4(-ta, 220), T4(20, 226), T4(30, 214), T4(b + 46, 220)], "ince")
    rect(S, T4, b, P.Z_KULAK_BACAK - 20, b + 40, P.Z_KULAK_BACAK + 20)
    S.daire(T4(b + P.BK2_E, P.Z_KULAK_BACAK), P.BK2_D / 2 / 2)
    S.cizgi([T4(0, P.Z_KULAK_X - 20), T4(b, P.Z_KULAK_X - 20)], "gizli"); S.cizgi([T4(0, P.Z_KULAK_X + 20), T4(b, P.Z_KULAK_X + 20)], "gizli")
    S.eksen(T4(b + P.BK2_E - 12, P.Z_KULAK_BACAK), T4(b + P.BK2_E + 12, P.Z_KULAK_BACAK))
    S.eksen(T4(b + P.BK2_E, P.Z_KULAK_BACAK - 12), T4(b + P.BK2_E, P.Z_KULAK_BACAK + 12))
    S.eksen(T4(-6, P.Z_KULAK_X), T4(b + 6, P.Z_KULAK_X))
    S.olcu(T4(b, P.Z_KULAK_BACAK + 20), T4(b + P.BK2_E, P.Z_KULAK_BACAK + 20), 6, "22", yon="yatay")
    S.olcu(T4(b, P.Z_KULAK_BACAK + 20), T4(b + 40, P.Z_KULAK_BACAK + 20), 14, "40", yon="yatay")
    S.olcu(T4(b + 40, P.Z_KULAK_BACAK - 20), T4(b + 40, P.Z_KULAK_BACAK + 20), -8, "40", yon="dusey")
    S.olcu(T4(-ta, 0), T4(-ta, P.Z_KULAK_BACAK), 24, "150 ±0,5", yon="dusey")
    S.olcu(T4(-ta, 0), T4(-ta, P.Z_KULAK_X), 10, "100 ±0,5 (X kulağı)", yon="dusey")
    S.olcu(T4(0, 0), T4(P.AY1_X, 0), -8, "100", yon="yatay")
    S.cap(T4(b + P.BK2_E, P.Z_KULAK_BACAK), P.BK2_D / 4, "Ø10,5 +0,1/0", aci=-40, uzun=12)

    def kaynak(p, q, s):
        p = np.asarray(p, float); q = np.asarray(q, float)
        S.cizgi([p, q], "ince"); S.ok(p, p - q)
        S.cizgi([q, q + [34, 0]], "ince")
        S.cizgi([[q[0] + 9, q[1]], [q[0] + 13, q[1]], [q[0] + 9, q[1] + 4]], "ince", kapali=True)
        S.yazi((q[0] + 0.5, q[1] + 0.8), "a1,5", 2.6); S.yazi((q[0] + 14, q[1] + 0.8), s, 2.4)
    kaynak(T4(b + 10, P.Z_KULAK_BACAK - 20), T4(b + 90, 60), "2 taraf, 4 kulak")
    kaynak(T4(P.DA1_A - ta + 5, P.AY1_T), T4(b + 90, -26), "boru–plaka, çevre")
    kaynak(T4(-ta, 200), T4(-40, 272), "L–boru, 2×300")
    S.yazi((T4(-ta, 0)[0] - 20, T4(0, 220)[1] + 8), "Detay D 1:2", 3.5, kalin=True)

    # ================= Detay E 1:2 (pim bölgesi, ön görünüş; pim ve halka ince hayalet)
    T5 = donustur((300, 168), 1 / 2)
    zc = 0.0
    S.cizgi([T5(0, -30), T5(0, 30)], "kalin"); S.cizgi([T5(b, -30), T5(b, -14)], "kalin"); S.cizgi([T5(b, 14), T5(b, 30)], "kalin")
    for zz in (-30, 30):
        S.cizgi([T5(-4, zz), T5(b + 4, zz)], "ince")
    rect(S, T5, b, -14, b + P.PM2_L, 14); rect(S, T5, b + P.PM2_L, -14, b + P.PM2_L + P.PM2_KAPAK_T, 14)
    for zz in (-7.25, 7.25):
        S.cizgi([T5(0, zz), T5(P.DK1_T, zz)], "gizli"); S.cizgi([T5(b - P.DK1_T, zz), T5(b, zz)], "gizli")
    S.cizgi([T5(0, -7), T5(165, -7), T5(165, 7), T5(0, 7)], "ince")   # pim (hayalet, ayrı parça)
    S.eksen(T5(-8, 0), T5(205, 0)); S.eksen(T5(b / 2, -34), T5(b / 2, 34))
    S.olcu(T5(b, 14), T5(b + P.PM2_L + P.PM2_KAPAK_T, 14), 6, "90", yon="yatay")
    S.olcu(T5(0, 30), T5(b, 30), 6, "60", yon="yatay")
    S.olcu(T5(b + P.PM2_L + P.PM2_KAPAK_T, -14), T5(b + P.PM2_L + P.PM2_KAPAK_T, 14), -8, "Ø28", yon="dusey")
    S.kilavuz(T5(150, -7), T5(110, -45), "pim SD-PM-01 Ø14 (ayrı parça)", h=2.4)
    S.yazi((T5(-4, 0)[0], T5(0, 62)[1]), "Detay E 1:2 (z = 908)", 3.5, kalin=True)

    # ================= parça listesi (antetin üstünde)
    S.tablo(240, 284, [("No", 8), ("Parça no", 19), ("Ad", 54), ("Ad.", 8), ("Malzeme", 45), ("kg/ad", 14)],
            [["1", "SD-DK-01", "Dikme dış boru □60×2 L950", "1", "S350GD+Z275", f(round(kutle('SD-DK-01'), 3))],
             ["2", "SD-DA-01", "L kılıf L65×65×3 L300", "1", "S350GD+Z275", f(round(kutle('SD-DA-01'), 3))],
             ["3", "SD-AY-01", "Taban plakası 100×80×3 rev B", "1", "S350GD+Z275", f(round(kutle('SD-AY-01'), 3))],
             ["4", "SD-BK-02", "Çatal kulak plakası 40×40×4", "4", "S355MC", f(round(kutle('SD-BK-02'), 3))],
             ["5", "SD-PM-02", "Pim yay gövdesi Ø28 + kapak", "1", "E235+Zn (TAHMİN)", f(round(kutle('SD-PM-02'), 3))]],
            baslik=f"Parça listesi — SD-DA-00 toplam {kgs('SD-DA-00')} (modelden)", h=2.5, sh=5.2)
    notlar(S, 25, 58, [
        "1. Kaynak MAG, EN ISO 5817 C, köşe a1,5 (boru eti 2,0: a ≈ 0,7·t; 2026-12-01). Zn-zengin boya rötuşu.",
        "2. Montaj z referansı: taban plakası alt yüzü = alt palet üst tahta yüzü (z = 0). Dış boru alt ucu z = 3.",
        "3. Kademe yuvası z = 908 ±0,5; yay gövdesi delik ekseniyle eş eksen (Ø0,3). Pim SD-PM-01, yay SD-PM-03 ayrı.",
        "4. Dış yüz çıkıntısı (x = 0, y = 0): L kılıf 3, pim 0 ≤ 8 mm (şartname v1.3 §14.3-7).",
        "5. İç boru SD-DK-02 (L997) gruba dahil değil. Kırık görünüşte z 330…870 çıkarıldı. Tol. ISO 2768-mK.",
        "6. " + STEP_NOTU], h=2.3)
    S.antet({"no": "SD-DA-00", "ad": "A dikmesi kaynaklı grup", "ek": "V2 ünite 1, köşe (x=0, y=0) · ölçüler montaj koordinatında",
             "malzeme": "bkz. parça listesi", "yuzey": "Z275 + kaynakta Zn rötuş",
             "kutle": kgs("SD-DA-00"), "olcek": "1:5 (1:2)", "kontrol": "K. Yıldız", "sayfa": f"{sayfa_no}/{toplam}",
             "tip": "Montaj resmi (kaynaklı)", "durum": "denetim bekliyor"})
    S.kaydet(pdf, os.path.join(RESIM, "SD-DA-00.png"))


# =====================================================================================================
def sayfa_kucuk(pdf, sayfa_no, toplam, no):
    S = Sayfa(); S.cerceve()
    if no == "SD-DA-01":
        a, t, Lk, ri = P.DA1_A, P.DA1_T, P.DA1_L, P.DA1_RI; ro = ri + t
        T = donustur((70, 75), 1 / 2)      # ön görünüş (−y'den): u = x, v = z
        rect(S, T, 0, 0, a, Lk); S.cizgi([T(ro, 0), T(ro, Lk)], "ince"); S.cizgi([T(t, 0), T(t, Lk)], "gizli")
        S.olcu(T(0, 0), T(0, Lk), 22, "300 ±0,5", yon="dusey"); S.olcu(T(0, 0), T(a, 0), -8, "65 ±0,5", yon="yatay")
        S.gorunus_adi((T(a / 2, 0)[0], T(0, Lk)[1] + 6), "Ön görünüş 1:2")
        S.kesit_izi(T(-10, 150), T(a + 10, 150), "E", (0, -1))
        T2 = donustur((185, 75), 1 / 2, ayna_x=True)  # sol görünüş
        rect(S, T2, 0, 0, a, Lk); S.cizgi([T2(ro, 0), T2(ro, Lk)], "ince")
        S.gorunus_adi((T2(a / 2, 0)[0], T2(0, Lk)[1] + 6), "Sol görünüş 1:2")
        # kesit (üstten) 5:1 değil 2:1
        T3 = donustur((245, 110), 2)
        th = np.linspace(np.pi, 1.5 * np.pi, 12)
        dis = np.vstack([[[0, a]], np.column_stack([ro + ro * np.cos(th), ro + ro * np.sin(th)]), [[a, 0]]])
        ic = np.vstack([[[t, a]], np.column_stack([ro + ri * np.cos(th), ro + ri * np.sin(th)]), [[a, t]]])
        pol = np.vstack([dis, ic[::-1]])
        S.tara([T3(*p) for p in pol]); S.cizgi([T3(*p) for p in pol], "kalin", kapali=True)
        S.olcu(T3(0, 0), T3(a, 0), -10, "65 ±0,5", yon="yatay"); S.olcu(T3(0, 0), T3(0, a), 10, "65 ±0,5", yon="dusey")
        S.olcu(T3(a, 0), T3(a, t), -8, "3", yon="dusey")
        S.kilavuz(T3(ro + ri * 0.707 - ro * 0 + 0, 0) * 0 + np.array(T3(ro - ri * 0.707, ro - ri * 0.707)),
                  np.array(T3(ro, ro)) + [18, 22], "ri 4 / R_dış 7 (SD-DK-01 R4 ile eş merkez)")
        S.gorunus_adi((T3(a / 2, 0)[0], T3(0, a)[1] + 8), "Kesit E–E (yatay kesit) 2:1")
        nts = ["1. S350GD+Z275 saçtan abkant büküm (Kerem KARAR B-4); ri 4 boru köşesine oturur (TAHMİN, Kerem teyidi).",
               "2. İç yüzler SD-DK-01 dış yüzlerine a1,5 köşe kaynağı (SD-DA-00). Alt uç taban plakası kenarına kaynaklı.",
               "3. BOM'daki 50×50×3 değil 65×65×3 (Kerem KARAR 2026-11-30); kütle farkı +%26 (0,70 → model).",
               "4. Belirtilmeyen tol. ISO 2768-mK. " + STEP_NOTU]
        ant = {"no": "SD-DA-01", "ad": "L kılıf (köşe pabucu)", "ek": "L65×65×3 – L300 · yalnız A dikmesi",
               "malzeme": "S350GD+Z275 (EN 10346) sac", "yuzey": "Z275 + kaynakta Zn rötuş",
               "kutle": kgs("SD-DA-01"), "olcek": "1:2 (2:1)"}
    elif no == "SD-AY-01":
        T = donustur((80, 140), 1)   # üst görünüş 1:1: u = x, v = y
        X, Y, t = P.AY1_X, P.AY1_Y, P.AY1_T
        rect(S, T, 0, 0, X, Y); S.daire(T(30, 30), P.AY1_DRENAJ_D / 2)
        S.eksen(T(20, 30), T(40, 30)); S.eksen(T(30, 20), T(30, 40))
        S.cizgi([T(0, 60), T(60, 60)], "ince"); S.cizgi([T(60, 0), T(60, 60)], "ince")
        S.yazi(T(2, 62), "boru izi □60 (kaynak çevresi)", 2.5)
        S.olcu(T(0, Y), T(X, Y), 8, "100 ±0,3", yon="yatay"); S.olcu(T(0, 0), T(0, Y), 10, "80 ±0,3", yon="dusey")
        S.olcu(T(0, 0), T(30, 0), -8, "30", yon="yatay"); S.olcu(T(X, 0), T(X, 30), -8, "30", yon="dusey")
        S.cap(T(30, 30), P.AY1_DRENAJ_D / 2, "Ø8 drenaj (TAHMİN)", aci=-45, uzun=30)
        S.gorunus_adi((T(X / 2, 0)[0], T(0, -24)[1]), "Üst görünüş 1:1")
        T2 = donustur((80, 95), 1)   # ön görünüş (üst görünüşün ÜSTÜNDE olmalı: birinci açı) → yerleşim: ön üstte
        T2 = donustur((80, 240), 1)
        rect(S, T2, 0, 0, X, t); S.olcu(T2(0, 0), T2(0, t), 8, "3 ±0,2", yon="dusey")
        for xx in (26, 34):
            S.cizgi([T2(xx, 0), T2(xx, t)], "gizli")
        S.gorunus_adi((T2(X / 2, 0)[0], T2(0, t)[1] + 8), "Ön görünüş 1:1")
        T3 = donustur((300, 240), 1, ayna_x=True)
        rect(S, T3, 0, 0, Y, t)
        for yy in (26, 34):
            S.cizgi([T3(yy, 0), T3(yy, t)], "gizli")
        S.gorunus_adi((T3(Y / 2, 0)[0], T3(0, t)[1] + 8), "Sol görünüş 1:1")
        nts = ["1. Lazer kesim, çapaksız; kenarlar R ≥ 0,5 kırık (Z. Çelik, parmak koruma).",
               "2. Montajda köşesi palet köşesinde, alt yüz z = 0; köşe takozu üstüne denk gelir (şartname §6A).",
               "3. AK1 pençe bağlantısı (SD-AY-02) için delik bu revizyonda yok — rev B.",
               "4. Belirtilmeyen tol. ISO 2768-mK. " + STEP_NOTU]
        ant = {"no": "SD-AY-01", "ad": "Taban plakası", "ek": "100×80×3", "malzeme": "S350GD+Z275 (EN 10346) sac",
               "yuzey": "Z275 + kesim/kaynakta Zn rötuş", "kutle": kgs("SD-AY-01"), "olcek": "1:1"}
    elif no == "SD-BK-02":
        c, h, t, d, e = P.BK2_C, P.BK2_H, P.BK2_T, P.BK2_D, P.BK2_E
        T = donustur((90, 160), 2)   # ön görünüş 2:1 (plaka yüzü)
        rect(S, T, 0, 0, c, h); S.daire(T(e, h / 2), d / 2 * 2 / 2 * 1)
        S.eksen(T(e - 9, h / 2), T(e + 9, h / 2)); S.eksen(T(e, h / 2 - 9), T(e, h / 2 + 9))
        S.olcu(T(0, h), T(c, h), 8, "40 ±0,3", yon="yatay"); S.olcu(T(0, 0), T(0, h), 10, "40 ±0,3", yon="dusey")
        S.olcu(T(0, 0), T(e, 0), -8, "22 ±0,2", yon="yatay"); S.olcu(T(c, 0), T(c, h / 2), -8, "20 ±0,2", yon="dusey")
        S.cap(T(e, h / 2), d, "Ø10,5 +0,1/0", aci=40, uzun=20)
        S.kilavuz(T(0, h * 0.25), T(0, h * 0.25) + np.array([8, -42]), "kaynak kenarı (boruya), 2 yüz a1,5 × 40", h=2.5)
        S.gorunus_adi((T(c / 2, 0)[0], T(0, h)[1] + 18), "Ön görünüş 2:1")
        T2 = donustur((200, 160), 2, ayna_x=True)
        rect(S, T2, 0, 0, t, h); S.cizgi([T2(0, h / 2 - d / 2), T2(t, h / 2 - d / 2)], "gizli")
        S.cizgi([T2(0, h / 2 + d / 2), T2(t, h / 2 + d / 2)], "gizli")
        S.olcu(T2(t, 0), T2(0, 0), -8, "4 ±0,2", yon="yatay")
        S.gorunus_adi((T2(t / 2, 0)[0], T2(0, h)[1] + 18), "Sol görünüş 2:1")
        T3 = donustur((90, 105), 2)
        rect(S, T3, 0, 0, c, t); S.cizgi([T3(e - d / 2, 0), T3(e - d / 2, t)], "gizli"); S.cizgi([T3(e + d / 2, 0), T3(e + d / 2, t)], "gizli")
        S.gorunus_adi((T3(c / 2, 0)[0], T3(0, 0)[1] - 10), "Üst görünüş 2:1")
        nts = ["1. Çift plaka (çatal), grup başına 4: X kulağı A'da +y, B'de −y yüzünde z = 100 (G-4 (a), Kerem 2026-12-01);",
               "   bacak kulağı +x yüzünde z = 150 (A ve B).",
               "2. Plakalar arası iç açıklık 52 (□50 uç için 1 mm/taraf; ≤ 4 mm parmak sıkışma kuralı, Z. Çelik).",
               "3. Delik konumu boru yüzünden 22, kenar mesafesi 18 (e1 ≥ 1,2·d0 = 12,6). SF kontrolü: Deniz Arslan — bekliyor.",
               "4. Belirtilmeyen tol. ISO 2768-mK. " + STEP_NOTU]
        ant = {"no": "SD-BK-02", "ad": "Dikme çatal kulak plakası", "ek": "40×40×4 · Ø10,5",
               "malzeme": "S355MC (EN 10149-2)", "yuzey": "Zn-zengin boya (kaynak sonrası)",
               "kutle": kgs("SD-BK-02"), "olcek": "2:1"}
    else:  # SD-PM-02
        dd, di, Lg, tk, dk = P.PM2_DD, P.PM2_ID, P.PM2_L, P.PM2_KAPAK_T, P.PM2_KAPAK_ID
        T = donustur((80, 160), 2)   # boyuna yarım kesit 2:1: u = eksen, v = yarıçap
        for sg in (1, -1):
            pol = [(0, sg * di / 2), (Lg, sg * di / 2), (Lg, sg * dk / 2), (Lg + tk, sg * dk / 2), (Lg + tk, sg * dd / 2), (0, sg * dd / 2)]
            S.tara([T(*p) for p in pol]); S.cizgi([T(*p) for p in pol], "kalin", kapali=True)
        S.eksen(T(-6, 0), T(Lg + tk + 6, 0))
        S.olcu(T(0, dd / 2), T(Lg, dd / 2), 8, "87 ±0,3", yon="yatay"); S.olcu(T(0, dd / 2), T(Lg + tk, dd / 2), 18, "90", yon="yatay")
        S.olcu(T(0, -dd / 2), T(0, dd / 2), 10, "Ø28", yon="dusey"); S.olcu(T(Lg + tk, -dk / 2), T(Lg + tk, dk / 2), -10, "Ø14,6 +0,1/0", yon="dusey")
        S.kilavuz(T(40, di / 2), T(60, -40), "iç Ø23 (yay yuvası)")
        S.gorunus_adi((T(45, 0)[0], T(0, dd / 2)[1] + 26), "Kesit F–F 2:1")
        Tg = donustur((330, 160), 2)
        Tg = donustur((330, 160), 2)
        S.daire(Tg(0, 0), dd); S.daire(Tg(0, 0), dk / 2 * 2); S.daire(Tg(0, 0), di)
        S.eksen(Tg(-18, 0), Tg(18, 0)); S.eksen(Tg(0, -18), Tg(0, 18))
        S.gorunus_adi((Tg(0, 0)[0], Tg(0, 14)[1] + 10), "Sol görünüş 2:1")
        nts = ["1. TAHMİN parça: yay SD-PM-03 ve pim SD-PM-01 ölçüleri Kerem onayı ve yay hesabı bekliyor (strok 62).",
               "2. Boru ucu SD-DK-01 +x yüzüne, delik ekseniyle eş eksen (Ø0,3) çevresel a1,5 kaynak; kapak kaynaklı/preslenmiş.",
               "3. Belirtilmeyen tol. ISO 2768-mK. " + STEP_NOTU]
        ant = {"no": "SD-PM-02", "ad": "Pim yay gövdesi", "ek": "Ø28×2,5 – L87 + kapak 3 · TAHMİN (taslak)",
               "malzeme": "E235 boru (EN 10305-3) TAHMİN", "yuzey": "elektro Zn", "kutle": kgs("SD-PM-02"),
               "olcek": "2:1", "durum": "TASLAK (denetim bkl.)"}
    notlar(S, 25, 58, nts, h=2.3)
    ant.update({"sayfa": f"{sayfa_no}/{toplam}", "tip": "Parça resmi"})
    if no in ("SD-DA-01", "SD-BK-02"):
        ant["kontrol"] = "K. Yıldız"      # Kerem kalite kapısı 2026-12-01 (R-1/2/3, R-6/7 kapandı)
    S.antet(ant)
    S.kaydet(pdf, os.path.join(RESIM, f"{no}.png"))


if __name__ == "__main__":
    os.makedirs(RESIM, exist_ok=True)
    yol = os.path.join(RESIM, "SD-DA-00_teknik_resim.pdf")
    N = 7
    with PdfPages(yol) as pdf:
        sayfa_DA00(pdf, 1, N)
        sayfa_DK01(pdf, 2, N)
        sayfa_DK02(pdf, 3, N)
        import importlib.util as _iu
        _sp = _iu.spec_from_file_location("resim_SD_DB_00", os.path.join(CAD, "resim_SD-DB-00.py"))
        DBR = _iu.module_from_spec(_sp); _sp.loader.exec_module(DBR)
        for i, no in enumerate(("SD-DA-01", "SD-AY-01", "SD-BK-02", "SD-PM-02")):
            if no == "SD-AY-01":
                DBR.sayfa_AY01(pdf, 4 + i, N)      # rev B (A ve B ortak; inceleme R-4, R-5)
            else:
                sayfa_kucuk(pdf, 4 + i, N, no)
        d = pdf.infodict(); d["Title"] = "SD-DA-00 A dikmesi teknik resim seti rev A"; d["Author"] = "E. Kaya (SmartDeck)"
    print(yol, {k: round(v, 3) for k, v in KG.items()})

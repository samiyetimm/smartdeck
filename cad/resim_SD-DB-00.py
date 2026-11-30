"""SD-DB-00 B dikmesi teknik resim seti (A3, ISO) — yedek yol (FreeCAD TechDraw yok, STEP yok).
Sayfa 1: SD-DB-00 kaynaklı grup montaj resmi (birinci açı: ön, sol, üst + Kesit B–B + Detay H, balon, parça listesi,
delik tablosu). Sayfa 2: SD-AY-01 taban plakası rev B (1,5×45° pah, R5 köşe; A ve B ortak).
Ortak parçalar (SD-DK-01, SD-DK-02, SD-BK-02, SD-PM-02) için parça resimleri: SD-DA-00_teknik_resim.pdf.
Tüm ölçüler cad/parametreler.py'den; kütleler modelden.
Çalıştır: python3 cad/resim_SD-DB-00.py -> cad/cikti/V2/resim/SD-DB-00_teknik_resim.pdf (+ PNG önizleme)"""
import os, sys
import numpy as np
CAD = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CAD); sys.path.insert(0, os.path.join(CAD, "parcalar"))
import parametreler as P
import ag as AG
from resim import Sayfa, donustur, kare_kesit, PdfPages
from _ortak import yukle, RESIM

DB = yukle("SD-DB-00"); AY1 = yukle("SD-AY-01")
TARIH = "2026-12-01"
KONTROL = os.environ.get("KONTROL", "K. Yıldız")   # Kerem kalite kapısı 2026-12-01 (D-1, D-2 sonrası)          # Kerem kalite kapısı onayından sonra "K. Yıldız"
STEP_NOTU = "STEP YOK: build123d/OCP kurulamadı; model numpy katı ağ (STL), resim matplotlib."
M = DB.kutleler()
KG = {"SD-DK-01": M["SD-DK-01"], "SD-AY-01": M["SD-AY-01"], "SD-BK-02": M["SD-BK-02 X-1"],
      "SD-PM-02": M["SD-PM-02"] + M["SD-PM-02 kapak"], "SD-DB-00": sum(M.values())}


def f(x, n=3):
    return f"{x:.{n}f}".replace(".", ",")


def rect(S, T, x0, y0, x1, y1, tip="kalin"):
    S.cizgi([T(x0, y0), T(x1, y0), T(x1, y1), T(x0, y1)], tip, kapali=True)


def notlar(S, x, y, satirlar, h=2.3, baslik="Notlar"):
    S.yazi((x, y), baslik, 3.0, kalin=True)
    for i, s in enumerate(satirlar):
        S.yazi((x, y - 4.2 * (i + 1)), s, h)


def kaynak(S, p, q, a, s):
    """ISO 2553 basitleştirilmiş köşe kaynağı sembolü: ok p'de, referans çizgisi q'dan sağa."""
    p = np.asarray(p, float); q = np.asarray(q, float)
    S.cizgi([p, q], "ince"); S.ok(p, p - q)
    S.cizgi([q, q + [34, 0]], "ince")
    S.cizgi([[q[0] + 9, q[1]], [q[0] + 13, q[1]], [q[0] + 9, q[1] + 4]], "ince", kapali=True)
    S.yazi((q[0] + 0.5, q[1] + 0.8), a, 2.6); S.yazi((q[0] + 14, q[1] + 0.8), s, 2.3)


# =====================================================================================================
def sayfa_DB00(pdf, sayfa_no, toplam):
    S = Sayfa(); S.cerceve()
    b, L, t = P.DK1_B, P.DK1_L, P.DK1_T
    z0 = P.DK1_Z0; zp = z0 + P.DK1_DELIK_Z
    k = 1 / 5
    ZK1, ZK2, BOS = 330.0, 870.0, 40.0
    W_ = P.PALET_W

    def zm(z):
        return z if z <= ZK1 else (z - ZK2 + ZK1 + BOS)

    def kirik_dik(T, x0, x1, za, zb):
        for xx in (x0, x1):
            S.cizgi([T(xx, zm(za)), T(xx, ZK1)], "kalin"); S.cizgi([T(xx, ZK1 + BOS), T(xx, zm(zb))], "kalin")
        S.cizgi([T(x0, zm(za)), T(x1, zm(za))], "kalin"); S.cizgi([T(x0, zm(zb)), T(x1, zm(zb))], "kalin")

    def kirik_cizgisi(T, x0, x1):
        for zz in (ZK1, ZK1 + BOS):
            xs = np.linspace(x0 - 3, x1 + 3, 9)
            ys = zz + np.array([0, 0, 0, 3, -3, 0, 0, 0, 0])
            S.cizgi([T(x, y) for x, y in zip(xs, ys)], "ince")

    zx, zb = P.Z_KULAK_X, P.Z_KULAK_BACAK
    hb, e, d = P.BK2_H / 2, P.BK2_E, P.BK2_D
    # ================= Ön görünüş 1:5 (−y'den, A tarafından bakış), kırık: u = x, v = z
    T = donustur((62, 170), k)
    kirik_dik(T, 0, b, z0, z0 + L)
    S.cizgi([T(0, 0), T(P.AY1_X, 0), T(P.AY1_X, P.AY1_T), T(b, P.AY1_T)], "kalin")
    S.cizgi([T(0, P.AY1_T), T(0, z0)], "kalin")
    for x0_ in (0, b - P.BK2_T):                                   # X kulakları kenardan (−y yüzünde)
        rect(S, T, x0_, zx - hb, x0_ + P.BK2_T, zx + hb)
    rect(S, T, b, zb - hb, b + P.BK2_C, zb + hb)                   # bacak kulağı (ön plaka yüzü)
    S.daire(T(b + e, zb), d / 2 * k)
    rect(S, T, b, zm(zp) - 14, b + P.PM2_L, zm(zp) + 14); rect(S, T, b + P.PM2_L, zm(zp) - 14, b + P.PM2_L + P.PM2_KAPAK_T, zm(zp) + 14)
    S.cizgi([T(150, zm(zp) - 7), T(165, zm(zp) - 7), T(165, zm(zp) + 7), T(150, zm(zp) + 7)], "ince")  # pim ucu (ayrı parça)
    S.daire(T(184, zm(zp)), 17 * k, "ince")
    kirik_cizgisi(T, 0, b)
    S.eksen(T(-8, zm(zp)), T(205, zm(zp))); S.eksen(T(b / 2, -10), T(b / 2, zm(z0 + L) + 10))
    S.eksen(T(-6, zx), T(b + 6, zx))
    S.olcu(T(0, 0), T(0, zm(z0 + L)), 22, "953", yon="dusey")
    S.olcu(T(0, 0), T(0, zm(zp)), 12, "908 ±0,5", yon="dusey")
    S.olcu(T(b + P.BK2_C, 0), T(b + P.BK2_C, zx), -8, "100 ±0,5", yon="dusey")
    S.olcu(T(b + P.BK2_C, 0), T(b + P.BK2_C, zb), -18, "150 ±0,5", yon="dusey")
    S.olcu(T(0, 0), T(P.AY1_X, 0), -8, "100", yon="yatay")
    S.olcu(T(b, zm(zp) + 14), T(b + P.PM2_L + P.PM2_KAPAK_T, zm(zp) + 14), 5, "90", yon="yatay")
    S.yazi((T(-30, 0)[0], T(0, zm(z0 + L))[1] + 12), "Ön görünüş 1:5 (kırık, −y'den)", 3.5, kalin=True)
    S.kesit_izi(T(-8, zx), T(b + 8, zx), "B", (0, -1))
    S.daire(T(40, 1.5), 4, "ince"); S.yazi(T(40, 1.5) + np.array([-17, 0]), "H", 5, kalin=True)
    S.balon(T(b / 2, 260), T(b / 2, 260) + np.array([26, 6]), 1)
    S.balon(T(80, 1.5), T(80, 1.5) + np.array([34, -6]), 2)
    S.balon(T(2, zx + 16), T(2, zx) + np.array([-30, 42]), 3)
    S.balon(T(b + 30, zb + 12), T(b + 30, zb) + np.array([20, 14]), 3)
    S.balon(T(110, zm(zp) - 10), T(110, zm(zp)) + np.array([16, -14]), 4)

    # ================= Sol görünüş 1:5 (−x'ten, ön görünüşün SAĞINDA), kırık: u = y − 800 (ayna)
    T2 = donustur((168, 170), k, ayna_x=True)
    kirik_dik(T2, -b, 0, z0, z0 + L)
    S.cizgi([T2(0, 0), T2(-P.AY1_Y, 0), T2(-P.AY1_Y, P.AY1_T), T2(-b, P.AY1_T)], "kalin")
    S.cizgi([T2(0, P.AY1_T), T2(0, z0)], "kalin")
    rect(S, T2, -b - P.BK2_C, zx - hb, -b, zx + hb)                 # X kulağı plaka yüzü
    S.daire(T2(-b - e, zx), d / 2 * k)
    S.daire(T2(-b / 2, zm(zp)), 7 * k)                              # pim ucu, x = 0 yüzünde gömme
    kirik_cizgisi(T2, -b, 0)
    S.eksen(T2(8, zm(zp)), T2(-b - 8, zm(zp))); S.eksen(T2(-b / 2, -10), T2(-b / 2, zm(z0 + L) + 10))
    S.eksen(T2(-b - e, zx - 26), T2(-b - e, zx + 26))
    S.olcu(T2(-b, zx + hb), T2(-b - P.BK2_C, zx + hb), 6, "40", yon="yatay")
    S.olcu(T2(-b, zx - hb), T2(-b - e, zx - hb), -6, "22", yon="yatay")
    S.olcu(T2(0, 0), T2(-P.AY1_Y, 0), -8, "80", yon="yatay")
    S.olcu(T2(0, zm(z0 + L)), T2(-b / 2, zm(z0 + L)), 4, "30", yon="yatay")
    S.yazi((T2(0, 0)[0] - 4, T2(0, zm(z0 + L))[1] + 12), "Sol görünüş 1:5 (kırık)", 3.5, kalin=True)

    # ================= Üst görünüş 1:5 (ön görünüşün ALTINDA): u = x, v = y − 800 (+y yukarı)
    T3 = donustur((45, 150), 1 / 2)
    dis, ic = kare_kesit(b, P.DK_RO, t)
    S.cizgi([T3(*(p + [b / 2, -b / 2])) for p in dis], "kalin", kapali=True)
    S.cizgi([T3(*(p + [b / 2, -b / 2])) for p in ic], "kalin", kapali=True)
    S.cizgi([T3(b, 0), T3(P.AY1_X, 0), T3(P.AY1_X, -P.AY1_Y), T3(b, -P.AY1_Y)], "kalin")
    S.cizgi([T3(0, -b), T3(0, -P.AY1_Y), T3(P.AY1_BX if hasattr(P, "AY1_BX") else 0, -P.AY1_Y)], "kalin")
    S.cizgi([T3(0, -P.AY1_Y), T3(P.AY1_X, -P.AY1_Y)], "kalin")
    for vv in (-AY1.PAH, -P.AY1_Y + AY1.PAH):
        S.cizgi([T3(0, vv), T3(P.AY1_X, vv)], "gizli")
    for x0_ in (0, b - P.BK2_T):
        rect(S, T3, x0_, -b - P.BK2_C, x0_ + P.BK2_T, -b)
    for y0_ in (-b, -P.BK2_T):
        rect(S, T3, b, y0_, b + P.BK2_C, y0_ + P.BK2_T)
    rect(S, T3, b, -b / 2 - 14, b + P.PM2_L + P.PM2_KAPAK_T, -b / 2 + 14)
    S.eksen(T3(b / 2, 8), T3(b / 2, -b - 48)); S.eksen(T3(-8, -b / 2), T3(160, -b / 2))
    S.olcu(T3(0, -b - P.BK2_C), T3(b, -b - P.BK2_C), -6, "60", yon="yatay")
    S.olcu(T3(P.AY1_X, 0), T3(P.AY1_X, -P.AY1_Y), -36, "80", yon="dusey")
    S.olcu(T3(b, -b - P.BK2_C), T3(b, -b), -6, "40", yon="dusey")
    S.yazi((T3(0, 0)[0], T3(0, -b - 52)[1] - 6), "Üst görünüş 1:2", 3.5, kalin=True)
    S.yazi((T3(0, 0)[0] + 60, T3(0, -b - 52)[1] - 6), "(pah izleri gizli: alt yüzde)", 2.3)
    S.yazi((T3(0, 0)[0] - 18, T3(0, 0)[1] + 1.5), "y = 800", 2.2)

    # ================= Kesit B–B 1:1 (z = 100 yatay kesit, X kulakları ve boru; üstten bakış): u = x, v = y − 800
    T4 = donustur((200, 232), 1)
    ox = np.array([b / 2, -b / 2])
    # boru duvarı (tam halka, taralı)
    pd = [T4(*(p + ox)) for p in dis]; pi = [T4(*(p + ox)) for p in ic]
    S.ax.fill([p[0] for p in pd], [p[1] for p in pd], fc="none", hatch="////", ec="none", lw=0, zorder=2)
    S.ax.fill([p[0] for p in pi], [p[1] for p in pi], fc="white", ec="none", zorder=2.5)
    S.cizgi(pd, "kalin", kapali=True); S.cizgi(pi, "kalin", kapali=True)
    # iç boru (H1000'de z = 100'de var): ince, taralı değil (ayrı parça, kesilmez kuralı uygulanmaz: boru kesilir → ters tarama)
    di_, ii_ = kare_kesit(P.DK2_B, P.DK_RO, P.DK2_T)
    p2d = [T4(*(p + ox)) for p in di_]; p2i = [T4(*(p + ox)) for p in ii_]
    S.ax.fill([p[0] for p in p2d], [p[1] for p in p2d], fc="none", hatch="\\\\\\\\", ec="none", lw=0, zorder=2.6)
    S.ax.fill([p[0] for p in p2i], [p[1] for p in p2i], fc="white", ec="none", zorder=2.7)
    S.cizgi(p2d, "kalin", kapali=True); S.cizgi(p2i, "kalin", kapali=True)
    # X kulak plakaları, delikten kesik
    for x0_ in (0, b - P.BK2_T):
        for (v0, v1) in ((-b - P.BK2_C, -b - e - d / 2), (-b - e + d / 2, -b)):
            pol = [T4(x0_, v0), T4(x0_ + P.BK2_T, v0), T4(x0_ + P.BK2_T, v1), T4(x0_, v1)]
            S.tara(pol); S.cizgi(pol, "kalin", kapali=True)
    S.eksen(T4(-8, -b - e), T4(b + 8, -b - e)); S.eksen(T4(b / 2, 6), T4(b / 2, -b - P.BK2_C - 6))
    S.olcu(T4(P.BK2_T, -b - P.BK2_C), T4(b - P.BK2_T, -b - P.BK2_C), -6, "52 +0,5/0", yon="yatay")
    S.olcu(T4(0, -b - P.BK2_C), T4(P.BK2_T, -b - P.BK2_C), -14, "4", yon="yatay")
    S.olcu(T4(b, -b), T4(b, -b - e), -6, "22 ±0,2", yon="dusey")
    S.olcu(T4(b, -b), T4(b, -b - P.BK2_C), -20, "40", yon="dusey")
    S.olcu(T4(0, 0), T4(b, 0), 6, "60 ±0,25", yon="yatay")
    S.kilavuz(T4(b - 1, -b / 2), T4(b + 10, -b / 2 + 8), "0,5 boşluk/taraf (nom.)", h=2.4)
    kaynak(S, T4(0, -b - 6), T4(-48, -b - 50), "a1,5", "2 yan × 40 (4 kulak)")
    S.yazi((T4(b / 2, 0)[0], T4(0, 0)[1] + 17), "Kesit B–B 1:1 (z = 100)", 3.5, ha="center", kalin=True)
    S.yazi((T4(-30, 0)[0], T4(0, -b - P.BK2_C)[1] - 18), "iç boru SD-DK-02 H1000 konumunda gösterildi (ters tarama)", 2.2)

    # ================= Detay H 5:1 (taban plakası y-kenarı pahı, y = 720 kenarı, x yönünden bakış)
    T5 = donustur((330, 112), 5, ayna_x=True)
    tt, ph = P.AY1_T, AY1.PAH
    pol = [(0, ph), (ph, 0), (12, 0), (12, tt), (0, tt)]
    pol5 = [T5(-u, v) for (u, v) in pol]
    S.tara(pol5); S.cizgi(pol5, "kalin", kapali=True)
    S.cizgi([T5(-12, -0.0), T5(-14, 0)], "ince")
    S.cizgi([T5(-14, tt), T5(-12, tt)], "ince")
    S.cizgi([T5(4, -1.5), T5(-14, -1.5)], "ince"); S.yazi(T5(2, -3.6), "üst tahta (kayma yüzü)", 2.2)
    S.olcu(T5(0, ph), T5(0, 0), 10, "1,5", yon="dusey")
    S.olcu(T5(-ph, 0), T5(0, 0), -8, "1,5", yon="yatay")
    S.olcu(T5(-12, 0), T5(-12, tt), -6, "3", yon="dusey")
    S.kilavuz(T5(-ph / 2, ph / 2), T5(3, -5), "1,5×45° (2 kenar)", h=2.4)
    S.yazi((T5(-6, 0)[0], T5(0, tt)[1] + 10), "Detay H 5:1 (kesit)", 3.5, ha="center", kalin=True)

    # ================= parça listesi + delik tablosu
    S.tablo(240, 284, [("No", 8), ("Parça no", 19), ("Ad", 66), ("Ad.", 8), ("Malzeme", 36), ("kg/ad", 13)],
            [["1", "SD-DK-01", "Dikme dış boru □60×2 L950 (ortak)", "1", "S350GD+Z275", f(KG["SD-DK-01"])],
             ["2", "SD-AY-01", "Taban plakası 100×80×3 rev B (ortak)", "1", "S350GD+Z275", f(KG["SD-AY-01"])],
             ["3", "SD-BK-02", "Çatal kulak plakası 40×40×4", "4", "S355MC", f(KG["SD-BK-02"])],
             ["4", "SD-PM-02", "Pim yay gövdesi Ø28 + kapak", "1", "E235+Zn (TAHMİN)", f(KG["SD-PM-02"])]],
            baslik=f"Parça listesi — SD-DB-00 toplam {f(KG['SD-DB-00'])} kg (modelden)", h=2.5, sh=5.2)
    S.tablo(282, 250, [("Delik", 13), ("Balon", 11), ("Ø", 22), ("x", 16), ("y", 19), ("z", 19), ("Eksen", 13)],
            [["K1–K2", "1", "14,5 +0,2/0", "0 / 60", "770", "908 ±0,5", "x"],
             ["X1–X2", "3", "10,5 +0,1/0", "2 / 58", "718 ±0,2", "100 ±0,5", "x"],
             ["B1–B2", "3", "10,5 +0,1/0", "82 ±0,2", "742 / 798", "150 ±0,5", "y"],
             ["D1", "2", "8", "30", "770", "0", "z"]],
            baslik="Delik tablosu (montaj koordinatı, mm)", h=2.4, sh=5.0)
    notlar(S, 25, 60, [
        "1. Kaynak MAG, EN ISO 5817 C; köşe dikişleri a1,5 (boru eti 2,0: a ≈ 0,7·t). ISO 2553 basit.",
        "   Kaynak sonrası Zn-zengin boya rötuşu. SD-PM-02 çevre dikişi a1,5, delikle eş eksen Ø0,3.",
        "2. z = 0: taban plakası alt yüzü = alt palet üst tahta yüzü. Dış yüzler x = 0, y = 800 palet yüzlerinde;",
        "   çıkıntı 0 (≤ 8, şartname §14.3-7). L kılıf ve ray/kızak YOK (Kerem KARAR 2026-12-01).",
        "3. Katlanırken B y boyunca A'ya kayar; kapalıda A–B dış yüz arası 105 (= 40 + 40 + 25, EN ISO 13854).",
        "4. Kademe yuvası/yay gövdesi A ile aynı (pim ucu x = 0'da gömme). İç boru SD-DK-02 gruba dahil değil.",
        "5. Belirtilmeyen tol. ISO 2768-mK. Kırık görünüşte z 330…870 çıkarıldı.",
        "6. " + STEP_NOTU], h=2.1)
    S.antet({"no": "SD-DB-00", "ad": "B dikmesi kaynaklı grup", "ek": "V2 ünite 1, köşe (x=0, y=800) · ölçüler montaj koordinatında",
             "malzeme": "bkz. parça listesi", "yuzey": "Z275 + kaynakta Zn rötuş",
             "kutle": f"{f(KG['SD-DB-00'])} kg", "olcek": "1:5 (1:1, 5:1)", "kontrol": KONTROL, "sayfa": f"{sayfa_no}/{toplam}",
             "tarih": TARIH, "tip": "Montaj resmi (kaynaklı)", "durum": "denetim bekliyor", "rev": "A"})
    S.kaydet(pdf, os.path.join(RESIM, "SD-DB-00.png"))


# =====================================================================================================
def sayfa_AY01(pdf, sayfa_no, toplam):
    S = Sayfa(); S.cerceve()
    X, Y, t, r, ph = P.AY1_X, P.AY1_Y, P.AY1_T, 5.0, AY1.PAH
    dd = P.AY1_DRENAJ_D

    def kose_rect(T):
        pts = []
        for cx, cy, a0 in ((X - r, Y - r, 0), (r, Y - r, 90), (r, r, 180), (X - r, r, 270)):
            for a in np.deg2rad(np.linspace(a0, a0 + 90, 8)):
                pts.append(T(cx + r * np.cos(a), cy + r * np.sin(a)))
        S.cizgi(pts, "kalin", kapali=True)
    # Ön görünüş 2:1 (−y'den): u = x, v = z
    T = donustur((60, 205), 1)
    rect(S, T, 0, 0, X, t); S.cizgi([T(0, ph), T(X, ph)], "kalin")
    for xx in (30 - dd / 2, 30 + dd / 2):
        S.cizgi([T(xx, 0), T(xx, t)], "gizli")
    S.eksen(T(30, -4), T(30, t + 4))
    S.olcu(T(X, 0), T(X, t), -8, "3 ±0,2", yon="dusey")
    S.olcu(T(0, t), T(X, t), 8, "100 ±0,3", yon="yatay")
    S.gorunus_adi((T(X / 2, 0)[0], T(0, t)[1] + 16), "Ön görünüş 1:1")
    # Sol görünüş 2:1 (−x'ten, sağda): u = y
    T2 = donustur((300, 205), 1, ayna_x=True)
    pol = [(0, ph), (ph, 0), (Y - ph, 0), (Y, ph), (Y, t), (0, t)]
    S.cizgi([T2(*p) for p in pol], "kalin", kapali=True)
    S.olcu(T2(Y, t), T2(0, t), 8, "80 ±0,3", yon="yatay")
    S.daire(T2(Y, 0), 4, "ince"); S.yazi(T2(Y, 0) + np.array([-3, -10]), "H", 5, kalin=True)
    S.gorunus_adi((T2(Y / 2, 0)[0], T2(0, t)[1] + 16), "Sol görünüş 1:1")
    # Üst görünüş 1:1 (ön görünüşün altında): u = x, v = y
    T3 = donustur((60, 88), 1)
    kose_rect(T3)
    S.cizgi([T3(0 + 0.01, ph), T3(X, ph)], "gizli"); S.cizgi([T3(0, Y - ph), T3(X, Y - ph)], "gizli")
    S.daire(T3(30, 30), dd / 2); S.eksen(T3(20, 30), T3(40, 30)); S.eksen(T3(30, 20), T3(30, 40))
    S.cizgi([T3(0, 60), T3(60, 60), T3(60, 0)], "ince"); S.yazi(T3(2, 62), "boru izi □60 (çevre kaynağı)", 2.4)
    S.olcu(T3(0, 0), T3(30, 0), -8, "30 ±0,2", yon="yatay"); S.olcu(T3(X, 0), T3(X, 30), -8, "30 ±0,2", yon="dusey")
    S.cap(T3(30, 30), dd / 2, "Ø8 drenaj (TAHMİN)", aci=125, uzun=12)
    S.kilavuz(T3(X - r + r * 0.707, Y - r + r * 0.707), T3(X + 12, Y + 12), "4× R5")
    S.gorunus_adi((T3(X / 2, 0)[0], T3(0, -26)[1]), "Üst görünüş 1:1")
    # Detay H 10:1
    T4 = donustur((290, 100), 10)
    pol = [(0, ph), (ph, 0), (6, 0), (6, t), (0, t)]
    S.tara([T4(*p) for p in pol]); S.cizgi([T4(*p) for p in pol], "kalin", kapali=True)
    S.olcu(T4(0, 0), T4(ph, 0), -8, "1,5 ±0,3", yon="yatay"); S.olcu(T4(0, 0), T4(0, ph), 8, "1,5", yon="dusey")
    S.olcu(T4(6, 0), T4(6, t), -8, "3", yon="dusey")
    S.kilavuz(T4(ph / 2, ph / 2), T4(-1.5, -1.8), "45° ±2°", h=3.0)
    S.gorunus_adi((T4(3, 0)[0], T4(0, t)[1] + 12), "Detay H 10:1 (kesit)")
    S.yazi((180, 172), "Rev B (2026-12-01): alt yüzün y'ye dik iki kenarına 1,5×45° pah (Kerem KARAR a1.4);", 2.6)
    S.yazi((180, 167), "köşe R5 ölçüsü eklendi (inceleme R-4). Rev A: pahsız.", 2.6)
    notlar(S, 25, 58, [
        "1. Lazer kesim, çapaksız; köşeler R5; üst kenarlar 0,3 kırık. Pah alt yüzde (palet tahtasına bakan yüz),",
        "   yalnız y = 0 ve y = 80 kenarlarında (B dikmesi y boyunca kayar).",
        "2. Montajda köşesi palet köşesinde, alt yüz z = 0; köşe takozu üstünde (§6A). A ve B'de ortak (B'de y aynası).",
        "3. AK1 pençe arayüzü (SD-AY-00) yok — rezerv: plaka + dış boru z 0–150, −x yüzü hariç (Kerem 2026-12-01).",
        "4. Model: köşe radyüsü keskin modellendi (kütle farkı 0,5 g). Belirtilmeyen tol. ISO 2768-mK.",
        "5. " + STEP_NOTU], h=2.2)
    S.antet({"no": "SD-AY-01", "ad": "Taban plakası", "ek": "100×80×3 · A ve B ortak · rev B pah", "rev": "B",
             "malzeme": "S350GD+Z275 (EN 10346) sac", "yuzey": "Z275 + kesim/kaynakta Zn rötuş",
             "kutle": f"{f(KG['SD-AY-01'])} kg", "olcek": "1:1 (10:1)", "kontrol": KONTROL, "sayfa": f"{sayfa_no}/{toplam}",
             "tarih": TARIH, "tip": "Parça resmi", "durum": "denetim bekliyor"})
    S.kaydet(pdf, os.path.join(RESIM, "SD-AY-01_revB.png"))


if __name__ == "__main__":
    yol = os.path.join(RESIM, "SD-DB-00_teknik_resim.pdf")
    with PdfPages(yol) as pdf:
        sayfa_DB00(pdf, 1, 2)
        sayfa_AY01(pdf, 2, 2)
        dd = pdf.infodict(); dd["Title"] = "SD-DB-00 B dikmesi teknik resim seti rev A"; dd["Author"] = "E. Kaya (SmartDeck)"
    print(yol, {k: round(v, 3) for k, v in KG.items()})

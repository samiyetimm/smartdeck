"""Yatay kol SD-KL-01/02 ve bacak SD-KL-11/12/13 parça resimleri (A3, ISO) — yedek yol (FreeCAD TechDraw yok, STEP YOK).
Görünüşler katı ağdan VEKTÖR (cad/teknik.py). Yerel çerçeve: a = pim ekseni, n = kol düzleminde dik, s = boru ekseni.
Birinci açı (ISO 5456-2): ÖN = −a'dan (sağ +s, yukarı +n); ÜST = +n'den, önün ALTINDA; SOL = −s'den, önün SAĞINDA.
Sayfa 1 SD-KL-01 · 2 SD-KL-02 · 3 SD-KL-11 · 4 SD-KL-12 + SD-KL-13.
Çalıştır: python3 cad/resim_KL.py → cad/cikti/V2/revB/resim/SD-KL_teknik_resim.pdf (+ sayfa PNG'leri)"""
import os, sys
import numpy as np
CAD = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CAD); sys.path.insert(0, os.path.join(CAD, "parcalar"))
import parametreler as P
import ag as AG
import render as RN
from resim import Sayfa, PdfPages
from _ortak import RESIM
import _teleskop as TL
import _kol as K
from resim_DK03 import Gor, ciz_gor, ciz_kesit, notlar, fmt, gorsel_ekle, STEP_NOTU, kaynak_sembol

TARIH = "2026-12-07" if P.KL01_REV == "C" else "2026-12-06"
KONTROL = os.environ.get("SD_KONTROL_KL", "K. Yıldız (rev A); rev B bekliyor")
DURUM = os.environ.get("SD_DURUM_KL", "rev B denetim bekliyor (rev A şartlı)")
REF = "V2 · şartname v1.7 · a2.0"
REV_A = ("A", "2026-12-05", "İlk yayın (parça resmi)", "E. Kaya")

VF = ((0, 0, 1), (0, 1, 0), (-1, 0, 0))     # ön: −a'dan, sağ = +s, yukarı = +n
VT = ((0, 0, 1), (1, 0, 0), (0, 1, 0))      # üst: +n'den (önün altında), yukarı = +a
VL = ((-1, 0, 0), (0, 1, 0), (0, 0, -1))    # sol: −s'den (önün sağında)
VR = ((1, 0, 0), (0, 1, 0), (0, 0, 1))      # sağ: +s'den (önün solunda)


def kg_(p, *on):
    return sum(AG.hacim(v) for k, v in p.items() if (not on or any(k.startswith(e) for e in on))) * P.RHO


def antet(S, d, n, top, rev=(REV_A,)):
    S.tablo(230, 64 + 4.4 * (len(rev) + 2) + 0.5, [("Rev", 12), ("Tarih", 24), ("Değişiklik", 116), ("Yapan", 28)],
            [list(r) for r in rev], h=2.2, sh=4.4, baslik="Revizyonlar")
    a = {"rev": rev[-1][0], "tarih": TARIH, "kontrol": KONTROL, "onay": "— (Sami)", "durum": DURUM, "ref": REF,
         "sayfa": f"{n}/{top}", "cizen": "E. Kaya"}
    a.update(d); S.antet(a)


def iso(p, ad, elev=24, azim=-60, R=np.array([[0, 0, 1.0], [1.0, 0, 0], [0, 1.0, 0]])):
    """küçük gölgeli bilgi görünüşü (s yatay)."""
    ag_ = []
    for v in p.values():
        a = AG.Ag(v.V @ R.T, v.T, v.ad, v.renk); a.yuz_renk = v.yuz_renk; ag_.append(a)
    yol = os.path.join(RESIM, f"_iso_{ad}.png")
    RN.sahne(ag_, yol, elev=elev, azim=azim, boyut=(7, 3.2), dpi=170, kenar_aci=30)
    return yol


def kirik(S, G, s, n0, n1):
    z = [G(0, n0, s), G(0, (n0 + n1) / 2 - 3, s) + [1.5, 0], G(0, (n0 + n1) / 2 + 3, s) + [-1.5, 0], G(0, n1, s)]
    S.cizgi(z, "ince")


# =====================================================================================================
REV_C = P.KL01_REV == "C"
MALZ_I8 = "S350GD+Z275 (EN 10346)"     # İ-8 (şartname §13.7-2/3)
YUZ_I8 = "Sendzimir + Zn-boya rötuşu"


def sayfa_kl01(pdf, n, top):
    S = Sayfa(); S.cerceve()
    p = K.kl01(); ag_ = list(p.values())
    Lo = P.KL_L[0]; so = Lo - P.KL_KILIT_E; sd = K.KL_SD(); nc = P.KL_DUGUM_N; R = P.KL_DUGUM_R
    s5 = 0.2
    GF = Gor(VF, (44, 256), s5); GT = Gor(VT, (44, 222), s5); GL = Gor(VL, (200, 256), s5)
    ciz_gor(S, ag_, GF, VF, px=10.0); ciz_gor(S, ag_, GT, VT, px=10.0); ciz_gor(S, ag_, GL, VL, px=8.0)
    S.gorunus_adi((GF(0, 0, 300)[0], 279), "Ön (−a'dan)  1:5", 3.4)
    S.gorunus_adi((GT(0, 0, 300)[0], 232), "Üst (+n'den)  1:5", 3.4)
    S.gorunus_adi((GL(0, 0, 0)[0], 279), "Sol  1:5", 3.4)
    S.olcu(GF(0, 20, 0), GF(0, 20, Lo), 4, f"{Lo:.0f} ±1", "yatay", h=3.0)
    S.olcu(GF(0, 20, -20), GF(0, 20, Lo), 11, "610", "yatay", h=3.0)
    S.olcu(GF(0, -60, 0), GF(0, -60, sd), -4, f"{sd:.0f} ±0,5", "yatay", h=3.0)
    S.eksen(GF(0, 0, -24), GF(0, 0, Lo + 4)); S.eksen(GF(0, nc, sd - 6), GF(0, nc, sd + 6))
    S.olcu(GT(-20, 20, 0), GT(-20, 20, so), -5, f"{so:.0f} ±0,3", "yatay", h=3.0)
    S.kesit_izi(GT(-28, 0, so), GT(28, 0, so), "B", np.array([1.0, 0]))
    S.kesit_izi(GF(0, -68, sd), GF(0, 26, sd), "C", np.array([1.0, 0]))
    S.kesit_izi(GT(0, 0, -34), GT(0, 0, -22), "A", np.array([0, 1.0])) if False else None
    S.kesit_izi(GL(0, 26, 0), GL(0, -66, 0), "A", np.array([-1.0, 0]))
    # Kesit A–A 1:1 (a = 0), pim A ucu
    uc = {k: v for k, v in p.items() if "uç" in k or "burç" in k}
    kisa = TL.boru(P.KL_B0, P.KL_T, 20.0, 80.0, ad="SD-KL-01", renk=K.KL_RENK)
    GA = Gor(VF, (48, 180), 1.0)
    ciz_kesit(S, list(uc.values()) + [kisa], GA, VF, (0, 0, 0), (-1, 0, 0), px=8.0)
    S.gorunus_adi((GA(0, 0, 30)[0], 205), "Kesit A–A  1:1 (pim A ucu)", 3.2)
    kirik(S, GA, 80.0, -20, 20)
    S.cap(GA(0, 0, 0), 20, "R20", aci=135, uzun=5, h=3.0)
    S.olcu(GA(0, -20, 0), GA(0, -20, 20), -5, "20", "yatay", h=3.0)
    S.olcu(GA(0, -20, 72), GA(0, 20, 72), -6, "□40×1,5", "dusey", h=3.0)
    S.kilavuz(GA(0, 3, 3), GA(0, 0, 0) + [26, -32], "burç (kalem 2)", h=2.8)
    S.eksen(GA(0, 0, -24), GA(0, 0, 24)); S.eksen(GA(0, -24, 0), GA(0, 24, 0))
    # Kesit B–B 1:1 (s = 550, −s'den), kilit delikleri
    GB = Gor(VL, (165, 180), 1.0)
    gB = TL.boru(P.KL_B0, P.KL_T, so - 25, so + 25, delik_x=[so], ad="SD-KL-01", renk=K.KL_RENK)
    ciz_kesit(S, [gB], GB, VL, (0, 0, so), (0, 0, -1), px=8.0)
    S.gorunus_adi((GB(0, 0, so)[0], 205), "Kesit B–B  1:1", 3.2)
    S.olcu(GB(-20, -20, so), GB(20, -20, so), -4, "40 ±0,25 (t1,5)", "yatay", h=2.8)
    S.olcu(GB(-20, -20, so), GB(-20, 20, so), -5, "40 ±0,25", "dusey", h=2.8)
    S.kilavuz(GB(-20, 4, so), GB(-20, 4, so) + [12, -24], "2× Ø10,5 +0,2/0 (±a)", h=2.6)
    S.kilavuz(GB(18, -20, so), GB(18, -20, so) + [10, -12], "t1,5; R_dış 3 (2t)", h=2.6)
    # Kesit C–C 1:1 (s = 508): düğüm plakaları
    GC = Gor(VL, (262, 165), 1.0)
    gC = [TL.boru(P.KL_B0, P.KL_T, sd - 30, sd + 30, ad="SD-KL-01", renk=K.KL_RENK)] + \
        [v for k, v in p.items() if "düğüm" in k or "manşon" in k]
    ciz_kesit(S, gC, GC, VL, (0, 0, sd), (0, 0, -1), px=8.0)
    S.gorunus_adi((GC(0, 0, sd)[0], 189) if not REV_C else (305, 104), "Kesit C–C  1:1", 3.2)   # İ-10: rev C başlık sağda
    if REV_C:
        bm, tm = P.KL_MANSON_B, P.KL_MANSON_T
        S.olcu(GC(-bm / 2, 20, sd), GC(bm / 2, 20, sd), 7, fmt(bm, 1) + " ±0,3 (iç 40,5 +0,3/0)", "yatay", h=2.6)
        S.olcu(GC(-bm / 2, 20, sd), GC(-bm / 2, -bm / 2, sd), -7, fmt(20 + bm / 2, 2), "dusey", h=2.6)
        S.kilavuz(GC(bm / 2 - 1, 0, sd), GC(bm / 2, 0, sd) + [10, 6], "manşon U t2,5 (kalem 4)", h=2.6)
    h = P.KL_DUGUM_ACIKLIK / 2; t = P.KL_DUGUM_T
    S.olcu(GC(-h, nc - 20, sd), GC(h, nc - 20, sd), -4, fmt(P.KL_DUGUM_ACIKLIK, 0) + " +0,5/0", "yatay", h=2.8)
    S.olcu(GC(-h - t, nc - 20, sd), GC(h + t, nc - 20, sd), -10, fmt(2 * (h + t), 0), "yatay", h=2.8)
    S.olcu(GC(h + t, 0, sd), GC(h + t, nc, sd), 8 if not REV_C else 16, f"{-nc:.0f} ±0,3", "dusey", h=2.8)
    S.eksen(GC(-h - t - 4, nc, sd), GC(h + t + 4, nc, sd)); S.eksen(GC(0, 24, sd), GC(0, nc - 24, sd))
    if REV_C:
        kaynak_sembol(S, GC(-h - t, -P.KL_MANSON_B / 2 - 1, sd), GC(-h - t, -23, sd) + [-26, -14], "a1,4", "2 yüz (plaka–manşon)")
    else:
        kaynak_sembol(S, GC(-h - t, -21, sd), GC(-h - t, -21, sd) + [12, -10], "a1", "2 yüz (t1,5)")
    # Detay D 1:1: düğüm plakası profili (ön)
    GD = Gor(VF, (168 - sd, 128 if not REV_C else 116), 1.0)   # İ-10: rev C 12 mm aşağı
    gD = [v for k, v in p.items() if "düğüm plakası #1" in k or "manşon" in k] + [TL.boru(P.KL_B0, P.KL_T, sd - 34, sd + 34, ad="SD-KL-01",
                                                                         renk=K.KL_RENK)]
    ciz_gor(S, gD, GD, VF, px=8.0)
    S.gorunus_adi((GD(0, 0, sd)[0] + 2, 151) if not REV_C else (96, 128), "Detay D 1:1 (SD-KL-01-3/-4)" if REV_C else "Detay D 1:1 (SD-KL-01-3)", 3.2)
    kirik(S, GD, sd - 34, -20, 20); kirik(S, GD, sd + 34, -20, 20)
    S.olcu(GD(0, nc, sd - R), GD(0, nc, sd + R), -(R + 5), "40", "yatay", h=2.8)
    S.cap(GD(0, nc, sd), R, "R20", aci=-35, uzun=5, h=2.8)
    S.cap(GD(0, nc, sd), P.XC_DELIK_D / 2, "Ø10,5 +0,2/0", aci=150, uzun=22, h=2.6)
    ntop = -P.KL_MANSON_B / 2 if REV_C else -20.0
    S.olcu(GD(0, ntop, sd - R), GD(0, nc - R, sd - R), 6, fmt(ntop - nc + R, 2), "dusey", h=2.8)
    if REV_C:
        L_ = P.KL_MANSON_L
        S.olcu(GD(0, 20, sd - L_ / 2), GD(0, 20, sd + L_ / 2), 5, fmt(L_, 0) + " ±0,5 (manşon)", "yatay", h=2.6)
        kaynak_sembol(S, GD(0, 20, sd + L_ / 2), GD(0, 20, sd + L_ / 2) + [6, 10], "a1", "not 5")
    S.eksen(GD(0, nc, sd - R - 4), GD(0, nc, sd + R + 4)); S.eksen(GD(0, nc - R - 4, sd), GD(0, 4, sd))
    S.yazi(GD(0, nc - R - 13, sd - 36), "2 adet ayna, t4; e1 = e2 = 20 (≥ 1,9 d0)", 2.4)
    # delik tablosu
    S.tablo(300, 186, [("Delik", 12), ("Ø", 22), ("s (pim A'dan)", 26), ("n", 14), ("Yüz", 16), ("Ad.", 8)],
            [["D1", "10,5 +0,2/0", "0 (burç)", "0", "eksen a", "1"],
             ["D2", "10,5 +0,2/0", f"{so:.0f} ±0,3", "0", "±a", "2"],
             ["D3", "10,5 +0,2/0", f"{sd:.0f} ±0,5", f"{nc:.0f} ±0,3", "plaka", "2"]], h=2.2, sh=4.5,
            baslik="Delik tablosu (eş eksen Ø0,2 her çift)")
    m = lambda *e: fmt(kg_(p, *e))
    if REV_C:
        return _kl01_revC_son(S, p, pdf, n, top, so, sd, nc, m)
    S.tablo(232, 285, [("No", 8), ("Kalem", 70), ("Ad.", 8), ("Malzeme", 62), ("kg (satır)", 18)],
            [["1", "Boru □40×1,5 L610, uç R20 lazer kesim", "1", "EN 10305-5 E355 (TAHMİN)",
              fmt(kg_(p, "SD-KL-01 boru", "SD-KL-01 uç"))],
             ["2", "SD-BK-01-1 burç Ø16×2,75 L40", "1", "E355 EN 10305-1", m("SD-BK-01-1")],
             ["3", "SD-KL-01-3 düğüm plakası t4 40×40, uç R20", "2", "S355MC EN 10149-2", m("SD-KL-01-3")],
             ["", "SD-KL-01 kaynaklı (toplam)", "", "", fmt(kg_(p))]], h=2.3, sh=5.0, baslik="Kalem listesi")
    notlar(S, 232, 249, [
        "1. Kesit a1.9-1: □40/35×1,5 (kol, n2); pimler x 92 / 1108 → pim–pim 1016 (a1.9-6).",
        "2. Pim A ucu: x-duvarları R20 (pim merkezli), n-duvarları s 0'da biter; burç eksende",
        "   (kaçıklık 0), çatal SD-DK-03-9 iç 44 → burç 40 + 2 × 2 boşluk.",
        "3. Kilit deliği D2 açık uçtan 40 (e1 = 40 ≥ 3,8 d0): açıkta SD-KL-02 açık deliği,",
        "   katlıda katlı deliği ile çakışır; pim SD-PM-10 Ø10 L46, eksen a, baş +a (Ø10 kalır, K-28).",
        "4. Düğüm D3: bacak dilleri (t8, ±5 kaçık) iki plaka arasında (iç 19 +0,5/0, rev B,",
        "   Ayşe A3: 0,5/taraf); pim SD-PM-10 L" + fmt(P.KL_DUGUM_PIM_L, 0) + ".",
        "   Düğüm pimi z H − 57 ↔ kol ekseni z H − 17 → n −40 (P.KL_DUGUM_N).",
        "5. Kaynak ISO 2553: burç–boru a1, plaka–boru a1 (2 yüz); sınır ince parça t1,5 →",
        "   a ≤ 0,7·1,5 ≈ 1,0 (rev B, Ayşe A1; Deniz kaynak hesabı bekliyor). Burç sonra rayba.",
        "6. Teleskop: dış iç 37 ↔ iç 35 → çap boşluğu 2,0 nom., min 0,87 (±0,25, t ±%10,",
        "   Z275); doğrusallık ≤ 0,3/1000 (K-1 ile aynı). Bindirme açık 150, katlı 521.",
        "7. Genel tolerans ISO 2768-mK; kenarlar ISO 13715 −0,3 (çapaksız).",
        "8. Yüzey: Sendzimir galvaniz boru; kaynak bölgesi Zn-zengin boya rötuşu (Ç-7 TAHMİN).",
        "9. SF kol eğilme 2,78 (LC-K1b), uç kuvveti 3,81 kN — Deniz 2026-12-05, revC_R15; plaka ezilme TAHMİN.",
        "10. " + STEP_NOTU[:62], "    " + STEP_NOTU[62:],
    ], h=2.1, baslik="Notlar", ara=3.3)
    gorsel_ekle(S, iso(p, "SD-KL-01", elev=30, azim=-35), 24, 16, 100, 120)
    S.yazi((26, 72), "Bilgi görünüşü (gölgeli, ölçeksiz)", 2.4)
    antet(S, {"no": "SD-KL-01", "ad": "Yatay kol dış kademe", "ek": "□40×1,5 L610, R20 uç + burç, kilit deliği, düğüm plakaları",
              "malzeme": "E355 (EN 10305-5) + S355MC", "yuzey": "Sendzimir galv. + Zn rötuş",
              "kutle": fmt(kg_(p)) + " kg", "olcek": "1:5 / 1:1", "tip": "Parça resmi (kaynaklı)"}, n, top, rev=(REV_A, ("B", TARIH, "Rev B: K-28 yok (Ø10 kalır); a1 kaynak, çatal 19, İ-1/2/5, B3", "E. Kaya")))
    S.kaydet(pdf, os.path.join(RESIM, "SD-KL-01.png"))
    return kg_(p)


def _kl01_revC_son(S, p, pdf, n, top, so, sd, nc, m):
    """Rev C (K-38 manşon, İ-8 malzeme, İ-9 düğüm, İ-10 yerleşim): kalem listesi, notlar, bilgi görünüşü, antet."""
    S.tablo(232, 287, [("No", 8), ("Kalem", 70), ("Ad.", 8), ("Malzeme", 62), ("kg (satır)", 18)],
            [["1", "Boru □40×1,5 L610, uç R20 lazer kesim", "1", "S350GD+Z275, tol. EN 10305-5",
              fmt(kg_(p, "SD-KL-01 boru", "SD-KL-01 uç"))],
             ["2", "SD-BK-01-1 burç Ø16×2,75 L40", "1", "E355 EN 10305-1", m("SD-BK-01-1")],
             ["3", "SD-KL-01-3 düğüm plakası t4, uç R20", "2", "S355MC EN 10149-2", m("SD-KL-01-3")],
             ["4", "SD-KL-01-4 manşon U t2,5 45,5×42,75 L60", "1", "S355MC EN 10149-2", m("SD-KL-01-4")],
             ["", "SD-KL-01 kaynaklı (toplam)", "", "", fmt(kg_(p))]], h=2.3, sh=4.6, baslik="Kalem listesi")
    notlar(S, 232, 252, NOTLAR_C(), h=2.1, baslik="Notlar", ara=3.3)
    gorsel_ekle(S, iso(p, "SD-KL-01C", elev=30, azim=-35), 24, 16, 100, 120)
    S.yazi((26, 72), "Bilgi görünüşü (gölgeli, ölçeksiz)", 2.4)
    antet(S, {"no": "SD-KL-01", "ad": "Yatay kol dış kademe", "ek": "□40×1,5 L610, R20 uç + burç, kilit deliği, manşonlu düğüm",
              "malzeme": MALZ_I8, "yuzey": YUZ_I8, "kontrol": "", "durum": "rev C — denetim bekliyor",
              "kutle": fmt(kg_(p)) + " kg", "olcek": "1:5 / 1:1", "tip": "Parça resmi (kaynaklı)"}, n, top,
          rev=(REV_A, ("B", "2026-12-06", "K-28 yok (Ø10 kalır); a1 kaynak, çatal 19, İ-1/2/5, B3", "E. Kaya"),
               ("C", TARIH, "K-38 manşon U t2,5 L60 (kalem 4); İ-8 malzeme; İ-9; İ-10", "E. Kaya")))
    S.kaydet(pdf, os.path.join(RESIM, "SD-KL-01_revC.png"))
    return kg_(p)


def NOTLAR_C():
    return [
        "1. Kesit □40/35×1,5 (a1.9-1), S350GD+Z275 EN 10346, boyut tol. EN 10305-5; pim–pim 1016.",
        "2. Pim A ucu R20, burç eksende; çatal SD-DK-03-9 iç 44 (burç 40 + 2 × 2).",
        "3. Kilit deliği D2 açık uçtan 40 (e1 ≥ 3,8 d0); pim SD-PM-10 Ø10 L46, baş +a.",
        "4. REV C (K-38, İ-9): düğüm yükü manşonla (kalem 4) iki yan duvara ve 60 mm boya yayılır.",
        "   Manşon t2,5 sac U büküm (alt + 2 yan), iç 40,5 +0,3/0 (0,25/taraf); ÜST AÇIK: kol üstü üst palet",
        "   oturma düzlemi (z H + 3). Plakalar manşon ALT yüzüne a1,4 (2 yüz); kola doğrudan kaynak YOK.",
        "5. Manşon–kol a1 (≤ 0,7·1,5): uçlarda 3 kenar + yan üst kenarları 2 × L60. " + DENIZ_KL01,
        "6. Düğüm D3: bacak dilleri (t8, ±5 kaçık) iç 19 +0,5/0; pim SD-PM-10 L" + fmt(P.KL_DUGUM_PIM_L, 0) + ";",
        "   pim n −40 (kol ekseninin altında, değişmedi); plaka üstü n −22,75.",
        "7. Teleskop: dış iç 37 ↔ iç 35, çap boşluğu nom 2,0 / min 0,87; bindirme açık 150.",
        "8. Genel tolerans ISO 2768-mK; kenarlar ISO 13715 −0,3. Kritik: D1–D3 Ø10,5 +0,2/0,",
        "   D3 konumu s ±0,5 / n ±0,3; manşon iç 40,5 +0,3/0; çatal 19 +0,5/0.",
        "9. " + STEP_NOTU.split("; ")[0] + ";", "   " + STEP_NOTU.split("; ")[1]]


DENIZ_KL01 = os.environ.get("SD_DENIZ_KL01", "Deniz hesabı: bekliyor.")


def main_kl01C():
    assert REV_C, "SD_KL01_REV=C ile çalıştır"
    yol = os.path.join(RESIM, "SD-KL-01_revC_teknik_resim.pdf")
    with PdfPages(yol) as pdf:
        a = sayfa_kl01(pdf, 1, 1)
    print(yol, round(a, 3))


# =====================================================================================================
def sayfa_kl02(pdf, n, top):
    S = Sayfa(); S.cerceve()
    p = K.kl02(); ag_ = list(p.values())
    Li = P.KL_L[1]; so = P.KL_L[0] - P.KL_KILIT_E
    s_ac, s_kt = -(P.KL_PIM_ARA - so), -(P.KL_KATLI - so)
    s5 = 0.2; x0 = 44 + Li * s5
    GF = Gor(VF, (x0, 262), s5); GT = Gor(VT, (x0, 228), s5); GR = Gor(VR, (210, 262), s5)
    ciz_gor(S, ag_, GF, VF, px=10.0); ciz_gor(S, ag_, GT, VT, px=10.0); ciz_gor(S, ag_, GR, VR, px=8.0)
    S.gorunus_adi((GF(0, 0, -300)[0], 280), "Ön (−a'dan)  1:5", 3.4)
    S.gorunus_adi((GT(0, 0, -300)[0], 236), "Üst (+n'den)  1:5", 3.4)
    S.gorunus_adi((GR(0, 0, 0)[0], 280), "Sağdan  1:5", 3.4)
    S.olcu(GF(0, -20, -Li), GF(0, -20, 0), -10, f"{Li:.0f} ±1 (pime)", "yatay")
    S.olcu(GF(0, 20, -Li), GF(0, 20, -20), 4, f"{Li - 20:.0f}", "yatay")
    S.olcu(GT(-20, 20, s_ac), GT(-20, 20, 0), -7, f"{-s_ac:.0f} ±0,3", "yatay")
    S.olcu(GT(-20, 20, s_kt), GT(-20, 20, 0), -14, f"{-s_kt:.0f} ±0,3", "yatay")
    S.eksen(GF(0, 0, -Li - 4), GF(0, 0, 24))
    S.kesit_izi(GF(0, -40, s_ac), GF(0, 40, s_ac), "B", np.array([1.0, 0]))
    S.kesit_izi(GR(0, 30, 0), GR(0, -30, 0), "A", np.array([1.0, 0]))
    # Kesit A–A 1:1 (a = 0): pim B ucu, uç kovanı
    uc = {k: v for k, v in p.items() if "uç" in k or "burç" in k}
    kisa = TL.boru(P.KL_B0 - P.KL_ADIM, P.KL_T, -110.0, -20.0, ad="SD-KL-02", renk=K.KL2_RENK)
    GA = Gor(VF, (150, 172), 1.0)
    ciz_kesit(S, list(uc.values()) + [kisa], GA, VF, (0, 0, 0), (-1, 0, 0), px=8.0)
    S.gorunus_adi((GA(0, 0, -45)[0], 198), "Kesit A–A  1:1 (a = 0, pim B ucu)", 3.2)
    kirik(S, GA, -110.0, -18, 18)
    S.cap(GA(0, 0, 0), 20, "R20", aci=45, uzun=6)
    S.olcu(GA(0, -20, -50), GA(0, -20, -20), -7, "30", "yatay")
    S.olcu(GA(0, -20, -20), GA(0, -20, 0), -7, "20", "yatay")
    S.olcu(GA(0, -17.5, -90), GA(0, 17.5, -90), 8, "□35×1,5", "dusey")
    S.olcu(GA(0, -20, -35), GA(0, 20, -35), -16, "□40×2,5", "dusey")
    S.kilavuz(GA(0, 3, 3), GA(0, 0, 0) + [-30, -32], "burç (kalem 3)", h=2.8)
    kaynak_sembol(S, GA(0, -20, -50), GA(0, -20, -50) + [-40, -16], "a1", "kovan–boru çevre (t1,5)")
    S.eksen(GA(0, 0, -24), GA(0, 0, 24)); S.eksen(GA(0, -24, 0), GA(0, 24, 0))
    # Kesit B–B 1:1 (s = −466)
    GB = Gor(VL, (210, 172), 1.0)
    gB = TL.boru(P.KL_B0 - P.KL_ADIM, P.KL_T, s_ac - 25, s_ac + 25, delik_x=[s_ac], ad="SD-KL-02", renk=K.KL2_RENK)
    ciz_kesit(S, [gB], GB, VL, (0, 0, s_ac), (0, 0, -1), px=8.0)
    S.gorunus_adi((GB(0, 0, 0)[0], 198), "Kesit B–B  1:1", 3.2)
    S.olcu(GB(-17.5, -17.5, s_ac), GB(17.5, -17.5, s_ac), -5, "35 ±0,25", "yatay", h=2.8)
    S.olcu(GB(-17.5, -17.5, s_ac), GB(-17.5, 17.5, s_ac), -5, "35 ±0,25", "dusey", h=2.8)
    S.kilavuz(GB(-17.5, 3, s_ac), GB(-17.5, 3, s_ac) + [8, -26], "2× Ø10,5 +0,2/0 (±a)", h=2.6)
    S.kilavuz(GB(15.5, -17.5, s_ac), GB(15.5, -17.5, s_ac) + [10, -12], "t1,5; R_dış 3 (2t)", h=2.6)
    S.kesit_izi(GF(0, -26, -60), GF(0, 26, -60), "A", np.array([0, 1.0])) if False else None
    # delik tablosu
    S.tablo(25, 114, [("Delik", 12), ("Ø", 24), ("s (pim B'den)", 30), ("Yüz", 14), ("Kullanım", 60)],
            [["D1", "10,5 +0,2/0", "0", "eksen a", "burç; pim B (karşı ünite B başlığı)"],
             ["D2", "10,5 +0,2/0", f"{-s_ac:.0f} ±0,3", "±a", "AÇIK: pim–pim 1016 (bindirme 150)"],
             ["D3", "10,5 +0,2/0", f"{-s_kt:.0f} ±0,3", "±a", "KATLI: pim–pim 645 (RAL 7004 etiket)"]],
            h=2.2, sh=4.5, baslik="Delik tablosu (eş eksen Ø0,2 her çift)")
    S.tablo(25, 88, [("Durum", 22), ("Pim–pim", 20), ("Bindirme", 20), ("Kovan ↔ dış boru ucu", 40)],
            [["açık", "1016", fmt(P.KL_L[0] - (P.KL_PIM_ARA - Li), 0), "—"],
             ["katlı", fmt(P.KL_KATLI, 0), fmt(P.KL_L[0] - (P.KL_KATLI - Li), 0),
              fmt(P.KL_KATLI - 50.0 - P.KL_L[0], 0) + " (≥ 5)"]], h=2.2, sh=4.5, baslik="Kol ölçü zinciri (SD-KL-01 ile)")
    m = lambda *e: fmt(kg_(p, *e))
    S.tablo(232, 285, [("No", 8), ("Kalem", 70), ("Ad.", 8), ("Malzeme", 62), ("kg (satır)", 18)],
            [["1", "Boru □35×1,5 L556", "1", "EN 10305-5 E355 (TAHMİN)", m("SD-KL-02 boru")],
             ["2", "SD-KL-02-2 kovan □40×2,5 L70, uç R20 lazer", "1", "EN 10305-5 E355",
              m("SD-KL-02-2", "SD-KL-02 uç")],
             ["3", "SD-BK-01-1 burç Ø16×2,75 L40", "1", "E355 EN 10305-1", m("SD-BK-01-1")],
             ["", "SD-KL-02 kaynaklı (toplam)", "", "", fmt(kg_(p))]], h=2.3, sh=5.0, baslik="Kalem listesi")
    notlar(S, 232, 249, [
        "1. Kesit a1.9-1 □35×1,5 (dış kademe □40×1,5 içinde 1,0/taraf).",
        "2. Pim B ucu: SD-KL-02-2 kovan □40×2,5 iç boruya 30 mm geçer, çevre a1 (t1,5, Ayşe A1);",
        "   uç R20 lazer kesim, burç eksende; karşı ünitenin B başlığı kol kulağına (iç 44).",
        "3. 2026-12-05 düzeltme (Emre): katlı pim–pim 620 → 645; 620'de kovan (s 570–600)",
        "   SD-KL-01 ucuyla (s 590) 20 mm girişim → katlı deliği D3 pim B'den 95.",
        "4. Kilit pimi SD-PM-10 Ø10 h11 / Ø10,5 +0,2/0 → boşluk 0,5…0,79.",
        "5. Kovan–iç boru geçmesi: □35 ±0,25 ↔ kovan iç 35,5 +0,3/0 (kalibre, rev B, Ayşe B2:",
        "   35,0'da 0,25 girişim olası); boşluk kaynakla kapanır. Teleskop: SD-KL-01 not 6.",
        "6. Genel tolerans ISO 2768-mK; kenarlar ISO 13715 −0,3.",
        "7. Yüzey: Sendzimir galvaniz; kaynak bölgesi Zn-zengin boya rötuşu (TAHMİN).",
        "8. " + STEP_NOTU[:62], "   " + STEP_NOTU[62:],
    ], h=2.1, baslik="Notlar", ara=3.3)
    gorsel_ekle(S, iso(p, "SD-KL-02"), 140, 14, 85, 60)
    S.yazi((142, 56), "Bilgi görünüşü (gölgeli, ölçeksiz)", 2.4)
    antet(S, {"no": "SD-KL-02", "ad": "Yatay kol iç kademe", "ek": "□35×1,5 L556 + uç kovanı □40×2,5, R20 uç + burç",
              "malzeme": "E355 (EN 10305-5)", "yuzey": "Sendzimir galv. + Zn rötuş",
              "kutle": fmt(kg_(p)) + " kg", "olcek": "1:5 / 1:1", "tip": "Parça resmi (kaynaklı)"}, n, top, rev=(REV_A, ("B", TARIH, "Rev B: kovan iç 35,5, a1 kaynak, İ-1/2/5", "E. Kaya")))
    S.kaydet(pdf, os.path.join(RESIM, "SD-KL-02.png"))
    return kg_(p)


# =====================================================================================================
def sayfa_kl11(pdf, n, top):
    S = Sayfa(); S.cerceve()
    p = K.kl11(); ag_ = list(p.values())
    (b, t), L1 = TL.x_kademeler()[0], P.BC_L[0]
    R1 = b / 2 - P.BK1_KACIK; kc = P.BK1_KACIK
    d = K.bacak_delikler(); kt = d["katlı"]; s_kt2 = kt["b2"] + P.BC_L[1] - P.XC_E_SABIT
    s5 = 0.2
    GF = Gor(VF, (48 + R1 * s5, 260), s5); GT = Gor(VT, (48 + R1 * s5, 226), s5); GL = Gor(VL, (210, 260), s5)
    ciz_gor(S, ag_, GF, VF, px=10.0); ciz_gor(S, ag_, GT, VT, px=10.0); ciz_gor(S, ag_, GL, VL, px=6.0)
    S.gorunus_adi((GF(0, 0, 320)[0], 278), "Ön (−a'dan)  1:5", 3.4)
    S.gorunus_adi((GT(0, 0, 320)[0], 236), "Üst (+n'den)  1:5", 3.4)
    S.gorunus_adi((GL(0, 0, 0)[0], 278), "Sol  1:5", 3.4)
    S.olcu(GF(0, -25, -R1), GF(0, -25, L1 - R1), -8, f"{L1:.0f} ±1", "yatay")
    S.olcu(GF(0, 25, -R1), GF(0, 25, 0), 5, f"{R1:.0f}", "yatay")
    S.eksen(GF(0, 0, -R1 - 4), GF(0, 0, L1 - R1 + 4))
    S.olcu(GT(-25, 25, -R1), GT(-25, 25, d["H1000"]["k1_delik"] - R1), -5, "k1 (tablo, H1000)", "yatay", h=3.0)
    # Kesit A–A 1:1 alt uç
    uc = {k: v for k, v in p.items() if "alt uç" in k or "burç" in k}
    kisa = TL.boru(b, t, R1, 85.0, ad="SD-KL-11", renk=K.BC_RENK)
    GA = Gor(VF, (75, 158), 1.0)
    ciz_kesit(S, list(uc.values()) + [kisa], GA, VF, (0, 0, 0), (-1, 0, 0), px=8.0)
    S.gorunus_adi((GA(0, 0, 30)[0], 198), "Kesit A–A  1:1 (a = 0, alt uç)", 3.2)
    kirik(S, GA, 85.0, -25, 25)
    S.olcu(GA(0, 25, -R1), GA(0, 25, 0), 6, f"{R1:.0f}", "yatay")
    S.olcu(GA(0, -25, 60), GA(0, 25, 60), -14, "□50×2,5", "dusey")
    S.olcu(GA(0, -kc, -R1), GA(0, 0, -R1), 10, f"{kc:.0f} (kaçıklık)", "dusey")
    S.cap(GA(0, -kc, 0), R1, f"R{R1:.0f}", aci=225, uzun=8)
    S.kilavuz(GA(0, -kc + 5, 5), GA(0, -kc, 0) + [34, -22], "burç (kalem 3)", h=2.8)
    S.kilavuz(GA(0, 10, -R1 + 1), GA(0, 10, -R1) + [6, -44], "uç plakası t2,5 (kalem 2)", h=2.6)
    kaynak_sembol(S, GA(0, -kc, 8), GA(0, -kc, 8) + [40, -32], "a1,7", "burç, 2 yüz")
    # Kesit B–B 1:1 (s = k1 H1000)
    sB = d["H1000"]["k1_delik"] - R1
    GB = Gor(VL, (200, 158), 1.0)
    gv = TL.boru(b, t, sB - 30, sB + 30, delik_n=[sB], ad="SD-KL-11", renk=K.BC_RENK)
    ciz_kesit(S, [gv], GB, VL, (0, 0, sB), (0, 0, -1), px=8.0)
    S.gorunus_adi((GB(0, 0, 0)[0], 198), "Kesit B–B  1:1", 3.2)
    S.olcu(GB(-25, 25, sB), GB(25, 25, sB), 4, "50 ±0,25", "yatay", h=2.8)
    S.olcu(GB(25, -25, sB), GB(25, 25, sB), 6, "50 ±0,25", "dusey", h=2.8)
    S.kilavuz(GB(0, -25, sB), GB(0, -25, sB) + [22, -14], "2× Ø" + fmt(P.XC_KADEME_D, 1) + " +0,2/0 (±n)\neş eksen Ø0,2", h=2.6)
    S.kilavuz(GB(20, -25, sB), GB(20, -25, sB) + [-6, -12], "t2,5; R_dış 5", h=2.6)
    S.kesit_izi(GF(0, -36, sB), GF(0, 36, sB), "B", np.array([1.0, 0]))
    # delik tablosu
    rows = [[k, v["ral"], fmt(v["k1_delik"], 1) + " ±0,3", fmt(v["L"], 1), fmt(v["bindirme12"], 0)] for k, v in d.items()]
    rows.append(["katlı-2", "7004", fmt(s_kt2 + R1, 1) + " ±0,3", fmt(P.BC_KATLI, 1), "(pim 2, 3 boru)"])
    S.tablo(25, 106, [("Kademe", 18), ("RAL bant", 18), ("Delik, alt uçtan", 32), ("L_B pim–pim", 26),
                      ("Bindirme 1–2", 28)], rows, h=2.2, sh=4.4,
            baslik="Delik tablosu (±n, Ø" + fmt(P.XC_KADEME_D, 1) + " +0,2/0, birikimsiz; 20 mm RAL bant)")
    S.tablo(232, 285, [("No", 8), ("Kalem", 70), ("Ad.", 8), ("Malzeme", 62), ("kg (satır)", 18)],
            [["1", "Boru □50×2,5 L660, alt uç lazer (R17)", "1", "EN 10305-5 S355 (TAHMİN)",
              fmt(kg_(p, "SD-KL-11 boru", "SD-KL-11 alt uç x", "SD-KL-11 alt uç n"))],
             ["2", "Uç plakası t2,5", "1", "S355MC", fmt(kg_(p, "SD-KL-11 alt uç uç"))],
             ["3", "SD-BK-01-1 burç Ø16×2,75 L50", "1", "E355 EN 10305-1", fmt(kg_(p, "SD-BK-01-1"))],
             ["", "SD-KL-11 kaynaklı (toplam)", "", "", fmt(kg_(p))]], h=2.3, sh=5.0, baslik="Kalem listesi")
    notlar(S, 232, 249, [
        "1. Kesit a1.9-1: □50/44/38×2,5 (X ile aynı; SD-KL-11 = SD-XC-01 kesit ve alt ucu,",
        "   yalnız boy 660 ve delik konumları farklı → aynı fikstür, farklı program).",
        "2. Alt uç (a1.9-3): burç 8 kaçık, R17 — bacakta korunur (K-29/İ-7: X ortalı, bacak oranı 1,71);",
        "   SD-BK-03 bacak çatalına (iç 52, pim z 150) SD-PM-10 Ø10 ile.",
        "3. Delikler H'ye göre (a1.9-4): L_B = √((600 − 92)² + (H − 57 − 150)²);",
        "   alt uçtan = b2 + 40 + 17, b2 = (L_B − 639)/2 (639 = 645 + 637 − 660 + 17; eşit bindirme).",
        "4. Katlı (L_B " + fmt(P.BC_KATLI, 0) + "): 2 delik — 'katlı' pim 1, 'katlı-2' pim 2 (2026-12-05: pim 2",
        "   katlıda SD-KL-11 içinde kalıyordu → 2. delik; yük yok, taşıma kilidi).",
        "5. Kaynak ISO 2553: burç–boru a1,7 (2 yüz), uç plakası a1,7; burç sonra rayba.",
        "6. Genel tolerans ISO 2768-mK; boru ±0,25, doğrusallık ≤ 0,3/1000;",
        "   teleskop 0,5/taraf (□45 iç ↔ □44) — X ile aynı zincir (SD-XC-00).",
        "7. Yüzey: Zn-zengin boya rötuşu (TAHMİN, Ç-7 açık).",
        "8. SF bacak burkulma 5,14 (LC-K4, H1750) — Deniz 2026-12-05, revC_R15. Kademe pimi",
        "   SD-PM-13 Ø12 (K-28, Ø12,5 delik; adım ≥ 53 ≥ 28, e1 ≥ 57 ≥ 15).",
        "9. " + STEP_NOTU[:62], "   " + STEP_NOTU[62:],
    ], h=2.1, baslik="Notlar", ara=3.3)
    gorsel_ekle(S, iso(p, "SD-KL-11"), 152, 14, 76, 54)
    S.yazi((154, 50), "Bilgi görünüşü (gölgeli, ölçeksiz)", 2.4)
    antet(S, {"no": "SD-KL-11", "ad": "Bacak dış kademe", "ek": "□50×2,5 L660, kaçık burçlu alt uç, H delikleri (9)",
              "malzeme": "S355 (EN 10305-5) + S355MC", "yuzey": "Zn-boya rötuşu (TAHMİN, Ç-7)",
              "kutle": fmt(kg_(p)) + " kg", "olcek": "1:5 / 1:1", "tip": "Parça resmi (kaynaklı)"}, n, top, rev=(REV_A, ("B", TARIH, "Rev B: K-28 Ø12,5 delik, katlı 709, İ-4/5, b2 formülü (B1)", "E. Kaya")))
    S.kaydet(pdf, os.path.join(RESIM, "SD-KL-11.png"))
    return kg_(p)


# =====================================================================================================
def sayfa_kl1213(pdf, n, top):
    S = Sayfa(); S.cerceve()
    s5 = 0.2; e = P.XC_E_SABIT
    p2 = K.kl12(); p3 = K.kl13(); d = K.bacak_delikler()
    (b2_, t2_), L2 = TL.x_kademeler()[1], P.BC_L[1]
    (b3_, t3_), L3 = TL.x_kademeler()[2], P.BC_L[2]
    ust = L3 - P.BC_DIL_BOY
    # --- KL-12
    F2 = Gor(VF, (35, 270), s5); T2 = Gor(VT, (35, 254), s5); L2g = Gor(VL, (178, 270), s5)
    for G, V in ((F2, VF), (T2, VT), (L2g, VL)):
        ciz_gor(S, list(p2.values()), G, V, px=10.0)
    S.gorunus_adi((F2(0, 0, 320)[0], 278), "SD-KL-12 — Ön 1:5", 3.2)
    S.gorunus_adi((T2(0, 0, 320)[0], 260.5), "Üst (+n'den) 1:5", 3.0)
    S.gorunus_adi((L2g(0, 0, 0)[0], 278), "Sol 1:5", 3.0)
    S.olcu(T2(-22, 22, 0), T2(-22, 22, L2), -5, f"{L2:.0f} ±1", "yatay", h=3.0)
    S.olcu(T2(-22, 22, 0), T2(-22, 22, e), -12, "40 ±0,3", "yatay", h=2.8)
    S.olcu(T2(-22, 22, L2), T2(-22, 22, L2 - e), -12, "40 ±0,3", "yatay", h=2.8)
    S.kesit_izi(F2(0, -40, e), F2(0, 40, e), "E", np.array([1.0, 0]))
    E2 = Gor(VL, (207, 248), 1.0)
    g2 = TL.boru(b2_, t2_, e - 25, e + 25, delik_n=[e], ad="SD-KL-12", renk=K.BC2_RENK)
    ciz_kesit(S, [g2], E2, VL, (0, 0, e), (0, 0, -1), px=8.0)
    S.gorunus_adi((E2(0, 0, 0)[0], 273), "Kesit E–E 1:1", 3.0)
    S.olcu(E2(-22, -22, e), E2(22, -22, e), -4, "44 ±0,25", "yatay", h=2.6)
    S.olcu(E2(22, -22, e), E2(22, 22, e), 5, "44 ±0,25", "dusey", h=2.6)
    S.kilavuz(E2(0, -22, e), E2(0, -22, e) + [-30, 2], "2× Ø" + fmt(P.XC_KADEME_D, 1) + " +0,2/0 (±n)", h=2.4)
    S.kilavuz(E2(20, 22, e), E2(20, 22, e) + [6, 8], "t2,5; R_dış 5", h=2.4)
    # --- KL-13
    F3 = Gor(VF, (35, 212), s5); T3 = Gor(VT, (35, 196), s5)
    ciz_gor(S, list(p3.values()), F3, VF, px=10.0); ciz_gor(S, list(p3.values()), T3, VT, px=10.0)
    S.gorunus_adi((F3(0, 0, 320)[0], 220), "SD-KL-13 — Ön 1:5", 3.2)
    S.gorunus_adi((T3(0, 0, 320)[0], 202.5), "Üst (+n'den) 1:5", 3.0)
    S.olcu(T3(-19, 19, 0), T3(-19, 19, ust), -5, f"{ust:.0f} ±0,5", "yatay", h=2.8)
    S.olcu(T3(-19, 19, 0), T3(-19, 19, L3), -12, f"{L3:.0f} ±0,5 (pime)", "yatay", h=2.8)
    S.olcu(T3(-19, 19, 0), T3(-19, 19, d["H1000"]["k3_delik"]), -19, "k3 (tablo, H1000)", "yatay", h=2.8)
    q = F3(0, 0, L3 + 30); S.cizgi([q, q - [8, 0]], "ince"); S.ok(q - [8, 0], [-1, 0], 3.5)
    S.yazi(q + [1.5, -1.8], "F", 5, kalin=True)
    # Görünüş F (+s'den) 1:1 — dil kaçıklığı
    R3 = Gor(VR, (205, 134), 1.0)
    uc3 = {k: v for k, v in p3.items() if k != "SD-KL-13 boru"}
    ciz_gor(S, list(uc3.values()) + [TL.boru(b3_, t3_, ust - 30, ust, ad="SD-KL-13")], R3, VR, px=8.0)
    S.gorunus_adi((R3(0, 0, 0)[0], 166), "Görünüş F (+s'den) 1:1", 3.0)
    a0 = -P.BC_DIL_KACIK
    S.olcu(R3(a0, 19, L3), R3(0, 19, L3), 4, f"{P.BC_DIL_KACIK:.0f} ±0,3", "yatay", h=2.6)
    S.olcu(R3(a0 - 4, -19, L3), R3(a0 + 4, -19, L3), -4, "t8", "yatay", h=2.6)
    S.olcu(R3(-19, -19, L3), R3(19, -19, L3), -13, "38 ±0,25", "yatay", h=2.6)
    S.eksen(R3(0, -23, L3), R3(0, 23, L3)); S.eksen(R3(a0, -23, L3), R3(a0, 23, L3))
    S.kesit_izi(R3(a0, 27, L3), R3(a0, -27, L3), "D", np.array([1.0, 0]))
    # Kesit D–D 1:1 üst uç (a = a0 düzlemi: dil ortası)
    D3 = Gor(VF, (150 - L3, 134), 1.0)
    kD = list(uc3.values()) + [TL.boru(b3_, t3_, ust - 50, ust, ad="SD-KL-13", renk=K.BC3_RENK)]
    ciz_kesit(S, kD, D3, VF, (a0, 0, 0), (-1, 0, 0), px=8.0)
    S.gorunus_adi((D3(0, 0, L3 - 50)[0], 166), "Kesit D–D 1:1 (dil ortası, a −5)", 3.0)
    kirik(S, D3, ust - 50, -19, 19)
    S.olcu(D3(0, 19, ust), D3(0, 19, L3), 5, f"{P.BC_DIL_BOY:.0f} ±0,5", "yatay", h=2.8)
    S.olcu(D3(0, -19, ust), D3(0, -19, ust + P.BC_UC_T), -5, fmt(P.BC_UC_T, 0), "yatay", h=2.6)
    cc = P.BC_DIL_E1 - P.BC_DIL_B / 2
    S.cap(D3(0, 0, L3 + cc), P.BC_DIL_B / 2, "R14", aci=40, uzun=5, h=2.8)
    S.olcu(D3(0, -14, L3), D3(0, -14, L3 + P.BC_DIL_E1), -9, "e1 16", "yatay", h=2.6)
    S.cap(D3(0, 0, L3), P.XC_DELIK_D / 2, "Ø10,5 +0,2/0", aci=-50, uzun=14, h=2.6)
    S.olcu(D3(0, -14, L3 - 30), D3(0, 14, L3 - 30), 4, "28", "dusey", h=2.6)
    S.olcu(D3(0, -19, ust - 46), D3(0, 19, ust - 46), 8, "□38×2,5", "dusey", h=2.6)
    kaynak_sembol(S, D3(0, -14, ust + 20), D3(0, -14, ust + 20) + [8, -20], "a5", "dil–plaka, 2 yüz")
    kaynak_sembol(S, D3(0, -19, ust + 1.5), D3(0, -19, ust + 1.5) + [-46, -12], "a1,7", "plaka–boru çevre")
    # tablolar
    rows = [[k, v["ral"], fmt(v["k3_delik"], 1) + " ±0,3", fmt(v["bindirme23"], 0)] for k, v in d.items()]
    S.tablo(25, 92, [("Kademe", 18), ("RAL bant", 18), ("SD-KL-13 deliği, alt uçtan", 44), ("Bindirme 2–3", 26)],
            rows, h=2.2, sh=4.4, baslik="SD-KL-13 delikleri (pim 2, ±n, Ø" + fmt(P.XC_KADEME_D, 1) + " +0,2/0)")
    S.tablo(232, 285, [("Parça / kalem", 34), ("Ad", 72), ("Ad.", 8), ("Malzeme", 34), ("kg", 18)],
            [["SD-KL-12", "Orta kademe □44×2,5 L645, 2 delik", "1", "S355 EN 10305-5", fmt(kg_(p2))],
             ["SD-KL-13 / 1", "Boru □38×2,5 L565, H delikleri", "1", "S355 EN 10305-5", fmt(kg_(p3, "SD-KL-13 boru"))],
             ["SD-KL-13-2", "Uç plakası 38×38×" + fmt(P.BC_UC_T, 0), "1", "S355MC", fmt(kg_(p3, "SD-KL-13-2"))],
             ["SD-KL-13-3", "Dil t8 × 28, R14, Ø10,5, L" + fmt(P.BC_DIL_BOY - P.BC_UC_T + P.BC_DIL_E1, 0), "1", "S355MC", fmt(kg_(p3, "SD-KL-13-3"))],
             ["SD-KL-13", "İç kademe kaynaklı (toplam)", "", "", fmt(kg_(p3))]],
            h=2.3, sh=5.0, baslik="Parça / kalem listesi (bu sayfa)")
    notlar(S, 232, 244, [
        "1. Kesitler a1.9-1: □44, □38 EN 10305-5 özel ölçü (tedarik riski, Burak); t 2,5.",
        "2. SD-KL-12 delikleri sabit (uçlardan 40), renk bandı yok: alt delik pim 1,",
        "   üst delik pim 2 (iki pim aynı: SD-PM-13 Ø12 L56, baş +n; K-28, ayrı renk).",
        "3. SD-KL-13 delikleri H'ye göre (= b2 + 605 − (L_B − 637)), 20 mm RAL bandı;",
        "   katlı deliği (" + fmt(d["katlı"]["k3_delik"], 0) + ") uç plakasına " + fmt(ust - d["katlı"]["k3_delik"], 0) + " (rev B, Ayşe A4: katlı L_B 700 → 709); taşıma kilidi.",
        "4. Dil a'da −5 kaçık: ünite 2'deki bacak 180° döner (+5) → düğümde iki dil",
        "   −9…−1 / +1…+9, SD-KL-01-3 iç 19 +0,5/0 (rev B). TEK PARÇA ÇEŞİDİ (A = B).",
        "5. Dil b28, e1 16 / e2 14 (Deniz 2026-12-05 revC_detay: b25/e1 12,5 RED, EN 1993-1-8",
        "   e ≥ 1,2 d0; Tablo 3.9 a 1,14 — Deniz revC_R15.md §4). Uç plakası t3 → t8 (rev B, Ayşe A2:",
        "   a5 ≤ 0,7·8); plaka içinden dil kuvveti 6,9 kN: Deniz hesabı bekliyor. a1,7 TAHMİN.",
        "5a. SF bacak burkulma 5,14 (LC-K4, uç 6,90 kN) — Deniz 2026-12-05, revC_R15.",
        "6. Genel tolerans ISO 2768-mK; boru ±0,25, doğrusallık ≤ 0,3/1000;",
        "   delik konumu uçtan ±0,3 birikimsiz; Ø12,5 eş eksen Ø0,2.",
        "7. Yüzey: Zn-zengin boya rötuşu (TAHMİN, Ç-7 açık).",
        "8. " + STEP_NOTU[:62], "   " + STEP_NOTU[62:],
    ], h=2.1, baslik="Notlar", ara=3.3)
    gorsel_ekle(S, iso(p3, "SD-KL-13"), 136, 14, 92, 60)
    S.yazi((138, 58), "SD-KL-13 bilgi görünüşü (ölçeksiz)", 2.4)
    antet(S, {"no": "SD-KL-12 / -13", "ad": "Bacak orta ve iç kademe", "ek": "□44×2,5 L645 · □38×2,5 + uç plakası + dil t8×28 (−5)",
              "malzeme": "S355 (EN 10305-5) + S355MC", "yuzey": "Zn-boya rötuşu (TAHMİN, Ç-7)",
              "kutle": fmt(kg_(p2)) + " / " + fmt(kg_(p3)) + " kg", "durum": "rev B denetim bekliyor (rev A: KL-13 RED)", "olcek": "1:5 / 1:1", "tip": "Parça resmi"}, n, top, rev=(REV_A, ("B", TARIH, "Rev B: K-28 Ø12,5, uç plakası t8, katlı delik e 20, İ-2/3/5", "E. Kaya")))
    S.kaydet(pdf, os.path.join(RESIM, "SD-KL-12_13.png"))


def main():
    yol = os.path.join(RESIM, "SD-KL_teknik_resim.pdf")
    with PdfPages(yol) as pdf:
        a = sayfa_kl01(pdf, 1, 4)
        b = sayfa_kl02(pdf, 2, 4)
        c = sayfa_kl11(pdf, 3, 4)
        sayfa_kl1213(pdf, 4, 4)
    print(yol, round(a, 3), round(b, 3), round(c, 3))


if __name__ == "__main__":
    main_kl01C() if REV_C else main()

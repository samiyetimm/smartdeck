"""SD-DK-03A / SD-DK-03B köşe başlığı teknik resim seti (A3, ISO) — yedek yol (FreeCAD TechDraw yok, STEP YOK).
Görünüşler katı ağdan VEKTÖR olarak çıkarılır (cad/teknik.py: özellik + siluet kenarı, z-tampon görünürlüğü, düzlem kesiti).
Sayfalar: 1 SD-DK-03A kaynaklı grup (1:2 üç görünüş, balon, parça listesi, kaynak tablosu, izometrik bilgi görünüşü)
          2 SD-DK-03A kesitler 1:1 (A–A, B–B, C–C), delik tablosu, kritik toleranslar, kesim listesi
          3 SD-DK-03B kaynaklı grup (1:2 üç görünüş + B–B 1:1, farklar)
Görünüş düzeni (birinci açı, ISO 5456-2): ÖN = +y'den bakış (u = −x, v = z'); SOL = +x'ten (önün sağında; u = y, v = z');
ÜST = +z'den (önün altında; u = −x, v = −y). z' = z − H (iç boru tepesi).
Çalıştır: python3 cad/resim_DK03.py → cad/cikti/V2/revB/resim/SD-DK-03_teknik_resim.pdf (+ PNG)"""
import os, sys
import numpy as np
CAD = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CAD); sys.path.insert(0, os.path.join(CAD, "parcalar"))
import parametreler as P
import ag as AG
import teknik as TK
import render as RN
from resim import Sayfa, PdfPages
from _ortak import RESIM, CIKTI, yukle

TARIH = "2026-12-04"
KONTROL = os.environ.get("SD_KONTROL_DK03", "K. Yıldız")   # Kerem kalite kapısı 2. tur KARAR 2026-12-04: ÇİZİM
DURUM = os.environ.get("SD_DURUM_DK03", "denetlendi (şartlı) — A. Koç 2026-12-04")
REF = "V2 · şartname v1.6 · a1.9"
STEP_NOTU = "STEP YOK: build123d/OCP kurulamadı; model numpy katı ağ (STL), resim matplotlib (vektör görünüş)."
A = yukle("SD-DK-03A")

VF = ((-1, 0, 0), (0, 0, 1), (0, 1, 0))      # ön: +y'den
VL = ((0, 1, 0), (0, 0, 1), (1, 0, 0))       # sol: +x'ten
VT = ((-1, 0, 0), (0, -1, 0), (0, 0, 1))     # üst: +z'den


class Gor:
    """Görünüş dönüşümü: model (x, y, z') → kağıt mm."""
    def __init__(self, temel, o, s):
        self.r, self.u, self.d = [np.asarray(v, float) for v in temel]; self.o = np.asarray(o, float); self.s = s

    def __call__(self, x, y, z):
        p = np.array([x, y, z], float); return self.o + self.s * np.array([p @ self.r, p @ self.u])

    def f2(self, u, v):
        return self.o + self.s * np.array([u, v])


def ciz_gor(S, aglar, G, temel, gizli=False, kesit=None, px=None):
    g = TK.gorunus(aglar, temel, px=px or max(4.0, 8.0 * G.s), kesit=kesit)
    TK.ciz(S, g, G.f2, G.s, gizli=gizli)
    return g


def ciz_kesit(S, aglar, G, temel, p0, nk, px=None):
    ciz_gor(S, aglar, G, temel, kesit=(p0, nk), px=px)
    K = TK.kesit(aglar, p0, nk, temel)
    TK.ciz_kesit(S, K, G.f2)


def kaynak_sembol(S, p, q, a, s, h=2.4):
    """ISO 2553 köşe dikişi (ok çizgisi + referans çizgisi + üçgen + a ölçüsü)."""
    p = np.asarray(p, float); q = np.asarray(q, float)
    S.cizgi([p, q], "ince"); S.ok(p, p - q)
    L = max(30, len(s) * h * 0.55 + 16)
    S.cizgi([q, q + [L, 0]], "ince")
    S.cizgi([[q[0] + 9, q[1]], [q[0] + 13, q[1]], [q[0] + 9, q[1] + 4]], "ince", kapali=True)
    S.yazi((q[0] + 0.5, q[1] + 0.8), a, 2.6); S.yazi((q[0] + 14, q[1] + 0.8), s, h)


def notlar(S, x, y, satirlar, h=2.3, baslik="Notlar", ara=3.7):
    S.yazi((x, y), baslik, 3.0, kalin=True)
    for i, s in enumerate(satirlar):
        S.yazi((x, y - ara * (i + 1)), s, h)


def antet(S, d, n, top):
    a = {"rev": "A", "tarih": TARIH, "kontrol": KONTROL, "onay": "— (Sami)", "durum": DURUM, "ref": REF,
         "sayfa": f"{n}/{top}", "cizen": "E. Kaya"}
    a.update(d); S.antet(a)


def kg(p, *on_ek):
    return sum(AG.hacim(v) for k, v in p.items() if any(k.startswith(e) for e in on_ek)) * P.RHO


def fmt(x, n=3):
    return f"{x:.{n}f}".replace(".", ",")


def gorsel_ekle(S, png, x0, y0, w, h):
    import matplotlib.image as mpimg
    im = mpimg.imread(png)
    ih, iw = im.shape[:2]; k = min(w / iw, h / ih)
    S.ax.imshow(im, extent=(x0, x0 + iw * k, y0, y0 + ih * k), zorder=1, interpolation="lanczos")
    S.ax.set_xlim(0, 420); S.ax.set_ylim(0, 297)


def iso_png(tip):
    p = A.kur(tip, pimli=True)
    yol = os.path.join(RESIM, f"_iso_SD-DK-03{tip}.png")
    RN.sahne(list(p.values()), yol, elev=26, azim=(40 if tip == "A" else -40), boyut=(6, 4.6), dpi=170, kenar_aci=30)
    return yol


# =====================================================================================================
def liste(p, tip):
    """parça listesi satırları (balon no, ad, adet, malzeme, kütle)."""
    m = lambda *e: fmt(kg(p, *e))
    tek = lambda k: fmt(AG.hacim(p[k]) * P.RHO)
    return [
        ["1", "SD-DK-03-1", "Kovan □70×2 L42", "1", "S350GD+Z275 (SD-DK-01 stok)", tek("SD-DK-03-1 kovan")],
        ["2", "SD-DK-03-2", "İç tapa □60×3 L70", "1", "S355J2H EN 10219", tek("SD-DK-03-2 iç tapa")],
        ["3", "SD-DK-03-3", "Kapak t3 (kol kesikli)", "1", "S355MC EN 10149-2", tek("SD-DK-03-3 kapak")],
        ["4", "SD-DK-03-4", "Duvar −x t3 120×105", "1", "S355MC", tek("SD-DK-03-4 duvar -x")],
        ["5", "SD-DK-03-5", "Duvar " + ("−y" if tip == "A" else "+y") + " t3 122×105", "1", "S355MC",
         tek("SD-DK-03-5 duvar -y")],
        ["6", "SD-DK-03-6", "Ara lam 70×42×5 Ø10,5", "2", "S355MC", m("SD-DK-03-6")],
        ["7", "SD-DK-03-7", "Sırt 40×8×4", "1", "S355MC", tek("SD-DK-03-7 sırt")],
        ["8", "SD-DK-03-8", "X üst çatal plakası 40×60×4", "2", "S355MC", m("SD-DK-03-8")],
        ["9", "SD-DK-03-9", "Kol kulağı 37×47×4", "2", "S355MC", m("SD-DK-03-9")],
        ["10", "SD-PM-12", "V-yaylı buton kilidi Ø10, 2 uçlu", "1", "C45 + yay çeliği", m("SD-PM-12")],
    ]


def sayfa_grup(pdf, tip, n, top):
    """SD-DK-03A/B kaynaklı grup, 1:2 üç görünüş + balon + parça listesi."""
    S = Sayfa(); S.cerceve()
    p = A.kur(tip, pimli=True, ayna=False)      # B de A-benzeri yerel (y_l = 800 − y) çizilir
    kay = list(A.kaynakli(p).values())
    s = 0.5
    GF = Gor(VF, (118, 234), s); GL = Gor(VL, (170, 234), s); GT = Gor(VT, (118, 178), s)
    ciz_gor(S, kay, GF, VF); ciz_gor(S, kay, GL, VL); ciz_gor(S, kay, GT, VT)
    yy = "y" if tip == "A" else "y_l"
    S.gorunus_adi((GF(55, 0, 0)[0], 278), f"Ön (+{yy}'den)  1:2", 3.8)
    S.gorunus_adi((GL(0, 52, 0)[0], 278), "Sol (+x'ten)  1:2", 3.8)
    S.gorunus_adi((GT(55, 0, 0)[0], 108), "Üst  1:2", 3.8)
    # eksenler (pimler)
    S.eksen(GF(35 + 8, 0, P.DK3_PIM_Z), GF(35 - 8, 0, P.DK3_PIM_Z))
    for xx in (35,):
        S.eksen(GL(0, -12, P.DK3_PIM_Z), GL(0, 82, P.DK3_PIM_Z))
    S.eksen(GL(0, P.DK3_X_PIM_Y, P.DK3_X_PIM_Z - 9), GL(0, P.DK3_X_PIM_Y, P.DK3_X_PIM_Z + 9))
    S.eksen(GL(0, P.DK3_X_PIM_Y - 9, P.DK3_X_PIM_Z), GL(0, P.DK3_X_PIM_Y + 9, P.DK3_X_PIM_Z))
    S.eksen(GF(92, 0, P.DK3_KOL_PIM_Z - 9), GF(92, 0, P.DK3_KOL_PIM_Z + 9))
    S.eksen(GF(92 - 9, 0, P.DK3_KOL_PIM_Z), GF(92 + 9, 0, P.DK3_KOL_PIM_Z))
    # ana ölçüler (ön)
    S.olcu(GF(117, 0, 63), GF(-8, 0, 63), 7, "125", "yatay")
    S.olcu(GF(117, 0, 63), GF(117, 0, -60), 17, "123", "dusey")
    S.olcu(GF(117, 0, 3), GF(117, 0, -60), 8, "63", "dusey")
    S.olcu(GF(117, 0, 63), GF(117, 0, 3), 8, "60", "dusey")
    # sol
    S.olcu(GL(0, -8, 63), GL(0, 112, 63), 7, "120", "yatay")
    S.olcu(GL(0, 112, 0), GL(0, 112, -42), -8, "42", "dusey")
    # üst
    S.olcu(GT(-8, 112, 0), GT(-8, -8, 0), -8, "120", "dusey")
    S.olcu(GT(117, 112, 0), GT(-5, 112, 0), -7, "122", "yatay")
    # H referansı
    q = GF(-8, 0, 3); S.cizgi([q, q + [6, 0]], "ince"); S.yazi(q + [6.5, 0.6], "H+3", 2.3)
    S.yazi(GF(-8, 0, 0) + [6.5, -3.2], "z'=0", 2.3)
    # balonlar (ön ve sol görünüşte parça merkezlerine)
    bal = {"1": ("SD-DK-03-1 kovan", GL, (-18, -4)), "2": ("SD-DK-03-2 iç tapa", GF, (14, -14)),
           "3": ("SD-DK-03-3 kapak", GT, (-28, -14)), "4": ("SD-DK-03-4 duvar -x", GF, (14, 10)),
           "5": ("SD-DK-03-5 duvar -y", GT, (-24, 22)), "6": ("SD-DK-03-6 ara lam -y", GL, (-16, -22)),
           "7": ("SD-DK-03-7 sırt", GF, (-30, -14)), "8": ("SD-DK-03-8 X çatalı #2", GL, (22, -20)),
           "9": ("SD-DK-03-9 kol kulağı #2", GL, (22, 24)), "10": ("SD-PM-12 buton #2", GF, (-4, -24))}
    for no, (k, G, d) in bal.items():
        c = p[k].V.mean(0)
        if k.startswith("SD-DK-03-2"):
            c = np.array([20, 35, -66.0])
        a2 = G(*c); S.balon(a2, a2 + np.array(d, float), no)
    # izometrik bilgi görünüşü (gölgeli)
    gorsel_ekle(S, iso_png(tip), 232, 140, 172, 140)
    S.yazi((236, 276), "İzometrik (bilgi, ölçeksiz) — gölgeli katı, pim takılı", 2.6, kalin=True)
    # parça listesi
    rows = liste(p, tip)
    tot = sum(float(r[5].replace(",", ".")) for r in rows[:-1])
    rows.append(["", "SD-DK-03" + tip, "Kaynaklı grup (pimsiz)", "", "", fmt(tot)])
    S.tablo(230, 136, [("No", 8), ("Parça no", 24), ("Ad", 52), ("Ad.", 8), ("Malzeme", 52), ("kg", 16)],
            rows, h=2.2, sh=5.0)
    # notlar
    notlar(S, 25, 100, [
        "1. Kaynak (ISO 2553, köşe dikişi, a ≤ 0,7·t_min): kovan (t2)–kapak, kovan–ara lam a1,4 (0,7·t) · tapa–kapak a2 (çevre)",
        "   duvar–kapak, duvar–ara lam, duvar–duvar köşesi a2 · plaka (8, 9, 7)–kapak/kovan a2 · plaka–sırt a2,5.",
        "2. Sıra: tapa → kapak; kovan → kapak; ara lamlar; duvarlar; 7–9 plakalar. Delikler kaynak SONRASI",
        "   birlikte delinir/raybalanır (kovan + tapa Ø10,5 eş eksen, 8 ve 9 çiftleri eş eksen).",
        "3. Yüzey: kaynak sonrası çinkoca zengin boya rötuşu (EN ISO 12944, C4); sıcak daldırma YASAK (şartn. 13.7).",
        "   Ç-7 kaplama kararı Elif/Burak'ta.  Kovan S350GD+Z275 stoktan (SD-DK-01 ile aynı profil).",
        "4. Genel tolerans ISO 2768-mK; kenarlar ISO 13715 −0,3…−0,5 kırık. Kritik toleranslar s.2.",
        "5. z' = z − H (iç boru SD-DK-02 tepesi). Kapak üstü = H + 3 = H_gerçek (C-4); kol üstü aynı seviye.",
        "6. Dış yüz çıkıntısı 8 (duvar dış yüzü x, y = −8; §14.3-7). Duvar iç yüzü palet yüzünden 5 (6.3.3).",
        "7. SD-PM-12 (tapa içinde, çıkıntı 0) + SD-DK-02 rev C (üstten 21'de 2 × Ø10,5, ±y); başlık X üst ucu sökülünce çıkar.",
        "8. Kovan yüzü + sırt kaynağı (X üst kuvveti ≈ 11,3 kN): Deniz doğrulaması bekliyor (R-17).",
        "9. Kütle modelden (pimsiz); BOM TAHMİN 0,47 kg/başlık (revB_detay §5) → fark +%" + f"{(tot / 0.47 - 1) * 100:.0f}"
        + " (tapa, kapak, duvarlar).",
        "10. Çakışma (montaj_DK03.py → cakisma_DK03.json): H1000/H1750, 182 kontrol, girişim 0. Kovan alt ucu ↔ dış boru",
        "    tepesi 5 mm (C-5); duvar ↔ üst palet 5 mm; kol (−60…+20° dönerken) ↔ kapak kesiği/K1 0; X □38 ucu ↔ sırt 3 mm.",
        "11. X-4 (Kerem KARAR 2026-12-04): X kol-2 düzlemi +3 mm → 03A X çatalı (8) x 66–70 / 110–114, rev C setinde.",
        "12. " + STEP_NOTU,
    ], h=2.15, ara=3.55)
    ad = "Köşe başlığı " + ("A" if tip == "A" else "B") + " — kaynaklı grup"
    ek = ("A dikmesi: duvar −x/−y, X kol-2 üst çatalı kaçık (eksen x 87)" if tip == "A"
          else "B: duvar −x/+y, X kol-1 çatalı eksende; çizim y_l = 800 − y")
    antet(S, {"no": "SD-DK-03" + tip, "ad": ad, "ek": ek, "malzeme": "S355MC (+ liste)",
              "yuzey": "Zn-zengin boya rötuşu (TAHMİN, Ç-7 açık)", "kutle": fmt(tot) + " kg", "olcek": "1:2",
              "tip": "Kaynaklı grup resmi"}, n, top)
    S.kaydet(pdf, os.path.join(RESIM, f"SD-DK-03{tip}.png"))
    return tot


def _kesit_hazirla():
    p = A.kur("A", pimli=True)
    return p, list(A.kaynakli(p).values()) + [v for k, v in p.items() if k.startswith("SD-PM-12")]


def sayfa_kesit_AC(pdf, n, top):
    """SD-DK-03A Kesit A–A (x = 35) ve C–C (y = 35), 1:1; kritik toleranslar."""
    S = Sayfa(); S.cerceve()
    p, ag_ = _kesit_hazirla()
    D = lambda G, a, b, o, t, y=None: S.olcu(G(*a), G(*b), o, t, y)
    # A–A: x = 35 düzlemi, +x'ten bakış (x > 35 kaldırılır), u = y
    GA = Gor(VL, (62, 190), 1.0)
    ciz_kesit(S, ag_, GA, VL, (35, 0, 0), (1, 0, 0))
    S.gorunus_adi((GA(0, 52, 0)[0], 278), "Kesit A–A  1:1", 3.8)
    D(GA, (35, -8, 63), (35, 0, 63), 6, "8", "yatay")
    D(GA, (35, 0, 63), (35, 70, 63), 6, "70", "yatay")
    D(GA, (35, -5, 63), (35, 112, 63), 14, "117", "yatay")
    D(GA, (35, 112, 3), (35, 112, -42), -8, "45", "dusey")
    D(GA, (35, 70, 0), (35, 70, -70), -26, "70", "dusey")
    D(GA, (35, 70, 0), (35, 70, P.DK3_PIM_Z), -17, "21 ±0,2", "dusey")
    D(GA, (35, -8, 63), (35, -8, 3), 8, "60", "dusey")
    D(GA, (35, -8, 3), (35, -8, 0), 8, "3", "dusey")
    D(GA, (35, -8, 0), (35, -8, -42), 8, "42", "dusey")
    D(GA, (35, 5, -70), (35, 65, -70), -7, "□60×3 (tapa)", "yatay")
    S.kilavuz(GA(35, 70, P.DK3_PIM_Z + 5.25), GA(35, 70, P.DK3_PIM_Z) + [32, 22], "P1: 3× Ø10,5 +0,2/0\neş eksen Ø0,3")
    S.kilavuz(GA(35, -6.0, 62), GA(35, -6.0, 62) + [14, -10], "2×45°")
    S.kilavuz(GA(35, 35, P.DK3_PIM_Z), GA(35, 35, P.DK3_PIM_Z) + [20, -40], "SD-PM-12 buton kilidi (V yay)")
    # C–C: y = 35 düzlemi, −y'den bakış (y < 35 kaldırılır), u = x
    VO = ((1, 0, 0), (0, 0, 1), (0, -1, 0))
    GC = Gor(VO, (238, 190), 1.0)
    ciz_kesit(S, ag_, GC, VO, (0, 35, 0), (0, -1, 0))
    S.gorunus_adi((GC(55, 0, 0)[0], 278), "Kesit C–C  1:1", 3.8)
    D(GC, (-8, 35, 63), (117, 35, 63), 8, "125", "yatay")
    D(GC, (70, 35, -47), (92, 35, -47), -8, "22", "yatay")
    D(GC, (70, 35, -47), (107, 35, -47), -16, "37", "yatay")
    D(GC, (63, 35, -60), (111, 35, -60), -24, "48 (X çatalı dış)", "yatay")
    D(GC, (117, 35, 0), (117, 35, P.DK3_KOL_PIM_Z), -13, "17 ±0,3", "dusey")
    D(GC, (117, 35, 0), (117, 35, -47), -24, "47", "dusey")
    D(GC, (117, 35, 0), (117, 35, -60), -36, "60", "dusey")
    S.kilavuz(GC(92, 35, P.DK3_KOL_PIM_Z + 5.25), GC(92, 35, P.DK3_KOL_PIM_Z) + [12, 42], "K1: 2× Ø10,5 +0,2/0\neş eksen Ø0,2")
    S.kilavuz(GC(70, 35, 3), GC(70, 35, 3) + [-10, 26], "kapak kol kesiği\nx ≥ 70, y 13–57")
    # kesit izleri (küçük üst görünüş anahtarı yerine notla)
    notlar(S, 25, 100, [
        "Kesit düzlemleri: A–A x = 35 (pim P1 ekseni, +x'ten bakış); C–C y = 35 (dikme ekseni, −y'den bakış);",
        "B–B z' = −21 (s.3). İzler s.3 Kesit B–B üzerinde gösterilmiştir.",
        "Kritik toleranslar:",
        "• Kovan iç □66 / iç boru □65: 0,5/taraf (I-01 zinciri; EN 10305-5 ±0,25 TAHMİN).",
        "• Tapa □60 / iç boru içi □61: 0,5/taraf; tapa ekseni ↔ kovan ekseni 0,3.",
        "• P1 z' −21 ±0,2 (SD-DK-02 rev C deliği üstten 21 ±0,2 ile aynı zincir); kovan + tapa + ara lam birlikte delinir.",
        "• X1 z' −30 ±0,3, y 92 ±0,3 (X boyu zinciri L_X, a1.9-4); K1 x 92 ±0,3, z' −17 ±0,3.",
        "• Çatal iç açıklıkları 40 +0,5/0 (X □38 ucu) ve 44 +0,5/0 (kol □40 ucu).",
        "• Kapak üst yüzü düzlemsellik 0,5 (üst palet oturma yüzü); duvar ↔ kapak diklik 1°;",
        "  duvar iç yüzü ↔ kovan dış yüzü 5 +0/−0,5 (her iki duvar; dış çıkıntı ≤ 8, Ayşe E-2).",
        "• Kovan yüzü + sırt kaynağı (X üst kuvveti ≈ 11,3 kN, R-15/R-17): Deniz doğrulaması bekliyor.",
        "• " + STEP_NOTU,
    ], h=2.3, baslik="Notlar", ara=3.9)
    antet(S, {"no": "SD-DK-03A", "ad": "Köşe başlığı A — kesit A–A, C–C", "ek": "Pim P1 ve yatay kol çatalı K1; toleranslar",
              "malzeme": "s.1 parça listesi", "yuzey": "Zn-zengin boya rötuşu (TAHMİN, Ç-7 açık)",
              "kutle": fmt(kg(A.kaynakli(p), "SD-DK")) + " kg", "olcek": "1:1", "tip": "Kesit resmi"}, n, top)
    S.kaydet(pdf, os.path.join(RESIM, "SD-DK-03A_kesit_AC.png"))


def sayfa_kesit_B(pdf, n, top, tip="A"):
    """SD-DK-03A Kesit B–B (z' −21) 1:1 + Sol görünüş 1:1 (X çatalı delikleri) + delik tablosu + kesim listesi."""
    S = Sayfa(); S.cerceve()
    p = A.kur(tip, pimli=True, ayna=False); ag_ = list(A.kaynakli(p).values()) + [v for k, v in p.items() if k.startswith("SD-PM-12")]
    D = lambda G, a, b, o, t, y=None: S.olcu(G(*a), G(*b), o, t, y)
    (xa, xb), (xi0, xi1) = A.xcat_x(tip); xa1, xb1 = xa + 4, xb + 4
    GB = Gor(VT, (165, 244), 1.0)
    ciz_kesit(S, ag_, GB, VT, (0, 0, P.DK3_PIM_Z), (0, 0, 1))
    S.gorunus_adi((GB(55, 0, 0)[0], 278), "Kesit B–B  1:1 (z' = −21)", 3.8)
    S.kesit_izi(GB(35, -14, 0), GB(35, 114, 0), "A", np.array([-1.0, 0]))
    S.kesit_izi(GB(-14, 35, 0), GB(123, 35, 0), "C", np.array([0, 1.0]))
    D(GB, (xa, 112, 0), (xa1, 112, 0), -27, "4", "yatay")
    D(GB, (xa1, 112, 0), (xb, 112, 0), -27, "40 +0,5/0", "yatay")
    D(GB, (0, 112, 0), (xa, 112, 0), -15, f"{xa:.0f}", "yatay")
    D(GB, (70, -8, 0), (0, -8, 0), 8, "70", "yatay")
    D(GB, (117, -8, 0), (-8, -8, 0), 16, "125", "yatay")
    D(GB, (117, 70, 0), (117, 110, 0), 8, "40", "dusey")
    D(GB, (117, 13, 0), (117, 57, 0), 8, "44 +0,5/0", "dusey")
    D(GB, (117, 0, 0), (117, 9, 0), 22, "9", "dusey")
    D(GB, (117, 0, 0), (117, 70, 0), 30, "70", "dusey")
    D(GB, (-8, 0, 0), (-8, -8, 0), -7, "8", "dusey")
    D(GB, (-8, -5, 0), (-8, -8, 0), -16, "3", "dusey")
    # Sol görünüş 1:1 (+x'ten): X çatalı plakaları yüzden, delik X1
    GL = Gor(VL, (268, 196), 1.0)
    ciz_gor(S, list(A.kaynakli(p).values()), GL, VL, px=6.0)
    S.gorunus_adi((GL(0, 52, 0)[0], 278), "Görünüş D (+x'ten)  1:1", 3.8)
    D(GL, (0, 70, -60), (0, P.DK3_X_PIM_Y, -60), -8, "22", "yatay")
    D(GL, (0, 70, -60), (0, 110, -60), -16, "40", "yatay")
    D(GL, (0, 110, 3), (0, 110, P.DK3_X_PIM_Z), -8, "33 ±0,3", "dusey")
    D(GL, (0, 110, 0), (0, 110, -60), -22, "60", "dusey")
    D(GL, (0, 0, 3), (0, 0, P.DK3_KOL_PIM_Z), 18, "20", "dusey")
    S.kilavuz(GL(0, P.DK3_X_PIM_Y + 4, P.DK3_X_PIM_Z - 4), GL(0, P.DK3_X_PIM_Y, P.DK3_X_PIM_Z) + [-30, -40],
              "X1: 2× Ø10,5 +0,2/0\neş eksen Ø0,2")
    S.tablo(25, 98, [("Delik", 11), ("Parça", 18), ("Çap", 23), ("x", 15), ("y", 13), ("z'", 10), ("Eksen", 11),
                      ("Not", 92)],
            [["P1", "1, 2, 6", "Ø10,5 +0,2/0", "35", "0 / 70", "−21", "y", "SD-PM-12 buton; kovan + tapa + ara lam eş eksen Ø0,3"],
             ["X1", "8 (×2)", "Ø10,5 +0,2/0", f"{xa:.0f}–{xb1:.0f}", "92" + ("" if tip == "A" else " (y_l)"), "−30", "x",
              ("X kol-2" if tip == "A" else "X kol-1") + " üst pimi (□38 ucu); eş eksen Ø0,2"],
             ["K1", "9 (×2)", "Ø10,5 +0,2/0", "92", "9–61", "−17", "y", "yatay kol pimi (□40 ucu); eş eksen Ø0,2"]],
            h=2.3, sh=5.0, baslik="Delik tablosu (ref: kovan köşesi x = y = 0; z' = 0 iç boru tepesi; konum ±0,3)")
    S.tablo(25, 69, [("No", 8), ("Parça", 22), ("Kesim / büküm ölçüsü", 112), ("Delik", 34)],
            [["1", "SD-DK-03-1", "□70×2 L42 (SD-DK-01 stoğu), uçlar dik ±0,2", "2×Ø10,5 (35; 21)"],
             ["2", "SD-DK-03-2", "□60×3 L70 (S355J2H), uçlar dik ±0,2", "2×Ø10,5 (30; 49)"],
             ["3", "SD-DK-03-3", "lazer t3: 122 × 117; kol kesiği 47 × 44 +0,5/0 (x ≥ 70, y 13–57)", "—"],
             ["4", "SD-DK-03-4", "lazer t3: 120 × 105; iç üst kenar 2×45°", "—"],
             ["5", "SD-DK-03-5", "lazer t3: 122 × 105; iç üst kenar 2×45°", "—"],
             ["6", "SD-DK-03-6", "lazer t5: 70 × 42 (×2)", "Ø10,5 (35; 21)"],
             ["7", "SD-DK-03-7", "lazer t4: 40 × 8 (yalnız kapak altı)", "—"],
             ["8", "SD-DK-03-8", "lazer t4: 40 × 60 (×2)", "Ø10,5 (22; 30)"],
             ["9", "SD-DK-03-9", "lazer t4: 37 × 47 (×2)", "Ø10,5 (22; 30)"]],
            h=2.3, sh=4.8, baslik="Kesim listesi (delik konumu: kenardan; kaynak sonrası birlikte delik/rayba önerilir)")
    antet(S, {"no": "SD-DK-03" + tip, "ad": f"Köşe başlığı {tip} — kesit B–B, D", "ek": "Plaka konumları, delik tablosu, kesim listesi"
              + ("" if tip == "A" else " (y_l = 800 − y)"),
              "malzeme": "s.1 parça listesi", "yuzey": "Zn-zengin boya rötuşu (TAHMİN, Ç-7 açık)",
              "kutle": fmt(kg(A.kaynakli(p), "SD-DK")) + " kg", "olcek": "1:1", "tip": "Kesit resmi"}, n, top)
    S.kaydet(pdf, os.path.join(RESIM, f"SD-DK-03{tip}_kesit_B.png"))


def main():
    yol = os.path.join(RESIM, "SD-DK-03_teknik_resim.pdf")
    with PdfPages(yol) as pdf:
        ma = sayfa_grup(pdf, "A", 1, 5)
        sayfa_kesit_AC(pdf, 2, 5)
        sayfa_kesit_B(pdf, 3, 5, "A")
        mb = sayfa_grup(pdf, "B", 4, 5)
        sayfa_kesit_B(pdf, 5, 5, "B")
    print(yol, "A", round(ma, 3), "B", round(mb, 3))


if __name__ == "__main__":
    assert P.SET_REV == "B", "Bu rev B/2026-12-04 resim seti: rev C geometrisiyle karışmasın → SD_SET_REV=B ile çalıştır (Emre 2026-12-05)"
    main()

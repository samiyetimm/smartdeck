"""SD-SK-MN-00 sürgü mandal grubu — teknik resim seti (A3, ISO). SK-a İÇ R4 (E. Kaya 2026-12-12).
Model: build123d (cad/konsept_senkron/_ks.py, STEP var: cad/cikti/SK-a/A/step/). Görünüşler katı modelin üçgen ağından
VEKTÖR olarak çıkarılır (cad/teknik.py: özellik + siluet kenarı, z-tampon görünürlüğü, düzlem kesiti); FreeCAD TechDraw yok.
Sayfa 1: grup resmi (bilezik + 4 sürgü + kılavuz + yay + pim), 1:1 üç görünüş, A–A kesit 3:1 (sıra A, kilitli), balon + liste.
Sayfa 2: parça resimleri MN-01 (3:1), MN-03 (2:1), B–B kesit (sıra B geri çekik) 3:1, MN-01L/03L farklar, MN-02, MN-07, bilezik
pencere/delik tablosu, kritik toleranslar.
Yerel eksen (resim): X = x − 37,5 (dikme ekseni), Y = y − 37,5, Z = z − z_burun (sürgü yük yüzü = 0). Köşe y0, ünite A.
Çalıştır: python3 cad/resim_SK_MN.py → cad/cikti/SK-a/A/resim/SD-SK-MN-00_teknik_resim.pdf (+ PNG)"""
import os, sys
import numpy as np
CAD = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CAD); sys.path.insert(0, os.path.join(CAD, "konsept_senkron"))
import teknik as TK
import render as RN
from resim import Sayfa, PdfPages
import _ks as K
import calistir as C
from build123d import Pos

OUT = os.path.join(CAD, "cikti", "SK-a", "A", "resim"); os.makedirs(OUT, exist_ok=True)
TARIH = "2026-12-12"
KONTROL = os.environ.get("SD_KONTROL_SKMN", "")          # Kerem tasarım incelemesinde doldurur
DURUM = os.environ.get("SD_DURUM_SKMN", "denetim bekliyor")
TASLAK = "TASLAK — eksik: DK-03 bilezik ayrı parça resmi, ISO 2553 kaynak sembolleri, perçin delikleri (AÇIK)"
REF = "SK-a İÇ R4 · K-79/80/83–88 · a2.7"
H = K.H_ALT                                                # H1010: sıra A taşır (kilitli), sıra B 5 mm geride
DG = K.dikme_geom(H, "A"); ZB = DG["z_burun"]; DU = DG["dis_ust"]
AX = K.D_DIS / 2                                           # dikme ekseni 37,5
BT, DT, TI = K.BILEZIK_T, K.D_T, K.D_T_IC


def fmt(x, n=1):
    s = f"{x:.{n}f}".replace(".", ",")
    return s[:-2] if s.endswith(",0") and n == 1 else s


class Gor:
    def __init__(self, temel, o, s):
        self.r, self.u, self.d = [np.asarray(v, float) for v in temel]; self.o = np.asarray(o, float); self.s = s

    def __call__(self, x, y, z):
        p = np.array([x, y, z], float); return self.o + self.s * np.array([p @ self.r, p @ self.u])

    def f2(self, u, v):
        return self.o + self.s * np.array([u, v])


def ciz_gor(S, aglar, G, temel, gizli=False, kesit=None):
    g = TK.gorunus(aglar, temel, px=max(4.0, 8.0 * G.s), kesit=kesit)
    TK.ciz(S, g, G.f2, G.s, gizli=gizli)
    return g


def ciz_kesit(S, aglar, G, temel, p0, nk, acilar=None):
    ciz_gor(S, aglar, G, temel, kesit=(p0, nk))
    TK.ciz_kesit(S, TK.kesit(aglar, p0, nk, temel), G.f2, acilar)


def notlar(S, x, y, satirlar, h=2.3, baslik="Notlar", ara=3.6):
    S.yazi((x, y), baslik, 3.0, kalin=True)
    for i, s in enumerate(satirlar):
        S.yazi((x, y - ara * (i + 1)), s, h)


def yerel(s):
    return Pos(-AX, -AX, -ZB) * s


def ag(e, tol=0.05):
    a = C.ag(e, tol); return a


# ----------------------------------------------------------------------------------------- model
def grup():
    """y0 köşesinin bilezik + mandal parçaları, yerel eksende. Döner dict ad → Oge (yerel)."""
    og, _ = K.dikmeler(H, "A")
    sec = {}
    for e in og:
        if e.ad.endswith("y0") and (e.grup == "mandal" or e.no == "SD-SK-DK-03"):
            sec[e.ad] = K.Oge(e.ad, e.no, yerel(e.s), e.renk, e.grup, e.malz)
    ref = {e.ad: K.Oge(e.ad, e.no, yerel(e.s), e.renk, e.grup, e.malz) for e in og
           if e.ad in ("dış dikme y0", "iç dikme y0")}
    return sec, ref


def kirp(ogeler, x0, x1, y0, y1, z0, z1):
    b = K.kutu(x0, x1, y0, y1, z0, z1); out = []
    for e in ogeler:
        try:
            r = e.s & b
            if r.volume > 0.01:
                out.append(K.Oge(e.ad, e.no, r, e.renk, e.grup, e.malz))
        except Exception:
            pass
    return out


def tek_surgu(tip, kilitli=True):
    """bağımsız parça (s = x, t = y, z = 0 yük yüzü)."""
    og, b = K.surgu_grubu((0.0, 0.0), (1, 0, 0), 0.0, 0.0, kilitli, tip, "tek")
    return {e.no.split("-")[-1]: e for e in og}, b


def kg(e):
    return e.s.volume * K.RHO[e.malz]


# Görünüş temelleri (r, up, d→bakana): birinci açı, ÖN = −x'ten (kullanıcı tarafı)
V_ON = ((0, -1, 0), (0, 0, 1), (-1, 0, 0))
V_SOL = ((-1, 0, 0), (0, 0, 1), (0, 1, 0))     # +y'den bakış → önün SAĞINA
V_UST = ((0, -1, 0), (1, 0, 0), (0, 0, 1))     # +z'den → önün ALTINA
V_KES = ((1, 0, 0), (0, 0, 1), (0, -1, 0))     # kesit: −y'den bakış, y < düzlem kaldırılır


def antet(S, d, n, top):
    S.yazi((232, 66.5), TASLAK, 2.3, renk="#b00000", kalin=True)
    a = {"rev": "A", "tarih": TARIH, "kontrol": KONTROL, "onay": "— (Sami)", "durum": DURUM, "ref": REF,
         "sayfa": f"{n}/{top}", "cizen": "E. Kaya"}
    a.update(d); S.antet(a)


# ===================================================================================================== sayfa 1
def sayfa1(pdf, png):
    S = Sayfa(); S.cerceve()
    sec, ref = grup()
    A = [ag(e) for e in sec.values()]
    s = 1.0
    GF = Gor(V_ON, (82, 224), s); GL = Gor(V_SOL, (222, 224), s); GT = Gor(V_UST, (82, 86), s)
    ciz_gor(S, A, GF, V_ON); ciz_gor(S, A, GL, V_SOL); ciz_gor(S, A, GT, V_UST)
    zb0, zt0 = DU - 70 - ZB, DU + K.FLANS_T - ZB          # bilezik alt / flanş üstü (yerel)
    e = AX + BT                                            # bilezik dış yarı genişliği 41,5
    S.gorunus_adi((GF(0, 0, 0)[0], 262), "Ön (−x'ten, kullanıcı tarafı)  1:1", 3.6)
    S.gorunus_adi((GL(0, 0, 0)[0] - 10, 262), "Sol (+y'den)  1:1", 3.6)
    S.gorunus_adi((182, 36), "Üst (+z'den)  1:1  (solda)", 3.6)
    # eksenler
    for G, ax in ((GF, "y"), (GL, "x")):
        if ax == "y":
            S.eksen(G(0, 0, zb0 - 4), G(0, 0, zt0 + 4))
            for t in (-K.SUTUN_T, K.SUTUN_T):
                S.eksen(G(0, t, -K.DIS_H - 6), G(0, t, 6))
        else:
            S.eksen(G(0, 0, zb0 - 4), G(0, 0, zt0 + 4))
    S.eksen(GT(0, -e - 5, 0), GT(0, e + 5, 0)); S.eksen(GT(-e - 18, 0, 0), GT(e + 38, 0, 0))
    # --- Ön görünüş ölçüleri
    S.olcu(GF(0, e, zb0), GF(0, -e, zb0), -8, fmt(2 * e), "yatay")
    S.olcu(GF(0, e, zb0), GF(0, e, zt0), 8, fmt(zt0 - zb0), "dusey")
    S.olcu(GF(0, e, DU - ZB), GF(0, e, zt0), 18, fmt(K.FLANS_T), "dusey")
    S.olcu(GF(0, -K.SUTUN_T, 0), GF(0, K.SUTUN_T, 0), 30, "30 ±0,1 (2×15 ±0,1)", "yatay")
    S.olcu(GF(0, -K.SUTUN_T + K.BIL_PEN[0] / 2, -K.BIL_PEN[1]), GF(0, -K.SUTUN_T - K.BIL_PEN[0] / 2, -K.BIL_PEN[1]), -6,
           "22,2 +0,1/0", "yatay", h=2.6)
    S.olcu(GF(0, -e, 0), GF(0, -e, zt0), -10, fmt(zt0), "dusey", h=2.8)
    # gösterge penceresi
    zg1 = DU + K.GOSTERGE["z_ust"] - ZB; zg0 = zg1 - K.GOSTERGE["h"]
    S.olcu(GF(0, K.GOSTERGE["b"] / 2, zg0), GF(0, -K.GOSTERGE["b"] / 2, zg0), -5, fmt(K.GOSTERGE["b"]), "yatay", h=2.6)
    S.olcu(GF(0, -K.GOSTERGE["b"] / 2, zg0), GF(0, -K.GOSTERGE["b"] / 2, zg1), -4, fmt(K.GOSTERGE["h"]), "dusey", h=2.6)
    # --- Sol görünüş ölçüleri (kılavuz çıkıntıları, z konumları)
    xm, xp = -AX - BT - K.KIL_L["dis"], AX + BT + K.KIL_L["ic"]
    S.olcu(GL(xm, 0, zb0), GL(-e, 0, zb0), -8, fmt(K.KIL_L["dis"]), "yatay")
    S.olcu(GL(-e, 0, zb0), GL(e, 0, zb0), -8, fmt(2 * e), "yatay")
    S.olcu(GL(e, 0, zb0), GL(xp, 0, zb0), -8, fmt(K.KIL_L["ic"]), "yatay")
    S.olcu(GL(xm, 0, zb0), GL(xp, 0, zb0), -18, fmt(xp - xm) + " (zarf; uç bandı x −16)", "yatay", h=2.8)
    zk0, zk1 = -K.DIS_H - 0.25 - K.KIL_T, 0.25 + K.KIL_UST_T
    S.olcu(GL(xp, 0, zk0), GL(xp, 0, zk1), -8, fmt(zk1 - zk0), "dusey")
    S.olcu(GL(xp, 0, 0), GL(xp, 0, zk1), -20, fmt(zk1, 2), "dusey", h=2.6)
    S.olcu(GL(xm, 0, zb0), GL(xm, 0, 0), 8, fmt(-zb0), "dusey")
    S.yazi(GL(xm, 0, 0) + [3, 1.0], "Z0", 2.2)
    S.kesit_izi(GT(-e - 16, -K.SUTUN_T, 0) + [0, 0], GT(e + 36, -K.SUTUN_T, 0), "A", (-1, 0))
    S.kesit_izi(GT(-e - 16, K.SUTUN_T, 0) + [0, 0], GT(e + 36, K.SUTUN_T, 0), "B", (1, 0))
    # --- A–A kesit (detay) 3:1 — −x sürgüsü, kilitli
    det = kirp(list(sec.values()) + list(ref.values()), -AX - 17, -AX + 22, -AX, AX, -24, 15)
    s3 = 3.0
    s3 = 2.0
    GK = Gor(V_KES, (142 + (AX + 17) * s3, 120), s3)
    p0 = np.array([0, -K.SUTUN_T, 0.0]); nk = np.array([0, -1.0, 0])
    sira = sorted(det, key=lambda e: e.ad)
    ciz_kesit(S, [ag(e, 0.02) for e in sira], GK, V_KES, p0, nk)
    S.gorunus_adi((182, 62), "A–A (sıra A, kilitli)  2:1", 3.6)
    xo = -AX - BT                                           # bilezik dış yüzü (s = 0)
    S.olcu(GK(xo, 0, 0), GK(xo + K.S_UC, 0, 0), 9, fmt(K.S_UC) + " ±0,1", "yatay", h=2.6)
    S.olcu(GK(xo - (K.KIL_L['dis'] - K.STROK), 0, 0), GK(xo, 0, 0), 9, fmt(K.KIL_L['dis'] - K.STROK), "yatay", h=2.6)
    S.olcu(GK(xo, 0, -K.DIS_H), GK(xo + BT, 0, -K.DIS_H), -7, fmt(BT), "yatay", h=2.6)
    S.olcu(GK(xo - K.KIL_L['dis'], 0, zk0), GK(xo, 0, zk0), -14, fmt(K.KIL_L['dis']), "yatay", h=2.6)
    S.olcu(GK(xo + K.S_UC, 0, -K.BURUN_H + 3), GK(xo + K.S_UC, 0, 0), -8, fmt(K.BURUN_H - 3), "dusey", h=2.4)
    S.olcu(GK(xo + BT + 1, 0, -K.BURUN_H), GK(xo + BT + 1, 0, 0), -3, fmt(K.BURUN_H) + " max", "dusey", h=2.4)
    S.olcu(GK(xo - K.KIL_L['dis'], 0, -K.DIS_H), GK(xo - K.KIL_L['dis'], 0, 0), 6, "16 h11", "dusey", h=2.4)
    S.olcu(GK(xo - K.KIL_L['dis'], 0, 0.25), GK(xo - K.KIL_L['dis'], 0, zk1), 14, fmt(K.KIL_UST_T), "dusey", h=2.4)
    S.kilavuz(GK(xo + K.S_UC - 1.5, 0, -K.BURUN_H + 1.5), (232, 100), "pah 3×45° (tık)", 2.3)
    S.kilavuz(GK(xo + 1.5, 0, -K.DIS_H), (232, 90), "YÜK YATAĞI: bilezik pencere\nalt kenarı 22,2×16,2 +0,1/0", 2.3)
    S.kilavuz(GK(xo + BT + 1.5, 0, -K.DIS_H - 0.6), (232, 79), "dış Al pencere +1/taraf\n(Al'a temas yok)", 2.3)
    S.kilavuz(GK(xo + BT + DT + 0.5 + 2, 0, 1.0), (232, 140), "iç □68×4 pencere 24×11,5\n+0,2/0, üst kenar = Z0", 2.3)
    S.kilavuz(GK(xo - 5, 0, -K.DIS_H / 2), (232, 120), "MN-02 pim Ø3 + MN-07 yay\n(her sürgüde ayrı)", 2.3)
    S.yazi((140, 55), "Ref. (grup dışı): DK-01 □75×3, DK-02 □68×4", 2.0)
    # --- balonlar (ön görünüş + sol)
    bal = [(1, "SD-SK-DK-03", GF(0, -e + 2, zb0 + 12), (32, 196)),
           (2, "SD-SK-MN-01", GF(0, K.SUTUN_T + 6, -3), (28, 244)),
           (3, "SD-SK-MN-03", GF(0, K.SUTUN_T + 12, 10), (28, 256)),
           (4, "SD-SK-MN-01L", GL(xp + 4, 0, -4), (150, 260)),
           (5, "SD-SK-MN-03L", GL(xp + 2, 0, 10), (162, 268)),
           (6, "SD-SK-MN-02", GL(xm + 7, 0, -8), (268, 260)),
           (7, "SD-SK-MN-07", GL(xm + 9, 0, -10), (280, 268))]
    for no, _, p, q in bal:
        S.balon(p, q, no, 4.2)
    # --- parça listesi
    t = {}
    for e in sec.values():
        k = t.setdefault(e.no, [0, 0.0]); k[0] += 1; k[1] += kg(e)
    ad = {"SD-SK-DK-03": ("Bilezik t4 □83 H70+flanş t5", "S355J2"),
          "SD-SK-MN-01": ("Sürgü kısa (−x) 22×16 L19,5", "C45 QT"),
          "SD-SK-MN-03": ("Kılavuz kısa (−x) L12", "S355J2"),
          "SD-SK-MN-01L": ("Sürgü uzun (+x) 22×16 L40,5", "C45 QT"),
          "SD-SK-MN-03L": ("Kılavuz uzun (+x) L33", "S355J2"),
          "SD-SK-MN-02": ("Pim ISO 8734 Ø3×26,5", "A1 (1.4305)"),
          "SD-SK-MN-07": ("Basma yayı d0,7 Dm4,8 L0 12", "EN 10270-1 SH")}
    rows = []
    for no, nm, *_ in bal:
        rows.append([str(no), nm, ad[nm][0], str(t[nm][0]), ad[nm][1], fmt(t[nm][1] * 1000, 0) + " g"])
    top = sum(v[1] for v in t.values())
    rows.append(["", "", "Grup toplamı (köşe başına)", "", "", fmt(top * 1000, 0) + " g"])
    S.tablo(296, 282, [("No", 6), ("Parça no", 23), ("Ad", 43), ("Ad.", 6), ("Malzeme", 22), ("Kütle", 14)],
            rows, h=1.95, sh=4.6, baslik="Parça listesi (balon no)")
    notlar(S, 296, 232, [
        "1. Yük yolu: burun üstü → bilezik pencere ALT kenarı (s 0…4). Kılavuz",
        "   yük taşımaz (yalnız yön + kuyruk tepkisi, üst et 12). K-83/K-84.",
        "2. Karşı yüz sürgüleri bağımsız yaylı (her sürgü kendi MN-07'si).",
        "3. Kademe: iç □ pencere adımı 40 ±0,1, sıra B 20 ±0,1 kaydırmalı (K-79).",
        "4. Sürgü kilitli s 12,5, geri çekik s 7,5, strok 5 (iç □ dış yüzü s 7,5",
        "   + 0,25 min boşluk → pay ≥ 1,0). s = bilezik dış yüzünden.",
        "5. Kılavuz bileziğe köşe kaynağı a3 çevresel (ISO 2553, kaba);",
        "   bilezik dikiş a3 tek dikiş. Kaynak sonrası sıcak daldırma galvaniz",
        "   EN ISO 1461; sürgü C45 QT 28–34 HRC, Zn-Ni 8 µm (galvaniz değil).",
        "6. Bilezik → dış Al bağlantısı: flanş alın yüzüne oturur (aşağı yük);",
        "   kalkma için köşe başına ≥ 2 Ø6 perçin TAHMİN — yeri AÇIK (taslak dışı).",
        "7. Al–çelik temas yüzleri yalıtılır (İ-64, Elif): AÇIK.",
        "8. ET-01 kademe gösterge penceresi 20×18 (ön görünüş): iç □ renk şeridi.",
        "9. Genel tolerans ISO 2768-mK; kırık kenar 0,3×45°. MN-06 bowden ayrı.",
    ], h=2.05, ara=3.25)
    S.tablo(296, 180, [("Kritik ölçü", 44), ("Tolerans", 30), ("Neden", 40)], [
        ["Sürgü kesiti 22 × 16", "h11", "kılavuz 22,5/16,5 +0,2/0"],
        ["Bilezik penceresi 22,2×16,2", "+0,1/0", "yük yatağı"],
        ["Sütun konumu ±15", "±0,1", "K-87, iç □ pencere"],
        ["Burun s 12,5 / geri s 7,5", "±0,1", "K-83/85 tutma, pay"],
        ["Burun yüksekliği 11,3", "0/−0,1", "iç □ pencere 11,5"],
        ["Yük yüzü ⊥ sürgü ekseni", "⊥ 0,05 A", "yük altında açılmaz"],
        ["Teleskop boşluğu DK-01/02", "0,5/taraf, min 0,25", "a2.7 §7"],
    ], h=1.95, sh=4.6, baslik="Kritik toleranslar")
    # izometrik bilgi görünüşü
    iso = os.path.join(OUT, "_iso_SD-SK-MN-00.png")
    RN.sahne([ag(e, 0.1) for e in sec.values()], iso, elev=24, azim=-130, boyut=(5, 4), dpi=160, kenar_aci=30)
    import matplotlib.image as mpimg
    im = mpimg.imread(iso); ih, iw = im.shape[:2]; k = min(70 / iw, 56 / ih)
    S.ax.imshow(im, extent=(150, 150 + iw * k, 182 - 0, 182 + ih * k * 0 + 0.0001), zorder=0) if False else None
    S.ax.imshow(im, extent=(340, 340 + iw * k, 70, 70 + ih * k), zorder=1, interpolation="lanczos")
    S.yazi((342, 70), "izometrik (bilgi, ölçeksiz)", 2.0)
    S.ax.set_xlim(0, 420); S.ax.set_ylim(0, 297)
    antet(S, {"no": "SD-SK-MN-00", "ad": "Sürgü mandal grubu (köşe)", "ek": "bilezik + 4 sürgü + kılavuz + yay + pim · SK-a İÇ R4",
              "malzeme": "S355J2 / C45 QT / yay çeliği", "yuzey": "galvaniz EN ISO 1461 / Zn-Ni (sürgü)",
              "kutle": fmt(top, 3) + " kg", "olcek": "1:1 (A–A 2:1)", "tip": "Grup (montaj) resmi"}, 1, 2)
    S.kaydet(pdf, png)
    return top


# ===================================================================================================== sayfa 2
def sayfa2(pdf, png):
    S = Sayfa(); S.cerceve()
    p, b = tek_surgu("dis", True)
    su = p["01"]; kl = p["03"]; pm = p["02"]; yy = p["07"]
    A = [ag(su, 0.02)]
    s = 3.0
    Lk = K.KIL_L["dis"]; sk = -(Lk - K.STROK); su_L = K.S_UC - sk
    # MN-01: yan görünüş (+y'den bakış → u = −x) yerine sürgü ekseni sağa: r = +x, up = z, d = −y (kesit C–C t = 0)
    GS = Gor(V_KES, (52 - sk * s, 238), s)
    ciz_kesit(S, A, GS, V_KES, np.array([0, 0.0, 0]), np.array([0, -1.0, 0]))
    GT = Gor(((1, 0, 0), (0, 1, 0), (0, 0, 1)), (52 - sk * s, 168), s)      # üst: +z'den, r = x, up = y (birinci açı: ön altında)
    ciz_gor(S, A, GT, ((1, 0, 0), (0, 1, 0), (0, 0, 1)), gizli=True)
    GE = Gor(((0, 1, 0), (0, 0, 1), (-1, 0, 0)), (165, 238), s)             # sol görünüş: −x'ten (kuyruk) → önün SAĞINA
    ciz_gor(S, A, GE, ((0, 1, 0), (0, 0, 1), (-1, 0, 0)), gizli=True)
    S.gorunus_adi((GS(su_L / 2 + sk, 0, 0)[0], 262), "SD-SK-MN-01  C–C (t = 0)  3:1", 3.4)
    S.gorunus_adi((GT(su_L / 2 + sk, 0, 0)[0], 130), "Üst  3:1", 3.2)
    S.gorunus_adi((GE(0, 0, 0)[0], 262), "Sol (kuyruk)  3:1", 3.2)
    S.olcu(GS(sk, 0, 0), GS(K.S_UC, 0, 0), 8, fmt(su_L) + " ±0,1", "yatay", h=2.6)
    S.olcu(GS(sk, 0, -K.DIS_H), GS(BT, 0, -K.DIS_H), -7, fmt(BT - sk), "yatay", h=2.6)
    S.olcu(GS(BT, 0, -K.BURUN_H), GS(K.S_UC - 3, 0, -K.BURUN_H), -7, fmt(K.S_UC - 3 - BT), "yatay", h=2.6)
    S.olcu(GS(K.S_UC - 3, 0, -K.BURUN_H), GS(K.S_UC, 0, -K.BURUN_H), -7, "3", "yatay", h=2.6)
    S.olcu(GS(K.S_UC, 0, -K.DIS_H), GS(K.S_UC, 0, 0), -10, "16 h11", "dusey", h=2.4)
    S.olcu(GS(K.S_UC, 0, -K.BURUN_H), GS(K.S_UC, 0, 0), -18, "11,3 0/−0,1", "dusey", h=2.4)
    S.olcu(GS(K.S_UC, 0, -K.BURUN_H + 3), GS(K.S_UC, 0, 0), -25, "8,3", "dusey", h=2.4)
    S.olcu(GS(sk, 0, -K.DIS_H / 2 - K.DELIK_D / 2), GS(sk, 0, -K.DIS_H / 2 + K.DELIK_D / 2), 6, "Ø6 H12", "dusey", h=2.4)
    S.olcu(GS(sk, 0, 0), GS(sk + K.DELIK_L, 0, 0), 15, "13 (delik derinliği)", "yatay", h=2.4)
    S.olcu(GS(sk, 0, -K.DIS_H / 2 + 1.6), GS(sk + 8, 0, -K.DIS_H / 2 + 1.6), 0.0001 + 13 - (K.DIS_H / 2 - 1.6) - 0.0001 if False else 4,
           "8", "yatay", h=2.2)
    S.kilavuz(GS(sk + 4, 0, -K.DIS_H / 2), (170, 150), "yarık 3,2 +0,1/0 × 8, boydan\n(MN-02 pimi kayar, strok 5)", 2.2)
    S.kilavuz(GS(K.S_UC - 1.5, 0, -K.BURUN_H + 1.5), GS(K.S_UC + 6, 0, -22), "pah 3×45° (tık)", 2.3)
    S.kilavuz(GS(K.S_UC - 3, 0, 0), GS(K.S_UC + 5, 0, 6), "yük yüzü ⊥ 0,05 A, Ra 1,6", 2.3)
    S.yazi(GS(sk, 0, 0) + [-6, 1], "A", 2.8, kalin=True)
    S.olcu(GT(sk, -K.DIS_B / 2, 0), GT(sk, K.DIS_B / 2, 0), 8, "22 h11", "dusey", h=2.4)
    S.olcu(GE(0, -K.DIS_B / 2, -K.DIS_H), GE(0, K.DIS_B / 2, -K.DIS_H), -7, "22 h11", "yatay", h=2.4)
    # MN-03 kılavuz 2:1 (−x, L12)
    s2 = 2.0
    B = [ag(kl, 0.02)]
    zk0, zk1 = -K.DIS_H - 0.25 - K.KIL_T, 0.25 + K.KIL_UST_T
    G1 = Gor(((0, 1, 0), (0, 0, 1), (-1, 0, 0)), (262, 228), s2)            # ön: −x'ten (kuyruk ağzı)
    G2 = Gor(((-1, 0, 0), (0, 0, 1), (0, 1, 0)), (262 + 50 - 0, 228), s2)   # sol: +y'den
    ciz_gor(S, B, G1, ((0, 1, 0), (0, 0, 1), (-1, 0, 0)), gizli=True)
    ciz_gor(S, B, G2, ((-1, 0, 0), (0, 0, 1), (0, 1, 0)), gizli=True)
    wk = K.KIL_IC[0] / 2 + K.KIL_T
    S.gorunus_adi((G1(0, 0, 0)[0] + 10, 262), "SD-SK-MN-03  Ön / Sol  2:1", 3.2)
    S.olcu(G1(0, -wk, zk0), G1(0, wk, zk0), -7, fmt(2 * wk), "yatay", h=2.4)
    S.olcu(G1(0, -K.KIL_IC[0] / 2, zk1 - K.KIL_UST_T), G1(0, K.KIL_IC[0] / 2, zk1 - K.KIL_UST_T), 3, "22,5 +0,2/0", "yatay", h=2.2)
    S.olcu(G1(0, wk, zk0), G1(0, wk, zk1), -7, fmt(zk1 - zk0), "dusey", h=2.4)
    S.olcu(G1(0, -wk, zk0 + K.KIL_T), G1(0, -wk, 0.25), 7, "16,5 +0,2/0", "dusey", h=2.2)
    S.olcu(G1(0, -wk, 0.25), G1(0, -wk, zk1), 18, "12", "dusey", h=2.4)
    S.olcu(G2(-Lk, 0, zk0), G2(0, 0, zk0), -7, fmt(Lk) + " (L: 33)", "yatay", h=2.4)
    sp = sk + 2.0
    S.olcu(G2(0, 0, zk1), G2(sp, 0, zk1), 6, fmt(-sp), "yatay", h=2.4)
    S.cap(G2(sp, 0, -K.DIS_H / 2), K.PIM_D / 2 * s2, "Ø3 H8 (2×)", 60, 10, 2.2)
    # B–B kesit (sıra B, geri çekik) 3:1, grup bağlamında
    sec, ref = grup()
    det = kirp(list(sec.values()) + list(ref.values()), -AX - 17, -AX + 22, -AX, AX, -24, 15)
    GK = Gor(V_KES, (40 + (AX + 17) * 2, 66), 2.0)
    ciz_kesit(S, [ag(e, 0.02) for e in sorted(det, key=lambda e: e.ad)], GK, V_KES, np.array([0, K.SUTUN_T, 0.0]), np.array([0, -1.0, 0]))
    S.gorunus_adi((100, 112), "B–B (sıra B, geri çekik; bu kademede A taşır)  2:1", 3.2)
    xo = -AX - BT
    S.olcu(GK(xo, 0, 0), GK(xo + K.S_CEK, 0, 0), 8, fmt(K.S_CEK) + " ±0,1", "yatay", h=2.4)
    S.olcu(GK(xo + K.S_CEK, 0, 0), GK(xo + BT + DT + 0.5, 0, 0), 15, "pay ≥ 1,0 (boşluk 0,25 min)", "yatay", h=2.2)
    S.olcu(GK(xo - K.KIL_L['dis'], 0, -K.DIS_H - 2.25), GK(xo - K.KIL_L['dis'] + 0, 0, -K.DIS_H - 2.25), -6, "", "yatay") if False else None
    # tablolar
    pmk = kg(pm); yk = kg(yy)
    S.tablo(232, 176, [("Parça", 18), ("Fark / veri", 142), ("Kütle", 14)], [
        ["MN-01L", f"MN-01 ile aynı kesit/burun; boy {fmt(K.KIL_L['ic'] - K.STROK + K.S_UC)} (kuyruk s −28); delik/yarık kuyruğa göre aynı", fmt(kg(tek_surgu('ic')[0]['01L']) * 1000, 0) + " g"],
        ["MN-03L", "MN-03 ile aynı kesit; boy 33, pim deliği arka uçtan 7 (s −26)", fmt(kg(tek_surgu('ic')[0]['03L']) * 1000, 0) + " g"],
        ["MN-02", "Pim ISO 8734 Ø3 m6 × 26,5, A1 paslanmaz; kılavuza sıkı geçme", fmt(pmk * 1000, 1) + " g"],
        ["MN-07", f"Yay EN 10270-1 SH d0,7 Dm4,8 L0 12 n_t 6, kapalı-taşlı; L {fmt(b['Ly_kilitli'])}/4,5; k≈4,7 N/mm TAHMİN", fmt(yk * 1000, 1) + " g"],
    ], h=1.95, sh=4.6, baslik="Varyantlar ve satın alınan parçalar")
    S.tablo(232, 142, [("Delik (DK-03 bilezik)", 40), ("Ölçü", 32), ("Konum (yerel X, Y, Z)", 60), ("Ad.", 8), ("Not", 10)], [
        ["Sürgü yatağı −x", "22,2×16,2 +0,1/0", "X −41,5…−37,5; Y ±15; Z −16,1…+0,1", "2", "A"],
        ["Sürgü yatağı +x", "22,2×16,2 +0,1/0", "X 37,5…41,5; Y ±15; Z −16,1…+0,1", "2", "A"],
        ["ET-01 gösterge", "20×18", "−x yüzü; Y 0; Z −42…−24", "1", ""],
        ["Flanş iç açıklığı", "69,5×69,5", "merkez; Z 24…29", "1", ""],
        ["Dış Al pencere (DK-01)", "24,2×18,2", "sürgü yatağı +1/taraf", "4", "ref"],
    ], h=1.95, sh=4.6, baslik="Delik / pencere tablosu (bilezik SD-SK-DK-03)")
    notlar(S, 232, 104, [
        "MN-01/01L: C45 (1.0503) QT 28–34 HRC, tüm kenarlar 0,3×45° (yük yüzü kenarı 0,5×45°, Deniz: Al temas 21).",
        "Yüzey: Zn-Ni 8 µm EN ISO 19598 (galvaniz değil, ölçü tutması için). Ra 3,2 genel, yük yüzü Ra 1,6.",
        "MN-03/03L: S355J2 lazer kesim + kaynak (ön kenar bileziğe a3) veya dolu blok frezeleme; grup galvanizi sonrası",
        "22,5 / 16,5 kalibre ile kontrol (galvaniz kalınlığı dahil). Pim delikleri galvanizden sonra raybalanır H8.",
        "Genel tolerans ISO 2768-mK. Kritik toleranslar sayfa 1 tablosunda.",
        "Bu sayfa parça resimleri; yük ve emniyet: Deniz 12-12 (ska_r4.py): sürgü eğilme 9,44 / kesme 8,73,",
        "bilezik kenarı −x 4,48, kılavuz üst 7,65, Al pencere 5,79 (K3a). Kaçırma ve çift arıza değerleri analiz/ dizininde.",
    ], h=2.05, ara=3.3)
    antet(S, {"no": "SD-SK-MN-01 / -03", "ad": "Sürgü ve kılavuz (−x), B–B", "ek": "parça resimleri + varyantlar (01L, 03L, 02, 07)",
              "malzeme": "C45 QT / S355J2", "yuzey": "Zn-Ni 8 µm / galvaniz", "kutle": f"{fmt(kg(su), 3)} / {fmt(kg(kl), 3)} kg",
              "olcek": "3:1 (MN-03 2:1)", "tip": "Parça resmi"}, 2, 2)
    S.kaydet(pdf, png)


def main():
    pdf_yol = os.path.join(OUT, "SD-SK-MN-00_teknik_resim.pdf")
    with PdfPages(pdf_yol) as pdf:
        top = sayfa1(pdf, os.path.join(OUT, "SD-SK-MN-00_s1.png"))
        sayfa2(pdf, os.path.join(OUT, "SD-SK-MN-00_s2.png"))
    print(pdf_yol, "grup kütlesi", round(top, 3))


if __name__ == "__main__":
    main()

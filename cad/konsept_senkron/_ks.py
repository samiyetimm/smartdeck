"""Senkron teleskopik konseptler (SK-a/b/c) — ortak yardımcılar. KONSEPT/TASLAK (çizim standardı iddiası yok).
E. Kaya 2026-12-11. Kaynak kararlar: docs/kararlar.md 2026-12-10 (Sami canlı 4 karar), K-62/K-65 (zarf 16/11, çatal açıklıkları).
Eksenler: alt palet üstü z 0, palet x 0…1200 (uzun), y 0…800 (kısa). Ünite A x = 0 ucunda; ünite B = x 600 düzlemine ayna.
Yapı yalnız uç bandında (x −16…0) ve yan bantlarda (y −11…0 / 800…811); yük zarfı palet izinde z 0…H−20 boş (§21/§22).
"""
import os, sys, json
import numpy as np

KS = os.path.dirname(os.path.abspath(__file__))
CAD = os.path.dirname(KS)
sys.path.insert(0, CAD)
import parametreler as P  # noqa: E402
from build123d import (Box, Cylinder, Rectangle, RectangleRounded, Polygon, Plane, Location, Pos, Compound,  # noqa: E402
                       Align, extrude, fillet, mirror, export_step, Axis)

CIKTI = os.path.join(CAD, "cikti")
RHO = {"çelik": 7.85e-6, "Al": 2.70e-6}
MIN = (Align.MIN, Align.MIN, Align.MIN)

# --- ortak konsept parametreleri (TAHMİN; Deniz'in profil önerisi gelince güncellenir) ---------------------------
UC_BANT, YAN_BANT = 16.0, 11.0          # K-65 dış zarf tasarım sınırı (uç / yan)
Z_ZEMIN = -P.PALET_H                    # −144
# R3 (Kerem K-79 / İ-58, Deniz 12-11): pencere adımı 40, iki sıra yarım adım kaydırılmış (sıra A ±y, sıra B ±x) → 20 mm efektif kademe.
# 20 mm ızgarası H1750'yi tutacak şekilde 1010'dan başlar (H1000 → H1010, +10 mm; alternatif 1000…1740).
H_ALT, H_UST = 1010.0, 1750.0
PENCERE_ADIM = 40.0
KADEME = PENCERE_ADIM / 2               # 20 mm efektif → 38 kademe
H_LISTE = [H_ALT + KADEME * i for i in range(int((H_UST - H_ALT) / KADEME) + 1)]
SIRA_A = H_LISTE[0::2]                  # ±y yüzlerindeki dişler bu yüksekliklerde taşır
SIRA_B = H_LISTE[1::2]                  # ±x yüzlerindeki dişler

GALV = (0.70, 0.73, 0.76); GALV_ACIK = (0.80, 0.83, 0.86); GALV_KOYU = (0.55, 0.59, 0.63)
SARI = (0.95, 0.72, 0.05)               # RAL 1023: mandal / bırakma kolu
KIRMIZI = (0.76, 0.07, 0.11)            # RAL 3020: halat / zincir
PIM = (0.30, 0.32, 0.35)
AHSAP, AHSAP_KOYU, TAKOZ = (0.83, 0.68, 0.47), (0.72, 0.56, 0.37), (0.76, 0.60, 0.40)


class Oge:
    def __init__(self, ad, no, s, renk, grup, malz="çelik"):
        self.ad, self.no, self.s, self.renk, self.grup, self.malz = ad, no, s, renk, grup, malz


def kutu(x0, x1, y0, y1, z0, z1):
    return Pos(x0, y0, z0) * Box(x1 - x0, y1 - y0, z1 - z0, align=MIN)


def L_kesit(a, b, t, ri=None):
    """L kesit (köşe orijinde, bacaklar +u (a) ve +v (b)); iç radyüs ri = t, dış ro = 1,5t (EN 10162 soğuk bükülmüş)."""
    ri = t if ri is None else ri
    s = Rectangle(a, b, align=(Align.MIN, Align.MIN)) - Rectangle(a, b, align=(Align.MIN, Align.MIN)).moved(Location((t, t)))
    s = fillet(s.vertices().sort_by_distance((t, t, 0))[0], ri)
    s = fillet(s.vertices().sort_by_distance((0, 0, 0))[0], ri + t)
    return s


def kutu_kesit(b, h, t, ro=None, ri=None):
    """Dikdörtgen boru kesiti b×h×t (EN 10219-2: ro = 2t, ri = t), merkezli."""
    ro = 2 * t if ro is None else ro    # çelik EN 10219-2: ro 2t; Al extrüzyon (EN 755-9) R4: ro = t, ri 0,5
    ri = (t if ro >= 2 * t else 0.5) if ri is None else ri
    return RectangleRounded(b, h, ro) - RectangleRounded(b - 2 * t, h - 2 * t, ri)


def U_kesit(b, h, t):
    """U kesit b (taban) × h (kanat) × t, taban v = 0, açık yüz +v; merkez u = 0."""
    return Rectangle(b, h, align=(Align.CENTER, Align.MIN)) - Rectangle(b - 2 * t, h, align=(Align.CENTER, Align.MIN)).moved(Location((0, t)))


def lama_kesit(b, t):
    return Rectangle(b, t)


def cubuk(p0, p1, kesit, xdir, uzat0=0.0, uzat1=0.0):
    """kesit (yerel XY) p0→p1 doğrultusunda ekstrüzyon. xdir: kesitin yerel u ekseninin dünya yönü."""
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float)
    d = p1 - p0; L = np.linalg.norm(d); d /= L
    x = np.asarray(xdir, float); x = x - d * (x @ d); x /= np.linalg.norm(x)
    o = p0 - d * uzat0
    pl = Plane(origin=tuple(o), x_dir=tuple(x), z_dir=tuple(d))
    return extrude(pl * kesit, L + uzat0 + uzat1)


def silindir(p, eksen, r, L):
    e = np.asarray(eksen, float); e /= np.linalg.norm(e)
    x = np.cross(e, [0, 0, 1.0]) if abs(e[2]) < 0.9 else np.array([1.0, 0, 0])
    pl = Plane(origin=tuple(np.asarray(p, float) - e * L / 2), x_dir=tuple(x), z_dir=tuple(e))
    return pl * Cylinder(r, L, align=(Align.CENTER, Align.CENTER, Align.MIN))


def ayna_y(s):
    return mirror(s, Plane(origin=(0, P.PALET_W / 2, 0), x_dir=(1, 0, 0), z_dir=(0, 1, 0)))


def ayna_x(s):
    return mirror(s, Plane(origin=(P.PALET_L / 2, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0)))


def palet(z_ust=0.0, ad="alt"):
    """EUR palet (EN 13698-1; şartname §2), DD-L8 montajıyla aynı ölçüler."""
    L, W = P.PALET_L, P.PALET_W
    out = []; gen = P.EP_UST_GEN; bos = (W - sum(gen)) / (len(gen) - 1); y = 0.0
    for i, g in enumerate(gen):
        out.append(Oge(f"{ad} palet üst tahta {i+1}", "EUR", kutu(0, L, y, y + g, z_ust - P.EP_UST_T, z_ust), AHSAP, f"palet {ad}", "ahşap"))
        y += g + bos
    z1 = z_ust - P.EP_UST_T
    for i, x in enumerate((0.0, (L - P.EP_ENINE_GEN) / 2, L - P.EP_ENINE_GEN)):
        out.append(Oge(f"{ad} palet enine tahta {i+1}", "EUR", kutu(x, x + P.EP_ENINE_GEN, 0, W, z1 - P.EP_ENINE_T, z1), AHSAP_KOYU, f"palet {ad}", "ahşap"))
    z2 = z1 - P.EP_ENINE_T; k = 0
    for x in (0.0, (L - P.EP_TAKOZ_X) / 2, L - P.EP_TAKOZ_X):
        for y in (0.0, (W - P.EP_TAKOZ_Y) / 2, W - P.EP_TAKOZ_Y):
            k += 1
            out.append(Oge(f"{ad} palet takoz {k}", "EUR", kutu(x, x + P.EP_TAKOZ_X, y, y + P.EP_TAKOZ_Y, z2 - P.EP_TAKOZ_H, z2), TAKOZ, f"palet {ad}", "ahşap"))
    z3 = z2 - P.EP_TAKOZ_H
    ys = [0.0, (W - P.EP_ALT_GEN[1]) / 2, W - P.EP_ALT_GEN[2]]
    for i, (y, g) in enumerate(zip(ys, P.EP_ALT_GEN)):
        out.append(Oge(f"{ad} palet alt tahta {i+1}", "EUR", kutu(0, L, y, y + g, z3 - P.EP_ALT_T, z3), AHSAP_KOYU, f"palet {ad}", "ahşap"))
    return out


# --- ortak elemanlar ---------------------------------------------------------------------------------------------
def L_dikme(ox, oy, a, t, z0, z1, ay=False):
    """Köşe L'si: dış köşe (ox, oy), bacaklar +y (uç bacağı, x düzlemi) ve +x (yan bacak). ay=True: y=800 köşesine ayna."""
    s = Pos(ox, oy, z0) * extrude(L_kesit(a, a, t), z1 - z0)
    return ayna_y(s) if ay else s


def pencereler(s, x0, x1, yc, b, h, zler):
    """uç bacağına (x0…x1 kalınlık) y ekseni yc, genişlik b, yükseklik h pencereler aç (mandal yuvaları)."""
    for z in zler:
        s = s - kutu(x0 - 1, x1 + 1, yc - b / 2, yc + b / 2, z, z + h)
    return s




# =================================================================================================================
# R4 (12-12, E. Kaya): SK-a İÇ. Dikme Al 6082-T6 □75×3 dış / □68×3 iç (Deniz 12-11: H1750 S_b ≥ 3,08; boşluk 0,5/taraf).
# Sürgü mandal grubu SD-SK-MN-00 (K-80 + K-83): yük yolu burun üstü → çelik bilezik pencere ALT KENARI (s 0…3, 0,2 boşluk);
# dış Al pencere bilezikten +1/taraf büyük (Al'a temas yok); kılavuz (MN-03) yalnız yön verir. Strok 5: burun kilitli s 10,5
# (iç □ iç yüzünden 1 içeri), geri çekik s 5,5 (iç □ dış yüzü s 6,5 → pay 1,0). Karşı yüz sürgüleri bağımsız yaylı (MN-07 her
# sürgüde kendi deliğinde, MN-02 tapa pimine dayanır). −x (uç bandı) kılavuz s −13…0 → kilitli yatak 8 + 3 = 11 (K-83 ≥ 11);
# +x (palet içi) kılavuz 33 (K-83), uzun sürgü. Kademe K-79: pencere 24×12, adım 40, iki sıra 20 kaydırmalı (sıra A t −15, B t +15).
# s ekseni: 0 = bilezik dış yüzü, + dikme eksenine doğru; t: yüz düzleminde yatay; z: yukarı.
# =================================================================================================================
D_DIS, D_IC, D_T = 75.0, 68.0, 3.0
YER = {
    "A": dict(px=0.0, py=0.0, dis_yuz="x", z_alt=8.0, L_dis=940.0, L_ic=960.0, bant=(-16.0, 0.0), taban=(0.0, 8.0)),
    "B": dict(px=-78.0, py=4.5, dis_yuz="y", z_alt=-136.0, L_dis=1100.0, L_ic=1100.0, bant=(-81.0, 0.0), taban=(-144.0, -136.0)),
}
BILEZIK_H, BILEZIK_T, FLANS_T = 70.0, 4.0, 5.0   # K-84: t3 → t4   # bilezik bandı 65 + üst flanş t5 (dış boru alın yüzüne oturur) = H75
DIS_B, DIS_H = 22.0, 16.0                # sürgü kesiti t × z (C45 QT, 22 h11 × 16 h11; a2.7 §7)
BURUN_H = 11.3                           # K-84: burun üstü ≤ 11,3 (iç □ penceresi 11,5)
STROK = 5.0
D_T_IC = 4.0                             # iç boru eti (Kerem 12-12: 3 ya da 4, Deniz FEA'sına göre)
S_UC = BILEZIK_T + D_T + 0.5 + D_T_IC + 1.0; S_CEK = S_UC - STROK   # K-85: t_ic 4 → kilitli 12,5 / geri çekik 7,5
KIL_L = {"dis": 12.0, "ic": 33.0}        # kılavuz boyu: dış (uç bandı, −x) / iç (palet içi, +x)
KIL_IC = (22.5, 16.5); KIL_T = 2.0; KIL_UST_T = 12.0   # kılavuz iç t × z (+0,2/0), yan/alt et 2, ÜST et 12 (K-84, kuyruk tepkisi)
BIL_PEN = (22.2, 16.2)                   # bilezik penceresi (sürgüye 0,2 boşluk) — YÜK YATAĞI
AL_PEN_PAY = 1.0                         # dış Al pencere bilezik penceresinden +1/taraf
SUTUN_T = 15.0                           # sıra A t −15, sıra B t +15
PIM_D = 3.0                              # MN-02 yay tapa pimi Ø3 (kılavuz yanaklarından geçer)
DELIK_D, DELIK_L = 6.0, 13.0             # sürgüde yay deliği Ø6 × 13 (kuyruktan)
YAY = dict(d=0.7, Dm=4.8, L0=12.0, n_t=6)  # MN-07 basma yayı (TAHMİN; EN 10270-1 SH)
PENCERE_B, PENCERE_H = 24.0, 11.5        # K-84: h 12 → 11,5 (+0,2/0); adım 40, iki sıra 20 kaydırmalı
HAZ_PAY = 30.0                           # en üst pencere – travers/başlık kaynağı ≥ 30 (Deniz 12-12)
KAP_T = 8.0
GOSTERGE = dict(b=20.0, h=18.0, z_ust=-48.0)   # ET-01 kademe gösterge penceresi (−x yüzü, dis_ust'e göre)
AL = (0.78, 0.80, 0.84); AL_IC = (0.88, 0.90, 0.93); MAVI = (0.10, 0.35, 0.75); PE = (0.12, 0.12, 0.13)
RHO.update({"PE": 0.95e-6, "bowden": 3.0e-6})
RENK_KADEME = [(0.85, 0.10, 0.10), (0.95, 0.55, 0.05), (0.95, 0.85, 0.10), (0.15, 0.60, 0.20), (0.10, 0.35, 0.75), (0.45, 0.20, 0.65), (0.95, 0.95, 0.95), (0.10, 0.10, 0.10)]


def kare_boru(x0, y0, b, t, z0, z1, h=None, ro=None, ri=None):
    h = b if h is None else h
    return Pos(x0 + b / 2, y0 + h / 2, z0) * extrude(kutu_kesit(b, h, t, ro, ri), z1 - z0)


def dikme_geom(H, yer):
    g = YER[yer]; px = g["px"]
    dis_ust = g["z_alt"] + g["L_dis"]
    ic_ust = H - KAP_T
    ic_alt = ic_ust - g["L_ic"]
    z_burun = dis_ust - 24.0              # sürgü yük (üst) yüzü = kilitli pencerenin üst kenarı (R4: −24; H1010'da X lama kılavuz üstünü 1,5 açıkla geçer)
    return dict(px=px, dis_ust=dis_ust, ic_ust=ic_ust, ic_alt=ic_alt, z_pim=z_burun - 46.0, z_burun=z_burun,
                bindirme=dis_ust - ic_alt)


def _yerel(yuz, n, t_off):
    """yüz merkezi (bilezik dış yüzü) + sütun ofseti → (o, n, tv): yerel s, t, z → dünya."""
    n = np.asarray(n, float); tv = np.cross([0, 0, 1.0], n)
    o = np.array([yuz[0], yuz[1], 0.0]) + tv * t_off
    return o, n, tv


def _blok(o, n, tv, s0, s1, t0, t1, z0, z1):
    """yerel kutu (s, t, z aralıkları) → dünya kutusu (eksenler dünya eksenine paralel)."""
    pts = [o + n * s + tv * t + np.array([0, 0, z]) for s in (s0, s1) for t in (t0, t1) for z in (z0, z1)]
    a = np.min(pts, 0); b = np.max(pts, 0)
    return kutu(a[0], b[0], a[1], b[1], a[2], b[2])


def surgu_profil(Lk):
    """sürgü yan profili (s, z−z_burun): kuyruk s = −(Lk−5) kilitliyken; gövde 16 (s ≤ 3, bilezik yatağı), burun 11,5,
    alt yüz pahı 45° (s 7,5 → 10,5), üst yük yüzü düz (z = 0, sürgü eksenine dik)."""
    s_k = -(Lk - STROK)
    bt = BILEZIK_T
    return [(s_k, -DIS_H), (bt, -DIS_H), (bt, -BURUN_H), (S_UC - 3.0, -BURUN_H), (S_UC, -BURUN_H + 3.0), (S_UC, 0.0), (s_k, 0.0)]


def surgu_grubu(yuz, n, t_off, z_b, kilitli, tip, tag):
    """Tek sürgü + kılavuz + tapa pimi + yay (SD-SK-MN-01/02/03/07). tip 'dis' (−x) ya da 'ic' (+x)."""
    o, n, tv = _yerel(yuz, n, t_off)
    Lk = KIL_L[tip]; kay = 0.0 if kilitli else -STROK
    prof = surgu_profil(Lk)
    pl = Plane(origin=tuple(o + n * kay + np.array([0, 0, z_b]) + tv * DIS_B / 2), x_dir=tuple(n), z_dir=tuple(-tv))   # yerel y = +z
    s = extrude(pl * Polygon(*prof, align=None), DIS_B)
    s_k = prof[0][0] + kay
    # yay deliği Ø6 × 13 kuyruktan + tapa pimi yarığı (t boyunca, z merkezde, s 0…8 kuyruktan)
    zc = z_b - DIS_H / 2
    s = s - silindir(o + n * (s_k + DELIK_L / 2) + np.array([0, 0, zc]), n, DELIK_D / 2, DELIK_L)
    s = s - _blok(o, n, tv, s_k - 0.1, s_k + 8.0, -DIS_B, DIS_B, zc - PIM_D / 2 - 0.1, zc + PIM_D / 2 + 0.1)
    s_pim = -(Lk - STROK) + 2.0          # pim, kilitli kuyruktan 2 içeride (geri çekikte 7)
    pim = silindir(o + n * s_pim + np.array([0, 0, zc]), tv, PIM_D / 2, KIL_IC[0] + 2 * KIL_T)
    # yay: pim yüzü (s_pim + 1,5) → delik dibi
    s_dip = s_k + DELIK_L; Ly = s_dip - (s_pim + PIM_D / 2)
    yay = silindir(o + n * (s_pim + PIM_D / 2 + Ly / 2) + np.array([0, 0, zc]), n, (YAY["Dm"] + YAY["d"]) / 2, Ly) - \
        silindir(o + n * (s_pim + PIM_D / 2 + Ly / 2) + np.array([0, 0, zc]), n, (YAY["Dm"] - YAY["d"]) / 2, Ly + 1)
    # kılavuz: dikdörtgen kutu (iç 22,5 × 16,5, et 2), s −Lk…0, bilezik dış yüzüne kaynaklı; üstte bowden ucu yarığı
    zi0, zi1 = z_b - DIS_H - 0.25, z_b + 0.25
    kil = _blok(o, n, tv, -Lk, 0.0, -KIL_IC[0] / 2 - KIL_T, KIL_IC[0] / 2 + KIL_T, zi0 - KIL_T, zi1 + KIL_UST_T) - \
        _blok(o, n, tv, -Lk - 1, 1.0, -KIL_IC[0] / 2, KIL_IC[0] / 2, zi0, zi1)
    return [Oge(f"sürgü {tag}", "SD-SK-MN-01" if tip == "dis" else "SD-SK-MN-01L", s, SARI, "mandal"),
            Oge(f"yay tapa pimi {tag}", "SD-SK-MN-02", pim, PIM, "mandal"),
            Oge(f"kılavuz {tag}", "SD-SK-MN-03" if tip == "dis" else "SD-SK-MN-03L", kil, GALV, "mandal"),
            Oge(f"basma yayı {tag}", "SD-SK-MN-07", yay, KIRMIZI, "mandal")], dict(Ly_kilitli=round(Ly, 2), s_kuyruk=round(s_k, 2))


def _pencere_kes(o, n, tv, t_off, z0, z1, s0, s1, b):
    return _blok(o, n, tv, s0, s1, t_off - b / 2, t_off + b / 2, z0, z1)


def dikmeler(H, yer, kanca_acik=False):
    """İki köşe dikmesi (y 0 ve ayna y 800): dış □75×3 + iç □68×3 + başlık + taban + çelik bilezik (flanşlı) + köşe başına
    4 sürgü (−x yüzünde 2: uç bandı, kısa; +x yüzünde 2: palet içi, uzun) + ET-01 gösterge penceresi. Her kademede aynı sıranın
    karşı yüzlerdeki 2 sürgüsü taşır; öbür sıranın 2 sürgüsü iç boru cidarına yaslanıp 5 mm geride bekler."""
    g = YER[yer]; d = dikme_geom(H, yer); px, py = d["px"], g["py"]
    out = []
    xc = px + D_DIS / 2; yc = py + D_DIS / 2
    zb = d["z_burun"]; du = d["dis_ust"]
    o_ = (D_DIS - D_IC) / 2
    bt = BILEZIK_T
    sira_tasiyan = "A" if any(abs(H - h) < 1e-6 for h in SIRA_A) else ("B" if any(abs(H - h) < 1e-6 for h in SIRA_B) else "-")
    yuzler = [((px - bt, yc), (1, 0, 0), "dis", "−x"), ((px + D_DIS + bt, yc), (-1, 0, 0), "ic", "+x")]
    bilgi = {}
    for ay in (False, True):
        f = ayna_y if ay else (lambda s: s)
        tag = "y800" if ay else "y0"
        dis = kare_boru(px, py, D_DIS, D_T, g["z_alt"], du, ro=D_T)          # Al extrüzyon ro = t (K-87: pencere kenarı radyüs teğetinden ≥ 1)
        ic = kare_boru(px + o_, py + o_, D_IC, D_T_IC, d["ic_alt"], d["ic_ust"], ro=D_T_IC)
        bil = kare_boru(px - bt, py - bt, D_DIS + 2 * bt, bt, du - BILEZIK_H, du, ro=D_T + bt, ri=D_T)   # iç radyüs = dış Al ro
        fl = kutu(px - bt, px + D_DIS + bt, py - bt, py + D_DIS + bt, du, du + FLANS_T) - \
            kutu(px + o_ - 0.75, px + o_ + D_IC + 0.75, py + o_ - 0.75, py + o_ + D_IC + 0.75, du - 1, du + FLANS_T + 1)
        bil = bil + fl
        mandal = []
        for yuz, n, tip, nm in yuzler:
            o, nn, tv = _yerel(yuz, n, 0.0)
            for sira, t_off in (("A", -SUTUN_T), ("B", SUTUN_T)):
                kil = (not kanca_acik) and sira == sira_tasiyan
                # bilezik penceresi (yatak, 22,2 × 16,2) ve dış Al pencere (+1/taraf)
                bil = bil - _pencere_kes(o, nn, tv, t_off, zb - BIL_PEN[1] + 0.1, zb + 0.1, -0.5, bt + 0.5, BIL_PEN[0])
                dis = dis - _pencere_kes(o, nn, tv, t_off, zb - BIL_PEN[1] - AL_PEN_PAY + 0.1, zb + AL_PEN_PAY + 0.1, bt - 0.5, bt + D_T + 0.5, BIL_PEN[0] + 2 * AL_PEN_PAY)
                og, b_ = surgu_grubu(yuz, n, t_off, zb, kil, tip, f"{sira}{nm} {tag}")
                mandal += og; bilgi[f"{tip}"] = b_
        # iç boru pencereleri (iki sıra, ±x yüzleri): kademe Hk kilitliyken pencere üst kenarı = z_burun
        for sira, Hs, t_off in (("A", SIRA_A, -SUTUN_T), ("B", SIRA_B, SUTUN_T)):
            for Hk in Hs:
                zt = zb + (H - Hk)
                if not (d["ic_alt"] + 20 < zt - PENCERE_H and zt < d["ic_ust"] - KAP_T - HAZ_PAY - 4):
                    continue
                for yuz, n, tip, nm in yuzler:
                    o, nn, tv = _yerel(yuz, n, 0.0)
                    ic = ic - _pencere_kes(o, nn, tv, t_off, zt - PENCERE_H, zt, bt + D_T + 0.5 - 1, bt + D_T + 0.5 + D_T_IC + 1, PENCERE_B)
        # ET-01 gösterge penceresi (−x yüzü, bilezik + dış Al) + iç boruda kademe renk şeritleri (boya, 0,2 mm sembolik)
        o, nn, tv = _yerel(yuzler[0][0], yuzler[0][1], 0.0)
        zg1 = du + GOSTERGE["z_ust"]; zg0 = zg1 - GOSTERGE["h"]
        bil = bil - _pencere_kes(o, nn, tv, 0.0, zg0, zg1, -0.5, bt + 0.5, GOSTERGE["b"])
        dis = dis - _pencere_kes(o, nn, tv, 0.0, zg0, zg1, bt - 0.5, bt + D_T + 0.5, GOSTERGE["b"])
        zgm = (zg0 + zg1) / 2
        ser = None
        for i, Hk in enumerate(H_LISTE):
            z = zgm + (H - Hk)
            if zg0 - 30 < z < zg1 + 30 and z - 3 > d["ic_alt"]:
                q = _pencere_kes(o, nn, tv, 0.0, z - 3, z + 3, bt + D_T + 0.3, bt + D_T + 0.5, 7.0)
                out.append(Oge(f"kademe şeridi {i + 1} {tag}", "SD-SK-ET-01", f(q), RENK_KADEME[(i // 5) % 8], "dikme", "PE"))
        kap = kutu(px, px + D_DIS, py, py + D_DIS, H - KAP_T, H)
        tab = kutu(px, px + D_DIS + 5, 0, D_DIS + 5, *g["taban"])
        out += [Oge(f"dış dikme {tag}", "SD-SK-DK-01", f(dis), AL, "dikme", "Al"),
                Oge(f"iç dikme {tag}", "SD-SK-DK-02", f(ic), AL_IC, "dikme", "Al"),
                Oge(f"bilezik {tag}", "SD-SK-DK-03", f(bil), GALV, "dikme"),
                Oge(f"başlık {tag}", "SD-SK-DK-04", f(kap), GALV_KOYU, "dikme"),
                Oge(f"taban {tag}", "SD-SK-DK-05", f(tab), GALV_KOYU, "dikme")]
        out += [Oge(e.ad, e.no, f(e.s), e.renk, e.grup, e.malz) for e in mandal]
    return out, {**d, "dis_yuzu": g["dis_yuz"], "sira_tasiyan": sira_tasiyan, "surgu": bilgi}


def eksik_kalemler(H, yer):
    """İ-59 kaba bloklar (R4): taban pençesi (DK-06), üst başlık pençesi (DK-07), bowden kılıfı + halka (MN-06, yol rezervi),
    uç tapaları (TP-01). Hepsi TAHMİN ölçü; işlev ve yer gösterir."""
    d = dikme_geom(H, yer); px = d["px"]; du = d["dis_ust"]
    out = []
    for ay in (False, True):
        f = ayna_y if ay else (lambda s: s)
        tag = "y800" if ay else "y0"
        # taban pençesi: L lama t4, palet uç (x −4…0) ve yan (y −4…0) yüzlerinden üst tahta alın yüzünü kavrar (z −22…8)
        pen = kutu(-4, 0, -4, 80, -P.EP_UST_T, 8) + kutu(-4, 30, -4, 0, -P.EP_UST_T, 8)   # yan bacak x ≤ 30 (çapraz kol alt ucu)   # yalnız üst tahta kalınlığı (22)
        out.append(Oge(f"taban pençesi {tag}", "SD-SK-AY-01", f(pen), GALV_KOYU, "dikme"))
        # üst başlık pençesi: L lama t4 H25 başlığın −x ve −y kenarında yukarı (üst paletin köşe bloğunu ortalar)
        ub = kutu(-4, 0, -4, 75, H - 8, H + 25) + kutu(-4, 75, -4, 0, H - 8, H + 25)
        out.append(Oge(f"üst başlık pençesi {tag}", "SD-SK-DK-07", f(ub), GALV_KOYU, "dikme"))
        # bowden kılıfı Ø5 (yol rezervi, kaba, R4): yalnız STATİK parçalar arasında (bilezik y0 ↔ bilezik y800) → boy H'den
        # bağımsız, gevşek halka yok. Yol: bilezik altı −y yan bandı (y −10…−5) aşağı → z −7 (palet üst tahtası alın yüzü hizası,
        # X'in altında) uç bandı boyunca (x −13,5…−8,5) → karşı köşe. Tetik (MN-08) y0 bileziğinin −y yüzünde, el yüksekliği ≈ 900.
        if not ay:
            segs = [((32.5, -7.5, du - 70), (32.5, -7.5, -7.0)), ((32.5, -7.5, -7.0), (-11.0, -7.5, -7.0)),
                    ((-11.0, -7.5, -7.0), (-11.0, P.PALET_W + 7.5, -7.0)), ((-11.0, P.PALET_W + 7.5, -7.0), (32.5, P.PALET_W + 7.5, -7.0)),
                    ((32.5, P.PALET_W + 7.5, -7.0), (32.5, P.PALET_W + 7.5, du - 66))]
            bw = None
            for a_, b_ in segs:
                a_, b_ = np.array(a_, float), np.array(b_, float)
                c = silindir((a_ + b_) / 2, b_ - a_, 2.5, np.linalg.norm(b_ - a_) + 5.0)
                bw = c if bw is None else bw + c
            out.append(Oge("bowden kılıfı (statik yol)", "SD-SK-MN-06", bw, (0.15, 0.15, 0.15), "senkron", "bowden"))
            out.append(Oge("bırakma tetiği (bilezikte)", "SD-SK-MN-08", kutu(15, 50, -10.5, -4.5, du - 92, du - 70), KIRMIZI, "senkron"))
        out.append(Oge(f"bowden terazisi {tag}", "SD-SK-MN-06T", f(kutu(-15.0, -6.0, 20, 58, du - 46, du - 43)), GALV, "senkron"))
    return out


# --- X (uç düzlemi, iki katman) ---------------------------------------------------------------------------------------
# A (bantta 16 mm): yalnız çekme alan teleskop kayış U 40×6×1,5 + lama 34×2,5, boyu kilitli (Deniz 12-11 (1)).
# B (bant 70 mm): Al □35×2 dış / □30×2 iç teleskop, boyu kilitli (Deniz: □35×2 kesişimde pimliyse; pimsiz □45×2).
XU = (40.0, 6.0, 1.5); XL = (34.0, 3.0)   # R4: lama 34×3 (Deniz 12-11 S 2,05 → 34×3)
XB = (35.0, 30.0, 2.0)
X_BOY = 1060.0
X_Y = {"A": (45.0, 755.0), "B": (95.0, 705.0)}
X_DZ = {"A": 15.0, "B": 45.0}   # üst X ucu H − dz (B: ▭100 traversin altında)   # R3: A'da X ucu dikmenin önünde, eksenden 12,5 (Deniz ≤ 20); B'de dikme düzleminde → 62 (AÇIK)


def x_kayislari(H, yer, y_alt=None, y_ust=None, z_alt=None, dz_ust=None, XU=XU, XL=XL, kat=None):
    g = YER[yer]; b0 = g["bant"][0]
    y_alt = X_Y[yer][0] if y_alt is None else y_alt; y_ust = X_Y[yer][1] if y_ust is None else y_ust
    dz_ust = X_DZ[yer] if dz_ust is None else dz_ust
    if z_alt is None:
        z_alt = 30.0 if yer == "A" else -20.0
    kal = XU[1] if yer == "A" else XB[0]
    if kat is None:
        kat = [(b0 + 0.5, b0 + 0.5 + kal), (b0 + 1.0 + kal, b0 + 1.0 + 2 * kal)]
    out = []
    for i, (xa, xb) in enumerate(kat):
        xm = (xa + xb) / 2
        ya, yu = (y_alt, y_ust) if i == 0 else (P.PALET_W - y_alt, P.PALET_W - y_ust)
        p0, p1 = np.array([xm, ya, z_alt]), np.array([xm, yu, H - dz_ust])
        Ltop = np.linalg.norm(p1 - p0); dvec = (p1 - p0) / Ltop
        ex = np.cross([1.0, 0, 0], dvec)
        if yer == "A":
            dis = cubuk(p0, p0 + dvec * X_BOY, U_kesit(XU[0], XU[1], XU[2]).moved(Location((0, -XU[1] / 2))), ex)
            ic = cubuk(p1 - dvec * X_BOY, p1, lama_kesit(XL[0], XL[1]), ex)
            adlar = ("dış U", "iç lama", "SK-XK-01", "SK-XK-02", GALV, GALV_ACIK, "çelik")
        else:
            dis = cubuk(p0, p0 + dvec * X_BOY, kutu_kesit(XB[0], XB[0], 2.0), ex)
            ic = cubuk(p1 - dvec * X_BOY, p1, kutu_kesit(XB[1], XB[1], 2.0), ex)
            adlar = ("dış □35×2", "iç □30×2", "SK-XB-01", "SK-XB-02", AL, AL_IC, "Al")
        out += [Oge(f"X{i+1} {adlar[0]}", adlar[2], dis, adlar[4], "X", adlar[6]),
                Oge(f"X{i+1} {adlar[1]}", adlar[3], ic, adlar[5], "X", adlar[6]),
                Oge(f"X{i+1} alt pim", "SK-PM-10", silindir(p0 + dvec * 15, (1, 0, 0), 5.0, kal), PIM, "X"),
                Oge(f"X{i+1} üst pim", "SK-PM-10", silindir(p1 - dvec * 15, (1, 0, 0), 5.0, kal), PIM, "X")]
    L = float(np.hypot(y_ust - y_alt, H - dz_ust - z_alt))
    return out, {"X_boy_pim_pim": round(L, 1), "X_bindirme": round(2 * X_BOY - L, 1), "X_kesit": "U40×6×1,5+lama 34×3 (çekme)" if yer == "A" else "Al □35×2/□30×2"}


def kulak(x0, x1, y0, y1, z0, z1, ad, grup="X"):
    return Oge(ad, "SK-KU-01", kutu(x0, x1, y0, y1, z0, z1), GALV, grup)


def x_kulaklari(H, yer, hareketli_ad="travers", y_alt=None, y_ust=None, dz_ust=None, xk=None):
    y_alt = X_Y[yer][0] if y_alt is None else y_alt; y_ust = X_Y[yer][1] if y_ust is None else y_ust
    dz_ust = X_DZ[yer] if dz_ust is None else dz_ust
    """X uç kulakları t3: alt (dış dikmeye sabit) ve üst (hareketli: travers ya da iç dikme başlığı). A: X katmanlarının
    palete bakan tarafında (bant içinde); B: X katmanları arasında değil, dikme +y yüzünden çıkan çift kulak (TAHMİN)."""
    g = YER[yer]; b0 = g["bant"][0]
    kal = XU[1] if yer == "A" else XB[0]
    xk0 = b0 + 1.0 + 2 * kal + 0.3; xk1 = min(xk0 + 3.0, 0.0)
    if yer == "B":
        xk0, xk1 = b0 + 0.5 - 3.3, b0 + 0.2   # dış kat önünde (zarf −73,8 → B zarfı ≈ 74 TAHMİN)
    if xk is not None:
        xk0, xk1 = xk
    z_alt = 30.0 if yer == "A" else -20.0
    out = []
    for ay in (False, True):
        f = ayna_y if ay else (lambda s: s)
        t = "y800" if ay else "y0"
        out.append(Oge(f"X alt kulak {t}", "SK-KU-01", f(kutu(xk0, xk1, min(5.0, y_alt - 25), y_alt + 20, z_alt - 18, z_alt + 25)), GALV, "X"))
        out.append(Oge(f"X üst kulak {t} ({hareketli_ad})", "SK-KU-02", f(kutu(xk0, xk1, y_ust - 20, min(y_ust + 20, P.PALET_W - 5), H - dz_ust - 20, H - 8)), GALV, "X"))
    return out


# --- kollar (Deniz R2: dikmeden dikmeye) ------------------------------------------------------------------------------
# yatay kol: ünite A dikme tepesi (y 0) → ünite B dikme tepesi; Al teleskop □40×20×2 dış / 34×16×2 iç (z H−20…H, palet izinde)
# çapraz kol: ünite A dikme altı (y 800) → ünite B dikme tepesi (y 800); yan bantta (y 801…809) çekme lamaları (U40×8×1,5 + lama 34×3)
KOL_Y = (100.0, 20.0, 2.5)      # R3: Al ▭100×20×2,5 tek parça (Deniz)
KOL_U = (40.0, 8.0, 1.5); KOL_L = (34.0, 3.0)
KOL_BOY = {"A": 1080.0, "B": 1150.0}   # A: katlı en uzun ≤ 1150; B: H1750 bindirme ≥ 140


def kollar(H, yer, katli=False, x_bas=None):
    """R3 (Deniz 12-11, İ-57): yatay kol Al ▭100×20×2,5 TEK PARÇA dikme tepesi → karşı dikme tepesi (K4x'te ≈ 4 kN basınç;
    ▭40×20 teleskop α 1,67 RED), z H−20…H. Not: Sami (1) 'bütün elemanlar teleskopik' — yatay kolun boyu H ile değişmez,
    teleskop yalnız katlamak içindi; Deniz rijit istiyor → Kerem/Sami'ye açık soru.
    Çapraz kol: dikme altı → karşı dikme tepesi, yan bantta çekme lamaları; alt düğüm dikme ekseninden 20 mm (Deniz ≤ 20)."""
    d = dikme_geom(H, yer); px = d["px"]
    x0 = px + D_DIS + 1.0 if x_bas is None else x_bas   # yatay kol ucu (dikme +x yüzü ya da travers ucu)
    x_karsi = P.PALET_L - x0                    # karşı ünitede aynı düğüm
    b_, h_, t_ = KOL_Y
    out = []
    if not katli:
        a = kutu(x0, x_karsi, 3.0, 3.0 + b_, H - h_, H)
        a = a - kutu(x0 - 1, x_karsi + 1, 3.0 + t_, 3.0 + b_ - t_, H - h_ + t_, H - t_)
        a = a - kutu(x0 - 1, x0 + 20, 3.0, 3.0 + b_, H - h_ - 1, H - h_ + t_ + 0.5) if False else a
    else:                                       # dikme tepesindeki menteşede aşağı katlanır (+x dişinin önünde)
        # ortada rijit ek (kilitli menteşe/manşon, TAHMİN): iki yarım katlı boy ≈ Lk/2 → katlı en uzunu belirlemez
        xf = px + D_DIS + BILEZIK_T + KIL_L["ic"] + 3.0   # R4: +x kılavuzun (33) önünde
        Lk = (x_karsi - x0) / 2
        a = kutu(xf, xf + h_, 3.0, 3.0 + b_, H - 20 - Lk, H - 20)
        a = a - kutu(xf + t_, xf + h_ - t_, 3.0 + t_, 3.0 + b_ - t_, H - 21 - Lk, H - 19)
        a2 = kutu(xf + h_ + 1, xf + 2 * h_ + 1, 3.0, 3.0 + b_, H - 20 - Lk, H - 20)
        a = a + (a2 - kutu(xf + h_ + 1 + t_, xf + 2 * h_ + 1 - t_, 3.0 + t_, 3.0 + b_ - t_, H - 21 - Lk, H - 19))
    out.append(Oge("yatay kol ▭100×20×2,5", "SK-KL-01", a, AL, "kol", "Al"))
    z0 = 18.0 if yer == "A" else -20.0   # R4 (K-87 a): 40 → 18, katlı en uzun ≤ 1150
    KB = KOL_BOY[yer]
    xa = px + D_DIS / 2 + 20.0         # alt düğüm dikme ekseninden 20 mm (Deniz R3 ≤ 20)
    yk = P.PALET_W + 1 + KOL_U[1] / 2
    p0 = np.array([xa, yk, z0])
    teta = np.deg2rad(3.0)             # katlıyken 3° eğik: dikmenin −y (sıra A) dişini 20 mm açıkla geçer
    p1 = np.array([P.PALET_L - xa, yk, H - 30.0]) if not katli else p0 + (KB + 30.0) * np.array([np.sin(teta), 0, np.cos(teta)])
    L = np.linalg.norm(p1 - p0); dv = (p1 - p0) / L
    ex = np.cross([0, 1.0, 0], dv)
    U = cubuk(p0, p0 + dv * KB, U_kesit(KOL_U[0], KOL_U[1], KOL_U[2]).moved(Location((0, -KOL_U[1] / 2))), ex)
    lam = cubuk(p1 - dv * KB, p1, lama_kesit(KOL_L[0], KOL_L[1]), ex)
    out += [Oge("çapraz kol dış U", "SK-KL-03", U, GALV, "kol"), Oge("çapraz kol iç lama", "SK-KL-04", lam, GALV_ACIK, "kol"),
            Oge("çapraz kol alt pim", "SK-PM-10", silindir(p0 + dv * 15, (0, 1, 0), 5.0, 10), PIM, "kol")]
    Lc = float(np.hypot(P.PALET_L - 2 * xa, H - 30 - z0))
    return out, {"capraz_pim_pim": round(Lc, 1), "capraz_bindirme": round(2 * KB - Lc, 1), "yatay_kol_boy": round(x_karsi - x0, 1),
                 "capraz_kacik_mm": 20.0}


def unite_B(ogeler):
    """Ünite B = ünite A'nın (600, 400) çevresinde 180° döndürülmüşü (özdeş üniteler)."""
    ax = Axis((P.PALET_L / 2, P.PALET_W / 2, 0), (0, 0, 1))
    return [Oge(e.ad + " (B)", e.no, e.s.rotate(ax, 180), e.renk, e.grup, e.malz) for e in ogeler]

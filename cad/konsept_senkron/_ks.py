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


def kutu_kesit(b, h, t):
    """Dikdörtgen boru kesiti b×h×t (EN 10219-2: ro = 2t, ri = t), merkezli."""
    return RectangleRounded(b, h, 2 * t) - RectangleRounded(b - 2 * t, h - 2 * t, t)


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
# 12-11 R1 (Deniz ACİL + Kerem KARAR): 16/11 bandında teleskop L dikme RED (R0: L60/52×4 S_b 0,80…1,02; L100×5 1,83).
# Dikme = Al 6082-T6 kapalı □65×3 dış / □58×3 iç (boşluk 0,5/taraf). İki yerleşim:
#   "A" köşe İÇİ cep 70×70 (dikme x 0…65, y 0…65, palet üstünde z 0'dan; dış zarf 16/11 korunur → 66 palet; yük köşe kolonu kadar kısalır)
#   "B" uçta DIŞARIDA (dikme x −67,5…−2,5, y 0…65, zemin z −144'ten; yük kenara kadar; uç zarfı 70 → dorse 60 palet)
# R2 (Deniz 12-11 konsept_senkron.md): mandal = çelik blok diş ≥ 22×10 (C45 QT) çelik bilezikte, köşe başına 2 diş (karşı yüzler),
# pencere h 12, adım 50 (p ≥ 40), köşe R ≥ 3; kollar dikmeden dikmeye (yatay: tepe–tepe; çapraz: alt–karşı tepe).
# =================================================================================================================
D_DIS, D_IC, D_T = 65.0, 58.0, 3.0
YER = {
    "A": dict(px=0.0, py=0.0, dis_yuz="x", z_alt=8.0, L_dis=940.0, L_ic=960.0, bant=(-16.0, 0.0), taban=(0.0, 8.0)),
    "B": dict(px=-68.0, py=4.5, dis_yuz="y", z_alt=-136.0, L_dis=1100.0, L_ic=1100.0, bant=(-71.0, 0.0), taban=(-144.0, -136.0)),
}
BILEZIK_H, BILEZIK_T = 70.0, 3.0         # çelik bilezik (diş yükü Al cidara değil bileziğe; Kerem/Deniz 12-11)
DIS_B, DIS_H = 22.0, 10.0                # çelik diş genişlik (x) × yük yüksekliği (z) (Deniz R2: ≥ 22×10 C45 QT)
PENCERE_B, PENCERE_H = 24.0, 12.0        # iç borudaki yuva (x × z), adım KADEME; köşe R3 (modelde keskin)
KAP_T = 8.0                              # iç boru başlık plakası (üst palet bloğu buna oturur)
AL = (0.78, 0.80, 0.84); AL_IC = (0.88, 0.90, 0.93)


def kare_boru(x0, y0, b, t, z0, z1, h=None):
    h = b if h is None else h
    return Pos(x0 + b / 2, y0 + h / 2, z0) * extrude(kutu_kesit(b, h, t), z1 - z0)


def dikme_geom(H, yer):
    g = YER[yer]; px = g["px"]
    dis_ust = g["z_alt"] + g["L_dis"]
    ic_ust = H - KAP_T
    ic_alt = ic_ust - g["L_ic"]
    z_pim = dis_ust - 60.0                # diş pimi (bilezik içinde)
    z_burun = z_pim + 46.0                # diş üst (yük) yüzü = pencere üst kenarı (kilitli)
    return dict(px=px, dis_ust=dis_ust, ic_ust=ic_ust, ic_alt=ic_alt, z_pim=z_pim, z_burun=z_burun,
                bindirme=dis_ust - ic_alt)


def kanca(yuz, n, z_pim, acik=False, merkez=None):
    """Yaylı sürgü diş (çelik blok C45 QT, kesit 22 (genişlik) × 16 (z), burun yük yüksekliği 10; Deniz R2 ≥ 22×10).
    R3 (12-11): döner kanca yerine öteleme sürgüsü — döner kancanın geri çekilince sırtı 6,5 mm dışarı çıkıp yan bandı (11)
    aşıyordu; sürgü yalnız n doğrultusunda 7 mm kayar. Yük düz üst yüze dik (kayma yönüne dik) → yük altında açılamaz;
    alt yüz pahlı → iç boru kalkarken pencere alt kenarı sürgüyü iter, sonraki pencerede yay 'tık'. Bas-tut: sürgü sırtındaki
    kulp bowdenle dışarı çekilir. yuz: bilezik dış yüzünde dişin ortası (x, y); n: içeri doğru birim vektör."""
    prof = Polygon((-5, 32), (0, 32), (13, 36.5), (13, 46), (-5, 46), (-5, 32), align=None)   # iç cidarda burun yüksekliği ≤ 11,8 < pencere 12
    n = np.asarray(n, float); up = np.array([0, 0, 1.0]); zd = np.cross(n, up)
    kay = -7.0 if acik else 0.0
    o = np.array([yuz[0], yuz[1], z_pim]) - zd * DIS_B / 2 + n * kay
    pl = Plane(origin=tuple(o), x_dir=tuple(n), z_dir=tuple(zd))
    k = extrude(pl * prof, DIS_B)
    # kılavuz yuvası (bileziğe kaynaklı U: iki yan + üst, t3; sürgü 0,5 boşlukla içinde) + yay tapası (pim)
    kul = []
    yz = np.array([yuz[0], yuz[1], 0.0])
    for sg in (-1, 1):
        c = yz + zd * sg * (DIS_B / 2 + 2.0) - n * 5.0
        if merkez is not None and np.linalg.norm(c[:2] - merkez) < np.linalg.norm(yz[:2] - merkez):
            continue            # yüzün ortasındaki ortak kılavuz plakası komşu sürgüde (tek plaka)
        a = np.abs(zd) * 1.5 + np.abs(n) * 5.0
        kul.append(kutu(c[0] - a[0], c[0] + a[0], c[1] - a[1], c[1] + a[1], z_pim + 28, z_pim + 50))
    yon_dis = 0.0 if merkez is None else np.sign(np.dot(yz[:2] - merkez, zd[:2]))
    c = yz - n * 5.0 + zd * yon_dis * 1.0
    a = np.abs(zd) * (DIS_B / 2 + 2.5 - (1.0 if merkez is not None else -1.0)) + np.abs(n) * 5.0
    ust = kutu(c[0] - a[0], c[0] + a[0], c[1] - a[1], c[1] + a[1], z_pim + 46.5, z_pim + 50)
    for q in kul:
        ust = ust + q
    pim_ = silindir(np.array([yuz[0], yuz[1], z_pim + 38]) - n * 10.5, n, 3.0, 2.0)   # yay tapası (Ø6, sembolik)
    return [k, pim_, ust]


def dikmeler(H, yer, kanca_acik=False):
    """İki köşe dikmesi (y = 0 ve ayna y = 800): dış □ + iç □ + başlık + taban + çelik bilezik + köşe başına 4 sürgü diş
    (K-79: iki sıra, sıra B sıra A'ya göre 20 mm kaydırılmış; her kademede karşı yüzlerdeki 2 diş taşır, öbür 2'si iç boru
    cidarına yaslanıp 7 mm geride bekler). Dişler A'da ±x yüzlerinde (uç bandı 16), B'de ±y yüzlerinde (dikme y'de 4 mm içeri
    → geri çekik diş sırtı y −11); her yüzde iki sütun: sıra A (−13), sıra B (+13)."""
    g = YER[yer]; d = dikme_geom(H, yer); px, py = d["px"], g["py"]
    out = []
    xc = px + D_DIS / 2; yc = py + D_DIS / 2
    zb = d["z_burun"]
    o = (D_DIS - D_IC) / 2
    bt = BILEZIK_T
    sira_tasiyan = "A" if any(abs(H - h) < 1e-6 for h in SIRA_A) else ("B" if any(abs(H - h) < 1e-6 for h in SIRA_B) else "-")
    for ay in (False, True):
        f = ayna_y if ay else (lambda s: s)
        tag = "y800" if ay else "y0"
        dis = kare_boru(px, py, D_DIS, D_T, g["z_alt"], d["dis_ust"])
        ic = kare_boru(px + o, py + o, D_IC, D_T, d["ic_alt"], d["ic_ust"])
        bil = kare_boru(px - bt, py - bt, D_DIS + 2 * bt, bt, d["dis_ust"] - BILEZIK_H, d["dis_ust"])
        pw = 26.0
        if g["dis_yuz"] == "x":
            pen = [kutu(px - bt - 1, px + D_T + 1, yc - pw, yc + pw, zb - 20, zb + 2), kutu(px + D_DIS - D_T - 1, px + D_DIS + bt + 1, yc - pw, yc + pw, zb - 20, zb + 2)]
        else:
            pen = [kutu(xc - pw, xc + pw, py - bt - 1, py + D_T + 1, zb - 20, zb + 2), kutu(xc - pw, xc + pw, py + D_DIS - D_T - 1, py + D_DIS + bt + 1, zb - 20, zb + 2)]
        for w in pen:
            dis = dis - w; bil = bil - w
        # iç boru pencereleri: kademe Hk kilitliyken pencere üst kenarı = z_burun → iç boruda üst kenarlar z_burun + (H − Hk)
        for sira, Hs, ds in (("A", SIRA_A, -13.0), ("B", SIRA_B, 13.0)):
            for Hk in Hs:
                zt = zb + (H - Hk)
                if not (d["ic_alt"] + 20 < zt - PENCERE_H and zt < d["ic_ust"] - 20):
                    continue
                if g["dis_yuz"] == "x":
                    for (xa, xb) in ((px + o - 1, px + o + D_T + 1), (px + o + D_IC - D_T - 1, px + o + D_IC + 1)):
                        ic = ic - kutu(xa, xb, yc + ds - PENCERE_B / 2, yc + ds + PENCERE_B / 2, zt - PENCERE_H, zt)
                else:
                    for (ya, yb) in ((py + o - 1, py + o + D_T + 1), (py + o + D_IC - D_T - 1, py + o + D_IC + 1)):
                        ic = ic - kutu(xc + ds - PENCERE_B / 2, xc + ds + PENCERE_B / 2, ya, yb, zt - PENCERE_H, zt)
        kap = kutu(px, px + D_DIS, py, py + D_DIS, H - KAP_T, H)
        tab = kutu(px, px + 70, 0, 70, *g["taban"]) if yer == "A" else kutu(px - 2.5, px + D_DIS + 2.5, py, py + D_DIS + 10, *g["taban"])
        out += [Oge(f"dış dikme {tag}", "SK-DK-01", f(dis), AL, "dikme", "Al"),
                Oge(f"iç dikme {tag}", "SK-DK-02", f(ic), AL_IC, "dikme", "Al"),
                Oge(f"bilezik {tag}", "SK-DK-03", f(bil), GALV, "dikme"),
                Oge(f"başlık {tag}", "SK-DK-04", f(kap), GALV_KOYU, "dikme"),
                Oge(f"taban {tag}", "SK-DK-05", f(tab), GALV_KOYU, "dikme")]
        if g["dis_yuz"] == "x":
            yuzler = [((px - bt, yc + ds), (1, 0, 0), f"{s_}−x") for s_, ds in (("A", -13.0), ("B", 13.0))] + \
                     [((px + D_DIS + bt, yc + ds), (-1, 0, 0), f"{s_}+x") for s_, ds in (("A", -13.0), ("B", 13.0))]
        else:
            yuzler = [((xc + ds, py - bt), (0, 1, 0), f"{s_}−y") for s_, ds in (("A", -13.0), ("B", 13.0))] + \
                     [((xc + ds, py + D_DIS + bt), (0, -1, 0), f"{s_}+y") for s_, ds in (("A", -13.0), ("B", 13.0))]
        for yuz, n, nm in yuzler:
            k, p_, kul = kanca(yuz, n, d["z_pim"], kanca_acik or nm[0] != sira_tasiyan,
                               merkez=np.array([px - bt if n[0] > 0 else (px + D_DIS + bt if n[0] < 0 else xc),
                                                py - bt if n[1] > 0 else (py + D_DIS + bt if n[1] < 0 else yc)]))
            out += [Oge(f"diş {nm} {tag}", "SK-MN-01", f(k), SARI, "mandal"), Oge(f"diş yay tapası {nm} {tag}", "SK-MN-02", f(p_), PIM, "mandal"),
                    Oge(f"diş kılavuzu {nm} {tag}", "SK-MN-03", f(kul), GALV, "mandal")]
    return out, {**d, "dis_yuzu": g["dis_yuz"], "sira_tasiyan": sira_tasiyan}


# --- X (uç düzlemi, iki katman) ---------------------------------------------------------------------------------------
# A (bantta 16 mm): yalnız çekme alan teleskop kayış U 40×6×1,5 + lama 34×2,5, boyu kilitli (Deniz 12-11 (1)).
# B (bant 70 mm): Al □35×2 dış / □30×2 iç teleskop, boyu kilitli (Deniz: □35×2 kesişimde pimliyse; pimsiz □45×2).
XU = (40.0, 6.0, 1.5); XL = (34.0, 2.5)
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
    return out, {"X_boy_pim_pim": round(L, 1), "X_bindirme": round(2 * X_BOY - L, 1), "X_kesit": "U40×6×1,5+lama 34×2,5 (çekme)" if yer == "A" else "Al □35×2/□30×2"}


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
        xf = px + D_DIS + BILEZIK_T + 16.0
        Lk = (x_karsi - x0) / 2
        a = kutu(xf, xf + h_, 3.0, 3.0 + b_, H - 20 - Lk, H - 20)
        a = a - kutu(xf + t_, xf + h_ - t_, 3.0 + t_, 3.0 + b_ - t_, H - 21 - Lk, H - 19)
        a2 = kutu(xf + h_ + 1, xf + 2 * h_ + 1, 3.0, 3.0 + b_, H - 20 - Lk, H - 20)
        a = a + (a2 - kutu(xf + h_ + 1 + t_, xf + 2 * h_ + 1 - t_, 3.0 + t_, 3.0 + b_ - t_, H - 21 - Lk, H - 19))
    out.append(Oge("yatay kol ▭100×20×2,5", "SK-KL-01", a, AL, "kol", "Al"))
    z0 = 40.0 if yer == "A" else -20.0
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

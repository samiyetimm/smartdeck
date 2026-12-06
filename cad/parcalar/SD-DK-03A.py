"""SD-DK-03A / SD-DK-03B Köşe başlığı (kaynaklı grup) — arayüzler §5.2 C-1…C-9, §5.4 K-1; Kerem KARAR a1.9 (2026-12-04).
03A (A dikmesi) ve 03B (B dikmesi) AYNA DEĞİL: A'da X kol-2 üst çatalı kaçık (eksen x 87), B'de kol-1 üst çatalı dikme
ekseninde (x 35). Duvarlar A: −x, −y; B: −x, +y (B = A-benzeri yerel kurulum + y aynası, y = 800). Diğer kalemler ortak.

Yerel koordinat: ünite 1, A köşesi (x = 0, y = 0); z' = z − H_nom (iç boru SD-DK-02 tepesi z' = 0).
Kalemler (A; B'de x değerleri parantezde):
  SD-DK-03-1 kovan        □70×2 (SD-DK-01 stoğu) L42, x,y 0–70, z' −42…0; ±y yüzünde Ø10,5 (x 35, z' −21)
  SD-DK-03-2 iç tapa      □60×3 L70 (iç boru içi 61 → 0,5/taraf), z' −70…0; ±y yüzünde Ø10,5 (x 35, z' −21)
  SD-DK-03-3 kapak        t3, x −5…117, y −5…112, z' 0…3 (üst yüzü H + 3 = H_gerçek, C-4); A ve B ortak
  SD-DK-03-4 duvar −x     t3, x −8…−5, y −8…112, z' −42…63 (kapaktan 60); iç üst kenar 2×45°
  SD-DK-03-5 duvar −y     t3, x −5…117, y −8…−5, z' −42…63; iç üst kenar 2×45°
  SD-DK-03-6 ara lam ×2   t5, 70×42, kovan ↔ duvar; Ø10,5 (pim ucu −y'de; −x'tekinde aynı delik → tek parça)
  SD-DK-03-7 sırt         t4 × 8 (z' −8…0; X □38 ucu R19 için), y 70–74, x 67–107 (B: 15–55), kovan +y yüzüne kaynaklı
  SD-DK-03-8 X çatalı ×2  40×60×4, Ø10,5 (kovan yüzünden 22, alttan 30): x 63–67 ve 107–111 (B: 11–15, 55–59),
                          y 70–110, z' −60…0 → pim (y 92, z' −30), iç açıklık 40 (X üst ucu □38, a1.9-3)
  SD-DK-03-9 kol kulağı ×2 37×47×4, Ø10,5 (kovan yüzünden 22, alttan 30): +x yüzü, y 9–13 ve 57–61, x 70–107,
                          z' −47…0 → pim (x 92, z' −17), eksen y, iç açıklık 44 (yatay kol □40, a1.9-6)
  SD-PM-12   V-yaylı buton kilidi Ø10, iki uçlu (x 35, z' −21, ±y): kovan + iç boru (SD-DK-02 rev C) + tapa; çıkıntı 0
             (Kerem KARAR 2026-12-04: B'de dış pim X kol-1 ucuyla çakışıyordu → SD-PM-10 başlıkta iptal, A = B aynı parça)
Dış yüz çıkıntısı 8 (duvar dış yüzü −8; §14.3-7), duvar iç yüzü palet yüzünden 5 (iç ölçü 1210, 6.3.3).
  Kapakta yatay kol bandı kesiği x ≥ 70, y 13…57 (Kerem İ-1, 2026-12-04).
Malzeme: kovan S350GD+Z275 (stok), tapa □60×3 S355J2H (EN 10219), sac S355MC; kaynak sonrası çinkoca zengin boya rötuşu
(sıcak daldırma YASAK, şartname 13.7; Ç-7 kaplama kararı Elif/Burak). Kovan yüzü + sırt kaynağı: Deniz doğrulaması bekliyor (R-17).
Çalıştır: python3 cad/parcalar/SD-DK-03A.py [A|B] → cad/cikti/V2/revB/stl/SD-DK-03A.stl + ölçüm."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _ortak import P, AG, KAYNAKLI, GALV, PIM, olc

NO = "SD-DK-03A"
RENK = (0.66, 0.70, 0.75)
DUVAR_RENK = (0.60, 0.64, 0.69)
TAPA_RENK = (0.55, 0.58, 0.62)
RX = np.array([[0, 0, 1.0], [1, 0, 0], [0, 1, 0]])     # (a, b, t) -> (x = t, y = a, z = b)
RY_ = np.array([[1.0, 0, 0], [0, 0, 1], [0, 1, 0]])    # (a, b, t) -> (x = a, y = t, z = b)

T_D = P.DK3_DUVAR_T; G_D = P.DK3_DUVAR_BOSLUK
X_D0 = -(G_D + T_D)          # −8
Z_ALT = -P.DK3_KOVAN_L       # −42
Z_UST = P.DK3_KAPAK_T + P.DK3_DUVAR_UST   # 63


def plaka_x(y0, y1, z0, z1, x0, t, delikler=(), ad="", renk=RENK):
    """x-normal plaka x0…x0+t, delikler [(y, z, d)]."""
    dl = [(y - y0, z - z0, d, d / 2 + 4) for (y, z, d) in delikler]
    return AG.plaka(y1 - y0, z1 - z0, t, dl, 6.0, 6.0, ad, renk).dondur(RX).tasi((x0, y0, z0))


def plaka_y(x0, x1, z0, z1, y0, t, delikler=(), ad="", renk=RENK):
    """y-normal plaka y0…y0+t, delikler [(x, z, d)]."""
    dl = [(x - x0, z - z0, d, d / 2 + 4) for (x, z, d) in delikler]
    return AG.plaka(x1 - x0, z1 - z0, t, dl, 6.0, 6.0, ad, renk).dondur(RY_).tasi((x0, y0, z0))


def prizma(poly, eksen, s0, s1, ad="", renk=RENK):
    """Dışbükey çokgen (a, b) eksen boyunca s0…s1. eksen 'x': (a,b)=(y,z); 'y': (a,b)=(x,z)."""
    poly = np.asarray(poly, float); n = len(poly)

    def p3(a, b, s):
        return (s, a, b) if eksen == "x" else (a, s, b)
    V = [p3(a, b, s0) for a, b in poly] + [p3(a, b, s1) for a, b in poly]
    T = []
    for k in range(1, n - 1):
        T.append((0, k + 1, k)); T.append((n, n + k, n + k + 1))
    for k in range(n):
        j = (k + 1) % n
        T.append((k, j, n + j)); T.append((k, n + j, n + k))
    a = AG.Ag(V, T, ad, renk)
    if AG.hacim(a) < 0:
        a.T = a.T[:, ::-1]
    return a


def kapak():
    """SD-DK-03-3 kapak t3, x −5…117, y −5…112, yatay kol bandı kesiği x ≥ 70, y 13…57 (Kerem İ-1: kol üstü z' +3 =
    kapak üstü, kol kapağın altına girmez). Dışbükey olmayan çokgen → kapaklar açık üçgenlerle."""
    x0, x1, y0, y1 = -G_D, P.DK3_DUVAR_BOY_X, -G_D, P.DK3_DUVAR_BOY_Y
    xk = P.DK1_B; k0, k1 = P.DK3_KOL_KESIK
    poly = [(x0, y0), (xk, y0), (x1, y0), (x1, k0), (xk, k0), (xk, k1), (x1, k1), (x1, y1), (xk, y1), (x0, y1)]
    caps = [(0, 1, 4), (0, 4, 5), (0, 5, 8), (0, 8, 9), (1, 2, 3), (1, 3, 4), (5, 6, 7), (5, 7, 8)]
    n = len(poly); t = P.DK3_KAPAK_T
    V = [(x, y, 0.0) for x, y in poly] + [(x, y, t) for x, y in poly]
    T = [(a, c, b) for a, b, c in caps] + [(a + n, b + n, c + n) for a, b, c in caps]
    for k in range(n):
        j = (k + 1) % n
        T.append((k, j, n + j)); T.append((k, n + j, n + k))
    a = AG.Ag(V, T, "SD-DK-03-3", RENK)
    if AG.hacim(a) < 0:
        a.T = a.T[:, ::-1]
    return a


def duvar_kesit(ic, dis):
    """Duvar kesiti (a = palete dik koordinat, b = z'): iç yüz a = ic, dış yüz a = dis; iç üst kenar pahlı."""
    s = 1.0 if ic > dis else -1.0
    pah = P.DK3_DUVAR_PAH
    return [(dis, Z_ALT), (ic, Z_ALT), (ic, Z_UST - pah), (ic - s * pah, Z_UST), (dis, Z_UST)]


def _kare_boru(b, t, ro, L, z0, delik_z, ad, renk):
    pr, S, sab, yuz = AG.kare_profil(b, ro, P.DK1_B / 2, P.DK1_B / 2)
    dl = [(yuz[f], delik_z - z0, P.XC_DELIK_D, 8.0) for f in ("-y", "+y")]
    return AG.kalin_sac(pr, S, sab, 0.0, L, [], t, dl, True, hs=7.0, hz=7.0, ad=ad, renk=renk).tasi((0, 0, z0))


def kovan():
    return _kare_boru(P.DK3_KOVAN_B, P.DK3_KOVAN_T, 2.0 * P.DK3_KOVAN_T, P.DK3_KOVAN_L, Z_ALT, P.DK3_PIM_Z, "SD-DK-03-1", GALV)


def tapa():
    return _kare_boru(P.DK3_TAPA_B, P.DK3_TAPA_T, 2 * P.DK3_TAPA_T, P.DK3_TAPA_L, -P.DK3_TAPA_L, P.DK3_PIM_Z,
                      "SD-DK-03-2", TAPA_RENK)


def xcat_x(tip):
    """X üst çatal plakaları x0 (iç açıklık 40; paket B 9): A kol-2 ekseni x 90, B kol-1 ekseni x 35. Döner (x0 listesi, sırt x)."""
    xm = P.X_KOL2_X if tip == "A" else P.DK1_B / 2   # rev C X-4: 87 → 90
    a = (P.XCAT_ACIKLIK if P.X_UST_DIL else P.DK3_X_ACIKLIK) / 2; t = P.DK3_XCAT[2]
    return [xm - a - t, xm + a], (xm - a, xm + a)


def _gruplar(tip):
    """A-benzeri yerel kurulum (B için sonra y aynası)."""
    xs, sirt = xcat_x(tip)
    c, h, t = P.DK3_KOL_KULAK
    xc, xh, xt = P.DK3_XCAT
    zk = P.DK3_KOL_PIM_Z - 30.0             # −47 (delik alttan 30, üstten 17)
    d = P.XC_DELIK_D
    kd = (P.DK3_KOVAN_B - P.DK1_B) / 2      # paket B □72×3: kovan dış yüzü dikme yüzünden 1 dışarı
    KY = P.DK1_B + kd                         # kovan +x/+y yüzü (71)
    p = {"SD-DK-03-1 kovan": kovan(), "SD-DK-03-2 iç tapa": tapa(),
         "SD-DK-03-3 kapak": kapak(),
         "SD-DK-03-4 duvar -x": prizma(duvar_kesit(-G_D, X_D0), "y", X_D0, P.DK3_DUVAR_BOY_Y, "SD-DK-03-4",
                                       DUVAR_RENK),
         "SD-DK-03-5 duvar -y": prizma(duvar_kesit(-G_D, X_D0), "x", -G_D, P.DK3_DUVAR_BOY_X, "SD-DK-03-5",
                                       DUVAR_RENK),
         "SD-DK-03-6 ara lam -x": plaka_x(0.0, P.DK1_B, Z_ALT, 0.0, -G_D, G_D - kd, [(P.DK1_B / 2, P.DK3_PIM_Z, d)],
                                          "SD-DK-03-6", RENK),
         "SD-DK-03-6 ara lam -y": plaka_y(0.0, P.DK1_B, Z_ALT, 0.0, -G_D, G_D - kd, [(P.DK1_B / 2, P.DK3_PIM_Z, d)],
                                          "SD-DK-03-6", RENK),
         "SD-DK-03-7 sırt": plaka_y(sirt[0], sirt[1], -P.DK3_SIRT_H, 0.0, P.DK1_B, 4.0, (), "SD-DK-03-7", RENK)}
    if P.X_UST_DIL:
        p.update(_xcat_dil(tip, xs, sirt))
        xs = []
    for i, x0 in enumerate(xs):
        p[f"SD-DK-03-8 X çatalı #{i+1}"] = plaka_x(P.DK1_B, P.DK1_B + xc, P.DK3_X_PIM_Z - 30.0, P.DK3_X_PIM_Z + 30.0,
                                                   x0, xt, [(P.DK3_X_PIM_Y, P.DK3_X_PIM_Z, d)], "SD-DK-03-8",
                                                   KAYNAKLI)
    a0 = P.DK1_B / 2 - P.DK3_KOL_ACIKLIK / 2
    for i, y0 in enumerate((a0 - t, a0 + P.DK3_KOL_ACIKLIK)):
        p[f"SD-DK-03-9 kol kulağı #{i+1}"] = plaka_y(KY, P.DK1_B + c, zk, zk + h, y0, t,
                                                     [(P.DK1_B + 22.0, P.DK3_KOL_PIM_Z, d)], "SD-DK-03-9", KAYNAKLI)
    return p


def _xcat_dil(tip, xs, sirt):
    """Paket B (K-34/K-40) X üst çatalı: dil t8 için iç açıklık 9, plaka t4 × 30 (y) × 46 (z' −46…0), Ø10,5 pim deliği
    yüzden 16 / ön kenardan 14 / alttan 16 (z' −30). A (D-3, kol-2 x 90): y 61–91 (pim y 77, e_y 42), arka kenar kol kulağı #2
    (y 61) + kapak altına kaynaklı, yatay kol uç pimi ucu için çentik (y 61–66, z' −25…−9) → SD-DK-03-8A. B (D-1, kol-1 x 35):
    y 70–100 (pim 86 yerel = 714 global, e_y 51), kovan yüzü + kapak → SD-DK-03-8B. Sırt t4 z' −8…0 plakalar arasında."""
    yp = P.X_UST_Y_A if tip == "A" else P.PALET_W - P.X_UST_Y_B
    KY = P.DK1_B + (P.DK3_KOVAN_B - P.DK1_B) / 2
    y0 = yp - P.XCAT_PIM_DERIN if tip == "A" else KY; y1 = yp - P.XCAT_PIM_DERIN + P.XCAT_DERIN; z0 = P.XCAT_Z0; t = P.XCAT_T; d = P.XC_DELIK_D
    zp = P.DK3_X_PIM_Z; no = "SD-DK-03-8" + tip
    out = {}
    for i, x0 in enumerate(xs):
        if tip == "A":
            yc, za, zb = P.XCAT_CENTIK
            out[f"{no} X çatalı #{i+1}"] = plaka_x(y0 + yc, y1, z0, 0.0, x0, t, [(yp, zp, d)], no, KAYNAKLI)
            out[f"{no} X çatalı #{i+1} arka alt"] = plaka_x(y0, y0 + yc, z0, za, x0, t, (), no, KAYNAKLI)
            out[f"{no} X çatalı #{i+1} arka üst"] = plaka_x(y0, y0 + yc, zb, 0.0, x0, t, (), no, KAYNAKLI)
        else:
            out[f"{no} X çatalı #{i+1}"] = plaka_x(y0, y1, z0, 0.0, x0, t, [(yp, zp, d)], no, KAYNAKLI)
    out["SD-DK-03-7 sırt"] = plaka_y(sirt[0], sirt[1], -P.DK3_SIRT_H, 0.0, y0, 4.0, (), "SD-DK-03-7", RENK)
    return out


def pim():
    """SD-PM-12 V-yaylı buton kilidi Ø10, iki uçlu (Kerem KARAR 2026-12-04, SD-PM-10 başlıkta iptal): tapa içinde V yay
    (yay çeliği şerit 0,8 × 8, TAHMİN), iki buton Ø10 (yaka Ø14 × 2 tapa iç yüzünde tutar), uçları kovan dış yüzleriyle
    aynı hizada (y 0 ve 70; dışarı çıkıntı 0). Başlık yalnız X üst ucu sökülünce, buton +y'den bastırılarak çıkar."""
    R = AG.Rx(-np.pi / 2); x, z = P.DK1_B / 2, P.DK3_PIM_Z
    y_ic0 = (P.DK1_B - P.DK3_TAPA_B) / 2 + P.DK3_TAPA_T; y_ic1 = P.DK1_B - y_ic0   # 8, 62
    out = {}
    for i_, (y0, y1, yk) in enumerate(((0.0, y_ic0 + 4.0, y_ic0), (y_ic1 - 4.0, P.DK1_B, y_ic1 - 2.0))):
        out[f"SD-PM-12 buton #{i_+1}"] = AG.silindir(P.PM10_D / 2, y1 - y0, 24, "SD-PM-12", PIM).dondur(R).tasi((x, y0, z))
        out[f"SD-PM-12 yaka #{i_+1}"] = AG.silindir(7.0, 2.0, 24, "SD-PM-12 yaka", PIM).dondur(R).tasi((x, yk, z))
    ya, yb_, xt = y_ic0 + 4.0, y_ic1 - 4.0, 55.0
    for i_, (pa, pb) in enumerate((((x, ya), (xt, (ya + yb_) / 2)), ((xt, (ya + yb_) / 2), (x, yb_)))):
        L = float(np.hypot(pb[0] - pa[0], pb[1] - pa[1])); ang = np.arctan2(pb[1] - pa[1], pb[0] - pa[0])
        k = AG.kutu(0.0, L, -0.4, 0.4, -4.0, 4.0, 8.0, "SD-PM-12 V yay", (0.20, 0.22, 0.25))
        out[f"SD-PM-12 V yay #{i_+1}"] = k.dondur(AG.Rz(ang)).tasi((pa[0], pa[1], z))
    return out


def _ayna_y(a, yB=P.PALET_W):
    b = a.kopya(); b.V = b.V.copy(); b.V[:, 1] = yB - b.V[:, 1]; b.T = b.T[:, ::-1].copy()
    return b


def kur(tip="A", H=0.0, pimli=True, ayna=True):
    """Başlık grubu (dict ad → Ag), montaj koordinatında (z = z' + H). tip 'B': y aynası (y = 800) — ayna=False ile yerel."""
    p = _gruplar(tip)
    if pimli:
        p.update(pim())
    p = {k: v.tasi((0, 0, H)) for k, v in p.items()}
    if tip == "B" and ayna:
        p = {k: _ayna_y(v) for k, v in p.items()}
    return p


def kaynakli(p):
    return {k: v for k, v in p.items() if not k.startswith("SD-PM")}


def ag(tip="A"):
    return AG.birlestir(list(kaynakli(kur(tip, pimli=False)).values()), "SD-DK-03" + tip)


if __name__ == "__main__":
    tip = sys.argv[1] if len(sys.argv) > 1 else "A"
    g = kur(tip, pimli=True)
    for k, v in g.items():
        kk = AG.kontrol(v)
        assert kk["manifold"] and AG.hacim(v) > 0, (k, kk)
    no = "SD-DK-03" + tip
    # BOM: analiz/sonuclar/revB_detay.md §5 "SD-DK-03 + A tepesi kaçık çatal (TAHMİN) 0,94" (iki başlık) → 0,47/başlık
    olc(ag(tip), no, bom_kg=0.47)
    for k, v in g.items():
        print(f"  {k:28s} {AG.hacim(v) * P.RHO:7.4f} kg")

"""R-15 yeniden koşusu + rev C doğrulaması (şartname v1.6 §17.1, arayüzler a1.9, genel-yapı g1.0) — Deniz Arslan, 2026-12-05.

Çerçeve (v13 tam LC kümesi, D70 + Ø16 dikme pimi) GERÇEK PİM GEOMETRİSİYLE:
  - X pimleri y 92 / 708 (açıklık 616; dikme ekseni y 35 / 765 → 57 mm içeride), z 50 / H − 30.
  - X kol-2 (B alt → A üst) düzlemi rev C (X-4) x 65–115 → ekseni dikme ekseninden e_x = 55 mm (rev B: 52).
    Kol-2 iki ucunda da kaçık (BK-05 altta, DK-03A tepede). Kol-1 x 10–60 = dikme ekseni (kaçıklık yok).
  - Bacak alt pimi x 92 (z 150) → dikme ekseninden 57 mm (uzun kenar yönünde içeri).
  - Yatay kol pimleri x 92 ↔ 1108 (1016) → uçlar 57 mm içeri; bacak düğümü x 600, bacak üst pimi kol ekseninin 60 mm altında.
  Kaçıklıklar rijit bağ elemanlarıyla (grup "rijit", □200×20) dikme düğümüne bağlanır → y 57 / x 55 momentleri dikmeye
  kendiliğinden gelir (v13.coz_x_kacik kullanılmaz, e_x = 0). Kol ve bacak düğümünün y'si dikme ekseni (TAHMİN).
  - Et kalınlığı §17.1-2: boru t_tas = (t_nom − 0,04)·90/95 (tol %10); P.t_tasarim üzerine yazılır (kesit + pim).
Kip: "gercek" (yukarıdaki) ya da "eksen" (eski eksenden eksene model, aynı t_cor — karşılaştırma).
Kullanım: python3 analiz/revC_R15.py <H> <kip> [tcor=1|0]  -> analiz/sonuclar/revC_cerceve_H<H>_<kip>.json
"""
import os, sys, json, copy
import numpy as np
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(KOK, "cad")); sys.path.insert(0, os.path.join(KOK, "analiz"))
import parametreler as P
import geometri as GEO
import v13
import v12 as V12
from cerceve import kare_boru

SON = os.path.join(KOK, "analiz", "sonuclar")
E_Y = float(os.environ.get("SMARTDECK_EY", 57.0))   # X pimi y kaçıklığı (92 − 35); duyarlılık için env
E_X2 = 55.0       # X kol-2 düzlemi, rev C X-4 (x 90 − 35)
E_BX = 57.0       # bacak alt pimi x 92 − 35
E_KX = 57.0       # kol pimi x 92 − 35
DZ_B = 0.0        # bacak üst pimi: gerçekte kol ekseninin 40 altında (KL_DUGUM_N). Kol uçları modelde tam mafsallı (x ekseni
                  # etrafında dönme serbest) olduğundan 40–60 mm kaçıklık kol burulma mekanizması yaratıyor (λ 0,01, 1. koşu);
                  # gerçekte kol çatalı burulmayı tutar → kaçıklık 0 alındı (TAHMİN; kol burulması ayrıca el hesabı)
RIJIT = kare_boru(200.0, 20.0)
PK = float(os.environ.get("SMARTDECK_PK", 0)) or None
TK = tuple(float(x) for x in os.environ.get("SMARTDECK_TK", "").split(",") if x) or None   # dikme kademe başına t (dış, iç)
TD = float(os.environ.get("SMARTDECK_TD", 0)) or None   # dikme et kalınlığı (duyarlılık, ör. 2,5)


def t_cor(t_nom, tol=10.0):
    return (t_nom - 0.04) * (100.0 - tol) / 95.0 if tol > 5 else t_nom - 0.04


def _ofset(m, ana, d, ad):
    k = m.dugum_ekle(m.dugum[ana] + np.asarray(d, float))
    m.eleman_ekle(ana, k, RIJIT, ad=ad, grup="rijit")
    return k


def cerceve_gercek(v, H):
    tb = GEO.teleskop_bilgi(v)
    c = GEO.ic_mesafe(v)
    m = GEO.Model(E=P.E_MOD, Gm=P.G_MOD, k_mentese=P.K_MENTESE)
    zxa, dzx, zd = GEO.zx(v)
    zx1, zx2 = zxa, H - dzx
    xy = {(1, "A"): (c, c), (1, "B"): (c, P.PALET_W - c),
          (2, "A"): (P.PALET_L - c, P.PALET_W - c), (2, "B"): (P.PALET_L - c, c)}
    lab = {}
    for (u, d), (x, y) in xy.items():
        alt = m.dugum_ekle([x, y, 0.0], f"{d}{u}_0")
        ust = m.dugum_ekle([x, y, H], f"{d}{u}_H")
        nd = GEO._tel_uye(m, alt, ust, tb["dikme"], ara_s=[zx1, zx2, zd], ad=f"Dikme {d}{u}", grup="dikme")
        lab[f"{d}{u}_0"], lab[f"{d}{u}_H"] = alt, ust
        lab[f"{d}{u}_x1"], lab[f"{d}{u}_x2"], lab[f"{d}{u}_d"] = nd[zx1], nd[zx2], nd[zd]
        m.sabitle(alt, (0, 1, 2, 5))
    sy = lambda n: np.sign(P.PALET_W / 2 - m.dugum[lab[n]][1])     # palet içine doğru y
    sx = lambda n: np.sign(P.PALET_L / 2 - m.dugum[lab[n]][0])     # palet içine doğru x
    for u in (1, 2):
        for (p, q, t, ex) in ((f"A{u}_x1", f"B{u}_x2", "a", 0.0), (f"B{u}_x1", f"A{u}_x2", "b", E_X2)):
            ip = _ofset(m, lab[p], [sx(p) * ex, sy(p) * E_Y, 0], f"rijit X{u}{t} alt")
            iq = _ofset(m, lab[q], [sx(q) * ex, sy(q) * E_Y, 0], f"rijit X{u}{t} üst")
            GEO._tel_uye(m, ip, iq, tb["x_capraz"], maf_i=True, maf_j=True, ad=f"X çapraz {u}{t}", grup="x_capraz")
    for u in (1, 2):
        karsi = 2 if u == 1 else 1
        pa, pb = f"A{u}_H", f"B{karsi}_H"
        ia = _ofset(m, lab[pa], [sx(pa) * E_KX, 0, 0], f"rijit kol{u} A")
        ib = _ofset(m, lab[pb], [sx(pb) * E_KX, 0, 0], f"rijit kol{u} B")
        Lk = float(np.linalg.norm(m.dugum[ib] - m.dugum[ia]))
        nd = GEO._tel_uye(m, ia, ib, tb["yatay_kol"], ara_s=[Lk / 2], maf_i=True, maf_j=True,
                          ad=f"Yatay kol {u}", grup="yatay_kol")
        lab[f"kol{u}_orta"] = nd[Lk / 2]
        lab[f"kol{u}_dug"] = _ofset(m, nd[Lk / 2], [0, 0, -DZ_B], f"rijit düğüm {u}") if DZ_B else nd[Lk / 2]
    for u in (1, 2):
        karsi = 2 if u == 1 else 1
        for d, kol in (("A", u), ("B", karsi)):
            n = f"{d}{u}_d"
            ib = _ofset(m, lab[n], [sx(n) * E_BX, 0, 0], f"rijit bacak {u}{d}")
            GEO._tel_uye(m, ib, lab[f"kol{kol}_dug"], tb["diyag_kol"], maf_i=True, maf_j=True,
                         ad=f"Diyagonal kol {u}{d}", grup="diyag_kol")
    return m, lab


_ek_orj = V12.eleman_kontrol
SON_EK = {}


def _ek(v, m, r, H, lam):
    out = {u: x for u, x in _ek_orj(v, m, r, H, lam).items() if x["grup"] != "rijit"}
    SON_EK.clear(); SON_EK.update(out)
    return out


_kontrol_orj = v13.kontrol


def _kontrol(*a, **k):
    o = _kontrol_orj(*a, **k)
    # grup başına belirleyici üye ayrıntısı (kriter sınıflaması için)
    det = {}
    for u, x in SON_EK.items():
        g = x["grup"]; bas = x["N"] < -1.0
        o_ = x["alfa"] / (3.0 if bas else 2.0) if a[5] == "olasi" else x["alfa"]
        if g not in det or o_ < det[g][0]:
            det[g] = (o_, u, float(x["alfa"]), float(x["N"]), float(x["M"]), bool(bas))
    o["det_g"] = det
    return o


def kur(kip, tcor=True):
    if tcor:
        P.t_tasarim = t_cor
    V12.eleman_kontrol = _ek
    v13.kontrol = _kontrol
    if kip == "gercek":
        GEO.cerceve_modeli = cerceve_gercek
        v13.GEO.cerceve_modeli = cerceve_gercek


def kos(H, kip="gercek", tcor=True):
    kur(kip, tcor)
    with open(os.path.join(SON, "tarama_V2_v13_D70.json")) as f:
        v = copy.deepcopy(json.load(f)["v"])
    v["dikme"]["pim_d"] = 16
    if PK:
        v["pim_kademe_d"] = PK
        for g in ("x_capraz", "diyag_kol"):
            v[g]["pim_d"] = PK
    if TD:
        v["dikme"]["t"] = TD
    if TK:
        v["dikme"]["t_k"] = list(TK)
    sat, _ = v13.analiz(v, H, e_x=(0.0 if kip == "gercek" else 52.0), bilgi=False)
    ol = [(a, k) for a, k in sat if k["sinif"] == "olasi"]
    kz = [(a, k) for a, k in sat if k["sinif"] == "kaza"]

    def mn(s, key):
        a, k = min(s, key=lambda x: x[1][key]); return [k[key], a]
    out = {"H": H, "kip": kip, "t_cor": tcor, "e_x2": E_X2 if kip == "gercek" else 52.0,
           "oran_tum_olasi": mn(ol, "oran"), "oran_guv_olasi": mn(ol, "oran_guv"),
           "alfa_min_olasi": mn(ol, "alfa_min"), "S_b_olasi": mn(ol, "S_b"), "lam_olasi": mn(ol, "lam"),
           "oran_tum_kaza": mn(kz, "oran"), "Rz_min": mn(ol, "Rz_min")}
    for g in ("dikme", "x_capraz", "yatay_kol", "diyag_kol"):
        a, k = min(ol, key=lambda x: x[1]["det_g"][g][0])
        o_, u, al, N, M, bas = k["det_g"][g]
        out[f"uye_{g}"] = {"oran": o_, "uye": u, "alfa": al, "N_N": N, "M_Nmm": M, "basinc": bas, "LC": a}
        olk = [(a, k) for a, k in ol if not a.startswith(("LC-K4", "LC-K1b"))]
        a, k = min(olk, key=lambda x: x[1]["det_g"][g][0])
        out[f"uye_{g}_K4K1b_kaza"] = {"oran": k["det_g"][g][0], "uye": k["det_g"][g][1], "alfa": k["det_g"][g][2], "LC": a}
    for g in ("dikme", "x_capraz"):
        a, k = min(ol, key=lambda x: x[1]["pimK"].get(g, (9, "", 9))[0])
        out[f"pim_{g}"] = [k["pimK"][g][0], k["pimK"][g][1], k["pimK"][g][2], a]
    for g in ("x_capraz", "yatay_kol", "diyag_kol"):
        a, k = max(ol, key=lambda x: x[1]["pimU"].get(g, (0, "", 0))[2])
        out[f"uc_{g}"] = {"F_N": k["pimU"][g][2], "pim_oran": k["pimU"][g][0], "LC": a}
    return out


if __name__ == "__main__":
    H, kip = float(sys.argv[1]), sys.argv[2]
    tc = (sys.argv[3] != "0") if len(sys.argv) > 3 else True
    out = kos(H, kip, tc)
    ad = f"revC_cerceve_H{int(H)}_{kip}{'' if tc else '_tnom'}{'_pk%d' % PK if PK else ''}{'_td%s' % TD if TD else ''}{'_ey%d' % E_Y if E_Y != 57.0 else ''}{'_tk' + '-'.join(str(x) for x in TK) if TK else ''}.json"
    with open(os.path.join(SON, ad), "w") as f:
        json.dump(out, f, ensure_ascii=False, indent=1, default=float)
    print(json.dumps(out, ensure_ascii=False, indent=1, default=float))

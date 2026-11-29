"""Varyantların tam analizi + özet (3. vardiya).
Her varyant için: tüm LC'ler H=1750 ve H=1000, yükseklik kademesine göre izinli yük,
BOM/kaba maliyet, katlanmış ölçüler. Çıktı: analiz/sonuclar/ozet.csv ve ekrana tablo.
Kullanım: python3 analiz/tam_analiz.py V1 V2 V3
"""
import os, sys, json
import numpy as np
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(KOK, "cad")); sys.path.insert(0, os.path.join(KOK, "analiz"))
import parametreler as P
import geometri as GEO
from varyant_analiz import analiz, ozet, izinli_yuk, izinli_yuk_v12, gecer, lc8_izin
from bom import bom

# Ayak–alt palet ankrajı (AK1 pençesi, şartname §6A) fiziksel testle doğrulanmadı (denetim B4).
ANKRAJ_DOGRULANDI = False

SONUC = os.path.join(KOK, "analiz", "sonuclar")


def _j(x):
    if isinstance(x, tuple):
        return tuple(_j(y) for y in x)
    if isinstance(x, (bool, np.bool_)):
        return bool(x)
    if isinstance(x, (float, np.floating, int, np.integer)):
        return float(x)
    return str(x)


def lc7b_devrilme(v, H, kg_unite):
    """LC7b ankrajsız: rijit cisim devrilmesi (tam kurulu boş sistem, 2 ünite + kollar).
    1 kN düşey kol1 ortasında (y = c kenarında), 0,3 kN yatay A1 tepesinde (z = H). Dönüş: en küçük M_stab/M_dev."""
    c = GEO.ic_mesafe(v)
    Ws = 2 * kg_unite * P.G
    bx, by = P.PALET_L - 2 * c, P.PALET_W - 2 * c
    Fh, Fv = 300.0, 1000.0
    oran = {
        "+y (kenar y=800−c)": (Ws * by / 2 + Fv * by) / (Fh * H),
        "−y (kenar y=c, 1 kN kenar üstünde)": (Ws * by / 2) / (Fh * H),
        "±x": (Ws * bx / 2 + Fv * bx / 2) / (Fh * H),
    }
    k = min(oran, key=oran.get)
    return {"min_oran": oran[k], "yon": k, "devrilme_yok": oran[k] >= 1.0, "W_sistem_N": Ws}


def tam_v12(vad, yuk_tablosu=True):
    v = P.VARYANTLAR[vad]
    o = {"varyant": vad, "yontem": "v1.2 (sartname §13)", "aciklama": v.get("aciklama", "")}
    on = {}
    for H in P.H_KADEMELER:
        sat = analiz(vad, float(H), yazdir=False, yaz=True)
        on[H] = sat
        o[f"H{int(H)}"] = {k: _j(x) for k, x in ozet(sat).items()}
    Hs = [f"H{int(H)}" for H in P.H_KADEMELER]
    for k in ("SF_akma", "SF_burkulma", "lam_cr_sis", "S_b_chi", "pim_kademe_oran", "pim_uc_oran"):
        h = min(Hs, key=lambda hh: o[hh][k][0])
        o["min_" + k] = [o[h][k][0], h, o[h][k][1], o[h][k][2]]
    o["min_SF_pim"] = 2 * min(o["min_pim_kademe_oran"][0], o["min_pim_uc_oran"][0])
    o["uplift"] = any(o[h]["uplift"] for h in Hs)
    o["Rz_min_N"] = min(o[h]["Rz_min_N"] for h in Hs)
    o["kanca_max_N"] = max(o[h]["kanca_max_N"] for h in Hs)
    # LC7b (ankrajlı: çerçeve satırları; ankrajsız: rijit cisim)
    lc7 = [x for x in on[1750] if x["LC"].startswith("LC7b")]
    o["LC7b_ankrajli"] = {"min_SF_akma": float(min(x["SF_akma"] for x in lc7)),
                          "min_Rz_N": float(min(x["Rz_min_N"] for x in lc7))}
    ko = GEO.katlanmis_olcu(v)
    o["katlanmis_mm"] = [round(float(x)) for x in ko["boyut_mm"]]
    o["en_uzun_mm"] = round(ko["en_uzun_mm"]); o["hacim_L"] = round(ko["hacim_L"], 1)
    o["katlanma_uyum"] = {k: bool(x) for k, x in ko["uyum"].items()}
    o["kg_geometri"] = round(GEO.kutle(v)[0], 2)
    o["bom"] = {k: (round(x, 2) if isinstance(x, float) else x) for k, x in bom(vad).items()}
    o["LC7b_ankrajsiz"] = {k: _j(x) for k, x in lc7b_devrilme(v, 1750.0, o["bom"]["kg"]).items()}
    o["LC8"] = {f"H{int(H)}": lc8_izin(vad, float(H)) for H in (1750.0, 1000.0)}
    if yuk_tablosu:
        tab = izinli_yuk_v12(vad, on=on)
        o["izinli_yuk_GECICI"] = [(int(H), int(me), round(float(t))) for H, me, t, _ in tab]
    o["analiz_uygun"] = bool(o["min_SF_akma"][0] >= P.SF_STATIK and o["min_SF_burkulma"][0] >= P.SF_BURKULMA
                             and o["min_lam_cr_sis"][0] >= P.SF_BURKULMA and o["min_pim_kademe_oran"][0] >= 1.0
                             and o["min_pim_uc_oran"][0] >= 1.0 and o["LC7b_ankrajsiz"]["devrilme_yok"])
    o["onay"] = bool(o["analiz_uygun"] and all(o["katlanma_uyum"].values())
                     and (ANKRAJ_DOGRULANDI or not o["uplift"]))
    o["onay_not"] = ("onay = SF şartları ∧ katlanma uyumu ∧ (ankraj doğrulandı ∨ kalkma yok). "
                     "Kalite Denetçi onayı değildir (CLAUDE.md kural 2).")
    with open(os.path.join(SONUC, f"ozet_{vad}.json"), "w") as f:
        json.dump(o, f, ensure_ascii=False, indent=1, default=_j)
    return o


def tam(vad, yuk_tablosu=True):
    if P.YONTEM == "v1.2":
        return tam_v12(vad, yuk_tablosu)
    v = P.VARYANTLAR[vad]
    o = {"varyant": vad, "aciklama": v.get("aciklama", "")}
    for H in (1750.0, 1000.0):
        z = ozet(analiz(vad, H, yazdir=False))
        o[f"H{int(H)}"] = {k: (float(x[0]), x[1], str(x[2])) if isinstance(x, tuple) else
                          (bool(x) if isinstance(x, (bool, np.bool_)) else float(x)) for k, x in z.items()}
    o["min_SF_akma"] = min(o["H1750"]["SF_akma"][0], o["H1000"]["SF_akma"][0])
    o["min_SF_burkulma"] = min(o["H1750"]["SF_burkulma"][0], o["H1000"]["SF_burkulma"][0])
    o["min_SF_pim"] = min(min(o[h]["SF_pim_kademe"][0], o[h]["SF_pim_uc"][0]) for h in ("H1750", "H1000"))
    ko = GEO.katlanmis_olcu(v)
    o["katlanmis_mm"] = [round(float(x)) for x in ko["boyut_mm"]]
    o["en_uzun_mm"] = round(ko["en_uzun_mm"]); o["hacim_L"] = round(ko["hacim_L"], 1)
    o["katlanma_uyum"] = {k: bool(x) for k, x in ko["uyum"].items()}
    o["kg_geometri"] = round(GEO.kutle(v)[0], 2)
    o["bom"] = {k: (round(x, 2) if isinstance(x, float) else x) for k, x in bom(vad).items()}
    if yuk_tablosu:
        o["izinli_yuk"] = [(int(H), round(float(mk))) for H, mk, _ in izinli_yuk(vad)]
    o["onay"] = (o["min_SF_akma"] >= P.SF_STATIK and o["min_SF_burkulma"] >= P.SF_BURKULMA
                 and o["min_SF_pim"] >= P.SF_STATIK)
    with open(os.path.join(SONUC, f"ozet_{vad}.json"), "w") as f:
        json.dump(o, f, ensure_ascii=False, indent=1)
    return o


def _yazdir_v12(o):
    print(f"{o['varyant']}: α_y={o['min_SF_akma'][0]:.2f} ({o['min_SF_akma'][1]} {o['min_SF_akma'][2]} {o['min_SF_akma'][3]}) "
          f"S_b={o['min_SF_burkulma'][0]:.2f} λcr={o['min_lam_cr_sis'][0]:.2f} S_bχ={o['min_S_b_chi'][0]:.2f} "
          f"pimK={o['min_pim_kademe_oran'][0]:.2f} ({o['min_pim_kademe_oran'][3]}) pimU={o['min_pim_uc_oran'][0]:.2f} "
          f"kg={o['bom']['kg']:.1f} katlanmış={o['katlanmis_mm']} ({o['hacim_L']} L) €/set={o['bom']['eur_set']:.0f} "
          f"etiket={o.get('izinli_yuk_GECICI')} LC8 ΣF_T,izin={o['LC8']['H1750']['FT_izin_kN']:.1f} kN "
          f"LC7b ankrajsız={o['LC7b_ankrajsiz']['min_oran']:.2f} uygun={o['analiz_uygun']} onay={o['onay']}", flush=True)


if __name__ == "__main__" and P.YONTEM == "v1.2":
    from multiprocessing import Pool
    with Pool(min(2, len(sys.argv[1:]) or 1)) as pool:
        for o in pool.imap(tam, sys.argv[1:]):
            _yazdir_v12(o)
elif __name__ == "__main__":
    for vad in sys.argv[1:]:
        o = tam(vad)
        print(f"{vad}: SF_y={o['min_SF_akma']:.2f} SF_b={o['min_SF_burkulma']:.2f} SF_pim={o['min_SF_pim']:.2f} "
              f"kg={o['bom']['kg']:.1f} katlanmış={o['katlanmis_mm']} ({o['hacim_L']} L) "
              f"€/set={o['bom']['eur_set']:.0f} izinli={o.get('izinli_yuk')} uygun={o['onay']}")

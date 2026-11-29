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
from varyant_analiz import analiz, ozet, izinli_yuk
from bom import bom

SONUC = os.path.join(KOK, "analiz", "sonuclar")


def tam(vad, yuk_tablosu=True):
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


if __name__ == "__main__":
    for vad in sys.argv[1:]:
        o = tam(vad)
        print(f"{vad}: SF_y={o['min_SF_akma']:.2f} SF_b={o['min_SF_burkulma']:.2f} SF_pim={o['min_SF_pim']:.2f} "
              f"kg={o['bom']['kg']:.1f} katlanmış={o['katlanmis_mm']} ({o['hacim_L']} L) "
              f"€/set={o['bom']['eur_set']:.0f} izinli={o.get('izinli_yuk')} uygun={o['onay']}")

"""φ = 2,75 (yaprak yaylı araç, Ahlbeck) duyarlılığı: V2, V3, V4.

İki kaynak:
 1) LC2s satırı (yalnız düşey 2,75 g, eksantriklik yok; tasarım listesinde zaten var).
 2) Tüm yük listesi φ = 2,75 ile yeniden çözülür (LC2 ve LC6D eksantrik + 2,75 g değişir; LC6H 1 g
    düşey + yatay olduğu için değişmez).
Her iki liste de bu scriptte geçici varyant adıyla yeniden çözülür (ara CSV'ler silinir); paylaşılan
<V>_H<H>.csv dosyaları başka işler tarafından yeniden yazılabildiği için OKUNMAZ.
Karşılaştırma: tasarım (φ = 2,0) en küçük SF'leri ve 750 kg'a göre izinli yük oranı.

Kullanım: python3 analiz/duyarlilik.py [V2 V3 V4]  ->  analiz/sonuclar/devrilme_phi275.csv
"""
import os, sys, csv, glob
import numpy as np
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(KOK, "cad")); sys.path.insert(0, os.path.join(KOK, "analiz"))
import parametreler as P
from varyant_analiz import analiz

SONUC = os.path.join(KOK, "analiz", "sonuclar")
HLER = (1750, 1000)
KRIT = ("SF_akma", "SF_burkulma", "SF_pim_kademe", "SF_pim_uc")


def oran(s):
    return min(min(x["SF_akma"] / P.SF_STATIK, x["SF_burkulma"] / P.SF_BURKULMA,
                   x["SF_pim_kademe"] / P.SF_STATIK, x["SF_pim_uc"] / P.SF_STATIK) for x in s)


def en_kucuk(s, k):
    i = int(np.argmin([x[k] for x in s]))
    return round(float(s[i][k]), 2), s[i]["LC"], str(s[i].get("kritik_eleman", ""))


def coz(vad, H, phi, burkulma=True):
    """Varyantı geçici bir adla çözer (paylaşılan <V>_H<H>.csv dosyalarına yazmaz), φ'yi geçici ayarlar."""
    ad = f"_tmp_{vad}_phi{int(phi * 100)}"
    phi0 = P.PHI_DIN
    P.VARYANTLAR[ad] = P.VARYANTLAR[vad]
    P.PHI_DIN = phi
    try:
        return analiz(ad, float(H), burkulma=burkulma, yazdir=False, yaz=False)   # G7: sonuç CSVlerine yazmaz
    finally:
        P.PHI_DIN = phi0
        P.VARYANTLAR.pop(ad, None)
        for f in glob.glob(os.path.join(SONUC, f"{ad}_H*.csv")):
            os.remove(f)


def calis(vadlar):
    out = []
    phi0 = P.PHI_DIN
    for vad in vadlar:
        for H in HLER:
            r0 = coz(vad, H, phi0)                      # φ = 2,0 tasarım listesi (LC2s dahil)
            tas = [x for x in r0 if not x["LC"].startswith("LC2s")]
            lc2s = next(x for x in r0 if x["LC"].startswith("LC2s"))
            lc2 = next(x for x in r0 if x["LC"].startswith("LC2 "))
            s = coz(vad, H, P.PHI_DIN_DUYARLILIK)         # tüm liste φ = 2,75
            s_lc6d = [x for x in s if x["LC"].startswith("LC6D")]
            t_lc6d = [x for x in tas if x["LC"].startswith("LC6D")]
            s_y = [x for x in s if not x["LC"].startswith("LC7a")]
            t_y = [x for x in tas if not x["LC"].startswith("LC7a")]
            row = {"varyant": vad, "H_mm": H,
                   "LC2_phi2_SF_akma": round(lc2["SF_akma"], 2), "LC2s_phi275_SF_akma": round(lc2s["SF_akma"], 2),
                   "LC2_phi2_SF_burk": round(lc2["SF_burkulma"], 2), "LC2s_phi275_SF_burk": round(lc2s["SF_burkulma"], 2),
                   "LC2s_phi275_SF_pim_kademe": round(lc2s["SF_pim_kademe"], 2),
                   "LC6D_phi2_SF_akma": en_kucuk(t_lc6d, "SF_akma")[0],
                   "LC6D_phi275_SF_akma": en_kucuk(s_lc6d, "SF_akma")[0],
                   "LC6D_phi275_kritik": " / ".join(en_kucuk(s_lc6d, "SF_akma")[1:][::-1]),
                   "LC6D_phi2_SF_burk": en_kucuk(t_lc6d, "SF_burkulma")[0],
                   "LC6D_phi275_SF_burk": en_kucuk(s_lc6d, "SF_burkulma")[0],
                   "LC6D_phi275_SF_pim_kademe": en_kucuk(s_lc6d, "SF_pim_kademe")[0]}
            for k in KRIT:
                a, b = en_kucuk(tas, k), en_kucuk(s, k)
                row[f"min_{k}_phi2"] = a[0]; row[f"min_{k}_phi275"] = b[0]
                row[f"belirleyici_{k}_phi275"] = b[1]
            row["izinli_kg_phi2"] = round(P.M_UST * oran(t_y))
            row["izinli_kg_phi275"] = round(P.M_UST * oran(s_y))
            row["phi275_uygun"] = bool(row["min_SF_akma_phi275"] >= P.SF_STATIK and
                                       row["min_SF_burkulma_phi275"] >= P.SF_BURKULMA and
                                       min(row["min_SF_pim_kademe_phi275"], row["min_SF_pim_uc_phi275"]) >= P.SF_STATIK)
            out.append(row)
            print(row, flush=True)
    return out


if __name__ == "__main__":
    vadlar = sys.argv[1:] or ["V2", "V3", "V4"]
    out = calis(vadlar)
    with open(os.path.join(SONUC, "devrilme_phi275.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0].keys()), delimiter=";")
        w.writeheader(); w.writerows(out)

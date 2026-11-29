"""Kısa BOM ve kaba birim maliyet (1.000 adet). TÜM fiyatlar TAHMİN — yalnız
varyantları karşılaştırmak içindir (CLAUDE.md: Ar-Ge elemesi).
Kullanım: python3 analiz/bom.py V2 [V3 V4 ...]  (V4: halat X + üst başlık desteklenir) -> analiz/sonuclar/bom_<V>.csv
"""
import os, sys
import numpy as np
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(KOK, "cad")); sys.path.insert(0, os.path.join(KOK, "analiz"))
import parametreler as P
import geometri as GEO

# TAHMİN birim fiyatlar (€, 2026, Avrupa, 1.000 ünite/yıl seviyesi)
EUR_KG_BORU = 1.6        # kaynaklı kare boru S350GD+Z, şerit galvanizli
EUR_KG_BORU_S550 = 2.1   # S550GD (TAHMİN, +%30)
EUR_M_PERFORASYON = 0.6  # delik zımbalama, m başına
EUR_KESIM = 0.4          # boru kesim + çapak alma, parça başına
EUR_PIM = 1.2            # yaylı kilitli pim + kayış, adet
EUR_KG_SAC_PARCA = 4.0   # L pabuç, ayak, pençe, kulak: kesme+bükme+kaynak+galvaniz, kg başına
EUR_KAYNAK = 0.5         # kaynak noktası başına
EUR_MONTAJ_UNITE = 6.0   # ünite montajı + etiket
EUR_ETIKET = 1.5


def bom(vad):
    v = P.VARYANTLAR[vad]
    tb = GEO.teleskop_bilgi(v)
    eur_kg = EUR_KG_BORU_S550 if v.get("fy", P.FY_BORU) >= 550 else EUR_KG_BORU
    sat = []
    pim_sayisi, kaynak = 0, 0
    for g in GEO.ELEMANLAR:
        k = GEO.adet(v, g)
        if g == "x_capraz" and GEO.gergili(v):
            gz = v["gergi"]; L = tb[g]["Lmax"] + 100
            kg = gz["kg_m"] * L / 1000 + gz["uc_kg"]
            sat.append((f"{g} gergi", gz["ad"], f"{L:.0f}", k, kg * k, 12.0 * k))
            continue
        for i, s in enumerate(tb[g]["kesitler"]):
            Ls = tb[g]["Ls"]
            kg = Ls * s.get("A_nom", s["A"]) * P.RHO * (1 - GEO.perf_orani(s))
            eur = kg * eur_kg + Ls / 1000 * EUR_M_PERFORASYON + EUR_KESIM
            sat.append((f"{g} kademe {i + 1}", f"□{s['b']:.0f}x{s['t']}", f"{Ls:.0f}", k, kg * k, eur * k))
        pim_sayisi += (tb[g]["n"] - 1) * k          # kademe pimleri
        if g != "dikme":
            pim_sayisi += 2 * k                     # uç mafsal pimleri
            kaynak += 2 * k                         # uç kulakları
    if v.get("ust_baslik"):
        # V4: A tepe–B tepe diz mafsallı üst başlık, iki yarım boru (deliksiz) + diz mafsalı (TAHMİN)
        ub = v["ust_baslik"]; s_ub = GEO.kare_boru(ub["b"], ub["t"])
        yarim = (P.PALET_W - 2 * GEO.ic_mesafe(v)) / 2
        kg = yarim * s_ub["A"] * P.RHO
        sat.append(("üst başlık yarım", f"□{ub['b']}x{ub['t']}", f"{yarim:.0f}", 2, 2 * kg,
                    2 * (kg * eur_kg + EUR_KESIM)))
        sat.append(("üst başlık diz mafsalı + kilit", "sac/çelik", "-", 1, ub.get("mafsal_kg", 0.3),
                    ub.get("mafsal_kg", 0.3) * EUR_KG_SAC_PARCA))
        pim_sayisi += 3                             # 2 uç mafsal + 1 diz pimi (kalıcı perçin-pim, TAHMİN)
        kaynak += 4                                 # 2 uç kulağı + 2 diz plakası
    for ad, kg in P.EK_KUTLE_UNITE.items():
        if ad.startswith("pimler"):
            continue
        sat.append((ad, "sac/çelik", "-", 1, kg, kg * EUR_KG_SAC_PARCA))
        kaynak += 2
    pim_kg = 0.05 * pim_sayisi
    sat.append(("pimler (kademe + uç)", "C45, yaylı kilit", "-", pim_sayisi, pim_kg, pim_sayisi * EUR_PIM))
    sat.append(("etiket + renk kodu", "-", "-", 1, 0.0, EUR_ETIKET))
    sat.append(("kaynak", "-", "-", kaynak, 0.0, kaynak * EUR_KAYNAK))
    sat.append(("montaj", "-", "-", 1, 0.0, EUR_MONTAJ_UNITE))
    toplam_kg = sum(x[4] for x in sat)
    toplam_eur = sum(x[5] for x in sat)
    cesit = len(set(x[1] for x in sat if x[1].startswith("□")))
    parca = sum(x[3] for x in sat if x[0] not in ("kaynak", "montaj", "etiket + renk kodu"))
    yol = os.path.join(KOK, "analiz", "sonuclar", f"bom_{vad}.csv")
    with open(yol, "w") as f:
        f.write("parca;malzeme;boy_mm;adet;kg;eur_TAHMIN\n")
        for x in sat:
            f.write(f"{x[0]};{x[1]};{x[2]};{x[3]};{x[4]:.2f};{x[5]:.2f}\n")
        f.write(f"TOPLAM (ünite);;;{parca};{toplam_kg:.2f};{toplam_eur:.2f}\n")
    return {"kg": toplam_kg, "eur_unite": toplam_eur, "eur_set": 2 * toplam_eur, "pim": pim_sayisi,
            "parca": parca, "boru_cesidi": cesit, "kaynak": kaynak}


if __name__ == "__main__":
    for vad in sys.argv[1:] or ["V1", "V2", "V3", "V4"]:
        print(vad, {k: round(x, 2) if isinstance(x, float) else x for k, x in bom(vad).items()})

#!/usr/bin/env python3
"""CAD-K60 üst dil kaçıklığı duyarlılığı + İ-37 UB-01 (Deniz Arslan, 2026-12-09; Emre v0.1 cevabı).
Emre: üst X düğümü kısa uçta (−8,5; 125), uzun kenarda (125; −7,5) → kaçıklık ≈ 112–113 (35 TAHMİN'i yanlıştı).
Koşular: alt e 70, üst e ∈ {70, 113}; H1500, H1750; t8, 750 kg. Ağırlık merkezi bu scriptte (11,6; 13,6) alındı
(K-59 keskin L 11,95/12,95 farkı ≤ 0,6 mm, ihmal).
İ-37 UB-01: pimden dikey kanada kadar 117 mm yalnız yatay kanat (40×4), N = kısa uç kirişi (KK) en büyük basıncı.
Çalıştırma: python3 analiz/ddl8_ust_dil.py → analiz/sonuclar/ddl8_ust_dil.json
"""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ddl8_cerceve as d
from dis_dikme_fizibilite import kesit, alfa_s
XC, YC = 11.6, 13.6
out = {"kosular": {}}
NKK = 0.0
for eu, H in ((70, 1750), (113, 1500), (113, 1750)):
    g = dict(d.GEOM_CAD, t=8.0, x_sabit=False, dz_lama_ust=-45.0,
             lama_kisa=(-8.5, YC + 70), lama_uzun=(XC + 70, -6.5),
             lama_kisa_ust=(-8.5, YC + eu), lama_uzun_ust=(XC + eu, -6.5))
    rap, dk = d.kos(H, 750, g)
    oz = d.ozet(rap)
    r = min(rap, key=lambda x: x["dikme_min"])
    out["kosular"][f"alt70_ust{eu}_H{H}"] = dict(S_b=oz["dikme_min"], S_vM=oz["S_vM_min"], lama=oz["lama_min"], eleman=r["dikme_eleman"], M=r["dikme_M"])
    print(f"alt 70 / üst {eu}  H{H}: S_b {oz['dikme_min'][0]:.2f} ({oz['dikme_min'][1]}, {r['dikme_eleman']}, M {r['dikme_M']}) | S_vM {oz['S_vM_min'][0]} | lama {oz['lama_min'][0]:.2f}", flush=True)
    N, M, sec, dk2 = d.model_tanim(H, g)
    L = d.yukler(H, 750, g)
    for lc in L:
        res, R = d.pynite_coz(N, M, sec, L[lc])
        for ad in ("KK0", "KK1"):
            NKK = max(NKK, -res[ad]["N"])
# UB-01: L60×40×4 yatay kanat 40×4, Lb 117
tc = 4 - 0.04
s = kesit([(0, tc, 0, 60, 1), (tc, 40, 60 - tc, 60, 1)])
ez = (60 - s["yc"]) - tc / 2
ey = 21.0
A = 40 * tc; I = 40 * tc ** 3 / 12; Wz = 40 * tc ** 2 / 6; Wy = tc * 40 ** 2 / 6
for Lb in (117.0, 14.0):
    Ncr = math.pi ** 2 * 210000 * I / Lb ** 2
    m = NKK * (ez + Lb / 200) / Wz + NKK * ey / Wy
    out[f"UB_lama_Lb{Lb:.0f}"] = dict(N_kN=round(NKK / 1e3, 2), alfa=round(alfa_s(NKK / 1e3, m, A, Ncr, 350.0), 2))
print(out)
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sonuclar", "ddl8_ust_dil.json"), "w"),
          ensure_ascii=False, indent=1, default=float)

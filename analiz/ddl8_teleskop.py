#!/usr/bin/env python3
"""19/13 mm mutlak zarfında teleskopik iç içe köşe L yeniden kontrolü (Deniz Arslan, 2026-12-09).

12-07 fizibilitesinin (dis_dikme_fizibilite.py) S3 değerlendirmesi aynen, yalnız zarf 19/13 (şartname §22.2-1,
mutlak; tasarım zarfı 14/9 → 16/11 K-59) ve t ≤ 6. İç içe iki L: y yığını 2t + 1 (montaj 1 mm), x yığını 2t + 1 + 6
(bilezik yok; teleskop pimi gömme, kılavuz 3+3 TAHMİN → x'te 2t + 1). Kapalı form §13.1.4, mod (ii) (iki yüzde X),
kusur e0 = H/200 + 0,248·(δ/L_ov)·H, δ 2,0 / L_ov 250 (12-07 TAHMİN). Yerel burkulma EN 1993-1-5 etkin genişlik.
Kütle: dış + iç L, her biri ≈ 1,06 m (katlı boy ≈ 1100, TAHMİN).
Çalıştırma: python3 analiz/ddl8_teleskop.py → analiz/sonuclar/ddl8_teleskop.json
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dis_dikme_fizibilite as F

F.HS = [1000, 1250, 1500, 1750]
rows = []
for zarf, (XB, YB) in {"mutlak 19/13": (19.0, 13.0), "tasarım 16/11 (K-59)": (16.0, 11.0)}.items():
    for t in (4.0, 4.5, 5.0, 5.5, 6.0):
        for a in (70, 80, 90, 100):
            tc = t - F.TCOR
            rect = F.L_kesit(a, a, tc, k=t + 1.0)
            r = F.rho_cikinti(a - t, tc, F.E_ST, F.FY_ST)
            rect_eff = F.L_kesit(t + r * (a - t), t + r * (a - t), tc, k=t + 1.0)
            s = dict(ad=f"L{a}×{a}×{t:g} iç içe", tip="S3", mat="çelik", rect=rect, rect_eff=rect_eff, rho=round(r, 2),
                     E=F.E_ST, fy=F.FY_ST, kgm=(2 * a - t) * t * F.RHO_ST * 1000, dmax=F.DMAX, lov=F.LOV, boy=2.145)
            der = 2 * t + 1
            if der > YB:
                continue
            res = [F.degerlendir(s, H, "ii")[0] for H in F.HS]
            kg_dikme = 2 * 1.06 * s["kgm"]          # dış + iç L (iç L ≈ aynı kesit, TAHMİN)
            rows.append(dict(zarf=zarf, kesit=s["ad"], t=t, a=a, yigin_mm=der, rho=s["rho"],
                             S_b=[float(round(x["min_alfa"], 2)) for x in res], S_b_brut=[float(round(x["min_brut"], 2)) for x in res],
                             kritik=[x["kritik"] for x in res], min=float(round(min(x["min_alfa"] for x in res), 2)),
                             gecer=bool(min(x["min_alfa"] for x in res) >= 3.0), kg_dikme=round(kg_dikme, 1)))
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sonuclar", "ddl8_teleskop.json")
json.dump(rows, open(out, "w"), ensure_ascii=False, indent=1)
for r in rows:
    if r["a"] in (80, 100) or r["gecer"]:
        print(f"{r['zarf']:<22} {r['kesit']:<20} yığın {r['yigin_mm']:4.1f} ρ {r['rho']:.2f}  S_b {r['S_b']}  brüt {r['S_b_brut']}  {'GEÇER' if r['gecer'] else 'RED'}  {r['kg_dikme']} kg/dikme")

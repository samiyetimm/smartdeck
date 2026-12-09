#!/usr/bin/env python3
"""CAD-K60 koşusu (Deniz Arslan, 2026-12-09, Selin görevi; Kerem İ-36 / K-62).

Emre CAD v0.1 geometrisi (GEOM_CAD: ped (37,3; 38,3) + 7,5, zemin z −144, kavrama z −27, UB pimleri, orta ek z 740)
+ K-60: X üst ucu BİLEZİKTE (x_sabit = False, pim z H − 40). Alt X düğümü dikmeye kaynaklı dilde z −100;
dil kaçıklığı e (dikme ağırlık merkezinden, dil boyunca) parametre: 35 / 70 / 113 mm.
Üst pim bilezik dilinde e_üst = 35 mm (TAHMİN; bilezik dili CAD'de K-60 için çizilmedi).
Lama düzlemleri CAD'den: kısa uç x −8,5, uzun kenar y −6,5. t8, 750 kg, ddl8_cerceve LC kümesi (36 LC).
Çalıştırma: python3 analiz/ddl8_cad_k60.py → analiz/sonuclar/ddl8_cad_k60.json
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ddl8_cerceve as d

XC, YC = 11.6, 13.6          # dikme ağırlık merkezi (Emre; script kesitiyle aynı ±0,1)
E_UST = 35.0
sonuc = {}
for e in [float(x) for x in (sys.argv[1].split(",") if len(sys.argv) > 1 else (35, 70, 113))]:
    for H in ([int(x) for x in sys.argv[2].split(",")] if len(sys.argv) > 2 else (1000, 1250, 1500, 1750)):
        g = dict(d.GEOM_CAD, t=8.0, x_sabit=False,
                 lama_kisa=(-8.5, YC + e), lama_uzun=(XC + e, -6.5),
                 lama_kisa_ust=(-8.5, YC + E_UST), lama_uzun_ust=(XC + E_UST, -6.5))
        rap, dk = d.kos(H, 750, g)
        oz = d.ozet(rap)
        r = min(rap, key=lambda x: x["dikme_min"])
        sonuc[f"e{e:.0f}_H{H}"] = dict(e=e, H=H, ozet=oz, kritik=dict(eleman=r["dikme_eleman"], N=r["dikme_N"], M=r["dikme_M"]),
                                      tau_max=max(x["tau_max"] for x in rap))
        print(f"e {e:5.0f}  H{H}: S_b {oz['dikme_min'][0]:.2f} ({oz['dikme_min'][1]}, {r['dikme_eleman']}, M {r['dikme_M']}) | "
              f"S_vM {oz['S_vM_min'][0]} ({oz['S_vM_min'][1]}) | lama {oz['lama_min'][0]:.2f} | λ {oz['lam_sis'][0]:.1f} | "
              f"kalkma {oz['kalkma_max']:.2f} | ΔN {oz['capraz_kontrol_max_dN']:.1e}", flush=True)
yol = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sonuclar", "ddl8_cad_k60.json" if len(sys.argv) < 2 else f"ddl8_cad_k60_e{sys.argv[1].replace(',', '_')}.json")
json.dump(sonuc, open(yol, "w"), ensure_ascii=False, indent=1, default=lambda o: float(o) if hasattr(o, "__float__") else str(o))

#!/usr/bin/env python3
"""İ-37 el hesabı: UB-02 (L60×40×4 basma çubuğu) → ped düşey Ø10 pimi yük yolu (Deniz Arslan, 2026-12-09).

Geometri (Emre 12-09 mesajı, CAD v0.1): UB-02 dikey kanadı y −5…−1, z H−70…H−10; yatay kanat içeride z H−14…H−10;
ped'e düşey Ø10 pimle (58, 18) bağlı; dikey kanat dikmeden 175 mm SONRA başlar → pim ile L başlangıcı arasında
yalnız yatay kanat (40×4 lama) var (yorum, Emre teyidi gerekli: TAHMİN).
Eksenel kuvvet N: CAD-K60 çerçevesinden (e = 70, LC-K4x ±, H1000 ve H1750), en büyük basınç.
Kontroller (§13, G2):
  (a) pim kesmesi tek kesme f_up 600 /1,25; (b) yatay kanatta ezilme e1 20 (TAHMİN);
  (c) 175 mm yalnız-lama bölgesi: N + N·e_z (L ağırlık merkezi ↔ lama orta düzlemi) + N·e_y (dikey kanat düzlemi ↔ pim),
      zayıf eksende basınçlı-eğilme, α kapalı form (13.1.4), Ncr = π²EI/L² (iki ucu mafsallı, muhafazakâr değil: L-tarafı rijit).
Çalıştırma: python3 analiz/ddl8_i37.py → analiz/sonuclar/ddl8_i37.json
"""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ddl8_cerceve as d
from dis_dikme_fizibilite import kesit, alfa_s

XC, YC = 11.6, 13.6
Nmax = 0.0
for H in (1000, 1750):
    g = dict(d.GEOM_CAD, t=8.0, x_sabit=False, lama_kisa=(-8.5, YC + 70), lama_uzun=(XC + 70, -6.5),
             lama_kisa_ust=(-8.5, YC + 35), lama_uzun_ust=(XC + 35, -6.5))
    N, M, sec, dk = d.model_tanim(H, g)
    L = d.yukler(H, 750, g)
    for lc in [k for k in L if "K4x" in k or "K2b" in k]:
        res, R = d.pynite_coz(N, M, sec, L[lc])
        for ad in ("BUA", "BUB"):
            Nmax = max(Nmax, -res[ad]["N"])
N_kN = Nmax / 1e3
tc = 4 - 0.04
# L60×40×4: dikey 60 (y-z düzleminde z), yatay 40 üstte; ağırlık merkezi z (üst yüzden)
s = kesit([(0, tc, 0, 60, 1), (tc, 40, 60 - tc, 60, 1)])      # (y, z) — z yukarı, üst yüz 60
ez = (60 - s["yc"]) - tc / 2                                   # L ağırlık merkezi ↔ lama orta düzlemi (düşey)
ey = 18 - (-3.0)                                               # pim y 18 ↔ dikey kanat orta düzlemi y −3
A = 40 * tc
I_z = 40 * tc ** 3 / 12; W_z = 40 * tc ** 2 / 6               # zayıf (düşey eğilme)
W_y = tc * 40 ** 2 / 6
Lb = 175.0
Ncr = math.pi ** 2 * 210000 * I_z / Lb ** 2
m = (Nmax * (ez + Lb / 200)) / W_z + Nmax * ey / W_y
a_c = alfa_s(N_kN, m, A, Ncr, 350.0)
Fv = 0.6 * math.pi * 25 * 600 / 1.25 / 1e3
e1 = 20.0
ab = min(e1 / (3 * 10.5), 430 / 600 * 600 / 430, 1.0)
Fb = 2.5 * ab * 430 * 10 * tc / 1.25 / 1e3
out = dict(N_kN=round(N_kN, 2), ez_mm=round(ez, 1), ey_mm=ey, Ncr_kN=round(Ncr / 1e3, 1),
           S_pim_kesme=round(Fv / N_kN, 2), S_ezilme=round(Fb / N_kN, 2), alfa_lama_bolgesi=round(a_c, 2),
           not_="175 mm yalnız-lama bölgesi yorumu TAHMİN (Emre teyidi); ez L ağırlık merkezinden")
print(out)
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sonuclar", "ddl8_i37.json"), "w"), ensure_ascii=False, indent=1)

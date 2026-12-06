"""Rev D tanı: H1750 LC-K4 kümesinde dikme üyelerinin en kötü 3 oranı. Kullanım: python3 analiz/revD_tani.py <EY_UST_A> <EY_UST_B> <EY_ALT> <M> [b_k:t_k dikme]"""
import sys, os, numpy as np
sys.path.insert(0, "/home/claude/smartdeck/analiz")
import revD_H1750 as D
from revD_H1750 import R, P, GEO, v13, V12
eu, eb, ea, M = map(float, sys.argv[1:5]); tk = sys.argv[5] if len(sys.argv) > 5 else ""
D.CFG.update(EY_UST=eu, EY_UST_B=eb, EY_ALT=ea)
R.kur("gercek", True); V12.eleman_kontrol = D._ek_goreli
GEO.cerceve_modeli = D.cerceve_revD
v = D.varyant(True, 12.0)
if tk:
    b, t = tk.split(":"); v["dikme"]["b_k"] = [float(x) for x in b.split(",")]; v["dikme"]["t_k"] = [float(x) for x in t.split(",")]; v["dikme"]["b0"] = v["dikme"]["b_k"][0]
H = 1750.0
m, lab = GEO.cerceve_modeli(v, H); c = GEO.ic_mesafe(v)
L = [x for x in v13.lc_listesi(m, lab, c, H, M, bilgi=False) if x[0].startswith("LC-K4 sürtme 3.7kN")]
res=[]
for ad, F, s in L:
    r = m.coz(F); lam = m.burkulma(r["N"], 1)[0][0]
    ek = V12.eleman_kontrol(v, m, r, H, lam)
    for u,x in ek.items():
        if x["grup"]=="dikme":
            hb = 3.0 if x["N"] < 0 else 2.0
            res.append((x["alfa"]/hb, x["alfa"], u, x["N"]/1e3, x["M"]/1e6, ad))
res.sort()
for x in res[:3]: print(sys.argv[1:], "oran %.3f a %.3f %s N %.2f M %.3f %s" % x)

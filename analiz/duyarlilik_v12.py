"""v1.2 duyarlılık: bacak alt bağlantı yüksekliği z_diyag_alt ile dikme kesiti (geometri önerisi, KARAR DEĞİL).
Sonuç CSV'lerini kirletmez (yaz=False). Kullanım: python3 analiz/duyarlilik_v12.py V2 V4
-> analiz/sonuclar/duyarlilik_v12_zdiyag.csv
"""
import os, sys, copy
from multiprocessing import Pool
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(KOK, "cad")); sys.path.insert(0, os.path.join(KOK, "analiz"))
import parametreler as P
import geometri as GEO
import varyant_analiz as VA

SENARYO = [(75.0, 55, 2.0), (75.0, 50, 2.0)]


def kos(arg):
    vad, zd, b, t = arg
    v = copy.deepcopy(P.VARYANTLAR[vad]); v["z_diyag_alt"] = zd; v["dikme"]["b0"] = b; v["dikme"]["t"] = t
    en = None
    for H in P.H_KADEMELER:
        o = VA.ozet(VA.analiz(vad, float(H), yazdir=False, yaz=False, v=v))
        r = min(o["SF_akma"][0] / 2, o["SF_burkulma"][0] / 3, o["lam_cr_sis"][0] / 3, o["pim_kademe_oran"][0], o["pim_uc_oran"][0])
        if en is None or r < en[0]:
            en = (r, H, o["SF_burkulma"][0], o["SF_burkulma"][2], o["pim_kademe_oran"][0])
    return (vad, zd, f"{b}x{t}", round(GEO.kutle(v)[0], 2), all(GEO.katlanmis_olcu(v)["uyum"].values()),
            round(en[0], 3), en[1], round(en[2], 2), en[3], round(en[4], 2))


if __name__ == "__main__":
    args = [(vad, zd, b, t) for vad in sys.argv[1:] or ["V2", "V4"] for zd, b, t in SENARYO]
    with Pool(2) as p:
        res = p.map(kos, args)
    yol = os.path.join(KOK, "analiz", "sonuclar", "duyarlilik_v12_zdiyag.csv")
    with open(yol, "w") as f:
        f.write("varyant;z_diyag_alt;dikme;unite_kg_geometri;katlanma_uyum;min_oran(>=1 gecer);H;S_b;kritik;pimK_oran\n")
        for r in res:
            f.write(";".join(str(x) for x in r) + "\n")
            print(r)

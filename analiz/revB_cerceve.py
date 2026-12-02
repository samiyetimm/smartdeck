"""Rev B (a1.7) çerçeve yeniden koşusu, yalnız iki H: dikme pimi Ø16 (delik Ø16,5 → net kesit) + X kol-2 kaçıklığı e_x.
Kullanım: python3 analiz/revB_cerceve.py <H> <e_x>  -> analiz/sonuclar/revB_cerceve_H<H>_e<e_x>.json
Kabul: v13.coz_x_kacik e_x'i dört X alt ucuna (A_x1, B_x1) +x yönünde uygular. Rev B'de kaçıklık B alt ucu (SD-BK-05)
ve A tepesinde (SD-DK-03) → model A tepesi yerine A altına koyar (moment büyüklüğü aynı, yeri farklı; A tepesi iç boru
için ayrıca el hesabı revB_detay.py §K-2). Kol-1 alt uçlarına da uygulandığı için toplamda muhafazakâr."""
import os, sys, json, copy
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(KOK, "cad")); sys.path.insert(0, os.path.join(KOK, "analiz"))
import v13

SON = os.path.join(KOK, "analiz", "sonuclar")

if __name__ == "__main__":
    H, ex = float(sys.argv[1]), float(sys.argv[2])
    with open(os.path.join(SON, "tarama_V2_v13_D70.json")) as f:
        v = copy.deepcopy(json.load(f)["v"])
    v["dikme"]["pim_d"] = 16
    sat, bilg = v13.analiz(v, H, e_x=ex, bilgi=False)
    ol = [(a, k) for a, k in sat if k["sinif"] == "olasi"]
    kz = [(a, k) for a, k in sat if k["sinif"] == "kaza"]
    def mn(s, key):
        a, k = min(s, key=lambda x: x[1][key]); return [k[key], a]
    out = {"H": H, "e_x": ex, "pim_d_dikme": 16,
           "oran_tum_olasi": mn(ol, "oran"), "oran_guv_olasi": mn(ol, "oran_guv"),
           "alfa_min_olasi": mn(ol, "alfa_min"), "S_b_olasi": mn(ol, "S_b"), "lam_olasi": mn(ol, "lam"),
           "oran_tum_kaza": mn(kz, "oran"), "Rz_min": mn(ol, "Rz_min")}
    for g in ("dikme", "x_capraz", "yatay_kol", "diyag_kol"):
        a, k = min(ol, key=lambda x: x[1]["oran_g"][g])
        out[f"oran_{g}"] = [k["oran_g"][g], k["kritik_g"][g], a]
    for g in ("dikme", "x_capraz"):
        a, k = min(ol, key=lambda x: x[1]["pimK"].get(g, (9, "", 9))[0])
        out[f"pim_{g}"] = [k["pimK"][g][0], k["pimK"][g][1], k["pimK"][g][2], a]
    with open(os.path.join(SON, f"revB_cerceve_H{int(H)}_e{int(ex)}.json"), "w") as f:
        json.dump(out, f, ensure_ascii=False, indent=1, default=float)
    print(json.dumps(out, ensure_ascii=False, indent=1, default=float))

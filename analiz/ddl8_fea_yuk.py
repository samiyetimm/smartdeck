#!/usr/bin/env python3
"""DD-L8 FEA yük çıkarımı (Deniz Arslan, 2026-12-10).

CAD-K60 çerçevesinden (ddl8_cerceve, GEOM_CAD, X üst ucu bilezikte, alt/üst dil e 70 — K-63 rev 1) her H, her LC ve her köşe
için köşe-yerel eksende (palet içi +x, +y; ayna köşeler dönüştürülür):
  * bilezik yükleri: ped (dış yük, z H, moment z H+60 kolundan), kısa uç dil pimi (X kısa lama + KK kirişi, z H−45),
    uzun kenar (X uzun lama + BU basma çubuğu → UB-02 → ped pimi), K1b uç kuvveti (z 1810);
  * orta ek kesit kuvvetleri z 740'ta (eleman 740 → H−45 doğrusal: düğüm yükü yok) — F ve M (ağırlık merkezinde).
Çalıştırma: python3 analiz/ddl8_fea_yuk.py → analiz/sonuclar/fea/ddl8_fea_yuk.json
Ölçüt (seçim): bilezik için dikmenin bilezik altı kesitinde τ (T) ve σ; ek için z 740 σ = N/A + M/W (kaba). En kötü 3 LC FEA'ya gider.
"""
import json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ddl8_cerceve as d

XC, YC = 11.6, 13.6
E_ALT = float(os.environ.get("SD_E_ALT", 70)); E_UST = float(os.environ.get("SD_E_UST", 70))
V02 = len(sys.argv) > 1 and sys.argv[1] == "v02"     # v0.2 (Emre 12-10): UB kulak düğümleri bk/bu ayrı
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sonuclar", "fea")
os.makedirs(OUT, exist_ok=True)


def yerel_F(v, sx, sy):
    return np.array([sx * v[0], sy * v[1], v[2]])


def yerel_M(m, sx, sy):
    return np.array([sy * m[0], sx * m[1], sx * sy * m[2]])


def dugum_kuvveti(res, M, nd, haric=("R",)):
    """Düğüme bağlı (R* rijit bağlar hariç) elemanların düğüme uyguladığı kuvvet, global."""
    F = np.zeros(3)
    for ad, i, j, s, tip, grup, ref in M:
        if ad.startswith(haric):
            continue
        fg = res[ad]["fg"]
        if i == nd:
            F -= fg[0:3]
        elif j == nd:
            F -= fg[6:9]
    return F


def main():
    if V02:
        import ddl8_v02
        g = ddl8_v02.GEOM_V02
    else:
        g = dict(d.GEOM_CAD, t=8.0, x_sabit=False, dz_lama_ust=-45.0,
                 lama_kisa=(-8.5, YC + E_ALT), lama_uzun=(XC + E_ALT, -6.5),
                 lama_kisa_ust=(-8.5, YC + E_UST), lama_uzun_ust=(XC + E_UST, -6.5))
    kayit = []
    for H in (1000, 1250, 1500, 1750):
        N, M, sec, dk = d.model_tanim(H, g)
        cen = np.array([dk["xc"], dk["yc"]])
        L = d.yukler(H, 750, g)
        zl = H + g["dz_lama_ust"]
        for lc, yuk in L.items():
            res, R = d.pynite_coz(N, M, sec, yuk)
            for c in d.koseler():
                k, X0, Y0, sx, sy = c
                v = yuk.get(f"{k}_otr", np.zeros(6))
                ped_F = yerel_F(v[0:3], sx, sy); ped_M = yerel_M(v[3:6], sx, sy)
                Fk = yerel_F(dugum_kuvveti(res, M, f"{k}_lku"), sx, sy)
                Fu = yerel_F(dugum_kuvveti(res, M, f"{k}_luu"), sx, sy)
                vt = yuk.get(f"{k}_z{g['z_tepe']:.0f}", np.zeros(6))
                Ft = yerel_F(vt[0:3], sx, sy)
                # orta ek: eleman D{k}_740 (740 → zl), j ucu
                ad = f"D{k}_740"
                fg = res[ad]["fg"]
                fj, mj = fg[6:9], fg[9:12]
                rj = np.array([*d.gl(c, (dk["xc"], dk["yc"]), zl)])
                rc = np.array([*d.gl(c, (dk["xc"], dk["yc"]), 740.0)])
                m740 = mj + np.cross(rj - rc, fj)            # üst parçanın z 740 kesitine etkisi (alt parçaya)
                ek_F = yerel_F(fj, sx, sy); ek_M = yerel_M(m740, sx, sy)
                # bilezik altı kesit (eleman 740 → zl, j ucu): T ve M
                bz_F = ek_F; bz_M = yerel_M(mj, sx, sy)
                ekstra = {}
                if V02:
                    ekstra = dict(ub01_F=yerel_F(dugum_kuvveti(res, M, f"{k}_bk"), sx, sy),
                                  ub02_F=yerel_F(dugum_kuvveti(res, M, f"{k}_bu"), sx, sy))
                kayit.append(dict(H=H, lc=lc, kose=k, ped_F=ped_F, ped_M=ped_M, dil_kisa_F=Fk, uzun_F=Fu, tepe_F=Ft, **ekstra,
                                  ek_F=ek_F, ek_M=ek_M, bz_F=bz_F, bz_M=bz_M))
        print("H", H, "tamam", flush=True)
    # seçim
    gs = dk["gross"]
    A = gs["A"]; Wmin = gs["Imin"] / 60.0 if "Imin" in gs else 1.0

    def ek_puan(r):
        Mb = math.hypot(r["ek_M"][0], r["ek_M"][1])
        return max(-r["ek_F"][2], 0) / A + Mb / Wmin + abs(r["ek_M"][2]) * 8 / dk["J"] * math.sqrt(3) / 2

    def bz_puan(r):
        return abs(r["bz_M"][2]) * 8 / dk["J"] + 0.3 * math.hypot(r["bz_M"][0], r["bz_M"][1]) / Wmin

    sec_ek = sorted(kayit, key=ek_puan, reverse=True)
    sec_bz = sorted(kayit, key=bz_puan, reverse=True)

    def tekil(lst, n=3):
        o, s = [], set()
        for r in lst:
            key = r["lc"][:8] + r["lc"][-2:]
            if key in s:
                continue
            s.add(key); o.append(r)
            if len(o) == n:
                break
        return o
    js = dict(geom=dict(E_ALT=E_ALT, E_UST=E_UST, xc=dk["xc"], yc=dk["yc"], A=A, J=dk["J"]),
              ek_secim=[dict(r, puan=ek_puan(r)) for r in tekil(sec_ek)],
              bilezik_secim=[dict(r, puan=bz_puan(r)) for r in tekil(sec_bz)])
    for k in ("ek_secim", "bilezik_secim"):
        print(k)
        for r in js[k]:
            print(f"  H{r['H']} {r['lc']} {r['kose']} puan {r['puan']:.0f}  ekF {np.round(r['ek_F']/1e3,2)} ekM {np.round(r['ek_M']/1e6,3)} "
                  f"bzM {np.round(r['bz_M']/1e6,3)} ped {np.round(r['ped_F']/1e3,2)} kisa {np.round(r['dil_kisa_F']/1e3,2)} uzun {np.round(r['uzun_F']/1e3,2)}")
    # v0.2: K2b köşe (düşey 6,6 kN) bilezik seçimine eklenir (pim/duvar ezilmesi)
    k2 = [r for r in kayit if r["lc"].startswith("LC-K2b") and r["kose"] == "A0" and r["H"] == 1750]
    if k2:
        js["bilezik_secim"].append(dict(max(k2, key=lambda r: -r["ped_F"][2]), puan=0.0))
    js["v02"] = V02
    json.dump(js, open(os.path.join(OUT, "ddl8_fea_yuk_v02.json" if V02 else "ddl8_fea_yuk.json"), "w"), ensure_ascii=False, indent=1,
              default=lambda o: o.tolist() if hasattr(o, "tolist") else float(o))


if __name__ == "__main__":
    main()

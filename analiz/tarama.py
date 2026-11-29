"""Kesit × et kalınlığı × bindirme × pim çapı taraması (2. vardiya).

Yöntem (koordinat taraması, grup bazında "en hafif uygun"):
  Her eleman grubu (dikme, x_capraz, yatay_kol, diyag_kol) için aday (b0, t) listesi
  kütleye göre sıralanır. Diğer gruplar sabitken, grubun kendi kontrollerini sağlayan
  en hafif aday seçilir. 3 tur tekrarlanır, sonunda tüm sistem tam kontrol edilir.
  Grubun kendi kontrolleri:
    - akma SF ≥ 2 (perfore net kesit + teleskop boşluğu başlangıç kusuru, 2. mertebe)
    - sistem burkulması λ ≥ 3 ya da burkulma modu bu grupta değil
    - kademe pimi (çift kesme + ezilme) SF ≥ 2
  Kısıtlar: (b − 3t)/t ≤ 34 (EN 1993-1-1 sınıf 3 sınırı, S350 için ≈ 42ε), iç kademe ≥ 20 mm.
Hız için tarama H = 1750'de ve azaltılmış LC kümesiyle yapılır; seçilen tasarım
varyant_analiz.py ile tüm LC'lerde ve iki yükseklikte doğrulanır.

Kullanım: python3 analiz/tarama.py <taban_varyant> <bindirme> <pim_kademe_d> [etiket]
Çıktı: analiz/sonuclar/tarama_<etiket>.csv (tüm denemeler) ve ekrana sonuç sözlüğü.
"""
import os, sys, copy, json, time
import numpy as np
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(KOK, "cad")); sys.path.insert(0, os.path.join(KOK, "analiz"))
import parametreler as P
import geometri as GEO
from yukler import yuk_durumu
from varyant_analiz import pim_kontrol

B_ADAY = [20, 25, 30, 35, 40, 45, 50]
T_ADAY = [1.0, 1.25, 1.5, 2.0]
PIM_UC_ADAY = [8, 10, 12, 14, 16]
PIM_KADEME_ADAY = [8, 10, 12, 14, 16]
H_TARAMA = 1750.0


def azaltilmis_lc(lab, c):
    L = [("LC2", yuk_durumu(lab, c, gz=P.PHI_DIN), True),
         ("LC6D++", yuk_durumu(lab, c, gz=P.PHI_DIN, ex=P.E_X, ey=P.E_Y), False)]
    for ex, ey in ((P.E_X, P.E_Y), (-P.E_X, -P.E_Y), (P.E_X, -P.E_Y)):
        for yon in ("x", "y"):
            for s in (1, -1):
                L.append((f"LC6H {ex:+.0f}{ey:+.0f} {yon}{s:+d}",
                          yuk_durumu(lab, c, ex=ex, ey=ey, ah=s * (P.C_ILERI if yon == "x" else P.C_Y_TASARIM),
                                     yon=yon), ex > 0 and ey > 0))
    return L


def adaylar(n):
    out = []
    for b in B_ADAY:
        for t in T_ADAY:
            if b - 5 * (n - 1) < 20 or (b - 3 * t) / t > 34:
                continue
            out.append((b, t))
    return out


def grup_kg(v, g):
    tb = GEO.teleskop_bilgi(v)[g]
    return sum(tb["Ls"] * s["A"] * P.RHO for s in tb["kesitler"]) * GEO.adet(v, g)


def degerlendir(v, H=H_TARAMA, burk_hepsi=False):
    """Grup bazında SF'ler. Dönüş dict."""
    m, lab = GEO.cerceve_modeli(v, H)
    c = GEO.ic_mesafe(v)
    tb = GEO.teleskop_bilgi(v)
    gr = np.array([e["grup"] for e in m.eleman])
    adl = np.array([e["ad"] for e in m.eleman])
    sf_y = {g: 9e9 for g in GEO.ELEMANLAR}
    sf_pim = {g: 9e9 for g in GEO.ELEMANLAR}
    Nmax_g = {g: 0.0 for g in GEO.ELEMANLAR}
    lam_min, sucu = 9e9, None
    Fuc = 0.0
    Lgerc = GEO.uye_boylari(v, H)
    for ad, F, burk in azaltilmis_lc(lab, c):
        r = m.coz(F)
        sig = m.gerilme(r)
        for g in GEO.ELEMANLAR:
            mask = gr == g
            tel_mi = not (g == "x_capraz" and GEO.gergili(v))
            if tel_mi:
                # teleskop boşluğu + üretim eğriliği başlangıç kusuru (eleman bazında)
                tel = v[g]; ks = tb[g]["kesitler"]; smin = ks[-1]
                delta = (5.0 - 2 * tel["t"]) if tel["n"] > 1 else 0.0
                theta = delta / tel["bindirme"] if tel["n"] > 1 else 0.0
                L = Lgerc[g]
                e0 = theta * L / 4 + L / 1000.0
                Ncr = np.pi ** 2 * P.E_MOD * smin["Iy"] / L ** 2
                for uye in set(adl[mask]):
                    mm = adl == uye
                    Nc = max(-r["N"][mm].min(), 0.0)
                    if Nc >= Ncr:
                        sf_y[g] = 0.0; continue
                    s_add = Nc * e0 / (1 - Nc / Ncr) / smin["W_net"]
                    sf_y[g] = min(sf_y[g], P.FY_BORU / (sig[mm].max() + s_add))
                Nmax_g[g] = max(Nmax_g[g], np.abs(r["N"][mask]).max())
            else:
                sf_y[g] = min(sf_y[g], P.FY_BORU / max(sig[mask].max(), 1e-9))
        for n, e in enumerate(m.eleman):
            if e["grup"] in ("x_capraz", "yatay_kol", "diyag_kol") and e["aktif"]:
                f = r["uc"][n]
                Fuc = max(Fuc, np.linalg.norm(f[0:3]), np.linalg.norm(f[6:9]))
        if burk or burk_hepsi:
            lam, md = m.burkulma(r["N"], 1)
            if lam[0] < lam_min:
                lam_min = lam[0]
                ph = md[0]; amp = {}
                for e in m.eleman:
                    d = np.linalg.norm([ph[m.dof[e["i"]][k]] for k in range(3)])
                    amp[e["grup"]] = max(amp.get(e["grup"], 0), d)
                sucu = max(amp, key=amp.get)
    # kademe pimi: grup başına gereken en küçük çap (çift kesme + ezilme, SF ≥ 2)
    d_kad = {}
    for g in GEO.ELEMANLAR:
        if g == "x_capraz" and GEO.gergili(v) or v[g]["n"] == 1:
            continue
        d_kad[g] = next((d for d in PIM_KADEME_ADAY
                         if min(pim_kontrol(Nmax_g[g], d, v[g]["t"])) >= P.SF_STATIK), None)
        sf_pim[g] = 9e9 if d_kad[g] else 0.0
    # uç pimi: en ince kol/çapraz cidarı
    t_uc = min(v[g]["t"] for g in ("yatay_kol", "diyag_kol"))
    d_uc = next((d for d in PIM_UC_ADAY if min(pim_kontrol(Fuc, d, t_uc)) >= P.SF_STATIK), None)
    return {"sf_y": sf_y, "sf_pim": sf_pim, "lam": lam_min, "sucu": sucu, "F_uc": Fuc, "d_uc": d_uc,
            "d_kad": d_kad}


def grup_uygun(d, g):
    return (d["sf_y"][g] >= P.SF_STATIK and d["sf_pim"][g] >= P.SF_STATIK
            and (d["lam"] >= P.SF_BURKULMA or d["sucu"] != g))


def tam_uygun(d):
    return (all(d["sf_y"][g] >= P.SF_STATIK and d["sf_pim"][g] >= P.SF_STATIK for g in GEO.ELEMANLAR)
            and d["lam"] >= P.SF_BURKULMA and d["d_uc"] is not None)


def tara(v0, bindirme, pim_d, etiket, turlar=3, log=None):
    v = copy.deepcopy(v0)
    v["pim_kademe_d"] = pim_d
    gruplar = [g for g in GEO.ELEMANLAR if not (g == "x_capraz" and GEO.gergili(v))]
    for g in gruplar:
        v[g]["bindirme"] = float(bindirme)
        v[g]["b0"], v[g]["t"] = 50 if v[g]["n"] < 4 else 50, 2.0   # ağır başlangıç
    kayit = []
    for tur in range(turlar):
        degisim = False
        for g in gruplar:
            onceki = (v[g]["b0"], v[g]["t"])
            ad = sorted(adaylar(v[g]["n"]), key=lambda bt: grup_kg({**v, g: {**v[g], "b0": bt[0], "t": bt[1]}}, g))
            secilen = None
            for (b, t) in ad:
                v[g]["b0"], v[g]["t"] = b, t
                d = degerlendir(v)
                kayit.append({"tur": tur, "grup": g, "b0": b, "t": t, "kg": GEO.kutle(v)[0],
                              "sf_y": round(d["sf_y"][g], 3), "sf_pim": round(d["sf_pim"][g], 3),
                              "lam": round(d["lam"], 3), "sucu": d["sucu"], "uygun": grup_uygun(d, g)})
                if grup_uygun(d, g):
                    secilen = (b, t)
                    if d["d_kad"].get(g):
                        v[g]["pim_d"] = d["d_kad"][g]
                    break
            if secilen is None:
                v[g]["b0"], v[g]["t"] = 50, 2.0
            if (v[g]["b0"], v[g]["t"]) != onceki:
                degisim = True
            if log:
                print(f"  [{etiket}] tur {tur} {g:10s} -> {v[g]['b0']}x{v[g]['t']}  ({len(kayit)} değerlendirme)", file=log, flush=True)
        if not degisim and tur > 0:
            break
    # son kontrol; uygun değilse en çok etkilenen grubu bir adım büyüt
    for _ in range(12):
        d = degerlendir(v, burk_hepsi=True)
        for g2, dd in d["d_kad"].items():
            if dd:
                v[g2]["pim_d"] = dd
        if tam_uygun(d):
            break
        kotu = [g for g in gruplar if d["sf_y"][g] < 2 or d["sf_pim"][g] < 2]
        if d["lam"] < P.SF_BURKULMA:
            kotu.append(d["sucu"])
        g = kotu[0]
        ad = sorted(adaylar(v[g]["n"]), key=lambda bt: grup_kg({**v, g: {**v[g], "b0": bt[0], "t": bt[1]}}, g))
        i = ad.index((v[g]["b0"], v[g]["t"]))
        if i + 1 < len(ad):
            v[g]["b0"], v[g]["t"] = ad[i + 1]
    v["pim_kol_d"] = d["d_uc"] or 16
    mk, kalem = GEO.kutle(v)
    ko = GEO.katlanmis_olcu(v)
    sonuc = {"etiket": etiket, "uygun": tam_uygun(d), "kg": round(mk, 2),
             "katlanmis_mm": [round(x) for x in ko["boyut_mm"]], "en_uzun_mm": round(ko["en_uzun_mm"]),
             "hacim_L": round(ko["hacim_L"], 1), "katlanma_uyum": all(ko["uyum"].values()),
             "lam": round(d["lam"], 2), "sf_y_min": round(min(d["sf_y"].values()), 2),
             "pim_kademe_d": pim_d, "pim_kol_d": v["pim_kol_d"], "bindirme": bindirme,
             "kesitler": {g: f"{v[g]['b0']}x{v[g]['t']} n={v[g]['n']} pim Ø{v[g].get('pim_d', '-')}" for g in gruplar},
             "v": v}
    yol = os.path.join(KOK, "analiz", "sonuclar", f"tarama_{etiket}.csv")
    with open(yol, "w") as f:
        f.write(";".join(kayit[0].keys()) + "\n")
        for k in kayit:
            f.write(";".join(str(x) for x in k.values()) + "\n")
    with open(os.path.join(KOK, "analiz", "sonuclar", f"tarama_{etiket}.json"), "w") as f:
        json.dump(sonuc, f, ensure_ascii=False, indent=1, default=float)
    return sonuc


if __name__ == "__main__":
    taban = sys.argv[1]; ov = float(sys.argv[2]); pd = float(sys.argv[3])
    et = sys.argv[4] if len(sys.argv) > 4 else f"{taban}_ov{int(ov)}_p{int(pd)}" + (
        f"_fy{int(P.FY_BORU)}" if P.FY_BORU != 350.0 else "") + (
        f"_cy{P.C_Y_TASARIM}" if P.C_Y_TASARIM != 0.8 else "")
    t0 = time.time()
    s = tara(P.VARYANTLAR[taban], ov, pd, et, log=sys.stdout)
    s.pop("v")
    print(json.dumps(s, ensure_ascii=False, default=float))
    print(f"süre {time.time() - t0:.0f} s")

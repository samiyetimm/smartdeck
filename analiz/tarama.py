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
            if b - 5 * (n - 1) < 20 or (b - 3 * t) / t > P.sinif_siniri():   # T1: 42ε (eski sabit 34 kalktı)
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


# =====================================================================================
# v1.2 taraması (docs/sartname.md §13): S6 pim seti sabit (dikme Ø14, diğer tümü Ø10), X = bacak boru seti,
# kontroller: kusurlu 2. mertebe α (L/200 + n−1 eklem kırığı, δ_max), λ_cr,sis ≥ 3, P1–P10, sınıf 42ε (t − 0,04).
# Hız için H = 1750'de azaltılmış LC kümesi; sistem özdeğeri 3 LC'de, diğer LC'lerde bu üçünün en küçüğü
# dikme Ncr'si için kullanılır (TAHMİN, tarama yaklaşımı). Seçilen tasarım tam_analiz.py ile tüm LC/H'de doğrulanır.
B_ADAY_V12 = [20, 25, 30, 35, 40, 45, 50, 55, 60]   # v1.2: 55 ve 60 eklendi
T_ADAY_V12 = [1.0, 1.25, 1.5, 2.0, 2.5]           # v1.2: 2,5 eklendi


def adaylar_v12(n, alt=None):
    out = []
    for b in B_ADAY_V12:
        for t in T_ADAY_V12:
            td = P.t_tasarim(t)
            if b - 5 * (n - 1) < 20 or (b - 3 * td) / td > P.sinif_siniri():
                continue
            if alt and (b < alt[0] or t < alt[1]):     # pratik alt sınır: b ≥ b_alt ve t ≥ t_alt
                continue
            out.append((b, t))
    return out


def azaltilmis_lc_v12(lab, c, H):
    import v12 as V12
    from yukler import hG
    hg, phi = hG(H), V12.sway_phi(H)
    L = [("LC2", yuk_durumu(lab, c, gz=P.PHI_DIN, h_g=hg, sway=(phi, 1, 1)), True),
         ("LC6D++", yuk_durumu(lab, c, gz=P.PHI_DIN, ex=P.E_X, ey=P.E_Y, h_g=hg, sway=(phi, 1, 1)), False)]
    for ex, ey in ((P.E_X, P.E_Y), (-P.E_X, -P.E_Y), (P.E_X, -P.E_Y)):
        for yon in ("x", "y"):
            for s in (1, -1):
                L.append((f"LC6H {ex:+.0f}{ey:+.0f} {yon}{s:+d}",
                          yuk_durumu(lab, c, ex=ex, ey=ey, ah=s * (P.C_ILERI if yon == "x" else P.C_Y_TASARIM),
                                     yon=yon, h_g=hg), ex > 0 and ey > 0 and s > 0))
    for yon in ("x", "y"):
        L.append((f"LC2u {yon}", yuk_durumu(lab, c, gz=0.0, ah=0.5, yon=yon, h_g=hg), False))
    return L


def degerlendir_v12(v, H=H_TARAMA):
    import v12 as V12
    from varyant_analiz import servis_zarf, _uc_kuvvet, _uc_geo
    m, lab = GEO.cerceve_modeli(v, H)
    c = GEO.ic_mesafe(v)
    gr = np.array([e["grup"] for e in m.eleman])
    gruplar = GEO.ELEMANLAR + (["ust_baslik"] if v.get("ust_baslik") else [])
    Fg, Fu = servis_zarf(v, m, lab, H)
    LCs = azaltilmis_lc_v12(lab, c, H)
    cozum = []
    lam_min, sucu = 9e9, None
    for ad, F, burk in LCs:
        r = m.coz(F)
        if burk:
            lam, md = m.burkulma(r["N"], 1)
            if lam[0] < lam_min:
                lam_min = float(lam[0]); ph = md[0]; amp = {}
                for e in m.eleman:
                    d = np.linalg.norm([ph[m.dof[e["i"]][k]] for k in range(3)])
                    amp[e["grup"]] = max(amp.get(e["grup"], 0), d)
                sucu = max(amp, key=amp.get)
        cozum.append(r)
    a_g = {g: 9e9 for g in gruplar}; pk_g = {g: 9e9 for g in gruplar}; pu_g = {g: 9e9 for g in gruplar}
    for r in cozum:
        ek = V12.eleman_kontrol(v, m, r, H, lam_min)
        for x in ek.values():
            g = x["grup"]
            hedef = P.SF_BURKULMA if x["N"] < -1.0 else P.SF_STATIK
            a_g[g] = min(a_g[g], x["alfa"] / hedef)          # oran ≥ 1 geçer
        for g in GEO.ELEMANLAR:
            if (g == "x_capraz" and GEO.gergili(v)) or v[g].get("n", 1) < 2:
                continue
            Nmax = np.abs(r["N"][gr == g]).max()
            pk_g[g] = min(pk_g[g], V12.pim_oran(V12.pim_grup(v, g, Nmax, Fg.get(g, Nmax)))[0])
        for g, f in _uc_kuvvet(m, r).items():
            tu, bu = _uc_geo(v, g)
            pu_g[g] = min(pu_g[g], V12.pim_oran(V12.pim_uc(v, f, Fu.get(g, f), tu, bu))[0])
    return {"a": a_g, "pk": pk_g, "pu": pu_g, "lam": lam_min, "sucu": sucu}


def grup_uygun_v12(d, gs):
    return all(min(d["a"][g], d["pk"][g], d["pu"][g]) >= 1.0 for g in gs)


def tam_uygun_v12(d):
    return all(min(d["a"][g], d["pk"][g], d["pu"][g]) >= 1.0 for g in d["a"]) and d["lam"] >= P.SF_BURKULMA


def _ata(v, gs, bt):
    for g in gs:
        v[g]["b0"], v[g]["t"] = bt


def tara_v12(v0, etiket, turlar=3, log=None, alt=None):
    """alt: {grup: (b, t)} pratik alt sınırlar (yatay kol 30×1,5)."""
    v = copy.deepcopy(v0)
    alt = alt or {}
    gergi = GEO.gergili(v)
    # S6 pim seti
    for g in GEO.ELEMANLAR:
        if g == "x_capraz" and gergi:
            continue
        v[g]["pim_d"] = 14 if g == "dikme" else 10
    v["pim_kademe_d"] = 10.0; v["pim_kol_d"] = 10.0
    # tarama blokları: X bacakla aynı boru seti (S6)
    # sıra: önce X+bacak (λ_cr,sis'i belirler; dikme Ncr = λ·N buna bağlı), sonra yatay kol, en son dikme
    bloklar = [("diyag_kol",) if gergi else ("diyag_kol", "x_capraz"), ("yatay_kol",), ("dikme",)]
    if not gergi:
        v["x_capraz"]["b0"], v["x_capraz"]["t"] = v["diyag_kol"]["b0"], v["diyag_kol"]["t"]
    kayit = []

    def kg_blok(gs, bt):
        vv = copy.deepcopy(v); _ata(vv, gs, bt)
        return sum(grup_kg(vv, g) for g in gs)
    for tur in range(turlar):
        degisim = False
        for gs in bloklar:
            onceki = (v[gs[0]]["b0"], v[gs[0]]["t"])
            ad = sorted(adaylar_v12(v[gs[0]]["n"], alt.get(gs[0])), key=lambda bt: kg_blok(gs, bt))
            secilen = None
            for bt in ad:
                _ata(v, gs, bt)
                d = degerlendir_v12(v)
                ok = grup_uygun_v12(d, gs)
                kayit.append({"tur": tur, "grup": "+".join(gs), "b0": bt[0], "t": bt[1], "kg": round(GEO.kutle(v)[0], 3),
                              "oran_a": round(min(d["a"][g] for g in gs), 3), "oran_pimK": round(min(d["pk"][g] for g in gs), 3),
                              "oran_pimU": round(min(d["pu"][g] for g in gs), 3), "lam": round(d["lam"], 3),
                              "sucu": d["sucu"], "uygun": ok})
                if ok:
                    secilen = bt
                    break
            if secilen is None:
                _ata(v, gs, ad[-1])
            if (v[gs[0]]["b0"], v[gs[0]]["t"]) != onceki:
                degisim = True
            if log:
                print(f"  [{etiket}] tur {tur} {'+'.join(gs):18s} -> {v[gs[0]]['b0']}x{v[gs[0]]['t']}  ({len(kayit)} değerlendirme)",
                      file=log, flush=True)
        if not degisim and tur > 0:
            break
    for _ in range(12):
        d = degerlendir_v12(v)
        if tam_uygun_v12(d):
            break
        kotu = [gs for gs in bloklar if not grup_uygun_v12(d, gs)]
        if d["lam"] < P.SF_BURKULMA:
            kotu += [gs for gs in bloklar if d["sucu"] in gs]
        if not kotu:
            break
        gs = kotu[0]
        ad = sorted(adaylar_v12(v[gs[0]]["n"], alt.get(gs[0])), key=lambda bt: kg_blok(gs, bt))
        i = ad.index((v[gs[0]]["b0"], v[gs[0]]["t"]))
        if i + 1 >= len(ad):
            break
        _ata(v, gs, ad[i + 1])
    mk, _ = GEO.kutle(v)
    ko = GEO.katlanmis_olcu(v)
    gruplar = [g for g in GEO.ELEMANLAR if not (g == "x_capraz" and gergi)]
    sonuc = {"etiket": etiket, "yontem": "v1.2", "uygun": tam_uygun_v12(d), "kg": round(mk, 2),
             "katlanmis_mm": [round(x) for x in ko["boyut_mm"]], "hacim_L": round(ko["hacim_L"], 1),
             "katlanma_uyum": all(ko["uyum"].values()), "lam": round(d["lam"], 2),
             "oranlar": {k: {g: round(x, 3) for g, x in d[k].items() if x < 1e8} for k in ("a", "pk", "pu")},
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


def _main_v12():
    """python3 analiz/tarama.py v12 V2 [V4 ...]  -> tarama_<V>_v12.{csv,json}"""
    for vad in sys.argv[2:]:
        t0 = time.time()
        s = tara_v12(P.VARYANTLAR[vad], f"{vad}_v12", log=sys.stdout, alt={"yatay_kol": (30, 1.5)})
        s.pop("v")
        print(json.dumps(s, ensure_ascii=False, default=float))
        print(f"süre {time.time() - t0:.0f} s", flush=True)


if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "v12":
    _main_v12()
elif __name__ == "__main__":
    taban = sys.argv[1]; ov = float(sys.argv[2]); pd = float(sys.argv[3])
    et = sys.argv[4] if len(sys.argv) > 4 else f"{taban}_ov{int(ov)}_p{int(pd)}" + (
        f"_fy{int(P.FY_BORU)}" if P.FY_BORU != 350.0 else "") + (
        f"_cy{P.C_Y_TASARIM}" if P.C_Y_TASARIM != 0.8 else "")
    t0 = time.time()
    s = tara(P.VARYANTLAR[taban], ov, pd, et, log=sys.stdout)
    s.pop("v")
    print(json.dumps(s, ensure_ascii=False, default=float))
    print(f"süre {time.time() - t0:.0f} s")

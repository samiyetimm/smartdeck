"""Bir varyantın tüm yük durumlarında analizi.
Kullanım: python3 analiz/varyant_analiz.py V1 [H ...]
Çıktı: analiz/sonuclar/<V>_H<H>.csv, <V>_yuk_tablosu.csv, ekrana özet.

Kontroller (her LC):
 - Akma: σ = |N|/A_net + |My|/W_net + |Mz|/W_net (perfore net kesit, muhafazakâr toplam)
   + teleskop boşluğu başlangıç kusuru 2. mertebe ek gerilmesi (kusurlu_gerilme)
   SF_y = fy / σ_max          (hedef ≥ 2,0)
 - Burkulma: doğrusal özdeğer λ (tüm sistem, Kg)   SF_b = λ   (hedef ≥ 3,0)
 - Kademe pimleri (Ø pim_kademe_d) çift kesme + ezilme (EN 1993-1-8 tip 1,5·fy·d·t)
 - Kol/çapraz uç pimleri (Ø pim_kol_d) çift kesme + ezilme
 - Ayak tepkileri: kalkma (Rz<0) ve yatay kuvvet
"""
import os, sys, csv
import numpy as np
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(KOK, "cad")); sys.path.insert(0, os.path.join(KOK, "analiz"))
import parametreler as P
import geometri as GEO
from yukler import yuk_listesi, kanca_kuvveti, lc8
import v12 as V12

SONUC = os.path.join(KOK, "analiz", "sonuclar")


def pim_kontrol(F, d, t):
    """Çift kesmeli pim. F: pimden geçen kuvvet (N). t: en ince cidar."""
    Ap = np.pi * d * d / 4
    kesme = 2 * Ap * P.FY_PIM / np.sqrt(3)
    ezilme = 2 * 1.5 * P.FY_BORU * d * t
    F = max(F, 1e-9)
    return kesme / F, ezilme / F


def kusurlu_gerilme(v, m, r, sig, H):
    """Teleskop boşluğu + üretim eğriliği başlangıç kusurunun 2. mertebe eğilme
    gerilmesini basınçtaki teleskopik elemanların tüm alt elemanlarına ekler
    (muhafazakâr). e0 = (δ/bindirme)·L/4 + L/1000, δ = 5 − 2t (kademe çap boşluğu),
    σ_ek = N·e0 / (1 − N/Ncr) / W_net(en ince kademe), Ncr = π²EI/L² (mafsallı)."""
    tb = GEO.teleskop_bilgi(v)
    Lg = GEO.uye_boylari(v, H)
    adl = np.array([e["ad"] for e in m.eleman])
    gr = np.array([e["grup"] for e in m.eleman])
    out = sig.copy()
    for g in GEO.ELEMANLAR:
        if g == "x_capraz" and GEO.gergili(v):
            continue
        tel = v[g]; smin = tb[g]["kesitler"][-1]
        theta = (5.0 - 2 * tel["t"]) / tel["bindirme"] if tel["n"] > 1 else 0.0
        L = Lg[g]
        e0 = theta * L / 4 + L / 1000.0
        Ncr = np.pi ** 2 * P.E_MOD * smin["Iy"] / L ** 2
        for uye in set(adl[gr == g]):
            mm = adl == uye
            Nc = max(-r["N"][mm].min(), 0.0)
            ek = 1e9 if Nc >= Ncr else Nc * e0 / (1 - Nc / Ncr) / smin["W_net"]
            out[mm] = out[mm] + ek
    return out


def analiz(vad, H, burkulma=True, yazdir=True, yaz=True, v=None, m_ust=None):
    """yaz=False: sonuç CSV'sine yazmaz (duyarlılık / tarama / bisection, §13.0 G7).
    v: varyant sözlüğü (verilmezse P.VARYANTLAR[vad]); m_ust: üst yük kütlesi (kg, etiket bisection'ı)."""
    if P.YONTEM == "v1.2":
        return analiz_v12(vad, H, yazdir=yazdir, yaz=yaz, v=v, m_ust=m_ust)
    v = P.VARYANTLAR[vad] if v is None else v
    m, lab = GEO.cerceve_modeli(v, H)
    c = GEO.ic_mesafe(v)
    gruplar = np.array([e["grup"] for e in m.eleman])
    adlar = np.array([e["ad"] for e in m.eleman])
    ayaklar = [lab[k] for k in ("A1_0", "B1_0", "A2_0", "B2_0")]
    satirlar = []
    for ad, F in yuk_listesi(lab, c):
        r = m.coz(F)
        sig = kusurlu_gerilme(v, m, r, m.gerilme(r), H)
        k = int(np.argmax(sig))
        sf_y = P.FY_BORU / sig[k]
        lam = m.burkulma(r["N"], 1)[0][0] if burkulma else np.nan
        # grup bazında akma
        sf_grup = {g: P.FY_BORU / sig[gruplar == g].max() for g in GEO.ELEMANLAR}
        # kademe pimleri: her grubun max |N|'i, en ince iç kademe cidarı
        pim_k = []
        for g in GEO.ELEMANLAR:
            Nmax = np.abs(r["N"][gruplar == g]).max()
            pim_k.append(min(pim_kontrol(Nmax, v[g].get("pim_d", v["pim_kademe_d"]), v[g]["t"])) if v[g].get("n", 1) > 1 else 9e9)
        # uç pimleri: mafsallı elemanların uç bileşke kuvveti
        Fuc = 0.0; t_uc = 9e9
        for n, e in enumerate(m.eleman):
            if e["grup"] in ("x_capraz", "yatay_kol", "diyag_kol"):
                f = r["uc"][n]
                Fuc = max(Fuc, np.linalg.norm(f[0:3]), np.linalg.norm(f[6:9]))
                if not e["cekme"]:
                    t_uc = min(t_uc, v[e["grup"]]["t"])
        sf_pim_uc = min(pim_kontrol(Fuc, v["pim_kol_d"], t_uc))
        Rz = [r["R"][m.dof[a][2]] for a in ayaklar]
        Rh = [np.hypot(r["R"][m.dof[a][0]], r["R"][m.dof[a][1]]) for a in ayaklar]
        utop = max(np.linalg.norm(m.oteleme(r["u"], lab[t])) for t in ("A1_H", "B1_H", "A2_H", "B2_H"))
        umid = max(np.linalg.norm(m.oteleme(r["u"], lab[t])) for t in ("kol1_orta", "kol2_orta"))
        satirlar.append({
            "LC": ad, "SF_akma": sf_y, "kritik_eleman": adlar[k], "SF_burkulma": lam,
            **{f"SF_{g}": sf_grup[g] for g in GEO.ELEMANLAR},
            "SF_pim_kademe": min(pim_k), "SF_pim_uc": sf_pim_uc,
            "Rz_min_N": min(Rz), "Rz_max_N": max(Rz), "R_yatay_max_N": max(Rh),
            "tepe_oteleme_mm": utop, "kol_orta_sehim_mm": umid,
        })
    yol = _yaz(vad, H, satirlar) if yaz else "(yazılmadı)"
    if yazdir:
        print(f"\n=== {vad}  H={H:.0f} mm  ({len(m.eleman)} eleman, {m.ndof} dof) -> {yol}")
        print(f"{'LC':42s} {'SF_y':>6s} {'SF_b':>6s} {'pimK':>6s} {'pimU':>6s} {'Rzmin':>7s} {'Rh':>6s} {'u_tepe':>6s}  kritik")
        for s in satirlar:
            print(f"{s['LC']:42s} {s['SF_akma']:6.2f} {s['SF_burkulma']:6.2f} {s['SF_pim_kademe']:6.2f} "
                  f"{s['SF_pim_uc']:6.2f} {s['Rz_min_N']:7.0f} {s['R_yatay_max_N']:6.0f} {s['tepe_oteleme_mm']:6.1f}  {s['kritik_eleman']}")
    return satirlar


def _yaz(vad, H, satirlar):
    os.makedirs(SONUC, exist_ok=True)
    yol = os.path.join(SONUC, f"{vad}_H{int(H)}.csv")
    with open(yol, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(satirlar[0].keys()), delimiter=";")
        w.writeheader()
        for s in satirlar:
            w.writerow({k: (f"{x:.4g}" if isinstance(x, (float, np.floating)) else x) for k, x in s.items()})
    return yol


UC_GRUPLAR = ("x_capraz", "yatay_kol", "diyag_kol", "ust_baslik")


def _uc_kuvvet(m, r, gruplar=UC_GRUPLAR):
    """Grup bazında mafsallı eleman uç bileşke kuvvetinin en büyüğü (N)."""
    F = {}
    for n, e in enumerate(m.eleman):
        if e["grup"] in gruplar and not e["cekme"]:
            f = r["uc"][n]
            F[e["grup"]] = max(F.get(e["grup"], 0.0), np.linalg.norm(f[0:3]), np.linalg.norm(f[6:9]))
    return F


def _uc_geo(v, g):
    """Uç pimi duvarı: grubun et kalınlığı ve en iç (en dar) kademe ölçüsü. Kulak (lug) detayı CAD'de
    tanımlanana kadar pim boru duvarından geçiyor kabul edilir (muhafazakâr, TAHMİN)."""
    if g == "ust_baslik":
        return v["ust_baslik"]["t"], v["ust_baslik"]["b"]
    return v[g]["t"], v[g]["b0"] - 5 * (v[g]["n"] - 1)


def kontrol_lc(v, m, lab, H, F, F_ser_g, F_ser_uc, burkulma=True, lam_sabit=None):
    """Tek LC: §13 kontrolleri. Dönüş satır sözlüğü."""
    gruplar = np.array([e["grup"] for e in m.eleman])
    r = m.coz(F)
    if lam_sabit is not None:
        lam = lam_sabit
    elif burkulma:
        lv = m.burkulma(r["N"], 1)[0]
        lam = float(lv[0]) if len(lv) else np.inf
    else:
        lam = np.inf
    ek = V12.eleman_kontrol(v, m, r, H, lam)
    kr = min(ek, key=lambda u: ek[u]["alfa"])
    bas = {u: x for u, x in ek.items() if x["N"] < -1.0}
    kb = min(bas, key=lambda u: bas[u]["Sb"]) if bas else ""
    kc = min(bas, key=lambda u: bas[u]["Sbchi"]) if bas else ""
    sf_g = {}
    for g in GEO.ELEMANLAR + (["ust_baslik"] if v.get("ust_baslik") else []):
        al = [x["alfa"] for x in ek.values() if x["grup"] == g]
        sf_g[g] = min(al) if al else np.inf
    # kademe pimleri (P1–P10)
    pk, pk_P, pk_g = np.inf, "", ""
    for g in GEO.ELEMANLAR:
        if (g == "x_capraz" and GEO.gergili(v)) or v[g].get("n", 1) < 2:
            continue
        Nmax = np.abs(r["N"][gruplar == g]).max()
        o, Pn = V12.pim_oran(V12.pim_grup(v, g, Nmax, F_ser_g.get(g, Nmax)))
        if o < pk:
            pk, pk_P, pk_g = o, Pn, g
    pu, pu_P = np.inf, ""
    for g, Fuc in _uc_kuvvet(m, r).items():
        tu, bu = _uc_geo(v, g)
        o, Pn = V12.pim_oran(V12.pim_uc(v, Fuc, (F_ser_uc or {}).get(g, Fuc), tu, bu))
        if o < pu:
            pu, pu_P = o, f"{Pn} {g}"
    ayaklar = [lab[k] for k in ("A1_0", "B1_0", "A2_0", "B2_0")]
    Rz = [r["R"][m.dof[a][2]] for a in ayaklar]
    Rh = [np.hypot(r["R"][m.dof[a][0]], r["R"][m.dof[a][1]]) for a in ayaklar]
    utop = max(np.linalg.norm(m.oteleme(r["u"], lab[t])) for t in ("A1_H", "B1_H", "A2_H", "B2_H"))
    return {"SF_akma": ek[kr]["alfa"], "kritik_eleman": kr,
            "SF_burkulma": bas[kb]["Sb"] if kb else np.inf, "kritik_burkulma": kb,
            "lam_cr_sis": lam, "S_b_chi": bas[kc]["Sbchi"] if kc else np.inf,
            **{f"SF_{g}": sf_g[g] for g in sf_g},
            "pim_kademe_oran": pk, "pim_kademe_P": f"{pk_P} {pk_g}", "pim_uc_oran": pu, "pim_uc_P": pu_P,
            "SF_pim_kademe": 2 * pk, "SF_pim_uc": 2 * pu,
            "Rz_min_N": min(Rz), "Rz_max_N": max(Rz), "R_yatay_max_N": max(Rh),
            "kanca_N": kanca_kuvveti(F, lab), "tepe_oteleme_mm": utop}


def servis_zarf(v, m, lab, H, m_ust=None):
    """P8–P10 servis kuvvetleri: LC1, LC6, LC4 0,5 g (katsayısız) zarfı."""
    c = GEO.ic_mesafe(v)
    gruplar = np.array([e["grup"] for e in m.eleman])
    Fg, Fu = {}, {}
    for ad, F in yuk_listesi(lab, c, H=H, m=m_ust, servis=True):
        r = m.coz(F)
        for g in GEO.ELEMANLAR:
            Fg[g] = max(Fg.get(g, 0.0), np.abs(r["N"][gruplar == g]).max())
        for g, f in _uc_kuvvet(m, r).items():
            Fu[g] = max(Fu.get(g, 0.0), f)
    return Fg, Fu


def analiz_v12(vad, H, yazdir=True, yaz=True, v=None, m_ust=None, haric=()):
    v = P.VARYANTLAR[vad] if v is None else v
    m, lab = GEO.cerceve_modeli(v, H)
    c = GEO.ic_mesafe(v)
    Fg, Fu = servis_zarf(v, m, lab, H, m_ust)
    satirlar = []
    for ad, F in yuk_listesi(lab, c, H=H, m=m_ust):
        if ad.startswith(haric) if haric else False:
            continue
        satirlar.append({"LC": ad, **kontrol_lc(v, m, lab, H, F, Fg, Fu)})
    yol = _yaz(vad, H, satirlar) if yaz else "(yazılmadı)"
    if yazdir:
        print(f"\n=== {vad}  H={H:.0f} mm  v1.2  ({len(m.eleman)} eleman) -> {yol}")
        print(f"{'LC':36s} {'α_y':>6s} {'S_b':>6s} {'λcr':>6s} {'Sbχ':>6s} {'pimK':>5s} {'pimU':>5s} {'Rzmin':>7s}  kritik")
        for s in satirlar:
            print(f"{s['LC']:36s} {s['SF_akma']:6.2f} {s['SF_burkulma']:6.2f} {s['lam_cr_sis']:6.2f} {s['S_b_chi']:6.2f} "
                  f"{s['pim_kademe_oran']:5.2f} {s['pim_uc_oran']:5.2f} {s['Rz_min_N']:7.0f}  {s['kritik_eleman']} / {s['kritik_burkulma']} / {s['pim_kademe_P']}")
    return satirlar


def ozet(satirlar, haric=("LC2s",)):
    """Tasarım LC'leri (duyarlılık hariç) üzerinden en küçük emniyetler."""
    s = [x for x in satirlar if not x["LC"].startswith(haric)]
    out = {}
    anahtar = ("SF_akma", "SF_burkulma", "SF_pim_kademe", "SF_pim_uc")
    if "lam_cr_sis" in s[0]:
        anahtar = anahtar + ("lam_cr_sis", "S_b_chi", "pim_kademe_oran", "pim_uc_oran")
    etiket = {"SF_burkulma": "kritik_burkulma", "SF_pim_kademe": "pim_kademe_P", "pim_kademe_oran": "pim_kademe_P",
              "SF_pim_uc": "pim_uc_P", "pim_uc_oran": "pim_uc_P"}
    for k in anahtar:
        i = int(np.argmin([x[k] for x in s]))
        out[k] = (s[i][k], s[i]["LC"], s[i].get(etiket.get(k, "kritik_eleman"), s[i].get("kritik_eleman", "")))
    if "kanca_N" in s[0]:
        out["kanca_max_N"] = max(x["kanca_N"] for x in s)
        out["Rz_min_N"] = min(x["Rz_min_N"] for x in s)
    out["uplift"] = min(x["Rz_min_N"] for x in s) < 0
    out["R_yatay_max_N"] = max(x["R_yatay_max_N"] for x in s)
    return out


def gecer(o):
    """§13 onay şartları (ozet sözlüğü üzerinden)."""
    return (o["SF_akma"][0] >= P.SF_STATIK and o["SF_burkulma"][0] >= P.SF_BURKULMA
            and o["lam_cr_sis"][0] >= P.SF_BURKULMA and o["pim_kademe_oran"][0] >= 1.0
            and o["pim_uc_oran"][0] >= 1.0)


def _oran(o):
    return min(o["SF_akma"][0] / P.SF_STATIK, o["SF_burkulma"][0] / P.SF_BURKULMA,
               o["lam_cr_sis"][0] / P.SF_BURKULMA, o["pim_kademe_oran"][0], o["pim_uc_oran"][0])


def izinli_yuk_v12(vad, Hler=P.H_KADEMELER, v=None, on=None):
    """§13.7: m_etiket(H) = min(750; ⌊m*/25⌋·25). m* gerçek kütleyle yeniden çözülerek aranır:
    25 kg ızgarasında ikiye bölme / adım araması (her deneme tüm LC'lerin tam çözümü; doğrusal ölçekleme yalnız
    başlangıç tahmini). Etiket "GEÇİCİ": ayak ankrajı (B4) doğrulanmadı. on: {H: 750 kg satırları} (tekrar çözmemek için)."""
    tablo = []
    for H in Hler:
        deneme = {}

        def dene(mk):
            if mk not in deneme:
                sat = on[H] if (on and H in on and mk == P.M_UST) else analiz(vad, H, yazdir=False, yaz=False, v=v, m_ust=mk)
                o = ozet(sat, haric=("LC2s",))
                deneme[mk] = (gecer(o), _oran(ozet(sat, haric=("LC2s", "LC7"))))
            return deneme[mk]
        ok750, oran = dene(P.M_UST)
        tahmin = P.M_UST * oran
        if ok750:
            mstar_alt = P.M_UST; me = P.M_UST
        else:
            lo, hi = 0, int(P.M_UST // 25)          # 25 kg ızgarası indisleri, lo geçer (0 kg: kabul), hi geçmez
            g = min(hi - 1, max(1, int(tahmin // 25)))
            if dene(25 * g)[0]:
                lo = g
                if g + 1 < hi and not dene(25 * (g + 1))[0]:
                    hi = g + 1
            else:
                hi = g
            while hi - lo > 1:
                mid = (lo + hi) // 2
                if dene(25 * mid)[0]:
                    lo = mid
                else:
                    hi = mid
            me = 25 * lo; mstar_alt = me
        tablo.append((H, me, tahmin, len(deneme)))
    if v is None:
        yol = os.path.join(SONUC, f"{vad}_yuk_tablosu.csv")
        with open(yol, "w") as f:
            f.write("H_mm;renk;etiket_kg_GECICI;dogrusal_tahmin_kg;cozum_sayisi;not\n")
            for (H, me, tah, nd), renk in zip(tablo, P.RENKLER):
                f.write(f"{H};{renk};{me};{tah:.0f};{nd};GEÇİCİ: ayak ankrajı doğrulanmadı (B4); v1.2 §13.7\n")
    return tablo


def lc8_izin(vad, H=1750.0, v=None, ust=60000.0, tol=250.0):
    """§13.6 LC8: tüm şartları sağlayan en büyük ΣF_T (bisection, N) + ΣF_T = 20 kN bilgi koşusu."""
    v = P.VARYANTLAR[vad] if v is None else v
    m, lab = GEO.cerceve_modeli(v, H)
    c = GEO.ic_mesafe(v)
    Fg, Fu = servis_zarf(v, m, lab, H)

    def sat(FT):
        return kontrol_lc(v, m, lab, H, lc8(lab, c, H, FT), Fg, Fu)

    def ok(s):
        return (s["SF_akma"] >= 2 and s["SF_burkulma"] >= 3 and s["lam_cr_sis"] >= 3
                and s["pim_kademe_oran"] >= 1 and s["pim_uc_oran"] >= 1)
    lo, hi = 0.0, ust
    if not ok(sat(0.0)):
        lo = hi = 0.0
    elif ok(sat(ust)):
        lo = ust
    while hi - lo > tol:
        mid = (lo + hi) / 2
        if ok(sat(mid)):
            lo = mid
        else:
            hi = mid
    s20 = sat(20000.0)
    return {"FT_izin_kN": lo / 1000.0, "H": H,
            "FT20": {k: (float(x) if isinstance(x, (float, np.floating)) else x) for k, x in s20.items()}}


def izinli_yuk(vad, Hler=P.H_KADEMELER):
    if P.YONTEM == "v1.2":
        return [(H, me, me / P.M_UST) for H, me, _, _ in izinli_yuk_v12(vad, Hler)]
    """Doğrusal model: yük m ile ölçeklenir (ayak tepkileri dahil). İzin verilen
    m = 750 · min(SF_y/2, SF_b/3, SF_pim/2). Forklift LC'si yükle ölçeklenmediği için hariç."""
    tablo = []
    for H in Hler:
        s = analiz(vad, H, yazdir=False)
        s = [x for x in s if not x["LC"].startswith(("LC2s", "LC7a"))]
        oran = min(min(x["SF_akma"] / P.SF_STATIK, x["SF_burkulma"] / P.SF_BURKULMA,
                       x["SF_pim_kademe"] / P.SF_STATIK, x["SF_pim_uc"] / P.SF_STATIK) for x in s)
        tablo.append((H, P.M_UST * oran, oran))
    yol = os.path.join(SONUC, f"{vad}_yuk_tablosu.csv")
    with open(yol, "w") as f:
        f.write("H_mm;renk;izinli_ust_yuk_kg;kullanim_orani_750kg\n")
        for (H, mk, o), renk in zip(tablo, P.RENKLER):
            f.write(f"{H};{renk};{mk:.0f};{1/o:.2f}\n")
    return tablo


if __name__ == "__main__":
    vad = sys.argv[1] if len(sys.argv) > 1 else "V1"
    Hler = [float(h) for h in sys.argv[2:]] or [1750.0, 1000.0]
    for H in Hler:
        o = ozet(analiz(vad, H))
        print("ÖZET:", {k: (tuple(round(x, 2) if isinstance(x, float) else x for x in v) if isinstance(v, tuple) else v) for k, v in o.items()})

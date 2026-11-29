"""Pim çapı standardizasyonu — el hesabı (üretilebilirlik, 2026-11-29).

Kullanım: python3 analiz/pim_standart.py [--kaynak DIZIN]   (V2, V3; H1750 ve H1000)
  --kaynak: <V>_H<H>.csv dosyalarının okunacağı dizin (varsayılan analiz/sonuclar)
Süre < 1 s. Çerçeve çözücüsünü ÇALIŞTIRMAZ; mevcut sonuç CSV'lerini okur.

Yöntem
1) Pim kuvveti, analiz/sonuclar/<V>_H<H>.csv'deki emniyet katsayılarından GERİ hesaplanır:
     F_g <= min( Kap_g(mevcut) / SF_pim_kademe ,  fy·A_net,min,g / SF_g )
   SF_pim_kademe tüm grupların en küçüğüdür, bu yüzden ilk terim her grup için bir ÜST SINIRDIR
   (muhafazakâr). İkinci terim σ >= |N|/A_net olduğundan geçerli bir üst sınırdır.
   Uç pimi: F_uc = Kap_uc(Ø12, t=1,25) / SF_pim_uc (tam değer).
2) Kapasite, varyant_analiz.pim_kontrol ile aynı formül:
     kesme  = 2·(π d²/4)·fy_pim/√3          (çift kesme)
     ezilme = 2·1,5·fy·d·t                  (EN 1993-1-8 Tablo 3.10, iç borunun iki cidarı)
3) Delik büyürse net kesit küçülür. Grup akma SF'si şu sınırla güncellenir:
     σ_yeni <= σ_eski · max_k max(A_net,eski/A_net,yeni , W_net,eski/W_net,yeni)
   (k: gruptaki tüm kademeler). Burkulma (brüt kesit) değişmez kabul edilir.
4) EN 1993-1-8 Tablo 3.9 (A tipi) geometri koşulu: 1,5·fy·d·t formülü ancak delikten
   yük yönündeki kenara mesafe a >= F/(2 t fy) + 2 d0/3 ise geçerlidir. Düzgün perforasyonda
   "kenar" komşu deliktir: a = p − d0. Çekmede kritik (dikme: ayak kalkması).
5) Kütle: pim = ρ·π d²/4·(b_dış + 25) + 0,015 kg (halka, kayış); boru perforasyon kaybı
   gerçek delik çapı ve yüz sayısıyla. Fiyatlar TAHMİN.
"""
import csv, os, sys
import numpy as np

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(KOK, "cad")); sys.path.insert(0, os.path.join(KOK, "analiz"))
import parametreler as P
import geometri as GEO
from cerceve import kare_boru

GRUP = ["dikme", "x_capraz", "yatay_kol", "diyag_kol"]
EUR_PIM_TAHMIN = {8: 1.00, 10: 1.10, 12: 1.30, 14: 1.60}   # yaylı kilitli pim + kayış, adet (TAHMİN)

# Şemalar: (grup -> kademe pim Ø), uç pimi Ø, perfore yüz sayısı (X/kol/bacak; dikme hep 'yuz_dikme')
SEMALAR = {
    "S0 mevcut 8/10/12/14":      ({"dikme": 14, "x_capraz": 8, "yatay_kol": 8, "diyag_kol": 10}, 12, 4, 4),
    "S1 10+14, 4 yüz":           ({"dikme": 14, "x_capraz": 10, "yatay_kol": 10, "diyag_kol": 10}, 10, 4, 4),
    "S1b 10+14, 2 yüz":          ({"dikme": 14, "x_capraz": 10, "yatay_kol": 10, "diyag_kol": 10}, 10, 2, 2),
    "S2 tümü 12, 4 yüz":         ({"dikme": 12, "x_capraz": 12, "yatay_kol": 12, "diyag_kol": 12}, 12, 4, 4),
    "S2b tümü 12, 2 yüz":        ({"dikme": 12, "x_capraz": 12, "yatay_kol": 12, "diyag_kol": 12}, 12, 2, 2),
    "S3 10+12, 2 yüz":           ({"dikme": 12, "x_capraz": 10, "yatay_kol": 10, "diyag_kol": 10}, 10, 2, 2),
    "S4 12+14, 2 yüz":           ({"dikme": 14, "x_capraz": 12, "yatay_kol": 12, "diyag_kol": 12}, 12, 2, 2),
    "S5 8+14, 4 yüz":            ({"dikme": 14, "x_capraz": 8, "yatay_kol": 8, "diyag_kol": 8}, 8, 4, 4),
    # S6: 10+14, X teleskobu bir kademe büyük (b0 + 5 mm). Brüt kesit büyür -> burkulma ve kusur
    # iyileşir; burada yalnız net kesit oranı sınırı kullanıldı (muhafazakâr).
    "S6 10+14, X b0+5, 4 yüz":   ({"dikme": 14, "x_capraz": 10, "yatay_kol": 10, "diyag_kol": 10}, 10, 4, 4,
                                  {"x_capraz": {"db0": 5}}),
    "S7 tümü 12, X b0+5, 4 yüz": ({"dikme": 12, "x_capraz": 12, "yatay_kol": 12, "diyag_kol": 12}, 12, 4, 4,
                                  {"x_capraz": {"db0": 5}}),
    "S8 8+10+14 (uç Ø10), 4 yüz": ({"dikme": 14, "x_capraz": 8, "yatay_kol": 10, "diyag_kol": 10}, 10, 4, 4),
}
DIKME_ADIMLARI = (25.0, 31.25)   # 31,25 = 125/4: H kademe ızgarasına (125 mm) oturur


def kap(d, t):
    kesme = 2 * np.pi * d * d / 4 * P.FY_PIM / np.sqrt(3)
    ezilme = 2 * 1.5 * P.FY_BORU * d * t
    return min(kesme, ezilme), ("kesme" if kesme < ezilme else "ezilme")


def uygula(v, sema):
    """Şemadaki kesit değişikliklerini (5. eleman) uygulanmış varyant kopyası."""
    if len(sema) < 5:
        return v
    v = {k: (dict(x) if isinstance(x, dict) else x) for k, x in v.items()}
    for g, o in sema[4].items():
        v[g]["b0"] = v[g]["b0"] + o.get("db0", 0); v[g]["t"] = o.get("t", v[g]["t"])
    return v


def kesitler(v, g, d0, yuz):
    tel = v[g]
    return [kare_boru(tel["b0"] - 5 * k, tel["t"], d0, yuz=yuz) for k in range(tel["n"])]


KAYNAK = os.path.join(KOK, "analiz", "sonuclar")


def oku(vad, H):
    with open(os.path.join(KAYNAK, f"{vad}_H{H}.csv")) as f:
        r = list(csv.DictReader(f, delimiter=";"))
    return [x for x in r if not x["LC"].startswith(("LC2s", "LC7a"))]   # izinli yük tablosuyla aynı küme


def kuvvetler(v, satir):
    """Bir LC için grup kademe pim kuvveti üst sınırları ve uç pim kuvveti (N)."""
    sfp = float(satir["SF_pim_kademe"])
    F = {}
    for g in GRUP:
        d_eski = v[g]["pim_d"]
        s_min = kesitler(v, g, d_eski + 0.5, 4)[-1]
        F[g] = min(kap(d_eski, v[g]["t"])[0] / sfp, P.FY_BORU * s_min["A_net"] / float(satir[f"SF_{g}"]))
    t_uc = min(v[g]["t"] for g in ("x_capraz", "yatay_kol", "diyag_kol"))
    F["uc"] = kap(v["pim_kol_d"], t_uc)[0] / float(satir["SF_pim_uc"])
    return F, t_uc


def oran_net(v, g, d_yeni, yuz_yeni, v_yeni=None):
    eski = kesitler(v, g, v[g]["pim_d"] + 0.5, 4)
    yeni = kesitler(v_yeni or v, g, d_yeni + 0.5, yuz_yeni)
    return max(max(e["A_net"] / n["A_net"], e["W_net"] / n["W_net"]) for e, n in zip(eski, yeni))


def tablo39_a_gerekli(F, d0, t, cidar=2):
    return F / cidar / (2 * t * P.FY_BORU) + 2 * d0 / 3


def kutle_maliyet(v, sema):
    v = uygula(v, sema)
    dmap, d_uc, yuz, yuz_d = sema[:4]
    tb = GEO.teleskop_bilgi(v)
    pim_kg = pim_eur = boru_kg = 0.0
    adetler = {}
    for g in GRUP:
        k = GEO.adet(v, g); n = v[g]["n"]; d = dmap[g]; d0 = d + 0.5
        yz = yuz_d if g == "dikme" else yuz
        for i, s in enumerate(kesitler(v, g, d0, yz)):
            delik = yz * np.pi * d0 ** 2 / 4 * s["t"] / P.PERF_ADIM   # mm2 eşdeğer kesit kaybı
            boru_kg += tb[g]["Ls"] * (s["A"] - delik) * P.RHO * k
        nk = (n - 1) * k
        b_dis = v[g]["b0"]
        pim_kg += nk * (P.RHO * np.pi * d * d / 4 * (b_dis + 25) + 0.015)
        pim_eur += nk * EUR_PIM_TAHMIN[d]
        adetler[d] = adetler.get(d, 0) + nk
        if g != "dikme":
            nu = 2 * k
            pim_kg += nu * (P.RHO * np.pi * d_uc ** 2 / 4 * (b_dis + 6 + 25) + 0.015)
            pim_eur += nu * EUR_PIM_TAHMIN[d_uc]
            adetler[d_uc] = adetler.get(d_uc, 0) + nu
    return boru_kg, pim_kg, pim_eur, adetler


def degerlendir(vad, H, ad, sema):
    v = P.VARYANTLAR[vad]
    vy = uygula(v, sema)
    dmap, d_uc, yuz, yuz_d = sema[:4]
    sf_min = {"akma": 9e9, "pim": 9e9, "uc": 9e9}
    kritik = {}
    a_kontrol = {}
    for s in oku(vad, H):
        F, t_uc = kuvvetler(v, s)
        for g in GRUP:
            yz = yuz_d if g == "dikme" else yuz
            sf_g = float(s[f"SF_{g}"]) / oran_net(v, g, dmap[g], yz, vy)
            if sf_g < sf_min["akma"]:
                sf_min["akma"] = sf_g; kritik["akma"] = (g, s["LC"])
            if v[g]["n"] > 1:
                c, mod = kap(dmap[g], vy[g]["t"])
                if c / F[g] < sf_min["pim"]:
                    sf_min["pim"] = c / F[g]; kritik["pim"] = (g, mod, F[g])
                d0 = dmap[g] + 0.5
                if g == "dikme":   # çekme = ayak kalkması (Rz_min < 0); basınçta sıyrılma yok
                    Ft = max(-float(s["Rz_min_N"]), 0.0)
                    adimlar = [(f"dikme@p{p:g}", p) for p in DIKME_ADIMLARI]
                else:              # üst sınır kuvvet, işaret bilinmiyor -> çekme kabul
                    Ft = F[g]; adimlar = [(g, P.PERF_ADIM)]
                a_req = tablo39_a_gerekli(Ft, d0, vy[g]["t"])
                for anahtar, p in adimlar:
                    a_av = p - d0
                    if a_av - a_req < a_kontrol.get(anahtar, (9e9,))[0]:
                        a_kontrol[anahtar] = (a_av - a_req, a_req, a_av)
        c, mod = kap(d_uc, t_uc)
        if c / F["uc"] < sf_min["uc"]:
            sf_min["uc"] = c / F["uc"]; kritik["uc"] = (mod, F["uc"])
    return sf_min, kritik, a_kontrol


def dikme_adim_kutle(v, d0, yuz, p):
    """Dikme borularının perforasyon kütle kaybı (kg/ünite), adım p ile."""
    tb = GEO.teleskop_bilgi(v)
    kay = 0.0
    for s in kesitler(v, "dikme", d0, yuz):
        kay += tb["dikme"]["Ls"] / p * yuz * np.pi * d0 ** 2 / 4 * s["t"] * P.RHO * GEO.adet(v, "dikme")
    return kay


def main():
    for vad in ("V2", "V3"):
        v = P.VARYANTLAR[vad]
        k25, k31 = (dikme_adim_kutle(v, 14.5, 4, p) for p in DIKME_ADIMLARI)
        print(f"\n{vad} dikme Ø14,5 4 yüz perforasyon kaybı: p25 {k25:.2f} kg, p31,25 {k31:.2f} kg "
              f"-> adım 31,25 ile Δ {k25 - k31:+.2f} kg/ünite")
        print(f"{vad} dikme Ø12 ezilme SF, fy ile ölçek: S350 ×1, S420GD ×{420/350:.2f}, S450GD ×{450/350:.2f}")
        print(f"\n######## {vad} ########")
        base = kutle_maliyet(P.VARYANTLAR[vad], SEMALAR["S0 mevcut 8/10/12/14"])
        for ad, sema in SEMALAR.items():
            bkg, pkg, peur, adt = kutle_maliyet(P.VARYANTLAR[vad], sema)
            print(f"\n{ad}:  çeşit={len(adt)} {dict(sorted(adt.items()))}  "
                  f"boru {bkg:.2f} kg  pim {pkg:.2f} kg  Δkütle {bkg + pkg - base[0] - base[1]:+.2f} kg/ünite  "
                  f"pim {peur:.1f} € (Δ {peur - base[2]:+.1f} €/ünite, TAHMİN)")
            for H in (1750, 1000):
                sf, kr, ak = degerlendir(vad, H, ad, sema)
                ok = sf["akma"] >= 2 and sf["pim"] >= 2 and sf["uc"] >= 2
                print(f"   H{H}: SF_akma≈{sf['akma']:.2f} ({kr['akma'][0]})  SF_pim_kademe≈{sf['pim']:.2f} "
                      f"({kr['pim'][0]}, {kr['pim'][1]}, F≤{kr['pim'][2] / 1000:.2f} kN)  SF_pim_uc≈{sf['uc']:.2f} "
                      f"(F={kr['uc'][1] / 1000:.2f} kN)  -> {'UYGUN' if ok else 'YETMEZ'}")
                if H == 1750:
                    print("        Tablo 3.9 a = p−d0 ≥ a_gerekli (mm): " + ", ".join(
                        f"{g}: {x[2]:.1f} / {x[1]:.1f}{'' if x[0] >= 0 else ' YETMEZ'}" for g, x in ak.items()))


if __name__ == "__main__":
    if "--kaynak" in sys.argv:
        KAYNAK = os.path.abspath(sys.argv[sys.argv.index("--kaynak") + 1])
    print(f"Kaynak CSV dizini: {KAYNAK}")
    main()

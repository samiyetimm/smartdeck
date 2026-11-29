"""V4 halat boyunun H kademesine göre ayarı: geometri, ön gerilme uzaması, seçenek karşılaştırması.

1) Her H kademesi için halat X'in pim-pim boyu (cad/geometri.uye_boylari), H1750'ye göre fark.
2) Tasarım halat kuvveti (analiz/sonuclar/V4_H*.csv, SF_x_capraz = 2·WLL/F'den geri hesap).
3) Ön gerilme T0 için elastik uzama ve yapısal uzama (TAHMİN) -> stop konum toleransı ihtiyacı.
4) "Kayan alt bağlantı" seçeneğinin çerçeve modelinde denenmesi: X alt bağlantısı yükseltilirse
   (halat sabit boy kalsın diye) altta çaprazsız bölme kalır -> SF düşüşü (çözücü çıktısı).
5) Seçeneklerin kütle / parça / kurulum adımı karşılaştırması (donanım kütleleri TAHMİN).

Kullanım: python3 analiz/halat_ayar.py  ->  analiz/sonuclar/halat_ayar_V4.csv, halat_secenek_V4.csv
"""
import os, sys, csv, copy, glob
import numpy as np
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(KOK, "cad")); sys.path.insert(0, os.path.join(KOK, "analiz"))
import parametreler as P
import geometri as GEO
from varyant_analiz import analiz, ozet

SONUC = os.path.join(KOK, "analiz", "sonuclar")
V = P.VARYANTLAR["V4"]
HAL = V["gergi"]
EA = HAL["A"] * HAL["E_oran"] * P.E_MOD          # N (halat eşdeğer eksenel rijitlik, TAHMİN değerlerden)
YAPISAL_UZAMA = (0.0025, 0.005)                    # 6x36 yeni halat yapısal uzama aralığı (TAHMİN)
MBL = 5 * HAL["WLL"]                               # WLL = MBL/5 varsayımı (parametreler.HALAT_8, TAHMİN)


def halat_kuvveti(H):
    """Tasarım LC'leri (LC2s hariç) üzerinden en büyük halat kuvveti, N."""
    yol = os.path.join(SONUC, f"V4_H{H}.csv")
    if not os.path.exists(yol):
        return None
    r = [x for x in csv.DictReader(open(yol), delimiter=";") if not x["LC"].startswith("LC2s")]
    sf = min(float(x["SF_x_capraz"]) for x in r)
    return 2 * HAL["WLL"] / sf


def boy_tablosu():
    satir = []
    L1750 = GEO.uye_boylari(V, 1750.0)["x_capraz"]
    for H, renk in zip(P.H_KADEMELER, P.RENKLER):
        L = GEO.uye_boylari(V, float(H))["x_capraz"]
        dT0 = HAL["T0"] * L / EA
        satir.append({"H_mm": H, "renk": renk, "halat_pim_pim_mm": round(L, 1),
                      "fark_H1750_mm": round(L - L1750, 1),
                      "fark_onceki_kademe_mm": round(L - satir[-1]["halat_pim_pim_mm"], 1) if satir else 0.0,
                      "T0_elastik_uzama_mm": round(dT0, 2),
                      "yapisal_uzama_min_mm_TAHMIN": round(YAPISAL_UZAMA[0] * L, 1),
                      "yapisal_uzama_max_mm_TAHMIN": round(YAPISAL_UZAMA[1] * L, 1)})
    return satir


def kayan_baglanti_testi():
    """X alt bağlantısını yükselterek halatı kısa tutma (sabit boy) denemesi, H = 1750."""
    out = []
    for za in (P.Z_X_ALT, 400.0, 850.0):
        v = copy.deepcopy(V); v["z_x_alt"] = za
        P.VARYANTLAR["_tmp_halat"] = v
        s = analiz("_tmp_halat", 1750.0, yazdir=False)
        z = ozet(s)
        out.append({"z_x_alt_mm": za, "halat_mm": round(GEO.uye_boylari(v, 1750.0)["x_capraz"]),
                    "SF_akma": round(float(z["SF_akma"][0]), 2), "kritik": f"{z['SF_akma'][2]} / {z['SF_akma'][1]}",
                    "SF_burkulma": round(float(z["SF_burkulma"][0]), 2),
                    "tepe_oteleme_max_mm": round(max(x["tepe_oteleme_mm"] for x in s), 1)})
    for f in glob.glob(os.path.join(SONUC, "_tmp_halat_*")):
        os.remove(f)
    P.VARYANTLAR.pop("_tmp_halat", None)
    return out


# Seçenekler: halat başına ayar donanımı (kg, TAHMİN) ve ünite başına etki.
# Referans: V4 modelinde halat başına uç donanımı uc_kg = 0,35 kg (TAHMİN) zaten var.
SECENEKLER = [
    {"kod": "S1", "ad": "Renk kodlu presli stoplu halat + dikmede anahtar deliği (keyhole) yuva + "
                        "üst başlık diz kilidiyle ön gerilme (disk yay paketi)",
     "donanim_kg_halat": {"sabit uç halkası + kilitli kanca": 0.10, "7 presli stop (çelik, renk kodlu)": 7 * 0.015,
                          "keyhole yuva plakası (kaynaklı)": 0.08, "disk yay paketi + tampon": 0.10},
     "halat_boy_mm": "Lmax + 100 (kuyruk klipsle toplanır)", "ek_parca_unite": 2, "ek_kaynak_unite": 2,
     "kurulum_adimi_halat": 1,
     "poka_yoke": "Güçlü: stop rengi = pim rengi. Yanlış stop -> halat ya gevşek (görünür) ya da diz kilidi kapanmaz.",
     "risk": "Stop konumu toleransı ±1–2 mm; yapısal uzama nedeniyle fabrikada ön germe (pre-stretch) şart. "
             "Stop tutma kuvveti test edilmeli."},
    {"kod": "S2", "ad": "Kısa halat + G80 Ø6 zincir kuyruk (≈ 650 mm) + tırnaklı kısaltma kancası + M10 gergi tokası",
     "donanim_kg_halat": {"sabit uç halkası": 0.10, "zincir kuyruk 0,65 m": 0.65 * P.ZINCIR_G80_6["kg_m"],
                          "tırnaklı kanca (grab hook)": 0.12, "M10 gergi tokası (kanca-göz)": 0.30},
     "halat_boy_mm": "Lmin ≈ L(H1000) − 100", "ek_parca_unite": 4, "ek_kaynak_unite": 0,
     "kurulum_adimi_halat": 2,
     "poka_yoke": "Orta: zincir baklası boyalı işaret; yanlış bakla gergi tokasıyla kısmen telafi edilir, hata gizlenebilir.",
     "risk": "Her kurulumda toka çevirme (≈ 30–60 s/halat, TAHMİN); toka gevşemesi (titreşim) için kontra somun/emniyet teli."},
    {"kod": "S3", "ad": "Sabit boy halat + dikmeyle birlikte kayan alt bağlantı (kovan, perforasyona pimli)",
     "donanim_kg_halat": {"sabit uç halkası": 0.10, "kayan kovan □50 + pim": 0.25},
     "halat_boy_mm": "L(H1000) sabit", "ek_parca_unite": 2, "ek_kaynak_unite": 0,
     "kurulum_adimi_halat": 1,
     "poka_yoke": "Orta: kovan pimi renk kodlu delik.",
     "risk": "X alt bağlantısı yükselir, altta çaprazsız bölme kalır -> çerçeve modelinde SF düşüyor (aşağıdaki test)."},
]


def secenek_tablosu(F_tas):
    ref = HAL["uc_kg"]
    out = []
    for s in SECENEKLER:
        kg = sum(s["donanim_kg_halat"].values())
        if s["kod"] == "S2":   # halatın bir kısmı zincirle değişir
            L_hal = GEO.uye_boylari(V, 1000.0)["x_capraz"] - 100 + 100
            L_ref = GEO.teleskop_bilgi(V)["x_capraz"]["Lmax"] + 100
            kg += (L_hal - L_ref) / 1000 * HAL["kg_m"]
        out.append({"kod": s["kod"], "ad": s["ad"], "ayar_donanimi_kg_halat_TAHMIN": round(kg, 3),
                    "unite_kg_farki_modele_gore_TAHMIN": round(2 * (kg - ref), 2),
                    "ek_parca_unite": s["ek_parca_unite"], "ek_kaynak_unite": s["ek_kaynak_unite"],
                    "kurulum_adimi_unite": 2 * s["kurulum_adimi_halat"],
                    "poka_yoke": s["poka_yoke"], "risk": s["risk"]})
    return out


def yaz(yol, satir):
    with open(yol, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(satir[0].keys()), delimiter=";")
        w.writeheader(); w.writerows(satir)


if __name__ == "__main__":
    bt = boy_tablosu()
    yaz(os.path.join(SONUC, "halat_ayar_V4.csv"), bt)
    print(f"Halat EA = {EA:.3g} N (TAHMİN), MBL = {MBL/1000:.0f} kN (TAHMİN), T0 = {HAL['T0']:.0f} N")
    for s in bt:
        print(s)
    F = {H: halat_kuvveti(H) for H in (1750, 1000)}
    print("Tasarım halat kuvveti (LC2s hariç, N):", {H: round(f) if f else None for H, f in F.items()})
    Fm = max(f for f in F.values() if f)
    print(f"Stop / uç bağlantısı için gereken tutma ≥ SF 2 × F = {2*Fm/1000:.1f} kN; MBL'ye oran F/MBL = {Fm/MBL:.2f}")
    kb = kayan_baglanti_testi()
    yaz(os.path.join(SONUC, "halat_kayan_baglanti_V4.csv"), kb)
    print("Kayan alt bağlantı testi (H = 1750):")
    for s in kb:
        print(" ", s)
    st = secenek_tablosu(Fm)
    yaz(os.path.join(SONUC, "halat_secenek_V4.csv"), st)
    for s in st:
        print(" ", {k: s[k] for k in ("kod", "ayar_donanimi_kg_halat_TAHMIN", "unite_kg_farki_modele_gore_TAHMIN",
                                       "ek_parca_unite", "kurulum_adimi_unite")})

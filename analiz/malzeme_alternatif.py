"""SmartDeck — çelik dışı malzeme alternatifleri: eleman bazında yeniden boyutlandırma (Elif Demir, 2026-12-05).

Yöntem (docs/malzeme-alternatifleri.md §2):
  Her teleskop grubu (dikme, X, bacak, yatay kol) kare boru kademelerinden oluşur. Referans: V2 rev B çelik
  kesitleri (S350GD+Z275, f_y 350). Yeni malzeme için her kademe aşağıdaki şartları referans kadar sağlamalı;
  referansın mevcut payı (oran = kapasite/hedef, Deniz v13/revB) kullanılabilir (aynı payla çelik de yeniden
  boyutlandırılır: "çelik-opt" satırı, adil karşılaştırma için):
    1. Burkulma/rijitlik:  E·I_k        >= E_ref·I_ref,k / r_bk
    2. Dayanım (eğilme):   f_eff·W_k    >= f_ref·W_ref,k / r_M      (kaynaklı kritik kesitte f_eff = rho_haz·f_o)
    3. Pim yatağı (servis P8-P10, ezilme 1,5·t·d·f): t_pim·f_b·(d_b/d) >= t_ref·f_ref / r_p
       (d_b/d: çelik burç varsa yatak çapı büyür; burçsuz 1)
    4. Yerel burkulma sınıf 3: çelik c/t <= 42ε (c = b-3t, ε = sqrt(235/fy), şartname G5);
       Al EN 1999-1-1 Tablo 6.2 iç parça β = (b-2t)/t <= 22ε kaynaksız, 18ε kaynaklı (ε = sqrt(250/f_o));
       GFRP b/t <= 16 (TAHMİN).
    5. Teleskop geometrisi: b_{k+1} = b_k - 2·t_max - 2·g (g = 0,5 mm/taraf, I-01).
  Al ekstrüzyonda pim delikli iki yüz (t1) ile diğer iki yüz (t2) farklı kalınlıkta olabilir (kalıp serbestliği).
  Kütle = Σ rho·A_k·L_k·adet. Oran (yeni/ref, aynı modelle) CAD boru kütlesine uygulanır; bağlantı parçaları ayrı.

Bütün malzeme değerleri kaynaklı (standart adı) ya da TAHMİN; ayrıntı docs/malzeme-alternatifleri.md §1.
Çalıştır:  python3 analiz/malzeme_alternatif.py   -> analiz/sonuclar/malzeme_alternatif.{csv,json}, ekrana tablo
"""
import itertools
import json
import math
import os

KOK = os.path.dirname(os.path.abspath(__file__))
G_BOSLUK = 0.5     # mm/taraf, teleskop boşluğu (arayüz I-01)

# --- Malzemeler -----------------------------------------------------------------------------------------
# f: tasarımda kullanılan akma/0,2 dayanımı; f_haz: kaynak ısı tesiri bölgesi; f_b: pim yatağı için dayanım;
# eur_kg: ham profil fiyatı TAHMİN (göreli sınıflama için).
MALZEME = {
    "S350GD": dict(ad="S350GD+Z275 Sendzimir boru (referans)", E=210000, rho=7.85e-6, f=350, f_haz=350, f_b=350,
                   yerel="celik", eur_kg=1.85, kaynak="EN 10346 (fy 350, fu 420); E,ρ EN 1993-1-1 3.2.6; €/kg repo BOM"),
    "S550GD": dict(ad="S550GD+Z275/ZM Sendzimir boru", E=210000, rho=7.85e-6, f=550, f_haz=550, f_b=550,
                   yerel="celik", eur_kg=2.3, kaynak="EN 10346 (fy 550, fu 560); €/kg TAHMİN"),
    "S700MC": dict(ad="S700MC soğuk şekillendirilmiş boru + kaplama", E=210000, rho=7.85e-6, f=700, f_haz=700, f_b=700,
                   yerel="celik", eur_kg=2.8, kaynak="EN 10149-2 (fy 700, fu 750-950); HAZ yumuşaması ihmal (TAHMİN, düşük ısı girdisi); €/kg TAHMİN"),
    "6082-T6": dict(ad="EN AW-6082 T6 ekstrüzyon", E=70000, rho=2.70e-6, f=250, f_haz=125, f_b=250,
                    yerel="al", eur_kg=4.5, kaynak="EN 1999-1-1 Tablo 3.2b EP/O t<=5 (fo 250, fu 290, fo,haz 125); E,ρ EN 1999-1-1 3.2.5 — bellekten, metin okunmadı; €/kg TAHMİN"),
    "6061-T6": dict(ad="EN AW-6061 T6 ekstrüzyon", E=70000, rho=2.70e-6, f=240, f_haz=115, f_b=240,
                    yerel="al", eur_kg=5.0, kaynak="EN 1999-1-1 Tablo 3.2b EP/O (fo 240, fu 260, fo,haz 115) — bellekten; €/kg TAHMİN"),
    "7020-T6": dict(ad="EN AW-7020 T6 ekstrüzyon (kaynaklanabilir 7xxx)", E=70000, rho=2.78e-6, f=290, f_haz=205, f_b=290,
                    yerel="al", eur_kg=6.0, kaynak="EN 1999-1-1 Tablo 3.2b (fo 290, fu 350, fo,haz 205) — bellekten; ρ 2780 TAHMİN; €/kg TAHMİN"),
    "7075-T6": dict(ad="EN AW-7075 T6 (kaynaklanmaz, EN 1999-1-1 kapsamı dışı)", E=71000, rho=2.81e-6, f=460, f_haz=None, f_b=460,
                    yerel="al", eur_kg=9.0, kaynak="fo 460 TAHMİN (EN 755-2 değerine bakılmadı); kaynak YASAK; SCC riski"),
    "GFRP-E23": dict(ad="Pultrüzyon GFRP kare profil, EN 13706-3 E23 sınıfı", E=20700, rho=1.90e-6, f=130, f_haz=130, f_b=75,
                     yerel="gfrp", eur_kg=8.0, kaynak="EN 13706-3 E23: E>=23 GPa, σt>=240 MPa (bellekten); tasarım: E·0,9 sünme/ısı, "
                     "σ·0,7/1,3 (CEN/TS 19101 kavramı, katsayılar TAHMİN); yatak 75 MPa TAHMİN; ρ TAHMİN"),
}


def kesit(b, t1, t2):
    """Kare kutu, iki karşı yüz t1 (pim delikli), iki yüz t2. Köşe radyüsü ihmal. -> A, I_min, W_min."""
    A = b * b - (b - 2 * t2) * (b - 2 * t1)
    Ia = (b ** 4 - (b - 2 * t2) * (b - 2 * t1) ** 3) / 12.0   # t1 yüzleri başlık
    Ib = (b ** 4 - (b - 2 * t1) * (b - 2 * t2) ** 3) / 12.0
    I = min(Ia, Ib)
    return A, I, I / (b / 2.0)


def yerel_ok(m, b, t, kaynakli):
    if m["yerel"] == "celik":
        eps = math.sqrt(235.0 / m["f"])
        return (b - 3 * t) / t <= 42 * eps
    if m["yerel"] == "al":
        eps = math.sqrt(250.0 / m["f"])
        return (b - 2 * t) / t <= (18 if kaynakli else 22) * eps
    return b / t <= 16.0          # GFRP TAHMİN


# --- Gruplar (referans V2 rev B) ----------------------------------------------------------------------------
# b: kademe dış ölçüleri, t: et (tasarım t = nominal − 0,04), L: kademe boyu, n: adet/ünite (kademe başına).
# r_*: referans payları (kapasite/hedef) — kaynak: analiz/sonuclar/v13_ozet.md §1, revB_detay.md §3-4.
# kaynakli: kritik kesitte kaynak var mı (Al'de HAZ). cad_boru/cad_diger: CAD kütle (rapor-2026-12-04) boru / bağlantı payı.
GRUP = {
    "dikme": dict(b=[70, 65], t=1.96, L=[950, 997], n=2, r_bk=0.75, r_M=0.75, r_p=1.077, kaynakli=True,
                  cad_boru=8.10 + 7.62, cad_diger=12.43 - 8.10,
                  not_="Deniz eleman_kriter.md (R-15 gerçek pim geometrisi): 2. mertebe eğilmeli burkulma α 2,24/3,0 = 0,75 RED (LC-K4); P8 Ø16 1,077. Kritik kesit manşon/kulak bölgesi (kaynaklı)"),
    "X": dict(b=[50, 44, 38], t=2.46, L=[708] * 3, n=2, r_bk=1.05, r_M=1.05, r_p=0.94, kaynakli=False,
              cad_boru=13.01, cad_diger=13.66 - 13.01,
              not_="Deniz eleman_kriter.md: LC-K4 basınç burkulması 3,16/3,0 = 1,05; kademe pimi Ø10 servis ezilme 0,94 RED"),
    "bacak": dict(b=[50, 44, 38], t=2.46, L=[666] * 3, n=2, r_bk=1.71, r_M=1.71, r_p=1.32, kaynakli=False,
                  cad_boru=12.24, cad_diger=12.35 - 12.24,
                  not_="Deniz eleman_kriter.md: burkulma 5,14/3,0 = 1,71 (belirleyici değil); pim payı 0,94·9,75/6,96 = 1,32 TAHMİN (kuvvet oranı)"),
    "yatay_kol": dict(b=[40, 35], t=1.46, L=[640] * 2, n=1, r_bk=99.0, r_M=1.39, r_p=1.39, kaynakli=False,
                      cad_boru=1.97, cad_diger=2.26 - 1.97,
                      not_="Deniz eleman_kriter.md: LC-K1b eğilme 2,78/2,0 = 1,39; basınç yok (r_bk serbest); pim payı = üye payı TAHMİN"),
}
SABIT = {"başlıklar (SD-DK-03)": 3.84, "pençe (SD-AY-02)": 2.44, "pimler": 0.88}   # CAD, rapor-2026-12-04


def grup_kutle(m, b_list, t1, t2, L, n):
    return sum(m["rho"] * kesit(b, t1, t2)[0] * Lk * n for b, Lk in zip(b_list, L))


def boyutlandir(gad, mad, b_serbest=1.0, burc=1.0, haz=True, iki_kalinlik=True):
    """Min kütleli (b0, t1, t2). b_serbest: dış ölçü üst sınırı çarpanı (1,0 = zarf sabit).
    burc: d_b/d (çelik burç ile yatak çapı oranı). haz=False: kaynak yerine mekanik birleşim."""
    g, m, r = GRUP[gad], MALZEME[mad], MALZEME["S350GD"]
    kaynakli = g["kaynakli"] and haz
    if kaynakli and m["f_haz"] is None:
        return None                       # 7075 kaynaklanmaz
    f_eff = m["f_haz"] if kaynakli else m["f"]
    ref = [kesit(b, g["t"], g["t"]) for b in g["b"]]
    m_ref = grup_kutle(r, g["b"], g["t"], g["t"], g["L"], g["n"])
    tgrid = [round(1.0 + 0.1 * i, 2) for i in range(51)]            # 1,0 … 6,0 mm
    b0grid = [g["b"][0] + 2.0 * i for i in range(int(g["b"][0] * (b_serbest - 1.0) / 2.0) + 1)]
    iki_kalinlik = iki_kalinlik and m["yerel"] != "celik"   # çelik boru: tek et kalınlığı
    en_iyi = None
    for b0 in b0grid:
        for t1 in tgrid:
            for t2 in (tgrid if iki_kalinlik else [t1]):
                if t2 > t1 + 1e-9 and iki_kalinlik:
                    continue              # pim yüzü kalın olan taraf
                tmax = max(t1, t2)
                bl = [b0 - k * (2 * tmax + 2 * G_BOSLUK) for k in range(len(g["b"]))]
                if bl[-1] < 20:
                    continue
                ok = True
                for k, b in enumerate(bl):
                    A, I, W = kesit(b, t1, t2)
                    Ar, Ir, Wr = ref[k]
                    if m["E"] * I < 210000 * Ir / g["r_bk"]:
                        ok = False; break
                    if f_eff * W < r["f"] * Wr / g["r_M"]:
                        ok = False; break
                    if t1 * m["f_b"] * burc < g["t"] * r["f_b"] / g["r_p"]:
                        ok = False; break
                    if not (yerel_ok(m, b, t1, kaynakli) and yerel_ok(m, b, t2, kaynakli)):
                        ok = False; break
                if not ok:
                    continue
                mk = grup_kutle(m, bl, t1, t2, g["L"], g["n"])
                if en_iyi is None or mk < en_iyi["m"]:
                    en_iyi = dict(m=mk, b=bl, t1=t1, t2=t2)
                break                     # bu t1 için en küçük uygun t2 bulundu
    if en_iyi is None:
        return dict(grup=gad, malzeme=mad, uygun=False, burc=burc, haz=kaynakli)
    oran = en_iyi["m"] / m_ref
    return dict(grup=gad, malzeme=mad, uygun=True, b=[round(x, 1) for x in en_iyi["b"]], t1=en_iyi["t1"],
                t2=en_iyi["t2"], kutle_oran=round(oran, 3), boru_kg=round(g["cad_boru"] * oran, 2),
                b_artis=round(en_iyi["b"][0] / g["b"][0] - 1, 3), haz=kaynakli, burc=burc,
                eur=round(g["cad_boru"] * oran * m["eur_kg"], 1))


def darbe_ozgul():
    """Elastik enerji yutma / kütle ∝ f²/(E·ρ) (yay gibi çalışan çubuk); çökme direnci/kütle ∝ f·t²/(ρ·t) ∝ f·t/ρ.
    Göreli değer (S350GD = 1)."""
    r = MALZEME["S350GD"]
    e_ref = r["f"] ** 2 / (r["E"] * r["rho"])
    return {k: round((m["f"] ** 2 / (m["E"] * m["rho"])) / e_ref, 2) for k, m in MALZEME.items()}


def calis():
    sonuc = []
    for gad in GRUP:
        for mad in MALZEME:
            for bs, burc, haz in itertools.product((1.0, 1.25, 1.5), (1.0, 1.6), (True, False)):
                if burc > 1 and MALZEME[mad]["yerel"] == "celik":
                    continue
                if not haz and not (GRUP[gad]["kaynakli"] and MALZEME[mad]["yerel"] != "celik"):
                    continue
                s = boyutlandir(gad, mad, b_serbest=bs, burc=burc, haz=haz)
                if s is None:
                    continue
                s.update(b_serbest=bs)
                sonuc.append(s)
    return sonuc


def senaryo(sonuc):
    def bul(g, m, bs=1.0, burc=1.0, haz=True):
        for s in sonuc:
            if s["uygun"] and (s["grup"], s["malzeme"], s["b_serbest"], s["burc"]) == (g, m, bs, burc) and \
               (s["haz"] == (haz and GRUP[g]["kaynakli"])):
                return s
        return None
    sab = sum(SABIT.values())
    tanim = {
        "S0 çelik referans (V2 rev B)": {g: ("S350GD", 1.0, 1.0, True) for g in GRUP},
        "S0' çelik, Deniz oranlarıyla gerekli kesit (dikme RED düzeltilmiş)": {g: ("S350GD", 1.25, 1.0, True) for g in GRUP},
        "S1 S550GD tüm borular (zarf ≤ ×1,25)": {g: ("S550GD", 1.25, 1.0, True) for g in GRUP},
        "A melez: Al 6082 bacak + yatay kol, çelik X + dikme": {
            "dikme": ("S350GD", 1.25, 1.0, True), "X": ("S350GD", 1.0, 1.0, True),
            "bacak": ("6082-T6", 1.25, 1.6, True), "yatay_kol": ("6082-T6", 1.0, 1.6, True)},
        "B melez: Al 6082 X + bacak + yatay kol, çelik dikme": {
            "dikme": ("S350GD", 1.25, 1.0, True), "X": ("6082-T6", 1.5, 1.6, True),
            "bacak": ("6082-T6", 1.25, 1.6, True), "yatay_kol": ("6082-T6", 1.0, 1.6, True)},
        "C tam Al 6082 (dikme mekanik birleşimli, kaynaksız)": {
            "dikme": ("6082-T6", 1.5, 1.6, False), "X": ("6082-T6", 1.5, 1.6, True),
            "bacak": ("6082-T6", 1.25, 1.6, True), "yatay_kol": ("6082-T6", 1.0, 1.6, True)},
        "C' tam Al 6082, dikme kaynaklı (HAZ)": {
            "dikme": ("6082-T6", 1.5, 1.6, True), "X": ("6082-T6", 1.5, 1.6, True),
            "bacak": ("6082-T6", 1.25, 1.6, True), "yatay_kol": ("6082-T6", 1.0, 1.6, True)},
    }
    out = []
    for ad, sec in tanim.items():
        top, satir, eur = sab, {}, 0.0
        for g, (mad, bs, burc, haz) in sec.items():
            if ad.startswith("S0 "):
                kg, e = GRUP[g]["cad_boru"], GRUP[g]["cad_boru"] * MALZEME["S350GD"]["eur_kg"]
                satir[g] = f"S350GD ref {kg:.2f}"
            else:
                s = bul(g, mad, bs, burc, haz)
                if s is None:
                    satir[g] = f"{mad} UYGUN DEĞİL"; kg, e = float("nan"), 0
                else:
                    kg, e = s["boru_kg"], s["eur"]
                    satir[g] = f"{mad} {kg:.2f} (b {s['b'][0]}, t {s['t1']}/{s['t2']})"
            # bağlantı parçaları: Al boruda çelik bağlantı + cıvata/perçin payı (TAHMİN +%15 mekanik birleşim)
            dig = GRUP[g]["cad_diger"] * (1.15 if MALZEME[mad]["yerel"] == "al" else 1.0)
            top += kg + dig
            eur += e + dig * 2.5
        out.append(dict(senaryo=ad, unite_kg=round(top, 1), boru_eur_TAHMIN=round(eur, 0), grup=satir))
    return out


if __name__ == "__main__":
    s = calis()
    os.makedirs(os.path.join(KOK, "sonuclar"), exist_ok=True)
    with open(os.path.join(KOK, "sonuclar", "malzeme_alternatif.csv"), "w") as f:
        f.write("grup;malzeme;b_serbest;burc_db_d;haz;uygun;b_kademe;t1_pim_yuzu;t2;kutle_oran;boru_kg;b_artis;eur_TAHMIN\n")
        for r in s:
            f.write(";".join(str(r.get(k, "")) for k in ("grup", "malzeme", "b_serbest", "burc", "haz", "uygun", "b", "t1",
                                                          "t2", "kutle_oran", "boru_kg", "b_artis", "eur")) + "\n")
    sen = senaryo(s)
    with open(os.path.join(KOK, "sonuclar", "malzeme_alternatif.json"), "w") as f:
        json.dump(dict(eleman=s, senaryo=sen, darbe_ozgul=darbe_ozgul()), f, ensure_ascii=False, indent=1)
    print(f"{'grup':10s} {'malzeme':9s} {'bs':>4s} {'burç':>4s} {'haz':>5s}  {'b kademe':22s} {'t1/t2':>9s} {'oran':>6s} {'kg':>6s} {'Δb':>5s}")
    for r in s:
        if r["burc"] > 1 and r["grup"] != "X":
            continue                      # burç yalnız X'te fark ediyor; tablo kısalsın (CSV'de hepsi var)
        if not r["uygun"]:
            print(f"{r['grup']:10s} {r['malzeme']:9s}  UYGUN DEĞİL"); continue
        print(f"{r['grup']:10s} {r['malzeme']:9s} {r['b_serbest']:4.2f} {r['burc']:4.1f} {str(r['haz']):>5s}  "
              f"{str(r['b']):22s} {r['t1']:4.2f}/{r['t2']:4.2f} {r['kutle_oran']:6.3f} {r['boru_kg']:6.2f} {r['b_artis']:5.2f}")
    print()
    for x in sen:
        print(f"{x['senaryo']:62s} {x['unite_kg']:6.1f} kg  {x['boru_eur_TAHMIN']:5.0f} €  {x['grup']}")
    print("darbe (elastik enerji/kütle, S350=1):", darbe_ozgul())

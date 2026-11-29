"""v1.2 sonuç özeti: analiz/sonuclar/ozet_<V>.json + tarama_<V>_v12.json -> analiz/sonuclar/v12_ozet.md
Kullanım: python3 analiz/v12_ozet.py V2 V3 V4
"""
import os, sys, json
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(KOK, "cad")); sys.path.insert(0, os.path.join(KOK, "analiz"))
import parametreler as P

SON = os.path.join(KOK, "analiz", "sonuclar")


def f2(x):
    return f"{x:.2f}".replace(".", ",")


def kesit(v, g):
    if g == "x_capraz" and v.get("kisa_uc") == "x_gergi":
        return f"{v['gergi']['ad']} (gergi)"
    t = v[g]
    return f"{t['b0']}×{str(t['t']).replace('.', ',')} / {t['n']} kademe, pim Ø{t.get('pim_d', '-')}"


def cerceve_ok(o):
    return (o["min_SF_akma"][0] >= 2 and o["min_SF_burkulma"][0] >= 3 and o["min_lam_cr_sis"][0] >= 3
            and o["min_pim_kademe_oran"][0] >= 1 and o["min_pim_uc_oran"][0] >= 1)


def durum(o):
    if o["analiz_uygun"]:
        return "v1.2 analiz: şartlar sağlanıyor; onay yok (ankraj B4 doğrulanmadı, denetim bekliyor)"
    if cerceve_ok(o) and not o["LC7b_ankrajsiz"]["devrilme_yok"]:
        return ("**RED (LC7b)**: çerçeve, burkulma ve pim şartları sağlanıyor; ankrajsız kurulumda devrilme "
                f"(M_stab/M_dev = {f2(o['LC7b_ankrajsiz']['min_oran'])} < 1). Kurulum sırası/ankraj kararı gerekli")
    return "v1.2 analiz: **RED** (emniyet şartı sağlanmıyor)"


def satir(vad):
    o = json.load(open(os.path.join(SON, f"ozet_{vad}.json")))
    v = P.VARYANTLAR[vad]
    return o, v


NOTLAR = """## Yöntem notları (bu koşuda verilen kararlar; Kalite Denetçi incelemeli)
1. §13.1.3 kesit kontrolü her alt elemanda kendi net kesiti, kendi N ve M_I'siyle yapıldı; e_tot = L/200 + e_k (en büyük H'de) her kesite eklendi (muhafazakâr), Ncr üye bazında. İlk sürümde "en ince kademe kesiti + üyenin en büyük M_I'si" birlikte alınmıştı; dikmede ayaktaki kalın kademedeki momenti ince kademeye taşıdığı için kaldırıldı.
2. Dikme Ncr = λ_cr,sis · N_Ed (§13.1.2, ilgili LC'nin en düşük modu). En düşük mod X/bacak modu olduğunda bu muhafazakârdır; dikme α ≤ λ_cr,sis sınırına doğrudan bağlanır.
3. P5 (Tablo 3.9 geometrisi) tek başına kapı alınmadı: sağlanmazsa birleşim cıvata tipi sayılır ve P2 yerine P3 (Tablo 3.4, αb, k1, f_u/1,25) kullanılır. Kontrol sırası `analiz/v12.py: pim_v12`.
4. Uç pimleri boru duvarından geçiyor kabul edildi (e1 = 32, p1 = 25, grubun en dar kademesi). Kulak (lug) detayı CAD'de tanımlanınca yeniden hesaplanmalı.
5. Sway H_φ = φ·ΣV/4 dikme tepelerine, x ve y bileşenleri aynı anda (eksantrikliğin işaretiyle), yalnız düşey LC'lerde (LC1, LC2, LC2s, LC6, LC6D, LC8).
6. Kol ortasında net kalkma olursa kuvvet aynı kenarın köşe kancalarına aktarıldı (denetim Y4). "tepe kancası en büyük" bu kuvvettir.
7. Servis zarfı (P8–P10): LC1, LC6 (4), LC4 x±/y± 0,5 g, katsayısız.
8. Etiket: 25 kg ızgarasında gerçek kütleyle yeniden çözüm (doğrusal tahmin yalnız başlangıç). 750 kg'da tüm şartlar sağlandığı için tüm kademeler 750 kg; `<V>_yuk_tablosu.csv`'de doğrusal tahmin (m*) ayrıca var. "GEÇİCİ": ankraj B4 doğrulanmadı.
9. LC7b ankrajsız: rijit cisim, tam kurulu boş sistem (2 ünite), 1 kN kol1 ortasında (y = c kenarı), 0,3 kN yatay A1 tepesinde. 1 kN kenar üstündeyken devirmeye karşı katkısı sıfır. Bu değerler TAHMİN (şartname §13.6).
10. Tarama H = 1750, azaltılmış LC (LC2, LC6D++, 12 LC6H, 2 LC2u) ve 3 LC'nin özdeğeriyle yapıldı; seçilen kesitler `tam_analiz.py` ile tüm LC ve tüm H'de doğrulandı. Yatay kol alt sınırı b ≥ 30 ve t ≥ 1,5 (TAHMİN, denetim T3).
11. V4 S_b = 3,00 (sınırda, 3,0011): tolerans payı yok. Dikme 60×2,0 en büyük aday kesit listesinin sonuna yakın.

## Yarım kalan / bu turda yapılmayanlar
- A15 CalculiX pim bölgesi modeli (P4/P5/P6 doğrulaması), Gmsh + CalculiX bu ortamda koşulmadı. Katı model STEP yok (`build123d-mcp` bağlı değil).
- Sınıf 4 etkin kesit (G5) uygulanmadı: seçilen tüm kesitler sınıf ≤ 3 (tarama 42ε ile süzüyor), S550 senaryoları yeniden koşulmadı.
- `cerceve.py` C1 (gergi yeniden devreye girme eşiği) düzeltilmedi.
- `devrilme.py`, `halat_ayar.py`, `pim_burcu.py` yeni kesitlerle yeniden koşulmadı (h_G(H) devrilme tablosu dahil).
- 12 kg ünite hedefi hiçbir varyantta sağlanmıyor (29–40 kg).

## Prototip test planı önerisi (Sami'ye; para harcama kararı Sami'nin)
1. Teleskop eklem boşluğu ölçümü: her boru çiftinden ≥ 10 numune, δ ölçümü (§13.8 δ_max varsayımını doğrular).
2. 1:1 X/bacak basma testi (3 kademe, en büyük H, pimli uçlar): göçme yükü ≥ 3 × N_Ed (LC6H) beklenir; kusur ölçülüp kaydedilir.
3. Dikme kademe pimi bölgesi çekme/basma testi (Ø14, 60×2,0 + 55×2,0, e1 = 45): P3/P4 doğrulaması, ezilme sonrası pimin elle çıkarılabilirliği (P8–P10).
4. Tam sistem statik test: 750 kg × 2,0 düşey + 0,8 g eşdeğer yanal itme, H = 1750; tepe ötelemesi ve kalıcı deformasyon.
5. AK1 ayak pençesi/çivi çekme testi (B4): 8,8 kN × 2 = 17,5 kN hedef; geçmeden etiket "GEÇİCİ" kalır.
6. Kurulum devrilme denemesi (LC7b): ankrajsız boş sistem, tepeye yaslanma kuvveti ölçümü; sonuca göre kurulum sırası (önce pençe) kararı.
7. −25 °C'de tutsak pim yayı ve kilit fonksiyonu; eldivenle kurulum süresi ölçümü.
"""


def main(vler):
    L = ["# v1.2 yeniden boyutlandırma özeti (şartname §13)", "",
         "Kaynak: `python3 analiz/tam_analiz.py " + " ".join(vler) + "` -> `analiz/sonuclar/ozet_<V>.json`, "
         "`<V>_H*.csv`, `<V>_yuk_tablosu.csv`, `bom_<V>.csv`; tarama: `tarama_<V>_v12.{csv,json}`. "
         "Bu dosya `python3 analiz/v12_ozet.py` ile üretilir. Kalite Denetçi onayı DEĞİLDİR (CLAUDE.md kural 2). "
         "Fiziksel testin yerini tutmaz.", ""]
    oz = {}
    for vad in vler:
        try:
            oz[vad] = satir(vad)
        except FileNotFoundError:
            L.append(f"- {vad}: ozet yok (koşulmadı)")
    for vad, (o, v) in oz.items():
        L.append(f"## {vad}")
        L.append(f"- Yöntem: {o.get('yontem')}")
        L.append("- Kesitler (□ b×t nominal; hesapta t − 0,04): " + "; ".join(
            f"{g}: {kesit(v, g)}" for g in ("dikme", "x_capraz", "yatay_kol", "diyag_kol"))
            + (f"; üst başlık {v['ust_baslik']['b']}×{v['ust_baslik']['t']}" if v.get("ust_baslik") else "")
            + f"; uç pimi Ø{v['pim_kol_d']:.0f}")
        a = o["min_SF_akma"]; b = o["min_SF_burkulma"]; lc = o["min_lam_cr_sis"]; c = o["min_S_b_chi"]
        pk = o["min_pim_kademe_oran"]; pu = o["min_pim_uc_oran"]
        L.append(f"- Min α akma: **{f2(a[0])}** ({a[3]}, {a[2]}, {a[1]}) — şart ≥ 2,0")
        L.append(f"- Kusurlu burkulma α (T-c, S_b): **{f2(b[0])}** ({b[3]}, {b[2]}, {b[1]}) — şart ≥ 3,0")
        L.append(f"- λ_cr,sis: **{f2(lc[0])}** ({lc[2]}, {lc[1]}) — şart ≥ 3,0")
        L.append(f"- S_b,χ (duyarlılık, eğri c): {f2(c[0])} ({c[3]}, {c[2]}, {c[1]})"
                 + (" — (a) ile fark > %15: Kalite Denetçi'ye not" if abs(c[0] - b[0]) / max(b[0], 1e-9) > 0.15 else ""))
        L.append(f"- En kötü pim kontrolü: kademe {pk[3]} oran {f2(pk[0])} ({pk[1]}, {pk[2]}); uç {pu[3]} oran {f2(pu[0])} "
                 f"({pu[1]}, {pu[2]}) — oran = değer/hedef, ≥ 1 geçer")
        bo = o["bom"]
        L.append(f"- Ünite: {f2(bo['kg'])} kg (ek parçalar {sum(P.EK_KUTLE_UNITE.values()):.2f} kg TAHMİN); katlanmış "
                 f"{o['katlanmis_mm']} mm, {o['hacim_L']} L, en uzun {o['en_uzun_mm']} mm (tel kafes, CAD değil); "
                 f"katlanma uyumu: {'evet' if all(o['katlanma_uyum'].values()) else 'HAYIR ' + str(o['katlanma_uyum'])}")
        et = o.get("izinli_yuk_GECICI", [])
        L.append("- Etiket (GEÇİCİ, ankraj doğrulanmadı): " + ", ".join(f"H{h}: {m} kg" for h, m, _ in et))
        L.append(f"- LC8 ΣF_T,izin: H1750 {f2(o['LC8']['H1750']['FT_izin_kN'])} kN, H1000 {f2(o['LC8']['H1000']['FT_izin_kN'])} kN; "
                 f"ΣF_T = 20 kN bilgi koşusu (H1750): α_y {f2(o['LC8']['H1750']['FT20']['SF_akma'])}, S_b {f2(o['LC8']['H1750']['FT20']['SF_burkulma'])}, "
                 f"λ {f2(o['LC8']['H1750']['FT20']['lam_cr_sis'])}")
        d7 = o["LC7b_ankrajsiz"]
        L.append(f"- LC7b ankrajsız (rijit cisim): M_stab/M_dev = {f2(d7['min_oran'])} ({d7['yon']}) -> "
                 f"{'devrilme yok' if d7['devrilme_yok'] else '**DEVRİLİR**'}; ankrajlı çerçeve min α {f2(o['LC7b_ankrajli']['min_SF_akma'])}, "
                 f"min Rz {o['LC7b_ankrajli']['min_Rz_N']:.0f} N")
        L.append(f"- Ayak min Rz {o['Rz_min_N'] / 1000:.2f} kN (kalkma: {'var' if o['uplift'] else 'yok'}), tepe kancası en büyük "
                 f"{o['kanca_max_N'] / 1000:.2f} kN")
        L.append(f"- Parça {bo['parca']}, pim {bo['pim']}, kaynak {bo['kaynak']}, boru çeşidi {bo['boru_cesidi']}; "
                 f"{bo['eur_set']:.0f} €/set (TAHMİN)")
        L.append(f"- Çerçeve + burkulma + pim şartları: {'sağlanıyor' if cerceve_ok(o) else '**sağlanmıyor**'}. Hüküm: {durum(o)}. "
                 f"onay bayrağı: {o['onay']} ({o['onay_not']})")
        L.append("")
    L.append("## Skor tablosu satırları (mevcut sütun düzeni; `docs/skor-tablosu.md`'ye Ar-Ge Lideri işler)")
    L.append("| Varyant | Min. emniyet katsayısı (akma) | Burkulma emniyeti | Katlanmış hacim (L) | Katlanmış en uzun boy (mm) "
             "| Ünite ağırlığı (kg) | Kurulum adımı | Parça sayısı | Kaba maliyet (€, 1.000 adet) | Durum |")
    L.append("|---|---|---|---|---|---|---|---|---|---|")
    for vad, (o, v) in oz.items():
        a = o["min_SF_akma"]; b = o["min_SF_burkulma"]; lc = o["min_lam_cr_sis"]; bo = o["bom"]
        dur = durum(o)
        if not all(o["katlanma_uyum"].values()):
            dur += "; katlanma uyumu YOK"
        L.append(f"| {vad} (v1.2 kesitleri) | {f2(a[0])} ({a[3]}, {a[1]}) | S_b {f2(b[0])} / λ_cr {f2(lc[0])} | {o['hacim_L']} (tel kafes) "
                 f"| {o['en_uzun_mm']} | {f2(bo['kg'])} (ek parçalar TAHMİN) | {bo['pim']} pim (TAHMİN) | {bo['parca']} "
                 f"| {bo['eur_set']:.0f} €/set (TAHMİN) | {dur} |")
    L.append("")
    L.append("| H (mm) | " + " | ".join(str(h) for h in P.H_KADEMELER) + " |")
    L.append("|---|" + "---|" * len(P.H_KADEMELER))
    for vad, (o, v) in oz.items():
        d = {h: m for h, m, _ in o.get("izinli_yuk_GECICI", [])}
        L.append(f"| {vad} (GEÇİCİ) | " + " | ".join(str(d.get(h, "-")) for h in P.H_KADEMELER) + " |")
    dy = os.path.join(SON, "duyarlilik_v12_zdiyag.csv")
    if os.path.exists(dy):
        L.append("")
        L.append("## Duyarlılık: bacak alt bağlantısı z_diyag_alt (geometri önerisi, KARAR DEĞİL; `analiz/duyarlilik_v12.py`)")
        L.append("Belirleyici eleman her üç varyantta dikme (LC6H x, H1750): bacak dikmeye 150 mm yükseklikte bağlanıyor, "
                 "ayak kesmesi bu kaçıklıkla dikmede 1. mertebe moment yaratıyor. Tüm H kademeleri, tüm LC:")
        L.append("| Varyant | z_diyag_alt | Dikme | Ünite kg (geometri) | Katlanma | min oran (≥ 1 geçer) | H | S_b | kritik | pimK oranı |")
        L.append("|---|---|---|---|---|---|---|---|---|---|")
        for row in open(dy).read().strip().split("\n")[1:]:
            L.append("| " + " | ".join(row.split(";")) + " |")
        L.append("Sonuç: V2'de z_diyag_alt = 75 mm ile dikme 55×2,0'a iner (≈ −1,2 kg/ünite), tüm kontroller geçer. V4'te yetmiyor "
                 "(S_b 2,62). Ayak/bacak kulağı detayına bağlı; CAD ve Baş Mühendis kararı gerekir.")
    L.append("")
    L.append(NOTLAR)
    yol = os.path.join(SON, "v12_ozet.md")
    open(yol, "w").write("\n".join(L) + "\n")
    print("\n".join(L))
    return yol


if __name__ == "__main__":
    main(sys.argv[1:] or ["V2", "V3", "V4"])

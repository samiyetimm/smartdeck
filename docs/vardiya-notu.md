# Vardiya Notu

## 2026-11-29 — 1. vardiya (00:21)

### Araç durumu
- `pip install build123d PyNiteFEA` engelli (ağ kapalı). build123d-mcp sunucusu bağlanamadı. Tekrar deneme.
- Yerine: `cad/geometri.py` (numpy tel kafes) + `analiz/cerceve.py` (numpy 3D çerçeve + Kg burkulma). Doğrulama: `python3 analiz/dogrulama.py` → 6/6 GEÇTİ.

### Yapılanlar
- `docs/sartname.md` v1 (bas-muhendis): yük durumları LC1–LC8, ivmeler kaynaklı, φ = 2,0, katlanmış ölçü seçenekleri, [SAMİ KARARI] maddeleri.
- `cad/parametreler.py`: tüm ölçüler + katsayılar + `VARYANTLAR` sözlüğü (yeni varyant = yeni sözlük girdisi).
- `cad/geometri.py`: üye boyları, teleskop kademe boyu `Ls = (Lmax + (n−1)·bindirme)/n`, kütle (perforasyon düşülmüş), çerçeve modeli (2 ünite, tam sistem), katlanmış tel kafes + uyum kontrolleri.
- `analiz/yukler.py`: LC1, LC2, LC2s, LC3 (±x, ±y), LC6/LC6D/LC6H (4 eksantriklik köşesi), LC7a forklift.
- `analiz/varyant_analiz.py V1 1750 1000`: akma (perfore net kesit), sistem burkulması, pimler, ayak tepkileri. `izinli_yuk()` fonksiyonu yükseklik tablosu için hazır (henüz çalıştırılmadı, ~70 s sürer).
- `cad/ciz.py V1`: `cad/cikti/V1/` altında açık H1750, açık H1000, katlanmış, 2D görünüşler.

### V1 sonucu: RED (baz)
- SF_akma 0,87: yatay kol orta açıklık eğilmesi (üst palet orta takoz yükü, 35'lik kademe). LC1 statikte bile 2,34; φ = 2,0 ile 1,17.
- SF_burkulma 2,12 (H = 1750): yanal 0,8 g'de X çapraz, ileri 0,8 g'de diyagonal kol basınçta burkuluyor.
- 19,3 kg/ünite (hedef 12). Katlanmış 183×130×990 mm, 23,6 L.
- Ayaklarda kalkma kuvveti −8,5 kN'a kadar → ayak ankrajı şart.

### Yarım kalanlar / sonraki vardiya ilk iş
1. Tarama (2. vardiya): `analiz/tarama.py` yaz. Değişkenler: her eleman grubu için b0 ∈ {25,30,35,40,45,50}, t ∈ {1,0;1,25;1,5;2,0}, bindirme, pim çapı. Hızlı ön eleme için LC1/LC2/LC3x/LC3y/LC6H-köşe alt kümesi; burkulma özdeğeri pahalı (~0,3 s/LC).
2. Yatay kol eğilmesi baskın: kol orta açıklığına destek (ör. orta dikme yok → kolu kutu yerine dikdörtgen 50×30 dik yönlü, veya diyagonal kolun kola orta noktadan bağlanması = K-kafes) dene.
3. K1 (gergi çaprazlar): yalnız-çekme eleman için çözücüye "çekme-only" iterasyonu gerekir (basınçtaki gergi elemanını sıfırla, yeniden çöz).
4. V2, V3 = `parametreler.VARYANTLAR`'a ekle, `python3 cad/ciz.py V2` ile görselleri üret.

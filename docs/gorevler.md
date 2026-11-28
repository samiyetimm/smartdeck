# Görevler

## Yapılacak — Faz 1: Temel tasarım (öncelikli)
- [ ] analiz-optimizasyon: Profil kesiti × et kalınlığı × bindirme boyu × pim çapı taraması (≤ 12 kg, SF_y ≥ 2, SF_b ≥ 3) — 2. vardiya
- [ ] bas-muhendis: En az 2 kompaktlık alternatifi (V2, V3). Aday fikirler: K1 gergi (yalnız çekme) çaprazlar, yatay kol orta açıklık desteği / daha kısa açıklık, 3 kademeli dikme (≤ 800 mm katlanmış) — 2. vardiya
- [ ] analiz-optimizasyon: V1–V3 tam analiz (burkulma, pim, net kesit, devrilme), yükseklik kademesine göre izinli yük tablosu — 3. vardiya
- [ ] uretilebilirlik: V1–V3 kısa BOM ve kaba maliyet (TAHMİN) — 3. vardiya
- [ ] kalite-denetci: Faz 1 teslimlerinin denetimi (çözücü, yük durumları, skor tablosu) — 3. vardiya
- [ ] bas-muhendis: Ayak–alt palet ankrajı (kalkma kuvveti V1'de 8,5 kN'a kadar, yatay 2,9 kN) — konsept seçenekleri
- [ ] analiz-optimizasyon: Teleskop boşluğu kaynaklı başlangıç kusuru, burkulmaya etkisi; alt palet tahtasında ayak basıncı
- [ ] Sami'ye: 750 kg palet dahil mi, katlanmış ölçü A/B/C, tie-down sınırı/yasağı, yaprak yaylı araç izni (sartname [SAMİ KARARI] maddeleri)

## Yapılacak — Faz 1 paralel (haftada 1)
- [ ] pazar-gereksinim: Dünyadaki kullanım alanları haritası ve palet standartları
- [ ] pazar-gereksinim: Model varyantı önerisi (hangisi önce geliştirilmeli)

## Sonraki fazlar
- Faz 2: En iyi 2 varyantın CalculiX doğrulaması ve teknik resimler
- Faz 3: Prototip ve fiziksel test planı
- Faz 4: Satış ve pazarlama

## Devam eden

## Bitti
- [x] 2026-11-29 bas-muhendis: Şartname v1 (`docs/sartname.md`), kamyon yük durumları (EN 12195-1, φ kaynaklı), katlanmış ölçü seçenekleri A/B/C
- [x] 2026-11-29 cad-tasarimci: `cad/parametreler.py`, `cad/geometri.py` (numpy tel kafes; build123d kurulamadı), `cad/ciz.py` görseller
- [x] 2026-11-29 analiz-optimizasyon: `analiz/cerceve.py` 3D çerçeve + doğrusal burkulma çözücü, `analiz/dogrulama.py` (6 el hesabı testi, hata < %0,01)
- [x] 2026-11-29 analiz-optimizasyon: V1 analizi (`analiz/varyant_analiz.py`), sonuç: RED (baz)

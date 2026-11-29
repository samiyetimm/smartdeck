# Görevler

## Yapılacak — Faz 1: Temel tasarım (öncelikli)
- [ ] kalite-denetci: Çözücü, yük durumları, kusur modeli, tarama, V1–V3 sonuçları ve skor tablosunun bağımsız denetimi — 3. vardiya (ÖNCELİK 1)
- [ ] analiz-optimizasyon: Devrilme (tüm istif, b/h) ve ayak/pençe kuvvetleri tablosu; φ = 2,75 duyarlılığı raporu — 3. vardiya
- [ ] uretilebilirlik: `analiz/bom.py` birim fiyatlarını ve parça listesini gözden geçir, pim çeşidini azalt (Ø8/10/12/14 → 2 çeşit?), tapa/burç detayı — 3. vardiya
- [ ] analiz-optimizasyon: V4 (halat X + katlanır üst başlık, sartname §11) modelle ve tara — 12 kg'a en büyük kaldıraç
- [ ] analiz-optimizasyon: Dikme kademe pimi ezilmesi için pim yatağı burcu (dış boru üstüne kalın bilezik) ile Ø10'a inme denemesi
- [ ] analiz-optimizasyon: Alt palet tahtasında ayak/pençe basıncı; AK1 pençesi CalculiX (Faz 2)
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
- [x] 2026-11-29 analiz-optimizasyon: Tarama (`analiz/tarama.py`): 3 topoloji × bindirme 100/150/200 × kademe pim çapı (grup başına seçim) × S350/S550 × y-ivme senaryosu; V2, V3 sabitlendi
- [x] 2026-11-29 analiz-optimizasyon: V1–V3 tam analiz + izinli yük tablosu (`analiz/tam_analiz.py`), BOM/kaba maliyet (`analiz/bom.py`, TAHMİN)
- [x] 2026-11-29 analiz-optimizasyon: Teleskop boşluğu başlangıç kusuru (2. mertebe) akma kontrolüne eklendi
- [x] 2026-11-29 bas-muhendis: Şartname v1.1: ayak ankrajı AK1–AK5, üst palet tutma, V4 üst başlık fikri, chevron/kol sayısı kararı (S2 analizle RED)
- [x] 2026-11-29 bas-muhendis: Şartname v1 (`docs/sartname.md`), kamyon yük durumları (EN 12195-1, φ kaynaklı), katlanmış ölçü seçenekleri A/B/C
- [x] 2026-11-29 cad-tasarimci: `cad/parametreler.py`, `cad/geometri.py` (numpy tel kafes; build123d kurulamadı), `cad/ciz.py` görseller
- [x] 2026-11-29 analiz-optimizasyon: `analiz/cerceve.py` 3D çerçeve + doğrusal burkulma çözücü, `analiz/dogrulama.py` (6 el hesabı testi, hata < %0,01)
- [x] 2026-11-29 analiz-optimizasyon: V1 analizi (`analiz/varyant_analiz.py`), sonuç: RED (baz)

# Görevler

## BU GECE (2026-11-30 00:21) — Sami'nin 2026-11-29 kararları (docs/kararlar.md, docs/pazar-gereksinimleri.md)
- [ ] bas-muhendis: Şartname v1.3 — yük durumlarını form kilitli yüklemeye göre yeniden tanımla (yatay ivme komşu paletler/duvar üzerinden; aparatın payı ne kadar — kaynaklı). Son sıra = destek direği. Streç film yapısal kabul edilmez
- [ ] bas-muhendis: Kurulum + forklift hatası yük durumları (LC-K): çatalla yatay itme/çarpma, eksantrik/eğik bırakma, düşürerek bırakma, sürtme — değerler kaynaklı ya da TAHMİN; kurulumda devrilmeme ve alt yapının bozulmaması kriterleri; poka-yoke/pençe çözümü
- [ ] analiz-optimizasyon: V2 ve V4'ü v1.3 yük durumlarıyla yeniden boyutlandır → 12 kg'a ne kadar yaklaşılıyor (V3 düşük öncelik)
- [ ] kalite-denetci: v1.2 yönteminin (analiz/v12.py) denetimi — v1.3 yük durumlarından bağımsız, yöntem aynen kullanılacak
- [ ] bas-muhendis: Kısmi kullanım durumu (Sami: kriz aracı, ör. 33+5): üst palet bir/iki yönde komşusuz. İki seçenek artı/eksi ile: (a) yükleme kuralı — önden tam enine sıra + üst seviyede destek direği; (b) aparat komşusuz üst kat için boyutlandırılır (kütle farkı hesapla). Sami seçer
- [ ] bas-muhendis/üretilebilirlik: Seyrek kullanım gereksinimleri — boş set saklama/istifleme, kılavuzsuz kurulum, uzun beklemede pim/teleskop sıkışmaması
- [ ] Sami'ye sor: tipik palet yükseklikleri (alt/üst), dorse iç yüksekliği, üst palet ağırlık dağılımı (750 kg gerçekçi mi)

## Yapılacak — Faz 1: Temel tasarım (öncelikli)
- [ ] kalite-denetci: v1.2 yeniden denetimi (analiz/v12.py, P1–P10, etiket bisection, V2–V4) — ÖNCELİK 1
- [ ] bas-muhendis: LC7b kurulum devrilmesi çözümü (kurulum sırası/ankraj), bacak alt bağlantısı 75 mm kararı
- [ ] analiz-optimizasyon: devrilme/halat/pim_burcu scriptlerini v1.2 kesitleriyle yeniden koş; S550GD v1.2 senaryosu
- [ ] analiz-optimizasyon: A15 dikme pim bölgesi FEA (Gmsh/CalculiX yok — araç bekliyor)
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
- [x] 2026-11-29 kalite-denetci: v1.1 bağımsız denetim → V2/V3 RED (docs/denetim-2026-11-29.md)
- [x] 2026-11-29 bas-muhendis: Şartname v1.2 §13 analiz yöntemi
- [x] 2026-11-29 analiz-optimizasyon: v1.2 uygulandı, V2–V4 yeniden boyutlandı (analiz/sonuclar/v12_ozet.md): kontroller geçiyor, LC7b RED
- [x] 2026-11-29 analiz-optimizasyon: V4 sabitlendi; devrilme/φ=2,75 (docs/devrilme-duyarlilik.md); halat ayarı (docs/v4-halat-ayar.md); pim burcu (önerilmez)
- [x] 2026-11-29 uretilebilirlik: BOM, pim standardizasyonu, profil/tolerans incelemesi (docs/uretilebilirlik-2026-11-29.md)
- [x] 2026-11-29 analiz-optimizasyon: Tarama (`analiz/tarama.py`): 3 topoloji × bindirme 100/150/200 × kademe pim çapı (grup başına seçim) × S350/S550 × y-ivme senaryosu; V2, V3 sabitlendi
- [x] 2026-11-29 analiz-optimizasyon: V1–V3 tam analiz + izinli yük tablosu (`analiz/tam_analiz.py`), BOM/kaba maliyet (`analiz/bom.py`, TAHMİN)
- [x] 2026-11-29 analiz-optimizasyon: Teleskop boşluğu başlangıç kusuru (2. mertebe) akma kontrolüne eklendi
- [x] 2026-11-29 bas-muhendis: Şartname v1.1: ayak ankrajı AK1–AK5, üst palet tutma, V4 üst başlık fikri, chevron/kol sayısı kararı (S2 analizle RED)
- [x] 2026-11-29 bas-muhendis: Şartname v1 (`docs/sartname.md`), kamyon yük durumları (EN 12195-1, φ kaynaklı), katlanmış ölçü seçenekleri A/B/C
- [x] 2026-11-29 cad-tasarimci: `cad/parametreler.py`, `cad/geometri.py` (numpy tel kafes; build123d kurulamadı), `cad/ciz.py` görseller
- [x] 2026-11-29 analiz-optimizasyon: `analiz/cerceve.py` 3D çerçeve + doğrusal burkulma çözücü, `analiz/dogrulama.py` (6 el hesabı testi, hata < %0,01)
- [x] 2026-11-29 analiz-optimizasyon: V1 analizi (`analiz/varyant_analiz.py`), sonuç: RED (baz)

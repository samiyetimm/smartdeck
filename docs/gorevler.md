# Görevler

## 2026-11-30 GECESİ — Sami talimatı: ofiste yalnız Kerem, Emre, Zeynep (aynı anda). Can, Ayşe, Elif, Burak çalışmaz; Deniz yalnız gerekirse 2. aşamada kısa kontrol. Ayrıntı: `docs/vardiya-notu.md`.

## 2026-12-12 SAMİ (canlı): KONSEPT DONDU — SK-a İÇ R4, Al 6082-T6, 20 mm kademe. Gereksinimler dondurulur (değişmez şartlar). Ölçüt: her gece standarda uygun bitmiş çizim. Ayrıntı: `docs/vardiya-notu.md`, `docs/kararlar.md` son 4 satır.
- [ ] bas-muhendis: DEĞİŞMEZ ŞARTLAR listesi (şartname başı) → Sami onayı
- [ ] bas-muhendis: SK-a İÇ R4 tam parça listesi + çizim sırası (arayüzler a2.8)
- [ ] mekanik-tasarim: SD-SK-MN-00 çizim kapısı → ilk BİTMİŞ resim
- [ ] malzeme-metalurji: 6082-T6 EN 1999-1-1 doğrulaması (Karar 2 şartı)
- [ ] kalite-test: SD-SK-MN-00 ilk denetim

## TASARIM ODAĞI (Sami, 2026-11-29): ürün gerçek bir mühendis gibi çizilecek
- [x] 2026-11-30 bas-muhendis: Parça ağacı + parça numaraları + arayüz tablosu (`docs/arayuzler.md` a1.2, referans V2)
- [ ] mekanik-tasarim: build123d kurulumu bir kez dene; yoksa yedek yol. Önce dikme (A, L profil + B) ve ayak/pençe parçaları: katı model (STL/STEP) + ölçülü A3 teknik resim (PDF); sonra kol/X, pim/mandal, montaj; açık-yüksek, açık-alçak, katlanmış ve kurulum ara pozisyonu
- [ ] endustriyel-tasarim: kurulum senaryosu (adım/süre/el sayısı), sıkışma noktaları, etiket/piktogram taslağı, boş set istifleme
- [ ] malzeme-metalurji: S350GD / S550GD / 6082-T6 alüminyum karşılaştırması (burkulmada E/ρ), korozyon sistemi (soğuk depo), yorulma
- [ ] imalat-uretim: parça başına üretim yöntemi + DFM (çizim ilerledikçe)
- [ ] kalite-test: standart uygulanabilirlik analizi (`docs/standartlar.md`) + prototip test planı (`docs/test-plani.md`)

## BU GECE (2026-11-30 00:21) — Sami'nin 2026-11-29 kararları (docs/kararlar.md, docs/pazar-gereksinimleri.md)
- [x] 2026-11-30 bas-muhendis: Şartname v1.3 (§14.1–14.2) — yük durumlarını form kilitli yüklemeye göre yeniden tanımla (yatay ivme komşu paletler/duvar üzerinden; aparatın payı ne kadar — kaynaklı). Son sıra = destek direği. Streç film yapısal kabul edilmez
- [x] 2026-11-30 bas-muhendis: Kurulum + forklift hatası yük durumları (LC-K, şartname §14.4–14.5; değerler TAHMİN): çatalla yatay itme/çarpma, eksantrik/eğik bırakma, düşürerek bırakma, sürtme — değerler kaynaklı ya da TAHMİN; kurulumda devrilmeme ve alt yapının bozulmaması kriterleri; poka-yoke/pençe çözümü
- [ ] yapisal-analiz: V2 ve V4'ü v1.3 yük durumlarıyla yeniden boyutlandır → 12 kg'a ne kadar yaklaşılıyor (V3 düşük öncelik)
- [ ] kalite-test: v1.2 yönteminin (analiz/v12.py) denetimi — v1.3 yük durumlarından bağımsız, yöntem aynen kullanılacak
- [x] 2026-11-30 bas-muhendis (§14.3; EN 12195-1 boşluk sınırı DOĞRULANMADI): Kısmi kullanım — Sami (a)'yı seçti: form kilidi yükleme pratiğiyle (≥ 6 destek direği, yüksek palet yanına, yükseklik eşleştirme). Şartnameye kullanım koşulu + etiket metni olarak yaz; yalnız EN 12195-1'in izin verdiği küçük boşluklar için kontrol (kaynaklı)
- [ ] endustriyel-tasarim/imalat-uretim: Seyrek kullanım gereksinimleri — boş set saklama/istifleme, kılavuzsuz kurulum, uzun beklemede pim/teleskop sıkışmaması
- [ ] Sami'ye sor: tipik palet yükseklikleri (alt/üst), dorse iç yüksekliği, üst palet ağırlık dağılımı (750 kg gerçekçi mi)

- [x] 2026-11-30 bas-muhendis: Konsept alternatifleri K0–K4 + melez (`docs/konsept-alternatifleri.md`) — Sami kararı bekliyor
- [ ] yapisal-analiz: v1.3 LC-F1/F2/F3 ve LC-K ile V2 (ve V4) yeniden boyutlandırma; δ_st (LC-K3a); K4/K4' kaba analiz
- [ ] mekanik-tasarim: SD-DK-03 köşe başlığı (Zeynep §4.2 geometri), pençe SD-AY-02, pençe–dikme sıra kilidi (T-14.1)

## Yapılacak — Faz 1: Temel tasarım (öncelikli)
- [ ] kalite-test: v1.2 yeniden denetimi (analiz/v12.py, P1–P10, etiket bisection, V2–V4) — ÖNCELİK 1
- [ ] bas-muhendis: LC7b kurulum devrilmesi çözümü (kurulum sırası/ankraj), bacak alt bağlantısı 75 mm kararı
- [ ] yapisal-analiz: devrilme/halat/pim_burcu scriptlerini v1.2 kesitleriyle yeniden koş; S550GD v1.2 senaryosu
- [ ] yapisal-analiz: A15 dikme pim bölgesi FEA (Gmsh/CalculiX yok — araç bekliyor)
- [ ] yapisal-analiz: Alt palet tahtasında ayak/pençe basıncı; AK1 pençesi CalculiX (Faz 2)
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
- [x] 2026-11-29 kalite-test: v1.1 bağımsız denetim → V2/V3 RED (docs/denetim-2026-11-29.md)
- [x] 2026-11-29 bas-muhendis: Şartname v1.2 §13 analiz yöntemi
- [x] 2026-11-29 yapisal-analiz: v1.2 uygulandı, V2–V4 yeniden boyutlandı (analiz/sonuclar/v12_ozet.md): kontroller geçiyor, LC7b RED
- [x] 2026-11-29 yapisal-analiz: V4 sabitlendi; devrilme/φ=2,75 (docs/devrilme-duyarlilik.md); halat ayarı (docs/v4-halat-ayar.md); pim burcu (önerilmez)
- [x] 2026-11-29 imalat-uretim: BOM, pim standardizasyonu, profil/tolerans incelemesi (docs/uretilebilirlik-2026-11-29.md)
- [x] 2026-11-29 yapisal-analiz: Tarama (`analiz/tarama.py`): 3 topoloji × bindirme 100/150/200 × kademe pim çapı (grup başına seçim) × S350/S550 × y-ivme senaryosu; V2, V3 sabitlendi
- [x] 2026-11-29 yapisal-analiz: V1–V3 tam analiz + izinli yük tablosu (`analiz/tam_analiz.py`), BOM/kaba maliyet (`analiz/bom.py`, TAHMİN)
- [x] 2026-11-29 yapisal-analiz: Teleskop boşluğu başlangıç kusuru (2. mertebe) akma kontrolüne eklendi
- [x] 2026-11-29 bas-muhendis: Şartname v1.1: ayak ankrajı AK1–AK5, üst palet tutma, V4 üst başlık fikri, chevron/kol sayısı kararı (S2 analizle RED)
- [x] 2026-11-29 bas-muhendis: Şartname v1 (`docs/sartname.md`), kamyon yük durumları (EN 12195-1, φ kaynaklı), katlanmış ölçü seçenekleri A/B/C
- [x] 2026-11-29 mekanik-tasarim: `cad/parametreler.py`, `cad/geometri.py` (numpy tel kafes; build123d kurulamadı), `cad/ciz.py` görseller
- [x] 2026-11-29 yapisal-analiz: `analiz/cerceve.py` 3D çerçeve + doğrusal burkulma çözücü, `analiz/dogrulama.py` (6 el hesabı testi, hata < %0,01)
- [x] 2026-11-29 yapisal-analiz: V1 analizi (`analiz/varyant_analiz.py`), sonuç: RED (baz)

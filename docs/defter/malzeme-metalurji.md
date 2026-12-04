# Rapor Defteri — Elif Demir (Malzeme ve Metalurji Mühendisi) · `malzeme-metalurji`

Her çalışmanın sonunda en üste (başlığın altına) yeni bir kayıt eklenir. Eski kayıtlar silinmez, düzeltme gerekirse yeni kayıtta "DÜZELTME" diye yazılır.

<!-- YENİ KAYITLAR BURAYA -->

## 2026-12-05 00:45 — DÜZELTME: malzeme alternatifleri rev 1 (Deniz'in eleman kriter tablosuyla)
- Görev: aynı (Sami 2026-12-03). 00:30 kaydından sonra Deniz'in `analiz/sonuclar/eleman_kriter.md` tablosu geldi.
- Yaptıklarım: scriptteki referans payları Deniz'in R-15 (gerçek pim geometrisi) oranlarıyla değiştirildi: dikme 0,75 RED (2. mertebe burkulma, LC-K4), dikme pimi 1,077, X burkulma 1,05, X kademe pimi 0,94 RED, bacak 1,71 (pim 1,32 TAHMİN), yatay kol 1,39; X/bacak kademeleri 50/44/38. Yeniden koşuldu.
  - Senaryolar (ünite, katlı hacim TAHMİN): S0 bugünkü CAD 55,5 kg / 67,6 L (RED'li) · S0' gerekli çelik 56,8 / ≈ 72 L (dikme □78×2,1) · S1 S550 55,3 · **A Al bacak+kol 51,6 / ≈ 75 L** · **B Al X+bacak+kol 45,0 / ≈ 83 L** (X □68) · C tam Al 40,9 / ≈ 92 L (dikme □92 kaynaksız) · C' 44,1.
  - Öneri değişmedi: A (düşük risk), B (hafiflik önce), C önerilmez; GFRP, 7xxx, S550/S700 boru elenir.
- Ürettiğim dosyalar: `docs/malzeme-alternatifleri.md` (rev 1), `analiz/malzeme_alternatif.py`, `analiz/sonuclar/malzeme_alternatif.{csv,json}`.
- Ofis görüşmeleri: Deniz (yapisal-analiz) tabloyu gönderdi; kriter sınıflamam doğrulandı (bacak aşırı boyutlu). Deniz'e sonuç ve Al bacak için çerçeve koşusu ihtiyacı bildirildi.
- Varsayımlar / TAHMİN'ler: dikme RED'i E·I + f·W eşdeğer büyütmeyle giderildi (kaba; asıl çare geometrik olabilir); katlı hacimler Emre'nin katman mantığıyla ölçeklendi.
- Açık sorular ve riskler: dikme 0,75 ve X pimi 0,94 RED malzemeden bağımsız, önce rev C'de çözülmeli (Kerem/Deniz); diğerleri 00:30 kaydındaki gibi.
- Sonraki adım: Sami kararı A/B; rev C dikme kesiti kesinleşince script yeniden koşulur.


## 2026-12-05 00:30 — Çelik dışı malzeme alternatifleri (Sami kararı 2026-12-03)
- Görev: Selin Aydın (ana oturum), Sami kararı 2026-12-03 / vardiya notu madde 4: 6082/6061/7xxx Al, GFRP, S550/S700MC, melez; eleman bazında kütle + HAZ, pim yatağı, galling, darbe, korozyon, yorulma, maliyet, tedarik; 2–3 bütün senaryo.
- Yaptıklarım:
  - `analiz/malzeme_alternatif.py`: teleskop kademeleri E·I, f·W (HAZ dahil), pim yatağı (burçlu/burçsuz), yerel burkulma sınıf 3, teleskop adımı şartlarıyla min kütle taraması; zarf ×1,0/1,25/1,5. Koşuldu.
  - Sonuç (boru kg, ref → en iyi): yatay kol 1,97 → Al 0,87 (aynı zarf); bacak 12,24 → Al 5,18 (□60); X 13,01 → Al 6,78 (□66, çelik burçlu; ×1,25'te çözüm yok); dikme 15,72 → Al 11,27 (□84, kaynaksız) / 13,19 (kaynaklı HAZ). S550/S700 aynı zarfta ağırlaşıyor (42ε sınıf 3 sınırı). GFRP hiçbir burkulma elemanında ×1,5 zarfta bile uygun değil.
  - Senaryolar (ünite): S0 55,5 · S0' çelik paylarla 51,3 · S1 S550 53,1 · **A Al bacak+kol 46,4 (≈ 70,6 L)** · **B Al X+bacak+kol 40,8 (≈ 77 L)** · C tam Al 37,4 (≈ 85 L) · C' 39,4.
  - R-11 teleskop boşluğu (0,02 mm) malzeme görüşü: iç boru □64,5 (min ≈ 0,5 mm) + POM/UHMW kayar pabuç + ZM310 + −25 °C ıslak kayma testi.
- Ürettiğim dosyalar: `docs/malzeme-alternatifleri.md`, `analiz/malzeme_alternatif.py`, `analiz/sonuclar/malzeme_alternatif.csv`, `analiz/sonuclar/malzeme_alternatif.json`.
- Ofis görüşmeleri: Deniz'e (yapisal-analiz) eleman kriter tablosu soruldu → bu gece cevap/dosya gelmedi; v13_ozet + revB_detay paylarıyla kendi sınıflamam kullanıldı (TAHMİN). Emre'ye (mekanik-tasarim) katlı zarf soruldu → cevap: zarf 67,6 L, X □66 ile ≈ 77 L, dikme □84 ile ≈ 85 L, X kulak çatalı 52 → ≥ 68 ya da uç parçası; Al yassılatma önerilmez (aynı görüşteyiz). Bana gelen soru olmadı.
- Varsayımlar / TAHMİN'ler: EN 1999-1-1 Al değerleri (fo, HAZ, Tablo 6.2 sınırları) bellekten, metin okunmadı; GFRP tasarım çarpanları; €/kg; bacak pim payı 1,44; Al bağlantı payı +%15; S700MC levhada −1,1 kg.
- Açık sorular ve riskler: Deniz çerçeve yeniden koşusu (Al bacak E·I %56 → kuvvet dağılımı); Al bacak alt kademesi forklift ezilmesi (f·t² %26 düşük); Al–Al galling (anodize/pabuç şart); çelik–Al galvanik (Zn/ZnNi pim, paslanmaz pim yasak/yalıtım); S350GD'de −25 °C çentik darbe garantisi yok (mevcut tasarım riski); Ayşe'nin standart doğrulaması.
- Sonraki adım: Sami kararı (A/B); seçilirse Al 6082 profil kesit önerisi (pim yüzü kalın ekstrüzyon, pabuç yuvası) + Deniz ile çerçeve koşusu; R-11 için Kerem'e boyut önerisi.

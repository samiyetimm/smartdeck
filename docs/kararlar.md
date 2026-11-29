# Karar Kaydı

| Tarih | Karar | Gerekçe | Elenen alternatifler | Karar veren |
|---|---|---|---|---|
| 2026-11-21 | Kısa uçlarda iki özdeş ünite, uzun kenarda pimli bağlantı | Sami'nin seçtiği varyant | Tek parça 4 bacaklı çerçeve | Sami |
| 2026-11-21 | A dikmesi 90° L profil, köşeye sabit | Bir flanş kısa kenara, diğeri uzun kenar kollarına bakıyor | — | Sami |
| 2026-11-28 | Tek ünite ağırlığı en fazla 12 kg | Tek kişinin taşıyabilmesi | 8 kg (mukavemet zor), 18 kg (taşıması zor) | Sami |
| 2026-11-28 | İlk model: kamyon içi çift katlı yükleme | Ana kullanım senaryosu. Titreşim, frenleme/ivmelenme yükleri ve düşük tavan yüksekliği dikkate alınmalı | Depo içi istifleme (sonraki model) | Sami |
| 2026-11-28 | Katlanmış ölçü hedefini ekip önerecek | Sami hedefi ekibin önermesini istedi | — | Sami |
| 2026-11-29 | Analiz varsayımları (geçici, Sami onayı bekliyor): ivmeler 0,8/0,5/0,5 g (devrilmede 0,6), düşey dinamik φ = 2,0, eksantriklik e_x = 200 / e_y = 133 mm, yük ağırlık merkezi üst palet tahtasının 500 mm üstünde, μ = 0,20 | EN 12195-1 (ikincil kaynaklar) ve Ahlbeck 1971; ayrıntı: sartname §5 | φ = 2,75 (yaprak yay, duyarlılık olarak hesaplanıyor), ASTM D4169 3σ (aşırı) | Ar-Ge Lideri (öneri) |
| 2026-11-29 | V1 topolojisi: iki ünite 180° döndürülmüş özdeş; her uzun kenarda bir ünitenin A dikmesinden karşı ünitenin B dikmesine 1 yatay + 1 diyagonal kol | Özdeş üniteler, her uzun kenar çaprazlı | — | Ar-Ge Lideri (öneri) |
| 2026-11-29 | CAD ve FEA araçları yerine numpy tel kafes geometri + numpy 3D çerçeve çözücü (doğrulandı, hata < %0,01) | build123d/PyNite kurulamadı (ağ kapalı), build123d-mcp bağlanamadı | — | Ar-Ge Lideri |
| 2026-11-29 | V1 RED (baz): SF_akma 0,87, SF_burkulma 2,12, 19,3 kg | analiz/sonuclar/V1_H1750.csv | — | Analiz (Kalite denetimi 3. vardiyada) |
| 2026-11-29 | V1 topolojisi (tek diyagonal karşı dikme tepesine) elendi | Kesit taramasında uygun çözüm yok: yatay kol orta açıklık eğilmesi (analiz/sonuclar/tarama_T-V1_ov150_p10.json) | — | Analiz (denetim bekliyor) |
| 2026-11-29 | Tek bacaklı K (yarım chevron, S2) elendi | Üçgen A ayağı etrafında dönüyor, bacak kuvvet almıyor, λ = 1,69 | — | Analiz |
| 2026-11-29 | Uzun kenarda ters V (chevron) önerildi: ünite başına 1 yatay kol + 2 bacak | Kol SF 0,87 → 22; ancak Sami'nin "ünite başına 2 kol" konseptini değiştiriyor | V1, S2 | Ar-Ge Lideri (öneri, **Sami kararı**) |
| 2026-11-29 | V2 (2 kademeli dikme, ≈ 995 mm) ve V3 (3 kademeli, ≈ 733 mm) analizden geçti; 12 kg'ı ikisi de sağlamıyor (23,7 / 25,7 kg) | analiz/sonuclar/ozet_V2.json, ozet_V3.json | T-K2O (tapa pimli, kazanç yok) | Analiz (denetim 3. vardiyada) |
| 2026-11-29 | Kalite denetimi: V2 RED, V3 RED (düzeltilebilir) | Dikme Ø14,5 delik 25 mm adım → köprü 10,5 mm, yırtılma SF 1,2–1,34 (EN 1993-1-8 p1 ≥ 2,2·d0); teleskop kusuru n−1 eklem; etiket ölçeklemesi muhafazakâr değil; S550 sınıf sınırı hatası (docs/denetim-2026-11-29.md). Üç ajan dikme pim köprüsünü bağımsız olarak buldu | — | Kalite Denetçi |
| 2026-11-29 | V4 (Ø8 halat X + üst başlık) sabitlendi: 22,2 kg, 21,6 L, 995 mm, 224 €/set (TAHMİN); B1 bulgusu V4'te de geçerli | analiz/sonuclar/ozet_V4.json | Kayan alt halat bağlantısı (S3, SF 0,37–0,89) | Analiz (denetlenmedi) |
| 2026-11-29 | Tüm istif hiçbir H kademesinde kendi başına devrilmeye karşı güvenli değil (yanal kritik ivme 0,12–0,17 g): taşımada form kilidi ya da araca bağlama zorunlu; AK1 pençesi zorunlu | analiz/sonuclar/devrilme.csv, docs/devrilme-duyarlilik.md | — | Analiz (öneri, **Sami kararı**: kullanım koşulu) |
| 2026-11-29 | Ø14 → Ø10 dikme pimi (burçla) önerilmez (+1,79 kg) | analiz/sonuclar/pim_burcu_V4.csv | — | Analiz |

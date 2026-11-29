# Vardiya Notu

## 2026-11-29 — 1. vardiya (00:21–01:35) — 1. ve 2. vardiyanın işi bitti, 3. vardiyanın bir kısmı da yapıldı

### Araç durumu
- `pip install build123d PyNiteFEA` engelli (ağ kapalı). build123d-mcp bağlanamadı. **Tekrar deneme.**
- Yerine: `cad/geometri.py` (numpy tel kafes) + `analiz/cerceve.py` (numpy 3D çerçeve + Kg burkulma + yalnız çekme gergi elemanı + ön gerilme). `python3 analiz/dogrulama.py` → 8/8 GEÇTİ.
- Ortam değişkenleri: `SMARTDECK_FY=550` (S550GD duyarlılığı), `SMARTDECK_CY=0.5` (y yönü 0,5 g senaryosu). Varsayılan: 350 / 0,8.

### Yapılanlar
1. Şartname v1 → v1.1 (bas-muhendis): yük durumları (kaynaklı), φ = 2,0, ayak ankrajı AK1 (+1,5 kg TAHMİN), üst palet tutma, V4 fikri, [SAMİ KARARI] maddeleri.
2. V1 analizi → **RED** (SF_y 0,44 kusur dahil, SF_b 2,12).
3. Topoloji: tek bacaklı K denendi → mekanizma benzeri zayıf mod (RED). **Ters V (chevron)** çalışıyor: her ünite A ve B altından birer bacak, kol ortasında birleşir. Ünite başına 3 kol (Sami kararı gerekiyor).
4. Tarama (`analiz/tarama.py`): sonuçlar `analiz/sonuclar/tarama_*.json`, özet `docs/skor-tablosu.md`.
5. V2 (2 kademe, 995 mm, 23,7 kg) ve V3 (3 kademe, 733 mm, 25,7 kg) `cad/parametreler.py`'de sabitlendi. Tam analiz `python3 analiz/tam_analiz.py V1 V2 V3` → `analiz/sonuclar/ozet_V*.json`. **İkisi de SF koşullarını sağlıyor**, 1,75 m'de izinli yük 837 / 777 kg. 12 kg'ı ikisi de sağlamıyor.
6. Görseller: `cad/cikti/V1|V2|V3/` (açık H1750, açık H1000, katlanmış, 2D görünüşler).
7. BOM ve kaba maliyet: `analiz/bom.py` (TAHMİN fiyatlar): 181 / 204 / 230 €/set.

### Ana bulgu
12 kg, mevcut varsayımlarla (φ = 2,0, iki yönde 0,8 g, SF 2/3, çelik) ulaşılamıyor. En iyi senaryo 18,3 kg (V4 halat X + S550GD + palet yönü etiketle sabit). Kütleyi belirleyenler: kısa uç X çaprazları (yanal 0,8 g'de burkulma ve kusur), dikme kademe pimi ezilmesi (Ø14 pim, büyük delik), iki bacak.

### 3. vardiya (04:21) ilk iş
1. **kalite-denetci**: bağımsız denetim. Kontrol edilecekler: `analiz/cerceve.py` (Kg işaretleri, mafsal yayı), `analiz/yukler.py` (6 nokta dağılımı, devirme kuvvet çifti), `varyant_analiz.kusurlu_gerilme` (e0 formülü), pim kontrolü (1,5·fy·d·t ezilme), tarama mantığı, yatay kol 30×1,5 pratik alt sınırı, skor tablosu. Scriptleri yeniden çalıştırıp aynı sonucu aldığını teyit etmeli (tam_analiz ≈ 4 dk/varyant).
2. analiz-optimizasyon: devrilme (b/h) tablosu, φ = 2,75 duyarlılık raporu (LC2s zaten CSV'lerde var), ayak kuvvetleri tablosu.
3. V4 modellendi ve tarandı (01:35–01:43): `TABANLAR["T-K2G"]` (zincir) ve `["T-K2H"]` (halat Ø8), üst başlık `v["ust_baslik"]` (grup "ust_baslik", taranmıyor, elle 30×1,5). Halat sonucu 21,3 kg ve 21,0 L, V2'den iyi. 3. vardiya isterse `T-K2H` sonucunu V4 olarak sabitlesin (kesitler `analiz/sonuclar/tarama_T-K2H_ov150_p10.json`; yatay kol 30×1,5 kuralını uygula). Ardından `python3 analiz/tam_analiz.py V4` ve `python3 cad/ciz.py V4` çalıştırılsın. Açık soru: halat boyunun H'ye göre ayarı (kanca + boy ayar plakası?). Kalite denetçi halat değerlerini (TAHMİN) işaretlemeli.
4. Dikkat: `tarama.py` yaklaşık 5–6 dakika sürüyor, 2 çekirdek var. `pgrep -f` ile bekleme döngüsü yazma; kendi komut satırını eşleştirip kilitleniyor.

### 4. vardiya için not
- En iyi varyant seçimi CLAUDE.md sırasıyla: güvenlikte ikisi de uygun. Kompaktlıkta V3 önde (733 / 20,6 L, V2: 995 / 25,9 L). Hafiflik, parça sayısı ve kurulumda V2 önde (−2 kg, 21 / 27 pim). Kompaktlık hafiflikten önce gelir, ama V3'ün +6 pim kurulum yükü de var. Karar 4. vardiyada gerekçelendirilecek.
- Sami'ye karar maddeleri: (1) 12 kg hedefi ve yük varsayımları, (2) chevron ile ünite başına 3 kol, (3) katlanmış ölçü A (≈ 1000) mı B (≈ 730) mı.

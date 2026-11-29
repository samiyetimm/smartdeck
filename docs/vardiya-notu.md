# Vardiya Notu

## 2026-11-29 — 2. vardiya (02:21–03:40): 3. vardiyanın işi yapıldı, 4. vardiyanın denetim düzeltmeleri de yapıldı

### Araç durumu
- Ağ kapalı (paket kurulumu yok), build123d-mcp yine bağlanamadı (CONNECTION_CLOSED). **Tekrar deneme.** numpy tel kafes + numpy çerçeve çözücü ile devam.
- `python3 analiz/dogrulama.py` → 8/8, `python3 analiz/dogrulama_v12.py` → 8/8.
- Yöntem bayrağı: `SMARTDECK_YONTEM=v1.2` (varsayılan) / `v1.1` (eski yol). `varyant_analiz.analiz(..., yaz=False)` duyarlılık koşularında kullanılmalı (sonuç CSV'lerini kirletmesin).

### Yapılanlar
1. **Kalite denetimi** (`docs/denetim-2026-11-29.md`): v1.1 sonuçlarıyla V2 RED, V3 RED. Çözücü doğru (8/8 + 15 ek el hesabı, mesh yakınsamış, tekrarlanabilir). Hatalar yöntemdeydi: dikme Ø14,5 delik 25 mm adım (köprü 10,5 mm, yırtılma SF 1,2–1,34), teleskop kusurunda tek eklem, L/1000 kusur, etiket doğrusal ölçeklemesi, S550 sınıf sınırı (34 sabit), gergi SF fy ölçeklemesi, hG sabit 500.
2. **V4 sabitlendi** (halat Ø8 X + diz mafsallı üst başlık), halat boy ayarı seçenekleri `docs/v4-halat-ayar.md` (öneri S1: renk kodlu preslenmiş stop + anahtar deliği yuva).
3. **Devrilme / φ = 2,75** (`docs/devrilme-duyarlilik.md`): tüm istif kendi başına yanal 0,12–0,17 g'da devriliyor → taşımada form kilidi ya da araca bağlama zorunlu. φ = 2,75 belirleyici durumu değiştirmiyor. Ø14 → Ø10 dikme pimi (burçla) önerilmez.
4. **Üretilebilirlik** (`docs/uretilebilirlik-2026-11-29.md`): kaba maliyet BOM'un ~%50 üstünde olabilir (TAHMİN: V2 ≈ 305 €/set), Sendzimir boru (sıcak daldırma yasak), kaynak 30 → 7 önerisi, t = 2,0'da 5 mm adımlı teleskopta tolerans sıkışma riski, gerçek parça sayısı ~100/120. Not: önerdiği 31,25 mm delik adımı Baş Mühendis tarafından RED (p1 < 2,2·d0).
5. **Şartname v1.2** (`docs/sartname.md` §13): bağlayıcı analiz yöntemi, P1–P10 pim kontrolleri, 125 mm dikme delik adımı, S6 pim seti (Ø14 + Ø10, tutsak pim poka-yoke), hG(H), LC2u/LC7b/LC8.
6. **v1.2 yeniden analiz** (`analiz/sonuclar/v12_ozet.md`, skor tablosunun GÜNCEL bölümü): V2 34,2 kg / 37,6 L / 1010 mm; V3 40,3 kg / 27,7 L / 743 mm; V4 29,2 kg / 28,2 L / 1010 mm. Üçü de çerçeve, burkulma ve pim şartlarını sağlıyor, etiket 750 kg (GEÇİCİ). **Üçü de LC7b'de (ankrajsız kurulum, kolda 1 kN + tepede 0,3 kN — TAHMİN yükler) devriliyor → RED.** `onay` = False (ankraj doğrulanmadı).

### Ana bulgu
Doğru yöntemle kütle 12 kg hedefinin 2,4–3,4 katı. Belirleyici eleman artık dikme (LC6H x, H1750, kusurlu burkulma α ≥ 3). V4 en hafif ama burkulmada payı yok (3,001) ve tepe ötelemesi büyük (halat elastik).

### 3. vardiya (04:21) ilk iş
1. **kalite-denetci: v1.2 yeniden denetimi.** Kontrol: `analiz/v12.py` (kapalı form α, e_k eklem konumları, Ncr eleman bazında, dikme Ncr = λ_cr,sis·N), pim P1–P10 (P5 sağlanmazsa P3'e geçiş kararı), sway kuvveti H_φ = φ·ΣV/4 iki yönde aynı anda, servis zarfı, etiket bisection, tarama kurulumu (H1750 + azaltılmış LC — tüm H'de tam_analiz ile doğrulandığı iddia ediliyor), kütle modeli (gerçek delikler). Analiz ajanının "Yöntem kararları" listesi `analiz/sonuclar/v12_ozet.md` içinde.
2. bas-muhendis: LC7b devrilme için kurulum sırası / ankraj çözümü (ör. "önce AK1 pençesi", ya da kurulumda geçici ayak), 1 kN / 0,3 kN değerlerinin gerekçesi. V2'de bacak alt bağlantısı 75 mm önerisi (−1,2 kg) geometri kararı.
3. analiz-optimizasyon: `devrilme.py`, `halat_ayar.py`, `pim_burcu.py` yeni kesitlerle yeniden koşulsun; S550GD senaryosu v1.2 ile (kütle kaldıracı); alüminyum ön değerlendirmesi isteğe bağlı.
4. Skor tablosuna 6 ölçütün tamamı (kurulum, basitlik — üretilebilirlik raporundaki gerçek parça/kaynak sayıları) işlenmeli.

### 4. vardiya (06:21) için not
- En iyi varyant seçimi CLAUDE.md sırasıyla: güvenlik (üçü de LC7b hariç uygun) → kompaktlık (V3 743 mm / 27,7 L; V4 28,2 L / 1010 mm) → hafiflik (V4 29,2 kg, V2 34,2, V3 40,3). V4 hacimde V3'e çok yakın ve 11 kg hafif; ama burkulma payı yok ve halat değerleri TAHMİN.
- Sami'ye karar maddeleri: (1) 12 kg hedefi ve yük varsayımları (doğru yöntemle 29–40 kg) — gevşetme seçenekleri: yön sabit 0,5 g, S550GD, kullanım yeri; (2) K-13.2 burkulma emniyeti tanımı (kusurlu α ≥ 3 vs λ_cr ≥ 3); (3) K-13.6 taşıma koşulu (form kilidi/araca bağlama) ve chevron ile ünite başına 3 kol.
- Raporda: hesaplar fiziksel testin yerini tutmaz; prototip test planı `v12_ozet.md` (analiz ajanı raporu) içinde 7 madde.

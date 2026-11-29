"""SmartDeck etiket / piktogram TASLAK panosu (Zeynep Çelik, 2026-11-30).
Çalıştır: python3 docs/gorseller/etiket-taslak-2026-11-30.py
Çıktı: docs/gorseller/etiket-taslak-2026-11-30.png (dpi 220)
Renkler: şartname §3.3 RAL (yaklaşık sRGB, TAHMİN) — Emre'nin render renkleriyle aynı.
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch, Polygon, Circle, FancyArrow

OUT = Path(__file__).with_suffix(".png")
KADEME = [  # no, H, RAL, hex, yazı rengi
    (1, 1000, "9016", "#F1F0EA", "k"), (2, 1125, "1023", "#F7B500", "k"),
    (3, 1250, "2004", "#E25303", "w"), (4, 1375, "3020", "#C1121C", "w"),
    (5, 1500, "5015", "#2271B3", "w"), (6, 1625, "6024", "#308446", "w"),
    (7, 1750, "9005", "#0A0A0A", "w")]
H_IC = {"tenteli": 2700, "mega": 2940}  # şartname §7
S = 50  # forklift/tavan payı (şartname §7, TAHMİN)
YUK = 750  # GEÇİCİ (v1.2 etiket, denetim bekliyor)
SARI, SIYAH, YESIL, KIRMIZI = "#F7B500", "#111111", "#2E8B3E", "#C1121C"

fig = plt.figure(figsize=(16.54, 11.69))  # A3 yatay
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 420); ax.set_ylim(0, 297); ax.axis("off")
ax.add_patch(Rectangle((0, 0), 420, 297, fc="white", ec="none"))

def kutu(x, y, w, h, baslik):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=3",
                                fc="#FAFAFA", ec="#333", lw=1.2))
    ax.text(x + 4, y + h - 6, baslik, fontsize=12, weight="bold", va="center")

# --- Başlık + TASLAK
ax.text(10, 287, "SmartDeck — etiket ve piktogram TASLAĞI", fontsize=20, weight="bold", va="center")
ax.text(10, 279, "TASLAK · ölçüsüz · denetim bekliyor · Zeynep Çelik (endustriyel-tasarim) · 2026-11-30 · "
        "izinli yük değerleri GEÇİCİ (v1.2, hesap/denetim bekliyor)", fontsize=9.5, color="#444", va="center")
ax.text(330, 287, "TASLAK", fontsize=30, weight="bold", color=KIRMIZI, va="center", alpha=0.85)

# --- 1. Yükseklik–yük etiketi
kutu(8, 120, 196, 152, "1  Yükseklik – yük etiketi (her dikmede, 150 × 110 mm öneri)")
cols = [14, 44, 74, 112, 150, 178]
hdr = ["Kademe", "H (mm)", "Maks. üst\npalet (kg)", "Üst yük maks.\ntenteli (mm)", "mega\n(mm)", "RAL"]
for c, t in zip(cols, hdr):
    ax.text(c, 255, t, fontsize=9, weight="bold", va="center")
for i, (no, H, ral, hx, tc) in enumerate(KADEME):
    y = 240 - i * 16.5
    ax.add_patch(Rectangle((12, y - 7), 26, 14, fc=hx, ec="#222", lw=1))
    ax.text(25, y, str(no), fontsize=15, weight="bold", ha="center", va="center", color=tc)
    ax.text(44, y, f"{H}", fontsize=13, va="center")
    ax.text(74, y, f"{YUK}*", fontsize=13, va="center", weight="bold")
    for c, k in ((112, "tenteli"), (150, "mega")):
        ax.text(c, y, f"{H_IC[k] - 144 - H - 144 - S}", fontsize=13, va="center")
    ax.text(178, y, ral, fontsize=10, va="center", color="#555")
ax.text(12, 126, "* GEÇİCİ: m(H) = min(750; ⌊m*/25⌋·25), v1.3 yükleriyle yeniden hesaplanacak.  "
        "Üst yük = H_iç − 144 − H − 144 − 50 (şartname §7).\nRenk tek başına yetmez: numara her delikte "
        "kabartma/lazer. Kural: 4 dikme + 4 kol AYNI renk.", fontsize=7.6, color="#333", va="bottom")

# --- 2. Yükleme kuralı
kutu(212, 120, 200, 152, "2  Dorse yükleme kuralı (form kilidi)")
# üstten görünüş dorse
ax.add_patch(Rectangle((220, 150), 110, 90, fc="#EEE", ec="#333", lw=1.5))
ax.text(275, 244, "dorse — üstten görünüş", fontsize=8, ha="center")
for r in range(3):          # 3 sıra × 3 palet
    for c in range(3):
        x = 226 + r * 34; y = 156 + c * 27
        cift = (r == 0 and c == 1)
        yuksek = (r == 0 and c in (0, 2)) or (r == 1 and c == 1)
        fc = "#9FC5E8" if cift else ("#C9C9C9" if yuksek else "#F4F4F4")
        ax.add_patch(Rectangle((x, y), 32, 25, fc=fc, ec="#333", lw=1))
        lab = "2 KAT" if cift else ("yüksek" if yuksek else "alçak")
        ax.text(x + 16, y + 12.5, lab, fontsize=7, ha="center", va="center", weight="bold" if cift else None)
for k in range(6):          # destek direkleri
    ax.add_patch(Circle((327 - (k % 2) * 0, 160 + k * 15), 2.2, fc=SIYAH))
ax.text(222, 146, "ön duvar ◀", fontsize=7.5)
ax.text(300, 146, "▶ kapı (direkler ●)", fontsize=7.5)
kurallar = ["Çift katlı istifi YÜKSEK paletin yanına koy",
            "Dorsede ≥ 6 taban–tavan destek direği",
            "Aynı üründe palet yüksekliklerini eşleştir",
            "Yan yana BOŞLUKSUZ (form kilidi)",
            "Komşusuz üst kat YASAK",
            "İki palet + aparat birlikte streç film*"]
for i, t in enumerate(kurallar):
    y = 238 - i * 15
    ok = i < 4 or i == 5
    ax.add_patch(Circle((339, y), 4.2, fc=YESIL if ok else KIRMIZI, ec="none"))
    ax.text(339, y, "✓" if ok else "✕", color="w", fontsize=10, ha="center", va="center", weight="bold")
    ax.text(346, y, t, fontsize=8.4, va="center")
ax.text(216, 126, "* R akışında (rampada sar, bütün taşı); D akışında streç yok — Sami kararı (K-13.6).",
        fontsize=7.6, color="#333")

# --- 3. Kurulum piktogram dizisi
kutu(8, 8, 300, 106, "3  Kurulum dizisi (kılavuzsuz; ünite başına, sonra set)")
adim = [("1", "A ▶ SAĞ köşe", "dışarıdan bak"), ("2", "Önce PENÇE", "kam aşağı → yeşil"),
        ("3", "B'yi AÇ", "klik → yeşil"), ("4", "RENK seç", "pim bırak → oturur"),
        ("5", "KOLLAR", "aynı renk delik"), ("6", "KONTROL", "4 renk aynı + yeşil"),
        ("7", "FORKLIFT", "5 cm üstte DUR"), ("8", "SAR", "streç film")]
for i, (n, t1, t2) in enumerate(adim):
    x = 13 + i * 36.6; y = 22
    ax.add_patch(FancyBboxPatch((x, y), 33, 70, boxstyle="round,pad=0,rounding_size=2", fc="white", ec="#333"))
    ax.add_patch(Circle((x + 6, y + 64), 4.5, fc=SIYAH)); ax.text(x + 6, y + 64, n, color="w", fontsize=10,
                                                               ha="center", va="center", weight="bold")
    cx, cy = x + 16.5, y + 36
    if n == "1":   # palet ucu + sağda L
        ax.add_patch(Rectangle((cx - 13, cy - 12), 26, 5, fc="#C8A26B", ec="#333"))
        ax.add_patch(Rectangle((cx + 8, cy - 7), 4, 24, fc="#888", ec="#333"))
        ax.add_patch(Rectangle((cx - 12, cy - 7), 4, 24, fc="#BBB", ec="#333"))
        ax.text(cx + 10, cy + 20, "A", fontsize=10, ha="center", weight="bold"); ax.text(cx - 10, cy + 20, "B", fontsize=10, ha="center")
    elif n == "2":
        ax.add_patch(Rectangle((cx - 13, cy - 4), 26, 6, fc="#C8A26B", ec="#333"))
        ax.add_patch(Polygon([[cx - 4, cy + 2], [cx + 2, cy + 2], [cx + 2, cy - 12], [cx + 8, cy - 12], [cx + 8, cy - 15], [cx - 4, cy - 15]], fc="#666", ec="#222"))
        ax.add_patch(FancyArrow(cx + 10, cy + 14, 0, -10, width=1.5, head_width=5, head_length=4, fc=YESIL, ec="none"))
    elif n == "3":
        ax.add_patch(Rectangle((cx - 13, cy - 14), 4, 30, fc="#888", ec="#333"))
        ax.add_patch(Rectangle((cx + 6, cy - 14), 4, 30, fc="#BBB", ec="#333"))
        ax.plot([cx - 9, cx + 6], [cy - 12, cy + 14], color="#333", lw=2); ax.plot([cx - 9, cx + 6], [cy + 14, cy - 12], color="#333", lw=2)
        ax.add_patch(FancyArrow(cx + 4, cy + 20, 9, 0, width=1.5, head_width=5, head_length=3, fc=YESIL, ec="none"))
    elif n == "4":
        for k, (_, _, _, hx, _) in enumerate(KADEME):
            ax.add_patch(Rectangle((cx - 3, cy - 16 + k * 4.6), 6, 4.2, fc=hx, ec="#333", lw=0.5))
        ax.add_patch(Circle((cx + 9, cy + 4), 3.5, fc="none", ec="#222", lw=2)); ax.plot([cx + 3, cx + 6], [cy + 4, cy + 4], color="#222", lw=2.5)
    elif n == "5":
        ax.add_patch(Rectangle((cx - 13, cy - 14), 4, 28, fc="#888", ec="#333"))
        ax.add_patch(Rectangle((cx + 9, cy - 14), 4, 28, fc="#888", ec="#333"))
        ax.add_patch(Rectangle((cx - 9, cy + 10), 18, 3, fc="#666", ec="#333"))
        ax.plot([cx - 9, cx, cx + 9], [cy - 10, cy + 10, cy - 10], color="#666", lw=2.2)
    elif n == "6":
        for k in range(4):
            ax.add_patch(Rectangle((cx - 12 + k * 6.5, cy - 4), 5, 10, fc=KADEME[2][3], ec="#333"))
        ax.add_patch(Circle((cx, cy - 14), 5, fc=YESIL)); ax.text(cx, cy - 14, "✓", color="w", ha="center", va="center", fontsize=10, weight="bold")
    elif n == "7":
        ax.add_patch(Rectangle((cx - 13, cy + 4), 26, 6, fc="#C8A26B", ec="#333"))
        ax.add_patch(Rectangle((cx - 13, cy - 10), 4, 9, fc=SARI, ec="#333", hatch="///"))
        ax.add_patch(Rectangle((cx + 9, cy - 10), 4, 9, fc=SARI, ec="#333", hatch="///"))
        ax.annotate("", xy=(cx + 15, cy - 1), xytext=(cx + 15, cy + 4), arrowprops=dict(arrowstyle="<->", lw=1))
        ax.text(cx, cy + 15, "1 m: kimse yok", fontsize=6.5, ha="center", color=KIRMIZI, weight="bold")
    elif n == "8":
        ax.add_patch(Rectangle((cx - 10, cy - 16), 20, 13, fc="#DDD", ec="#333"))
        ax.add_patch(Rectangle((cx - 10, cy + 1), 20, 13, fc="#DDD", ec="#333"))
        for k in range(5):
            ax.plot([cx - 12, cx + 12], [cy - 15 + k * 7, cy - 11 + k * 7], color="#4A90C2", lw=1.3)
    ax.text(x + 16.5, y + 10, t1, fontsize=8.2, ha="center", weight="bold")
    ax.text(x + 16.5, y + 4, t2, fontsize=6.8, ha="center", color="#333")
ax.text(13, 12, "Sökümde ters sıra; pençe EN SON açılır. Tutma yalnız köşe başlığının üstünden — iç boruyu tutma (sıkışma S2).",
        fontsize=8, color="#333")

# --- 4. Forklift hedefi + uyarılar
kutu(314, 8, 98, 106, "4  Forklift hedefi + uyarılar")
bx, by = 322, 66
ax.add_patch(Polygon([[bx, by], [bx + 30, by], [bx + 30, by + 22], [bx + 34, by + 26], [bx + 28, by + 26], [bx + 26, by + 22], [bx + 4, by + 22], [bx + 4, by + 30], [bx, by + 30]], fc="#BBB", ec="#222"))
for k in range(6):
    ax.add_patch(Polygon([[bx + k * 5, by + 22], [bx + k * 5 + 3, by + 22], [bx + k * 5 + 3 - 2, by + 17], [bx + k * 5 - 2, by + 17]], fc=SIYAH, ec="none"))
ax.add_patch(Rectangle((bx, by + 17), 30, 5, fc="none", ec=SARI, lw=1.5))
ax.add_patch(Polygon([[bx + 48, by + 6], [bx + 56, by + 22], [bx + 64, by + 6]], fc=SARI, ec=SIYAH, lw=1.5))
ax.text(bx + 56, by + 1, "merkez oku\ny = 400 / x = 600", fontsize=6.8, ha="center", va="top")
ax.text(bx, by - 4, "köşe başlığı: sarı-siyah bant,\n45° pah, yakalama ±15 mm", fontsize=6.8, va="top")
uy = ["5 cm üstte DUR → HİZALA → İNDİR", "Çatalı tam indir, sonra çek", "İstif tek başına devrilmeye",
      "  karşı güvenli DEĞİL", "Komşusuz istif taşınmaz/bırakılmaz"]
for i, t in enumerate(uy):
    ax.text(318, 46 - i * 7.2, ("▲ " if not t.startswith("  ") else "   ") + t.strip(), fontsize=7.8,
            color=KIRMIZI if i in (2, 3) else "#111", weight="bold" if i in (2, 3) else None)

fig.savefig(OUT, dpi=220, facecolor="white")
print(OUT)

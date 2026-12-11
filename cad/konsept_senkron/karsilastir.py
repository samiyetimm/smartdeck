"""Senkron konsept karşılaştırma sayfası (tek PNG, sabah raporu için). Önce calistir.py --render koşmuş olmalı.
python3 cad/konsept_senkron/karsilastir.py → cad/cikti/konsept-senkron-karsilastirma.png  (E. Kaya 2026-12-11, KONSEPT/TASLAK)"""
import os, json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

CIKTI = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "cikti")
SUTUN = [("SK-a", "A", "SK-a üst traversli\nİÇ (köşe içi; dosya A)"), ("SK-a", "B", "SK-a üst traversli\nDIŞ (uçta dışarıda; dosya B)"),
         ("SK-b", "A", "SK-b makas / pantograf\n(A)"), ("SK-c", "A", "SK-c kremayer–pinyon mili\n(A)")]
# Deniz Arslan 12-11 analiz/sonuclar/konsept_senkron.md (kaba, kafes kabulü) — yapısal hüküm
YAPI = {("SK-a", "A"): "R2 CAD 0,56 RED → R3 düzeltildi (▭100, kaçıklık 12,5/20); Deniz beklenen 1,06 — koşu bekliyor",
        ("SK-a", "B"): "R2 CAD 0,43 RED → R3: ▭100 + kol 20 mm; X □35 kaçık 62 → □55 gerekli (AÇIK)",
        ("SK-b", "A"): "ELENDİ (Kerem): lama S_b < 1, kızak 24,5 kN", ("SK-c", "A"): "SK-a'nın senkron alt seçeneği (mil yalnız senkron)"}


def _kirp(img, pay=10):
    g = img[..., :3].mean(-1) if img.ndim == 3 else img
    m = g < 0.97
    m[:int(0.07 * len(m))] = False; m[int(0.965 * len(m)):] = False    # başlık / alt yazı çıkar
    ys, xs = np.where(m)
    return img[max(ys.min() - pay, 0):ys.max() + pay, max(xs.min() - pay, 0):xs.max() + pay]


def main():
    fig = plt.figure(figsize=(16.5, 11.7), dpi=150)
    fig.text(0.01, 0.985, "SmartDeck senkron teleskop konseptleri — karşılaştırma (KONSEPT/TASLAK, çizim değildir)",
             fontsize=15, weight="bold", va="top")
    fig.text(0.01, 0.958, "Sami 2026-12-10 kararları: tüm elemanlar teleskop ve birlikte hareket · ünite ≤ 25 kg · açarken 'tık', kapatırken bas-tut · "
             "kademe 20 mm (K-79: 2 sıra pencere × adım 40; 38 kademe H1010…H1750). Dikme Al 6082-T6 □65×3/□58×3 (Deniz/Kerem 12-11). Modeller build123d, kütleler CAD'den.",
             fontsize=9, va="top", color="#333")
    n = len(SUTUN)
    satir = []
    for i, (ad, yer, bas) in enumerate(SUTUN):
        d = os.path.join(CIKTI, ad, yer)
        oz = json.load(open(os.path.join(d, "ozet.json")))
        for j, (dosya, h0, hh) in enumerate(((f"{ad}_{yer}_H1750_izo.png", 0.43, 0.49), (f"{ad}_{yer}_katli_izo.png", 0.215, 0.19))):
            ax = fig.add_axes([0.005 + i / n, h0, 1 / n - 0.01, hh]); ax.axis("off")
            ax.imshow(_kirp(plt.imread(os.path.join(d, dosya))))
            if j == 0:
                ax.set_title(bas, fontsize=11, weight="bold")
            else:
                ax.set_title("katlı (H1010, kollar katlı)", fontsize=8.5)
        p = oz["poz"]["H1750"]
        satir.append([f"{oz['kutle_kg']:.1f} (Al {oz['kutle_Al_kg']:.1f})", f"{oz['katli']['en_uzun_mm']:.0f}", f"{oz['katli']['hacim_L']:.0f}",
                      f"{oz['zarf']['uc_mm']:.1f} / {oz['zarf']['yan_mm']:.1f}", str(oz["zarf"]["dorse_palet"]),
                      f"{p['yuk_zarfi']['ihlal_L']:.2f} L ({p['yuk_zarfi']['uc_derinlik_mm']:.0f} mm)",
                      f"{oz['parca_sayisi']} / {oz['parca_cesidi']}", oz["bilgi"]["kilit_sayisi"].replace(", ", "\n"),
                      f"{len(p['cakisma'])} / {len(oz['poz']['H1010']['cakisma'])} / {len(oz['katli']['cakisma'])}",
                      YAPI[(ad, yer)]])
    basliklar = ["ünite kg (CAD)", "katlı en uzun mm", "katlı kutu L", "zarf uç / yan mm", "çift katlı dorse palet", "yük zarfı ihlali\n(köşe derinlik)",
                 "parça / çeşit", "kilit", "çakışma\nH1750/H1010/katlı", "yapısal (Deniz)"]
    ax = fig.add_axes([0.11, 0.0, 0.885, 0.20]); ax.axis("off")
    hucre = [[satir[i][k] for i in range(n)] for k in range(len(basliklar))]
    t = ax.table(cellText=hucre, rowLabels=basliklar, colLabels=[s[2].replace("\n", " ") for s in SUTUN], loc="center", cellLoc="center")
    t.auto_set_font_size(False); t.set_fontsize(7.2); t.scale(1, 0.92)
    for (r, c), cel in t.get_celld().items():
        if r == 0 or c == -1:
            cel.set_facecolor("#e8ecf2"); cel.set_text_props(weight="bold")
        if "\n" in cel.get_text().get_text():
            cel.set_height(cel.get_height() * 1.6)
    yol = os.path.join(CIKTI, "konsept-senkron-karsilastirma.png")
    fig.savefig(yol, facecolor="white"); plt.close(fig)
    print(yol)


if __name__ == "__main__":
    main()

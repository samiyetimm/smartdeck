"""Kurulum animasyonundan seçili anların gölgeli katı render'ı (Emre Kaya, 2026-12-08). Kinematik: cad/kurulum_kin.py,
akış: cad/kurulum_anim.py senaryo(). Çıktı: cad/cikti/web3d/kurulum_anlar.png (2 × 3 pano) — TASLAK (STEP YOK, numpy katı ağ).
Çalıştır: python3 cad/render_kurulum.py"""
import os, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

CAD = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CAD); sys.path.insert(0, os.path.join(CAD, "parcalar"))
import ag as AG
import render as RN
import kurulum_anim as KA

OUT = os.path.join(CAD, "cikti", "web3d")
ANLAR = [("#3 Ünite oturur", 1.0, "1 · #3 katlı ünite köşeye oturdu", (22, -135)),
         ("#5 B dikmesi y'de açılır", 0.5, "2 · #5 B açılıyor, X makas", (22, -135)),
         ("#6 A: iç boru başlık üstünden kaldırılır", 0.5, "3 · #6 A iç borusu kalkıyor", (20, -135)),
         ("#14 Kol yataya çevrilir", 0.5, "4 · #14 yatay kol parktan yataya", (18, -60)),
         ("#14 bacak A (ü1): teleskop uzatılır", 0.6, "5 · #14 bacak dili düğüme giriyor", (18, -60)),
         ("R17 1. aşama", 1.0, "6 · R17 üst palet 50 mm üstte durdu", (16, -58))]


def main():
    Sc = KA.Sahne(); C = KA.senaryo(Sc)
    lo, hi, _ = KA.yuk_zarfi(Sc, C)
    Sc.yuk_kutulari(lo, hi)
    parca = {}
    for n, (V, T) in Sc.obj.items():
        parca[n] = (V, T, None)
    renk = {}
    for u in (1, 2):
        for n, a in Sc.U.parca.items():
            renk[Sc.u_ad[u][n]] = np.asarray(a.renk)
    for n, m in Sc.ek.items():
        parca[n] = (np.asarray(m.vertices), np.asarray(m.faces), None)
        renk[n] = np.asarray(m.visual.material.baseColorFactor[:3]) / 255.0
    pal = (0.80, 0.66, 0.46)
    dosyalar = []
    for k, (ad, f, baslik, (el, az)) in enumerate(ANLAR):
        sg = next(s for s in C.seg if s["adim"].startswith(ad))
        S = KA.ara(sg["bas"], sg["son"], f)
        Dd = Sc.D(S)
        aglar = []
        for n, (V, T, _) in parca.items():
            if n in sg["gizli"] or n.startswith("forklift") and "R17" not in ad:
                continue
            D = Dd.get(n, np.eye(4))
            a = AG.Ag(V @ D[:3, :3].T + D[:3, 3], T, n, tuple(renk.get(n, pal)))
            aglar.append(a)
        yol = os.path.join(OUT, f"_an{k}.png")
        sinir = ((-700, -900, -150), (1900, 1300, 2900)) if "R17" in ad else ((-600, -700, -150), (1800, 1200, 2000))
        RN.sahne(aglar, yol, elev=el, azim=az, sinir=sinir, baslik=baslik, dpi=110, boyut=(8, 6.5), kenar=True)
        dosyalar.append(yol)
    fig, ax = plt.subplots(2, 3, figsize=(18, 10.5))
    for a, y in zip(ax.ravel(), dosyalar):
        a.imshow(plt.imread(y)); a.axis("off")
    fig.suptitle("SmartDeck kurulum kinematiği — seçili anlar (2 ünite, katlı → H1750, R17) · TASLAK · STEP YOK (numpy katı ağ) · "
                 "E. Kaya 2026-12-08 · personel/forklift stilize, kol ve bacak yolu TAHMİN", fontsize=11)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "kurulum_anlar.png"), dpi=110)
    for y in dosyalar:
        os.remove(y)
    print("yazıldı", os.path.join(OUT, "kurulum_anlar.png"))


if __name__ == "__main__":
    main()

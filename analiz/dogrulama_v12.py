"""v1.2 yöntem yardımcılarının (analiz/v12.py) el hesabıyla doğrulanması.
Kullanım: python3 analiz/dogrulama_v12.py  -> analiz/sonuclar/dogrulama_v12.csv
"""
import os, sys
import numpy as np
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(KOK, "cad")); sys.path.insert(0, os.path.join(KOK, "analiz"))
import parametreler as P
import v12 as V

sat = []


def kaydet(ad, hesap, el, tol=0.5):
    hata = abs(hesap - el) / max(abs(el), 1e-12) * 100
    sat.append((ad, hesap, el, hata, hata <= tol))
    print(f"{ad:52s} hesap={hesap:12.5g} el={el:12.5g} hata=%{hata:.3f} {'OK' if hata <= tol else 'HATA'}")


# 1) Tek kırık ortada: e = θL/4
L = 1000.0
kaydet("Kırık çizgi, tek eklem ortada, e/(θL)", V.kirik_sapma(L, [500.0], [0.01]) / (0.01 * L), 0.25)
# 2) Eşit aralıklı 3 eklem (L/4, L/2, 3L/4): e = θ·(L/4·... ) = θL/2
kaydet("Kırık çizgi, 3 eklem L/4 aralıklı, e/(θL)", V.kirik_sapma(L, [250, 500, 750], [0.01] * 3) / (0.01 * L), 0.5)
# 3) Uniform mafsallı kolon Ncr = π²EI/L²
EI = 210000.0 * 50000.0
kaydet("Kademeli Ncr, uniform kesit = Euler", V._ncr_kademeli(2000.0, [(0, 2000.0, EI)]), np.pi ** 2 * EI / 2000.0 ** 2)
# 4) α kapalı form: σ(α) = fy denklemini sağlamalı
N, M, e, A, W, Ncr = 5000.0, 2.0e4, 10.0, 200.0, 1500.0, 30000.0
al = V.alfa_kapali(N, M, e, A, W, Ncr, fy=350.0)
sig = al * N / A + (al * M + al * N * e) / (1 - al * N / Ncr) / W
kaydet("α kapalı form: σ(α) = fy", sig, 350.0, tol=1e-6)
# 5) χ eğri c (α_imp = 0,49), λ̄ = 1,0: Φ = 1,196, χ = 0,5399
kaydet("χ eğri c, λ̄ = 1,0 (EN 1993-1-1 Tablo 6.1/Şekil 6.4: 0,5399)", V.chi(1.0, 1.0), 0.5399, tol=0.1)
# 6) Sway φ, H = 1750: 1/231 (şartname §13.1.1)
kaydet("Sway φ, H=1750 (1/φ)", 1 / V.sway_phi(1750.0), 231.0, tol=0.2)
# 7) δ_max(t=1,5) = 2,8 mm (§13.8)
kaydet("δ_max(t=1,5)", P.delta_max(1.5), 2.8, tol=1e-6)
# 8) Sınıf sınırı S350: 42ε = 34,4
kaydet("42ε, fy=350", P.sinif_siniri(350.0), 34.4, tol=0.2)

ok = all(s[4] for s in sat)
os.makedirs(os.path.join(KOK, "analiz", "sonuclar"), exist_ok=True)
with open(os.path.join(KOK, "analiz", "sonuclar", "dogrulama_v12.csv"), "w") as f:
    f.write("test;hesap;el;hata_yuzde;gecti\n")
    for s in sat:
        f.write(f"{s[0]};{s[1]:.6g};{s[2]:.6g};{s[3]:.4f};{s[4]}\n")
print(f"{sum(s[4] for s in sat)}/{len(sat)} GEÇTİ" if ok else "DOĞRULAMA BAŞARISIZ")
sys.exit(0 if ok else 1)

"""SD-AY-02 Pençe (TASLAK, 2026-12-03) — alt palete ayak kalkmasına karşı kanca. S355MC sac t10 (EN 10149-2), büküm.
Şart (Kerem KARAR a1.8, P-3 rev): çekme ≥ 19,2 kN (2 × 9,58 kN, LC-K4 boş ünite, X kaçıklığı dahil).
Boyut girdisi Deniz Arslan (ofis 2026-12-03, el hesabı TAHMİN): tırnak t10 × b100, konsol kolu ≈ 20 mm, W_el → SF ≈ 2,1+;
kavrama: köşe takozunun yanındaki çatal açıklığında enine tahta + üst tahta paketinin ALT yüzü (I-07, 22 + 22 = 44),
ezilme alanı ≥ 5100 mm² (C24 f_c90 TAHMİN) → 100 × 65 = 6500 mm². Blok yan yüzü taşıyıcı değil.
Geometri (montaj koordinatı, A köşesi; B'de y aynası, y_l): palet x = 0 dış yüzü, açıklık y 100–350 (takozlar 0–100 / 350–450).
  bacak  x −8…0 (t8),  y 102–202, z −54…+60 (palet dış yüzünde düşey; üstte Ø10,5 mafsal deliği z 30 — bağlantı braketi
         SD-AY-03 MODELLENMEDİ, TAHMİN: taban plakası/L kılıftan pimli kol)
  tırnak x 0…65,   y 102–202, z −54…−44 (enine tahta alt yüzü z −44'e dayanır; açıklığa yatay girer)
Büküm modelde keskin köşe (iç R TAHMİN 15 = 1,5t, resimde gösterilecek). Takozla y'de 2 mm boşluk.
P-2 (Kerem KARAR 2026-12-03, geçici seçenek 2): bacak t8 (x −8…0, çıkıntı 8), tırnak t10 kaynaklı palet içinde; Deniz kontrolü bekliyor."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _ortak import P, AG, olc

NO = "SD-AY-02"
RENK = (0.45, 0.50, 0.58)
T, B = 10.0, 100.0
T_BACAK = 8.0                         # Kerem KARAR P-2 (2026-12-03): dış yüz ≤ 8 istisnasız → bacak t8, tırnak t10 kaynaklı (palet içinde)
Y0 = P.EP_TAKOZ_Y + 2.0               # 102
Z_ALT = -(P.EP_UST_T + P.EP_ENINE_T) - T   # −54
Z_UST = 60.0
KAVRAMA = 65.0
Z_DELIK = 30.0
D_DELIK = 10.5


def gruplar():
    R = np.array([[0, 0, 1.0], [1, 0, 0], [0, 1, 0]])   # plaka (lx, ly, lz) -> (x = lz, y = lx, z = ly)
    h = Z_UST - Z_ALT
    bacak = AG.plaka(B, h, T_BACAK, [(B / 2, Z_DELIK - Z_ALT, D_DELIK, 8.0)], 8.0, 8.0, "SD-AY-02 bacak", RENK)
    bacak = bacak.dondur(R).tasi((-T_BACAK, Y0, Z_ALT))
    tirnak = AG.kutu(0.0, KAVRAMA, Y0, Y0 + B, Z_ALT, Z_ALT + T, 10.0, "SD-AY-02 tırnak", RENK)
    return {"SD-AY-02 bacak": bacak, "SD-AY-02 tırnak": tirnak}


def ag():
    return AG.birlestir(list(gruplar().values()), NO)


def yB(a, yb=P.PALET_W):
    """B köşesi için y aynası."""
    b = a.kopya(); b.V = b.V.copy(); b.V[:, 1] = yb - b.V[:, 1]; b.T = b.T[:, ::-1].copy()
    return b


if __name__ == "__main__":
    g = gruplar()
    for k, v in g.items():
        assert AG.kontrol(v)["manifold"] and AG.hacim(v) > 0, k
        print(k, round(AG.hacim(v) * P.RHO, 4), "kg")
    print(olc(ag(), NO))

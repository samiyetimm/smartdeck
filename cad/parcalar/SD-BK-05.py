"""SD-BK-05 Kaçık kutu çatal (yalnız B dikmesi alt ucu, X kol-2). Kerem KARAR 2026-12-02: krank yok, pim konsolu RED
(9,75 kN × ≈ 30 mm = 290 N·m Ø10 pimi taşımaz) → kol-2 düzlemi (x 62–112) için manşona kaynaklı kutu çatal.
Malzeme S355MC sac t 4 (TAHMİN). Kaçıklık momenti (≈ 0,4 kN·m burulma + 0,32 kN·m eğilme) dikmeye gider — Deniz doğrulaması bekliyor.
Parçalar (A-benzeri yerel koordinat, B'de y = 800 − y aynası; manşon dış yüzleri x = 73, y = 73):
  SD-BK-05-1 iç plaka   x 57–61,  y 73–110, z 20–80, Ø10,5 delik (y 92, z 50)
  SD-BK-05-2 dış plaka  x 113–117, y 17–110, z 20–80, Ø10,5 delik (y 92, z 50) — kutunun yan duvarı
  SD-BK-05-3 sırt       x 61–113,  y 73–77,  z 20–80 (manşon +y yüzüne kaynaklı)
  REV C (2026-12-04, Kerem KARAR): sırt KALDIRILDI — X kol-2 alt ucu (a1.9-3 kaçıklık) y 75'e iner; açık kesit R-20 (Deniz).
  SD-BK-05-4 kanat      x 73–77,   y 17–73,  z 20–80 (manşon +x yüzüne kaynaklı, köşeyi sarar)
  SD-BK-05-5 kapak ×2   x 77–113,  y 17–73,  z 16–20 ve 80–84 (kutuyu kapatır)
  SD-BK-05-6 uç plakası x 77–113,  y 17–21,  z 20–80 (Kerem inceleme İ-3: kutunun y = 17 ucu kapalı)
Pim ekseni x (Ø10), kol-2 iç açıklık 52. x_max = 117 (R-8: alt yük kısa uçta ≥ 120 mm geri)."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _ortak import P, AG, KAYNAKLI, olc

NO = "SD-BK-05"
RENK = (0.60, 0.64, 0.70)
Z0, Z1 = P.Z_KULAK_X - 30.0, P.Z_KULAK_X + 30.0
Y_PIM = P.DK1_B + P.BK2_E + P.X_ALT_KAYMA      # 92 (rev D: 100)
CK = P.BK3_KULAK_C + P.X_ALT_KAYMA


def _plaka_x(x0, y0, y1, ad, delik=True):
    """x-normal plaka (kalınlık 4), y0…y1, z Z0…Z1, delik (Y_PIM, z 50)."""
    a = AG.plaka(y1 - y0, Z1 - Z0, P.BK2_T, [(Y_PIM - y0, 30.0, P.BK2_D, 8.0)] if delik else [], 6.0, 6.0, ad, RENK)
    R = np.array([[0, 0, 1.0], [1, 0, 0], [0, 1, 0]])
    return a.dondur(R).tasi((x0, y0, Z0))


def gruplar():
    (a0, a1), (b0, b1) = P.BK5_X
    yk = P.BK5_KANAT_Y0; ym = P.BK3_A; kt = P.BK5_KAPAK_T
    p = {"SD-BK-05-1 iç plaka": _plaka_x(a0, ym, ym + CK, "SD-BK-05-1"),
         "SD-BK-05-2 dış plaka": _plaka_x(b0, yk, ym + CK, "SD-BK-05-2"),
         "SD-BK-05-4 kanat": AG.kutu(ym, ym + P.BK2_T, yk, ym, Z0, Z1, 8.0, "SD-BK-05-4", RENK),
         "SD-BK-05-5 kapak alt": AG.kutu(ym + P.BK2_T, b0, yk, ym, Z0 - kt, Z0, 8.0, "SD-BK-05-5", RENK),
         "SD-BK-05-5 kapak üst": AG.kutu(ym + P.BK2_T, b0, yk, ym, Z1, Z1 + kt, 8.0, "SD-BK-05-5", RENK),
         "SD-BK-05-6 uç plakası": AG.kutu(ym + P.BK2_T, b0, yk, yk + P.BK2_T, Z0, Z1, 8.0, "SD-BK-05-6", RENK)}
    if P.BK5_REV == "B":   # rev B: sırt vardı; X kol-2 alt ucuyla 2 mm çakışma → rev C'de kaldırıldı (Kerem KARAR 2026-12-04)
        p["SD-BK-05-3 sırt"] = AG.kutu(a1, b0, ym, ym + P.BK2_T, Z0, Z1, 8.0, "SD-BK-05-3", RENK)
    return p


def ag():
    return AG.birlestir(list(gruplar().values()), NO)


if __name__ == "__main__":
    g = gruplar()
    for k, v in g.items():
        assert AG.kontrol(v)["manifold"] and AG.hacim(v) > 0, k
    olc(ag(), NO)
    for k, v in g.items():
        print(k, round(AG.hacim(v) * P.RHO, 4), "kg")

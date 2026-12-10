"""SK-c — senkron mil (kremayer–pinyon) ile bağlı iki teleskop □ dikme (KONSEPT/TASLAK, E. Kaya 2026-12-11).
Travers yok: her iç dikme başlığından bantta sarkan çelik kremayer (6×12, m1), bilezik üstündeki pinyon Ø11 (z 11) ile
y boyunca uzanan Ø8 senkron mile bağlı. Kullanıcı BİR dikme başlığının sarı tutamağını kaldırır → kremayer pinyonu
döndürür → mil diğer pinyonu döndürür → diğer iç dikme aynı miktarda kalkar; X kayışları kendiliğinden uzar.
Yük dikme kancalarında ('tık' her 50 mm); mil yalnız senkron (yük taşımaz). İndirme: tutamaktaki tetik bas-tut → bowden
2 kanca + 2 kayış kilidi."""
import numpy as np
import _ks as K
from _ks import Oge, kutu, silindir, ayna_y

AD = "SK-c"
BASLIK = "SK-c senkron mil (kremayer–pinyon)"
KREM = (6.0, 8.0, 900.0)    # kalınlık x, genişlik y, boy
Z_PINYON = 905.0


def unite(H, yer="A", katli=False, kanca_acik=False):
    o, d = K.dikmeler(H, yer, kanca_acik)
    if yer == "A":   # bant 16 mm: X kayışları 5 mm katmanlar (U 40×5×1,5 + lama 34×2), mil Ø5 kendi katmanında
        x, xd = K.x_kayislari(H, yer, y_alt=100.0, y_ust=700.0, XU=(40.0, 5.0, 1.5), XL=(34.0, 2.0), kat=[(-16.0, -11.0), (-10.8, -5.8)])
    else:
        x, xd = K.x_kayislari(H, yer, y_alt=100.0, y_ust=700.0)
    k, kd = K.kollar(H, yer, katli)
    px = d["px"]
    if yer == "A":
        xs = -2.9                         # mil ekseni x (Ø5: −5,4…−0,4)
    else:
        xs = px + 20.0
    xr1 = xs - 5.5; xr0 = xr1 - KREM[0]   # kremayer pinyonun −x tarafında
    out = []
    zp = Z_PINYON if yer == "A" else Z_PINYON + 16
    for ay in (False, True):
        f = ayna_y if ay else (lambda s: s)
        t = "y800" if ay else "y0"
        y0 = K.D_DIS + 4.0
        out.append(Oge(f"kremayer {t}", "SK-SN-01", f(kutu(xr0, xr1, y0, y0 + KREM[1], H - 8 - KREM[2], H - 8)), K.GALV_KOYU, "senkron"))
        out.append(Oge(f"kremayer askısı {t}", "SK-SN-02", f(kutu(xr0, 0.0, y0 - 12, y0 + KREM[1], H - 8, H) if yer == "A"
                                                          else kutu(xr0, px + K.D_DIS, 0.0, y0 + KREM[1], H - 16, H - 8)), K.GALV, "senkron"))
        out.append(Oge(f"pinyon {t}", "SK-SN-03", f(silindir((xs, y0 + KREM[1] / 2, zp), (0, 1, 0), 5.5, KREM[1])), K.PIM, "senkron"))
        out.append(Oge(f"mil yatağı {t}", "SK-SN-04", f(kutu(xs - 6, min(xs + 6, 0.0 if yer == 'A' else xs + 6), y0 + KREM[1] + 1, y0 + KREM[1] + 9, zp - 8, zp + 8)), K.GALV, "senkron"))
        out.append(Oge(f"kaldırma tutamağı {t}", "SK-SN-05", f(kutu(xr0 - 6.0 if yer == 'B' else -16.0, xr0 if yer == 'B' else -10.0, 20.0, 60.0, H - 60, H - 8)), K.SARI, "senkron"))
    y0 = K.D_DIS + 4.0 + KREM[1]
    out.append(Oge("senkron mil", "SK-SN-06", silindir((xs, K.P.PALET_W / 2, zp), (0, 1, 0), 2.5 if yer == "A" else 4.0, K.P.PALET_W - 2 * y0 + 2), K.GALV_KOYU, "senkron"))
    out += K.x_kulaklari(H, yer, "iç dikme başlığı", y_alt=100.0, y_ust=700.0, xk=(-2.7, 0.0) if yer == "A" else None)
    bilgi = {"mekanizma": "kremayer–pinyon senkron mili", "kilit_sayisi": "2 kanca + 2 X kayış kilidi, tek tetik + bowden",
             "kademe_mm": K.KADEME, "pinyon_tur_mm": round(np.pi * 11, 1), **d, **xd, **kd}
    return o + x + k + out, bilgi


YAKIN = {"merkez": "kanca y0"}

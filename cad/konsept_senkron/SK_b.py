"""SK-b — 3 katlı makas (pantograf) senkron + teleskop □ dikmeler (KONSEPT/TASLAK, E. Kaya 2026-12-11).
Makas uç düzleminde (bantta, iki lama katmanı); alt uçları sabit mafsal (y 80) + alt rayda kızak, üst uçları üst rayda
(iç dikmelere bağlı). Kullanıcı bir dikme başlığını kaldırır → makas tüm katları eşit açar → diğer dikme aynı yüksekliğe
gelir (makas = senkron + X bağlantısı). Kızakta yaylı pawl, ray üstünde kremayer adım 8 mm → H adımı ≈ 48 (H1000) … 18
(H1750); dikme kancaları her 50 mm'de 'tık' (yük kancada, pawl yalnız makası tutar). İndirme: rayın ucundaki pedal (pawl)
+ bowden (2 kanca) — bas-tut."""
import numpy as np
import _ks as K
from _ks import Oge, kutu, cubuk, lama_kesit, silindir, ayna_y

AD = "SK-b"
BASLIK = "SK-b makas (pantograf) senkron"
LAMA = (40.0, 5.0)        # makas çubuğu lama 40×5 S350 (zayıf eksen! Deniz: 50×6 Ncr ≈ 2,8 kN → RED beklenir)
Y_F, N_KAT, KREM_ADIM = 80.0, 3, 8.0


def makas_geom(H, yer):
    z_b = 30.0 if yer == "A" else -20.0
    z_t = H - 45.0
    h = (z_t - z_b) / N_KAT
    Lb = np.hypot(620.0, (1000.0 - 45.0 - z_b) / N_KAT)
    s = np.sqrt(max(Lb ** 2 - h ** 2, 1.0))
    dHds = N_KAT * s / h
    return dict(z_b=z_b, z_t=z_t, h_kat=round(h, 1), Lb=round(Lb, 1), s=round(s, 1), H_adim=round(dHds * KREM_ADIM, 1))


def unite(H, yer="A", katli=False, kanca_acik=False):
    o, d = K.dikmeler(H, yer, kanca_acik)
    k, kd = K.kollar(H, yer, katli)
    m = makas_geom(H, yer)
    b0 = K.YER[yer]["bant"][0]
    kat = [(b0 + 0.5, b0 + 0.5 + LAMA[1]), (b0 + 6.0, b0 + 6.0 + LAMA[1])]
    zs = [m["z_b"] + i * m["h_kat"] for i in range(N_KAT + 1)]
    yA, yB = Y_F, Y_F + m["s"]
    out = []
    for i in range(N_KAT):
        for j, (pa, pb) in enumerate((((yA, zs[i]), (yB, zs[i + 1])), ((yB, zs[i]), (yA, zs[i + 1])))):
            xm = sum(kat[j]) / 2
            p0 = np.array([xm, pa[0], pa[1]]); p1 = np.array([xm, pb[0], pb[1]])
            dv = (p1 - p0) / np.linalg.norm(p1 - p0)
            c = cubuk(p0, p1, lama_kesit(LAMA[0], LAMA[1]), np.cross([1.0, 0, 0], dv), 12, 12)
            out.append(Oge(f"makas çubuğu {i+1}{'ab'[j]}", "SK-MK-01", c, K.GALV, "senkron"))
        ym, zm = (yA + yB) / 2, (zs[i] + zs[i + 1]) / 2
        out.append(Oge(f"makas orta pimi {i+1}", "SK-PM-11", silindir((b0 + 5.75, ym, zm), (1, 0, 0), 5.0, 11.0), K.PIM, "senkron"))
    for z in zs:
        for y in (yA, yB):
            out.append(Oge(f"makas uç pimi y{y:.0f} z{z:.0f}", "SK-PM-11", silindir((b0 + 5.75, y, z), (1, 0, 0), 5.0, 11.0), K.PIM, "senkron"))
    # alt ray (sabit, bantta, palete bağlı dikmelere kaynaklı) + kızak + pawl; üst ray (hareketli, iç dikmelere bağlı)
    xr0, xr1 = b0, b0 + 14.0
    alt = kutu(xr0, xr1, 65.0, K.P.PALET_W - 65.0, m["z_b"] - 50, m["z_b"] - 26)
    alt = alt - kutu(xr0 + 2, xr1 - 2, 64, K.P.PALET_W - 64, m["z_b"] - 48, m["z_b"] - 28)
    ust = kutu(xr0, xr1, 0.0, K.P.PALET_W, m["z_t"] + 24, m["z_t"] + 36)
    ust = ust - kutu(xr0 + 2, xr1 - 2, -1, K.P.PALET_W + 1, m["z_t"] + 26, m["z_t"] + 34)
    bag = [kutu(xr1, 3.0 if yer == "A" else d["px"] + 3.5, y0, y0 + 40, m["z_t"] + 24, H - 8) if yer == "A" else kutu(d["px"] - 1, d["px"] + 3.5, y0, y0 + 40, m["z_t"] + 24, H - 8) for y0 in (12.0, K.P.PALET_W - 52)]
    out += [Oge("alt ray (kremayer adım 8)", "SK-MK-02", alt, K.GALV, "senkron"),
            Oge("üst ray", "SK-MK-03", ust + bag[0] + bag[1], K.GALV, "senkron")]
    # kızaklar lama katmanlarının arkasında (palete bakan katman b0+11,5…b0+15), pim içinden geçer
    xk0, xk1 = b0 + 11.5, b0 + 15.0
    out.append(Oge("alt kızak", "SK-MK-04", kutu(xk0, xk1, yB - 20, yB + 20, m["z_b"] - 26, m["z_b"] + 10), K.GALV_KOYU, "senkron"))
    out.append(Oge("üst kızak", "SK-MK-04", kutu(xk0, xk1, yB - 20, yB + 20, m["z_t"] - 10, m["z_t"] + 24), K.GALV_KOYU, "senkron"))
    out.append(Oge("pawl (kızak)", "SK-MN-04", kutu(xk0, xk1, yB + 21, yB + 45, m["z_b"] - 26, m["z_b"] - 16), K.SARI, "mandal"))
    out.append(Oge("bırakma pedalı", "SK-MN-05", kutu(xr0 + 1, xr0 + 13, 736, 760, m["z_b"] - 50, m["z_b"] - 38), K.KIRMIZI, "mandal"))
    bilgi = {"mekanizma": "3 katlı makas (alt/üst ray)", "kilit_sayisi": "4 diş + 1 kızak pawl, tek pedal + bowden",
             "kademe_mm": K.KADEME, "makas": m, **d, **kd}
    return o + k + out, bilgi


YAKIN = {"merkez": "kanca y0"}

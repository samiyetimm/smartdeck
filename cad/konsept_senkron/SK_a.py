"""SK-a — üst traversle birleşik teleskop dikmeler (KONSEPT/TASLAK, E. Kaya 2026-12-11).
Senkron zinciri: kullanıcı traversin ortasındaki sarı kolu tutup kaldırır → iki iç □ dikme traverse kaynaklı olduğu için
birlikte kalkar → X çekme kayışları (teleskop U + lama) kendiliğinden uzar. Her 50 mm'de iki dikme kancası 'tık' (kayış
kilitleri de aynı kola bowdenle bağlı). İndirme: kolun altındaki bırakma tetiğine basılı tut → bowden 2 kanca + 2 kayış
kilidini açar → indir, tetiği bırak → en yakın alt kademede 'tık'."""
import numpy as np
import _ks as K
from _ks import Oge, kutu, ayna_y

AD = "SK-a"
BASLIK = "SK-a üst traversli senkron teleskop"
TRAVERS = (100.0, 20.0, 2.5)         # R3 (Deniz İ-57): Al ▭100×20×2,5, z H−20…H


def unite(H, yer="A", katli=False, kanca_acik=False):
    o, d = K.dikmeler(H, yer, kanca_acik)
    x, xd = K.x_kayislari(H, yer)
    px = d["px"]
    k, kd = K.kollar(H, yer, katli, x_bas=(px + 2.5 + TRAVERS[0] + 1.0) if yer == "B" else TRAVERS[0] + 1.0)
    if yer == "A":
        x0, x1, z0 = 0.0, TRAVERS[0], H - TRAVERS[1]
    else:
        x0, x1, z0 = px + 2.5, px + 2.5 + TRAVERS[0], H - TRAVERS[1]
    py = K.YER[yer]["py"]
    t = kutu(x0, x1, py + K.D_DIS, K.P.PALET_W - py - K.D_DIS, z0, H)
    t = t - kutu(x0 + TRAVERS[2], x1 - TRAVERS[2], py + K.D_DIS - 1, K.P.PALET_W - py - K.D_DIS + 1, z0 + TRAVERS[2], H - TRAVERS[2])
    tr = [Oge("üst travers", "SK-TR-01", t, K.AL, "senkron", "Al")]
    # kaldırma kolu + bırakma tetiği (traversin ortası, bantta)
    b0 = K.YER[yer]["bant"][0]
    hx0, hx1 = (b0 + 1, b0 + 13) if yer == "A" else (x0 + 10, x0 + 22)   # A: bantta; B: traversin altında
    zt = H - 10 if yer == "A" else H - TRAVERS[1]
    tr.append(Oge("kaldırma kolu", "SK-TR-02", kutu(hx0, hx1, 340, 460, H - 70, H - 55) +
                  kutu(hx0, hx1, 340, 352, H - 55, zt) + kutu(hx0, hx1, 448, 460, H - 55, zt), K.SARI, "senkron"))
    tr.append(Oge("bırakma tetiği", "SK-TR-03", kutu(hx0 + 2, hx1 - 2, 375, 425, H - 82, H - 72), K.KIRMIZI, "senkron"))
    tr += K.x_kulaklari(H, yer, "travers")
    bilgi = {"mekanizma": "rijit travers (iç dikmeler birleşik)", "kilit_sayisi": "köşe başına 4 sürgü diş + 2 X kilidi, tek tetik + bowden",
             "kademe_mm": K.KADEME, **d, **xd, **kd}
    return o + x + k + tr, bilgi


YAKIN = {"merkez": "kanca y0"}

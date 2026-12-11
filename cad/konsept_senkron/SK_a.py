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
    if yer != "A": tr.append(Oge("bırakma tetiği", "SK-TR-03", kutu(hx0 + 2, hx1 - 2, 375, 425, H - 82, H - 72), K.KIRMIZI, "senkron"))
    tr += K.x_kulaklari(H, yer, "travers")
    ek = K.eksik_kalemler(H, yer) if yer == "A" else []
    # uç tapaları (PE, t5): yatay kol iki ucu + iç dikme alt ucu (aynı zamanda teleskop kayma pabucu)
    if yer == "A" and not katli:
        x0k = TRAVERS[0] + 1.0; xk1 = K.P.PALET_L - x0k; b_, h_, t_ = K.KOL_Y
        for xa_ in (x0k, xk1 - 5.0):
            ek.append(Oge(f"uç tapası yatay kol x{int(xa_)}", "SD-SK-TP-01", kutu(xa_, xa_ + 5.0, 3.0 + t_, 3.0 + b_ - t_, H - h_ + t_, H - t_), K.PE, "kol", "PE"))
    if yer == "A":
        dd = K.dikme_geom(H, yer); o_ = (K.D_DIS - K.D_IC) / 2; ti = K.D_T_IC
        for f in (lambda s: s, ayna_y):
            ek.append(Oge("uç tapası iç dikme alt", "SD-SK-TP-02", f(kutu(o_ + ti + 1.5, o_ + K.D_IC - ti - 1.5, o_ + ti + 1.5, o_ + K.D_IC - ti - 1.5, dd["ic_alt"], dd["ic_alt"] + 5.0)), K.PE, "dikme", "PE"))
    tr += ek
    bilgi = {"mekanizma": "rijit travers (iç dikmeler birleşik)", "kilit_sayisi": "köşe başına 4 sürgü diş + 2 X kilidi, tek tetik + bowden",
             "kademe_mm": K.KADEME, **d, **xd, **kd}
    return o + x + k + tr, bilgi


YAKIN = {"merkez": "kanca y0"}
REVIZYON = "R4 (12-12): □75/□68 Al, sürgü mandal K-80/K-83/K-84, kademe 40/20, eksik kalemler kaba"

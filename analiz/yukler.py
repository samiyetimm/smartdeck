"""Yük durumları (docs/sartname.md §5.4) -> düğüm yükleri.

Üst palet 6 noktadan oturur: her uzun kenardaki yatay kolun iki ucu (dikme tepeleri)
ve ortası. Rijit palet kabulüyle eksantrik yük kaldıraç kuralıyla dağıtılır.
Yatay ivme kuvveti 4 dikme tepesine eşit (pozitif durdurucular), yük ağırlık
merkezinin kol seviyesinden yüksekliği (144 + h_G) devirme momenti olarak düşey
kuvvet çiftine çevrilir.
"""
import os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "cad"))
import parametreler as P


def _noktalar(lab, c):
    a = 600.0 - c
    # (düğüm, x_rel, y_taraf) ; y_taraf: 0 -> y=c kenarı, 1 -> y=800-c kenarı
    return [(lab["A1_H"], -a, 0), (lab["kol1_orta"], 0.0, 0), (lab["B2_H"], a, 0),
            (lab["B1_H"], -a, 1), (lab["kol2_orta"], 0.0, 1), (lab["A2_H"], a, 1)], a


H_IC = 2940.0   # mm, mega treyler iç yüksekliği (en kötü durum, §13.5)


def hG(H):
    """§13.5: üst yük ağırlık merkezi h_G(H) = max(500; (2940 − 144 − H − 144)/2)."""
    if P.YONTEM != "v1.2" or H is None:
        return P.H_G_MIN
    return max(P.H_G_MIN, (H_IC - P.PALET_H - H - P.PALET_H) / 2.0)


def yuk_durumu(lab, c, gz=1.0, ex=0.0, ey=0.0, ah=0.0, yon="x", forklift=None, m=None,
               h_g=None, sway=None, FT=0.0, ek=(), kanca=None):
    """sway=(φ, sx, sy): dikme tepelerine H_φ = φ·ΣV/4 (x ve y bileşenleri aynı anda, §13.1.1).
    FT: üst palet köşelerinden (dikme tepeleri) toplam düşey bağlama kuvveti (LC8, N).
    ek: [(düğüm, [Fx,Fy,Fz])] ek noktasal yükler (LC7b). kanca: kol ortasında net kalkma
    olursa kuvvet aynı kenarın köşe kancalarına aktarılır (denetim Y4; v1.2'de varsayılan açık)."""
    m = P.M_UST if m is None else m
    h_g = P.H_G_MIN if h_g is None else h_g
    kanca = (P.YONTEM == "v1.2") if kanca is None else kanca
    W = m * P.G * gz
    pts, a = _noktalar(lab, c)
    b = (P.PALET_W - 2 * c) / 2.0
    F = {}

    def ekle(d, f):
        F.setdefault(d, np.zeros(6))
        F[d][:3] += f

    fy1 = 0.5 + ey / (2 * b)
    for d, xr, side in pts:
        wx = 1 / 3 + ex * xr / (2 * a * a)
        wy = fy1 if side == 1 else 1 - fy1
        ekle(d, [0, 0, -W * wx * wy])
    if ah:
        Fh = ah * m * P.G
        sgn = np.sign(ah)
        tepeler = [lab["A1_H"], lab["B1_H"], lab["A2_H"], lab["B2_H"]]
        vec = np.array([1, 0, 0]) if yon == "x" else np.array([0, 1, 0])
        for d in tepeler:
            ekle(d, vec * Fh / 4)
        Mo = abs(Fh) * (P.PALET_H + h_g)
        for d, xr, side in pts:
            if yon == "x":
                if abs(xr) > 1:  # uç noktalar
                    on = (xr > 0) == (sgn > 0)
                    ekle(d, [0, 0, (-1 if on else 1) * Mo / (2 * a) / 2])
            else:
                on = (side == 1) == (sgn > 0)
                ekle(d, [0, 0, (-1 if on else 1) * Mo / (2 * b) / 3])
    tepeler = [lab["A1_H"], lab["B1_H"], lab["A2_H"], lab["B2_H"]]
    if FT:
        for d in tepeler:
            ekle(d, [0, 0, -FT / 4])
    if sway:
        phi, sx, sy = sway
        Hp = phi * (W + FT) / 4
        for d in tepeler:
            ekle(d, [sx * Hp, sy * Hp, 0])
    if forklift:
        d, vec = forklift
        ekle(d, np.asarray(vec, float))
    for d, vec in ek:
        ekle(d, np.asarray(vec, float))
    if kanca:
        for orta, (k1, k2) in ((lab["kol1_orta"], (lab["A1_H"], lab["B2_H"])),
                               (lab["kol2_orta"], (lab["B1_H"], lab["A2_H"]))):
            if orta in F and F[orta][2] > 0:
                fz = F[orta][2]; F[orta][2] = 0.0
                F[k1][2] += fz / 2; F[k2][2] += fz / 2
    return F


def kanca_kuvveti(F, lab):
    """Köşelerde (dikme tepeleri) yukarı yönlü net kuvvetin en büyüğü (N): tepe kancası TK1 tasarım kuvveti."""
    return max([F[lab[k]][2] for k in ("A1_H", "B1_H", "A2_H", "B2_H") if lab[k] in F] + [0.0])


def yuk_listesi(lab, c, H=None, m=None, servis=False):
    """Tasarım LC listesi. H verilirse (v1.2) h_G(H), sway, LC2u, LC4 (servis), LC7b eklenir.
    servis=True: yalnız P8–P10 servis zarfı (LC1, LC6, LC4 0,5 g; katsayısız)."""
    v12 = P.YONTEM == "v1.2" and H is not None
    hg = hG(H) if v12 else None
    phi = None
    if v12:
        import v12 as _v
        phi = _v.sway_phi(H)
    kw = {"m": m, "h_g": hg}

    def sw(sx=1, sy=1):
        return (phi, sx, sy) if phi else None
    L = []
    L.append(("LC1 statik 1,0g", yuk_durumu(lab, c, sway=sw(), **kw)))
    if servis:
        for sx in (1, -1):
            for sy in (1, -1):
                tag = f"ex{'+' if sx > 0 else '-'}ey{'+' if sy > 0 else '-'}"
                L.append((f"LC6 eksantrik {tag}", yuk_durumu(lab, c, ex=sx * P.E_X, ey=sy * P.E_Y,
                                                             sway=sw(sx, sy), **kw)))
        for yon in ("x", "y"):
            for s in (1, -1):
                L.append((f"LC4{yon}{'+' if s > 0 else '-'} 1g + 0.5g", yuk_durumu(lab, c, ah=s * 0.5, yon=yon, **kw)))
        return L
    L.append((f"LC2 dinamik {P.PHI_DIN}g", yuk_durumu(lab, c, gz=P.PHI_DIN, sway=sw(), **kw)))
    L.append((f"LC2s duyarlılık {P.PHI_DIN_DUYARLILIK}g", yuk_durumu(lab, c, gz=P.PHI_DIN_DUYARLILIK, sway=sw(), **kw)))
    for yon in ("x", "y"):
        for s in (1, -1):
            cc = P.C_ILERI if yon == "x" else P.C_Y_TASARIM
            L.append((f"LC3{yon}{'+' if s > 0 else '-'} 1g + {cc}g", yuk_durumu(lab, c, ah=s * cc, yon=yon, **kw)))
    for sx in (1, -1):
        for sy in (1, -1):
            ex, ey = sx * P.E_X, sy * P.E_Y
            tag = f"ex{'+' if sx > 0 else '-'}ey{'+' if sy > 0 else '-'}"
            L.append((f"LC6 eksantrik {tag}", yuk_durumu(lab, c, ex=ex, ey=ey, sway=sw(sx, sy), **kw)))
            L.append((f"LC6D eksantrik+{P.PHI_DIN}g {tag}", yuk_durumu(lab, c, gz=P.PHI_DIN, ex=ex, ey=ey,
                                                                       sway=sw(sx, sy), **kw)))
            for yon in ("x", "y"):
                for s in (1, -1):
                    cc = P.C_ILERI if yon == "x" else P.C_Y_TASARIM
                    L.append((f"LC6H {tag} {yon}{'+' if s > 0 else '-'}{cc}g",
                              yuk_durumu(lab, c, ex=ex, ey=ey, ah=s * cc, yon=yon, **kw)))
    for vec, t in (([P.F_FORKLIFT, 0, 0], "x"), ([0, P.F_FORKLIFT, 0], "y")):
        L.append((f"LC7a forklift 2kN {t} (A1, z=100)", yuk_durumu(lab, c, forklift=(lab["A1_x1"], vec), **kw)))
    if v12:
        for yon in ("x", "y"):
            for s in (1, -1):
                L.append((f"LC2u 0g + {yon}{'+' if s > 0 else '-'}0.5g", yuk_durumu(lab, c, gz=0.0, ah=s * 0.5, yon=yon, **kw)))
        L.extend(lc7b(lab, c))
    return L


def lc7b(lab, c):
    """LC7b kurulum: boş, tam kurulu sistem. Kol ortasına 1,0 kN düşey + dikme tepesine 0,3 kN yatay (TAHMİN)."""
    out = []
    for vec, t in (([300.0, 0, 0], "x"), ([0, 300.0, 0], "y")):
        out.append((f"LC7b kurulum 1kN+0.3kN {t}", yuk_durumu(lab, c, m=0.0, kanca=False,
                                                             ek=[(lab["kol1_orta"], [0, 0, -1000.0]), (lab["A1_H"], vec)])))
    return out


def lc8(lab, c, H, FT, m=None):
    """LC8: LC1 + üst palet köşelerinden ΣF_T düşey (top-over bağlama kötüye kullanımı)."""
    import v12 as _v
    return yuk_durumu(lab, c, m=m, h_g=hG(H), FT=FT, sway=(_v.sway_phi(H), 1, 1))

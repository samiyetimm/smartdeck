"""SD-XL-01 (kısa uç yarım lama 40×3), SD-XL-02 (uzun kenar yarım lama 30×3), SD-XL-03 (X orta düğüm plakası t4).
K-58: X düğümleri dikmede SABİT (alt z −100, üst z 1750); her X = 4 özdeş yarım lama + çapraz noktasında düğüm plakası.
Lama P düzleminin dış yüzünde (kısa x −10…−7, uzun y −8…−5), plaka P düzleminde (kısa x −7…−3, uzun y −5…−1).
SD-XL-03 tek çeşit: uzun kenar delikleri r 45, kısa uç delikleri r 75 (8 delik). S355MC."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _dd import P, lama_duzlem, kutle, Pos, Rectangle, Circle, extrude, fillet, Plane, Align

def geometri(taraf):
    """taraf 'uzun' (s = x) | 'kisa' (s = y). Döner: merkez, düğümler, delik r, açı."""
    span = P.PALET_L if taraf == "uzun" else P.PALET_W
    s0, s1 = P.DD_DUGUM_UC, span - P.DD_DUGUM_UC
    z0, z1 = P.DD_DUGUM_ALT_Z, P.DD_DUGUM_UST_Z
    m = np.array([(s0 + s1) / 2, (z0 + z1) / 2])
    dug = [np.array(p) for p in ((s0, z0), (s1, z0), (s0, z1), (s1, z1))]
    r = P.DD_XL03_R_UZUN if taraf == "uzun" else P.DD_XL03_R_KISA
    return m, dug, r

def yarim_lama(taraf, i):
    m, dug, r = geometri(taraf)
    u = (dug[i] - m) / np.linalg.norm(dug[i] - m)
    p_ic = m + r * u
    gen, t = P.DD_XL_UZUN if taraf == "uzun" else P.DD_XL_KISA
    L = float(np.linalg.norm(dug[i] - p_ic))
    katman = P.DD_LAMA_UZUN if taraf == "uzun" else P.DD_LAMA_KISA
    return lama_duzlem(p_ic, dug[i], gen, t, "xz" if taraf == "uzun" else "yz", katman, delikler_s=(0.0, L)), L

def plaka_yerel():
    """(s, z) yerel düzlemde plaka çizimi + delikler; merkez orijinde."""
    pts = []
    for taraf in ("uzun", "kisa"):
        m, dug, r = geometri(taraf)
        for d in dug:
            u = (d - m) / np.linalg.norm(d - m); pts.append(r * u)
    pts = np.array(pts)
    w = 2 * (np.abs(pts[:, 0]).max() + 22.0); h = 2 * (np.abs(pts[:, 1]).max() + 22.0)
    sk = Rectangle(w, h)
    sk = fillet(sk.vertices(), 20.0)
    for p in pts:
        sk -= Pos(p[0], p[1]) * Circle(P.DD_DELIK / 2)
    return extrude(sk, P.DD_XL03_T), (w, h)

def plaka(taraf):
    m, _, _ = geometri(taraf)
    pl, _ = plaka_yerel()
    pl = Pos(m[0], m[1], 0) * pl
    if taraf == "uzun":
        return Plane(origin=(0, P.DD_P_UZUN[1], 0), x_dir=(1, 0, 0), z_dir=(0, -1, 0)).location * pl
    return Plane(origin=(P.DD_P_KISA[0], 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0)).location * pl

if __name__ == "__main__":
    for taraf, no in (("kisa", "SD-XL-01"), ("uzun", "SD-XL-02")):
        l, L = yarim_lama(taraf, 0)
        print(no, "pim-pim", round(L, 1), "kg", round(kutle(l), 3), l.bounding_box().min, l.bounding_box().max)
    pl, wh = plaka_yerel(); print("SD-XL-03", [round(x, 1) for x in wh], "kg", round(kutle(pl), 3))

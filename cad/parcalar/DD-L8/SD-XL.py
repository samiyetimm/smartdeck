"""SD-XL-01 (kısa uç yarım lama 40×3), SD-XL-02 (uzun kenar yarım lama 30×3), SD-XL-03 (X orta düğüm plakası t4).
K-60 (K-58 iptal): alt düğüm dikmede sabit (z −100), üst düğüm H ile hareket eder (kısa uç bilezik dili, uzun kenar UB-02;
z = H − 45). Her X = 4 özdeş yarım lama + çapraz noktasında düğüm plakası; yarım lama ve plaka H'ye özgü RENK KODLU TAKIM.
Lama P düzleminin dış yüzünde (kısa x −10…−7, uzun y −8…−5), plaka P düzleminde (kısa x −7…−3, uzun y −5…−1).
SD-XL-03 tek çeşit: uzun kenar delikleri r 45, kısa uç delikleri r 75 (8 delik). S355MC."""
import os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _dd import P, kutu, lama_duzlem, kutle, Pos, Rectangle, Circle, extrude, fillet, Plane, Align

def geometri(taraf, H=1750.0):
    """taraf 'uzun' (s = x) | 'kisa' (s = y). Döner: merkez, düğümler, delik r."""
    span = P.PALET_L if taraf == "uzun" else P.PALET_W
    s0, s1 = P.DD_DUGUM[taraf], span - P.DD_DUGUM[taraf]     # v0.2 K-63 rev 1
    z0, z1 = P.DD_DUGUM_ALT_Z, H - P.DD_DUGUM_UST_DZ
    m = np.array([(s0 + s1) / 2, (z0 + z1) / 2])
    dug = [np.array(p) for p in ((s0, z0), (s1, z0), (s0, z1), (s1, z1))]
    r = P.DD_XL03_R_UZUN if taraf == "uzun" else P.DD_XL03_R_KISA
    return m, dug, r

def yarim_lama(taraf, i, H=1750.0):
    m, dug, r = geometri(taraf, H)
    u = (dug[i] - m) / np.linalg.norm(dug[i] - m)
    p_ic = m + r * u
    gen, t = P.DD_XL_UZUN if taraf == "uzun" else P.DD_XL_KISA
    L = float(np.linalg.norm(dug[i] - p_ic))
    katman = P.DD_LAMA_UZUN if taraf == "uzun" else P.DD_LAMA_KISA
    l = lama_duzlem(p_ic, dug[i], gen, t, "xz" if taraf == "uzun" else "yz", katman, delikler_s=(0.0, L))
    # v0.2: düğüm ucunda L bacak ucuna paralel düz kesik (kısa y 71, uzun x 70; karşı köşede ayna)
    span = P.PALET_L if taraf == "uzun" else P.PALET_W
    kes = P.DD_LAMA_KES[taraf]
    if dug[i][0] < span / 2:
        a, b = -200.0, kes
    else:
        a, b = span - kes, span + 200.0
    zc = dug[i][1]
    if taraf == "uzun":
        l -= kutu(a, b, -50, 50, zc - 100, zc + 100)
    else:
        l -= kutu(-50, 50, a, b, zc - 100, zc + 100)
    return l, L

def plaka_yerel(H=1750.0):
    """(s, z) yerel düzlemde plaka çizimi + delikler; merkez orijinde (H'ye özgü, uzun + kısa delik takımı)."""
    pts = []
    for taraf in ("uzun", "kisa"):
        m, dug, r = geometri(taraf, H)
        for d in dug:
            u = (d - m) / np.linalg.norm(d - m); pts.append(r * u)
    pts = np.array(pts)
    w = 2 * (np.abs(pts[:, 0]).max() + 22.0); h = 2 * (np.abs(pts[:, 1]).max() + 22.0)
    sk = Rectangle(w, h)
    sk = fillet(sk.vertices(), 20.0)
    for p in pts:
        sk -= Pos(p[0], p[1]) * Circle(P.DD_DELIK / 2)
    return extrude(sk, P.DD_XL03_T), (w, h)

def plaka(taraf, H=1750.0):
    m, _, _ = geometri(taraf, H)
    pl, _ = plaka_yerel(H)
    pl = Pos(m[0], m[1], 0) * pl
    if taraf == "uzun":
        return Plane(origin=(0, P.DD_P_UZUN[1], 0), x_dir=(1, 0, 0), z_dir=(0, -1, 0)).location * pl
    return Plane(origin=(P.DD_P_KISA[0], 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0)).location * pl

def takim_tablosu():
    """Her H için yarım lama pim-pim boyu, toplam boy, kütle ve plaka ölçüsü (renk kodlu takım)."""
    t = []
    for k, H in enumerate(P.DD_H):
        row = {"H": H, "RAL": P.RAL_NO[P.DD_H_RAL.get(H, k)]}
        for taraf, no, (gen, _) in (("kisa", "SD-XL-01", P.DD_XL_KISA), ("uzun", "SD-XL-02", P.DD_XL_UZUN)):
            l, L = yarim_lama(taraf, 0, H)
            row[no] = {"pim_pim_mm": round(L, 1), "boy_mm": round(L + gen, 1), "kg": round(kutle(l), 3)}
        pl, wh = plaka_yerel(H)
        row["SD-XL-03"] = {"olcu_mm": [round(float(x), 1) for x in wh], "kg": round(kutle(pl), 3)}
        t.append(row)
    return t

if __name__ == "__main__":
    for r in takim_tablosu():
        print(r)

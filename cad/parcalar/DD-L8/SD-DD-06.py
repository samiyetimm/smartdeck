"""SD-DD-06 — köşe kavrama sürgüsü (kalkma tutucu): t8 dil 60 geniş, alt dildeki yuvadan geçip EUR palet 1. üst tahtasının
altına (çatal boşluğu x 145…527) y 105'e kadar girer; dışta y −8…−5 tutamak tırnağı (RAL 1023). Kilit: yaylı bilye (TAHMİN).
konum: 'acik' (takılı) ya da 'geri' (kurulumda geri çekili, y −115)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _dd import P, kutu, Pos, kutle

def parca(konum="acik"):
    x0, x1 = P.DD_KAV_X; z0, z1 = P.DD_KAV_Z
    ya, yb = P.DD_LAMA_UZUN
    s = kutu(x0, x1, ya, P.DD_KAV_Y1, z0, z1) + kutu(x0, x1, ya, yb, -60.0, z0)
    if konum == "geri":
        s = Pos(0, -(P.DD_KAV_Y1 + 10), 0) * s
    return s

if __name__ == "__main__":
    p = parca(); print("SD-DD-06", round(kutle(p), 3), "kg", p.bounding_box().min, p.bounding_box().max)

"""DD-L8 parça scriptleri için ortak build123d yardımcıları (Emre Kaya 2026-12-09).
Bütün parçalar montaj koordinatında (ünite 1, köşe A) üretilir; §2: z = 0 alt palet üst yüzü, zemin −144.
Ölçüler cad/parametreler.py "DD-L8" bloğundan."""
import os, sys, importlib.util
import numpy as np
from build123d import (Box, Cylinder, Rectangle, Align, Pos, Rot, Location, Plane, extrude, fillet, Part, Compound,
                       Vector, SlotCenterToCenter, Circle)

KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
CAD = os.path.join(KOK, "cad")
if CAD not in sys.path:
    sys.path.insert(0, CAD)
import parametreler as P  # noqa: E402

RHO = P.RHO
CIKTI = os.path.join(CAD, "cikti", "DD-L8")
os.makedirs(os.path.join(CIKTI, "step"), exist_ok=True)
os.makedirs(os.path.join(CIKTI, "stl"), exist_ok=True)

# renkler (render/web3d)
GALV = (0.70, 0.73, 0.76)      # parça galvanizi (EN ISO 1461)
GALV_KOYU = (0.58, 0.62, 0.66)
LAMA = (0.80, 0.82, 0.84)
PIM = (0.30, 0.32, 0.35)
PED = (0.22, 0.24, 0.27)
KAVRAMA = (0.95, 0.75, 0.10)   # RAL 1023 trafik sarısı (tutamak)


def hex2rgb(h):
    h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def yukle(ad):
    yol = os.path.join(os.path.dirname(os.path.abspath(__file__)), ad + ".py")
    spec = importlib.util.spec_from_file_location(ad.replace("-", "_"), yol)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def kutu(x0, x1, y0, y1, z0, z1):
    return Pos(x0, y0, z0) * Box(x1 - x0, y1 - y0, z1 - z0, align=(Align.MIN, Align.MIN, Align.MIN))


def silindir(p, eksen, r, L, merkez=True):
    """p: başlangıç (merkez=False) ya da orta nokta; eksen 'x'|'y'|'z'."""
    c = Cylinder(r, L, align=(Align.CENTER, Align.CENTER, Align.CENTER if merkez else Align.MIN))
    rot = {"x": Rot(0, 90, 0), "y": Rot(-90, 0, 0), "z": Rot(0, 0, 0)}[eksen]
    return Pos(*p) * (rot * c)


def L_kesit(a=P.DD_L_A, t=P.DD_L_T, r1=P.DD_L_R1, r2=P.DD_L_R2):
    """Eşit kollu L kesit, topuk (0,0), kollar +x ve +y (K-59: kaynaklı, iç köşe r1 ≤ 1, uç radyüsü yok)."""
    f = Rectangle(a, t, align=(Align.MIN, Align.MIN)) + Rectangle(t, a, align=(Align.MIN, Align.MIN))
    if r1 > 0:
        f = fillet([v for v in f.vertices() if abs(v.X - t) < 1e-6 and abs(v.Y - t) < 1e-6], r1)
    if r2 > 0:
        f = fillet([v for v in f.vertices() if (abs(v.X - a) < 1e-6 and abs(v.Y - t) < 1e-6) or
                    (abs(v.X - t) < 1e-6 and abs(v.Y - a) < 1e-6)], r2)
    return f


def L_cubuk(z0, z1):
    """Dikme L'si montajda: topuk P.DD_TOPUK, z0…z1."""
    s = extrude(L_kesit(), z1 - z0)
    return Pos(P.DD_TOPUK[0], P.DD_TOPUK[1], z0) * s


def L_ofset_kesit(bosluk=0.5):
    """Dikmenin bilezik/ped kayma boşluğu için şişirilmiş L (çıkarma gövdesi), sonsuz z yerine 4000 boy."""
    a, t = P.DD_L_A + bosluk, P.DD_L_T + 2 * bosluk
    f = Rectangle(a + bosluk, t, align=(Align.MIN, Align.MIN)) + Rectangle(t, a + bosluk, align=(Align.MIN, Align.MIN))
    if P.DD_L_R1 - bosluk > 0.05:
        f = fillet([v for v in f.vertices() if abs(v.X - t) < 1e-6 and abs(v.Y - t) < 1e-6], P.DD_L_R1 - bosluk)
    return Pos(P.DD_TOPUK[0] - bosluk, P.DD_TOPUK[1] - bosluk, -500) * extrude(f, 4000)


def lama_duzlem(p0, p1, gen, t, duzlem, katman, delikler_s=(), uc_r=None):
    """İki pim merkezi arasında yuvarlak uçlu lama (p0,p1: düzlem içi 2B (s, z)).
    duzlem 'xz' (uzun kenar, kalınlık y: katman=(y0,y1)) ya da 'yz' (kısa uç, kalınlık x: katman=(x0,x1)).
    delikler_s: p0'dan p1'e boy boyunca delik mesafeleri (mm)."""
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float)
    d = p1 - p0; L = float(np.linalg.norm(d)); a = np.degrees(np.arctan2(d[1], d[0]))
    r = gen / 2 if uc_r is None else uc_r
    sk = SlotCenterToCenter(L, gen)                     # x boyunca, merkez orijinde
    for s in delikler_s:
        sk -= Pos(s - L / 2, 0) * Circle(P.DD_DELIK / 2)
    part = extrude(sk, t)                               # z 0…t
    part = Rot(0, 0, a) * part                          # yerel (s,z) düzleminde döndür
    part = Pos((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2, 0) * part
    # yerel: x = s, y = z_montaj, z = kalınlık  → montaja
    if duzlem == "xz":   # s→x, yerel y→z, kalınlık→ y (katman)
        part = Plane(origin=(0, katman[1], 0), x_dir=(1, 0, 0), z_dir=(0, -1, 0)).location * part
    else:                # s→y, yerel y→z, kalınlık→ x
        part = Plane(origin=(katman[0], 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0)).location * part
    return part


def pim(p, eksen, L, yon=-1, bas=True):
    """SD-PM-11 Ø10 pim; p: başın iç yüzü (oturduğu yüzey) noktası; gövde -yon yönünde L boyunca, baş yon yönünde."""
    p = np.asarray(p, float); e = {"x": 0, "y": 1, "z": 2}[eksen]
    u = np.zeros(3); u[e] = 1.0
    govde = silindir(tuple(p - yon * u * L / 2), eksen, P.DD_PIM_D / 2, L)
    if not bas or P.DD_PIM_BAS_T <= 0:      # K-59: gömme baş → dışa çıkıntı yok
        return govde
    b = silindir(tuple(p + yon * u * P.DD_PIM_BAS_T / 2), eksen, P.DD_PIM_BAS_D / 2, P.DD_PIM_BAS_T)
    return govde + b


def ayna_y(s, y0=P.PALET_W / 2):
    """Köşe B: y = 400 düzleminde ayna (sağ/sol el parça)."""
    return s.mirror(Plane(origin=(0, y0, 0), z_dir=(0, 1, 0)))


def unite2(s):
    """Ünite 2: z ekseni etrafında (600, 400) çevresinde 180°."""
    return Pos(P.PALET_L / 2, P.PALET_W / 2, 0) * (Rot(0, 0, 180) * (Pos(-P.PALET_L / 2, -P.PALET_W / 2, 0) * s))


def kutle(s):
    return s.volume * RHO

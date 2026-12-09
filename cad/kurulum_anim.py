"""Kurulum animasyonu verisi → 3D görüntüleyicinin "Kurulum" modu (altyapı Selin 2026-12-07; kinematik Emre 2026-12-08).
Çıktı: cad/cikti/web3d/kurulum.json
  {"model": "H1750",                      # hangi poz dosyasının parçaları kullanılır (GLB orada)
   "glb": "<base64>",                      # ek sahne nesneleri (yükler, personel, forklift), Z-yukarı → Y-yukarı
   "kareler": [{"t": s, "adim": "metin", "D": {parça_adı: 16 sayı}, "gizli": [parça_adı, ...]}, ...]}
  D = o karede parçanın, GLB'deki konumuna göre 4×4 rijit dönüşümü (Z-yukarı model koordinatı, mm, satır öncelikli).
  Listede olmayan parça = birim dönüşüm (GLB'deki yerinde). Görüntüleyici kareler arasında konum + dönüşü (slerp)
  yumuşak geçirir. Parça adı = web3d.py düğüm adı ("grup (üN) / parça no").
Kinematik: cad/kurulum_kin.py (katlı ve H1750 pozlarına 0,000 mm uyar). Akış docs/kurulum-senaryosu.md §3.1 (#1–#16) + R17.
Çakışma: hareket boyunca her ≤ 4 mm / ≤ 1,5° örnekte yüzey nokta bulutu (≈ 3 mm aralık) mesafesi →
  cad/cikti/web3d/cakisma_kurulum.json (en küçük boşluk, nerede, hangi adımda; EN 349 25 mm sıkışma adayları; kurulum
  sırasında alt yük zarfına girişler).
Çalıştır: python3 cad/kurulum_anim.py              → yalnız kurulum.json (≈ 20 s; gece sonu web3d yayını için)
          python3 cad/kurulum_anim.py --cakisma   → + çakışma kontrolü (≈ 8 dk), cakisma_kurulum.json
          python3 cad/kurulum_anim.py --cakisma --hizli  (seyrek örnekleme, yalnız deneme)
Görseller: python3 cad/render_kurulum.py → cad/cikti/web3d/kurulum_anlar.png"""
import base64, json, math, os, sys, time
import numpy as np
import trimesh
from scipy.spatial import cKDTree

CAD = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CAD); sys.path.insert(0, os.path.join(CAD, "parcalar"))
import parametreler as P
import montaj as M
import ag as AG
import kurulum_kin as K

OUT = os.path.join(CAD, "cikti", "web3d", "kurulum.json")
OUT_C = os.path.join(CAD, "cikti", "web3d", "cakisma_kurulum.json")
ZUP = trimesh.transformations.rotation_matrix(-np.pi / 2, [1, 0, 0])
H = 1750.0
Z_ZEMIN = -P.PALET_H                       # −144: zemin (palet üst yüzü z 0)
Z_UST_ALT = H + P.DK3_KAPAK_T              # 1753: üst palet alt yüzü
YUK_H = 1000.0                             # alt yük yüksekliği (TAHMİN, örnek koli istifi)
UST_YUK = (1180.0, 780.0, 900.0)           # üst palet yükü (TAHMİN)
ZAMAN = 0.8                                # bütün adım sürelerinin ölçeği (toplam ≈ 67 s)
SIKISMA = 25.0                             # EN 349 parmak (EN ISO 13854:2019 Tablo 1)
FORK_Y = (225.0, 575.0)                    # çatal ekseni y (palet takoz arası açıklıklar 100–350 / 450–700)
FORK_W, FORK_T, FORK_L = 100.0, 40.0, 1150.0
FORK_X0 = -60.0                            # çatal sırtı (taşıyıcı ön yüzü) x — ünite başlığı x −8'in 52 mm önünde
Z_CATAL_TASI = -44.0                       # palet z'sine göre çatal üst yüzü (enine tahta altı)


# ----------------------------------------------------------------------------- ek sahne nesneleri
def kutu(lo, hi):
    lo, hi = np.asarray(lo, float), np.asarray(hi, float)
    return trimesh.creation.box(extents=hi - lo, transform=trimesh.transformations.translation_matrix((lo + hi) / 2))


def silindir(r, p0, p1, n=20):
    return trimesh.creation.cylinder(radius=r, segment=np.array([p0, p1], float), sections=n)


def renkli(m, rgb):
    m.visual = trimesh.visual.TextureVisuals(material=trimesh.visual.material.PBRMaterial(
        baseColorFactor=(np.r_[rgb, 1.0] * 255).astype(np.uint8), metallicFactor=0.1, roughnessFactor=0.7))
    return m


TEN, TULUM, YELEK, KASK, GRI = (0.85, 0.66, 0.52), (0.18, 0.24, 0.36), (0.95, 0.55, 0.10), (0.98, 0.85, 0.10), (0.3, 0.3, 0.32)
OMUZ_Z = 1440.0


def personel():
    """Stilize personel 1,75 m (ayak tabanı orijinde, +x'e bakar). Göz ≈ 1640, omuz 1440, el (kol aşağı) ≈ 760 (TAHMİN,
    DIN 33402 erkek 50. persantil yaklaşık). Kollar omuz ekseni (y) etrafında döner."""
    p = {}
    p["bacak sol"] = renkli(kutu((-70, 20, 0), (70, 150, 860)), TULUM)
    p["bacak sağ"] = renkli(kutu((-70, -150, 0), (70, -20, 860)), TULUM)
    p["gövde"] = renkli(kutu((-110, -190, 860), (110, 190, 1450)), YELEK)
    p["boyun"] = renkli(silindir(45, (0, 0, 1450), (0, 0, 1530)), TEN)
    p["baş"] = renkli(trimesh.creation.icosphere(subdivisions=2, radius=105).apply_translation((0, 0, 1630)), TEN)
    p["kask"] = renkli(trimesh.creation.icosphere(subdivisions=2, radius=118).slice_plane((0, 0, 1660), (0, 0, 1))
                       .apply_translation((0, 0, 1660 - 1660)), KASK) if False else \
        renkli(trimesh.creation.cylinder(radius=118, height=70).apply_translation((0, 0, 1700)), KASK)
    for ad, y in (("kol sol", 235.0), ("kol sağ", -235.0)):
        k = trimesh.util.concatenate([silindir(48, (0, y, OMUZ_Z), (0, y, 820)),
                                      trimesh.creation.icosphere(subdivisions=1, radius=55).apply_translation((0, y, 790))])
        p[ad] = renkli(k, TULUM)
    return p


def forklift():
    """Stilize forklift (≈ 2,5 t sınıfı, TAHMİN ölçüler). Gövde nesneleri x < FORK_X0; çatal + taşıyıcı ayrı (yükselir).
    Taşıyıcı nesneleri çatal üst yüzü z = 0'da tanımlı (D ile kaldırılır)."""
    x0 = FORK_X0
    g = {"gövde": renkli(kutu((x0 - 2300, 60, Z_ZEMIN + 150), (x0 - 450, 740, Z_ZEMIN + 1150)), (0.95, 0.62, 0.08)),
         "karşı ağırlık": renkli(kutu((x0 - 2500, 80, Z_ZEMIN + 150), (x0 - 2250, 720, Z_ZEMIN + 1050)), GRI),
         "kabin tavanı": renkli(kutu((x0 - 1900, 70, Z_ZEMIN + 2100), (x0 - 700, 730, Z_ZEMIN + 2160)), GRI)}
    for i, (xa, xb) in enumerate(((x0 - 1850, x0 - 1800), (x0 - 750, x0 - 700))):
        for j, (ya, yb) in enumerate(((70, 120), (680, 730))):
            g[f"tavan direği {i}{j}"] = renkli(kutu((xa, ya, Z_ZEMIN + 1150), (xb, yb, Z_ZEMIN + 2100)), GRI)
    for i, x in enumerate((x0 - 650, x0 - 1900)):
        for j, y in enumerate((40.0, 760.0)):
            g[f"teker {i}{j}"] = renkli(silindir(280 if i == 0 else 230, (x, y - 70 if j == 0 else y - 50, Z_ZEMIN + 280),
                                                 (x, y + 50 if j == 0 else y + 70, Z_ZEMIN + 280), 24), (0.12, 0.12, 0.12))
    for j, y in enumerate((150.0, 650.0)):
        g[f"direk {j}"] = renkli(kutu((x0 - 260, y - 45, Z_ZEMIN + 100), (x0 - 170, y + 45, Z_ZEMIN + 3600)), (0.25, 0.25, 0.27))
    c = {"taşıyıcı": renkli(kutu((x0 - 160, 100, -20), (x0, 700, 500)), (0.3, 0.3, 0.33))}
    for j, y in enumerate(FORK_Y):
        c[f"çatal {j}"] = renkli(kutu((x0, y - FORK_W / 2, -FORK_T), (x0 + FORK_L, y + FORK_W / 2, 0)), (0.2, 0.2, 0.2))
        c[f"çatal sırtı {j}"] = renkli(kutu((x0 - 40, y - FORK_W / 2, -FORK_T), (x0, y + FORK_W / 2, 600)), (0.2, 0.2, 0.2))
    return g, c


# ----------------------------------------------------------------------------- durum ve zaman çizelgesi
def ust_dur(**k):
    d = {"ins": np.zeros(3), "yB": 0.0, "zA": 0.0, "zB": 0.0, "pinA": 0.0, "pinB": 0.0, "penA": 0.0, "penB": 0.0,
         "kol": 0.0, "bacA": 0.0, "bacB": 0.0, "xpin_katli": True}
    d.update(k); return d


class Yol:
    """Yatay kol ve bacak yolları (ünite 1 yerel). TAHMİN: park → açık yolu senaryoda tanımsız; burada en kısa
    çakışmasız yol arandı (kol: park pimi çekilir, düşey kaldırılır, y 35 düzlemine alınır, yataya çevrilir, başlık
    kulağına +x yönünden sokulur, teleskop ü2 B başlığına uzatılır)."""

    def __init__(self, U):
        self.U = U
        P0k, P1k = U.uc["yatay kol"]["katlı"]
        P0r, P1r = U.uc["yatay kol"]["ref"]
        Lk, Lr = float(np.linalg.norm(P1k - P0k)), float(np.linalg.norm(P1r - P0r))
        zp = P0r[2]
        # (P0, φ°, L): φ = eksenin +x'ten (x-z düzleminde) açısı
        self.kol_k = [(P0k, 90.0, Lk),
                      (P0k + [0, 0, 810.0], 90.0, Lk),             # 1: düşey kaldır (alt uç z 980: pim halkası üstü)
                      (np.array([P0k[0], 35.0, P0k[2] + 810.0]), 90.0, Lk),  # 2: y 35 düzlemine
                      (np.array([250.0, 35.0, zp]), 0.0, Lk),      # 3: yataya çevir (P0 x 250, pim yüksekliği)
                      (np.array([P0r[0], 35.0, zp]), 0.0, Lk),     # 4: −x: A başlık kulağına sok
                      (np.array([P0r[0], 35.0, zp]), 0.0, Lr)]     # 5: teleskop: ü2 B başlık kulağına
        self.bac = {}
        for b in ("bacak A", "bacak B"):
            (Q0, Q1), (R0, R1) = U.uc[b]["katlı"], U.uc[b]["ref"]
            ak = math.atan2(Q1[0] - Q0[0], Q1[2] - Q0[2]); lk = float(np.linalg.norm(Q1 - Q0))
            ar = math.atan2(R1[0] - R0[0], R1[2] - R0[2]); lr = float(np.linalg.norm(R1 - R0))
            self.bac[b] = (ak, lk, ar, lr, R0)

    def kol(self, p):
        i = min(int(p), len(self.kol_k) - 2); f = p - i
        (A0, a0, l0), (A1, a1, l1) = self.kol_k[i], self.kol_k[i + 1]
        P0 = A0 + (A1 - A0) * f; a = math.radians(a0 + (a1 - a0) * f); L = l0 + (l1 - l0) * f
        return P0, P0 + L * np.array([math.cos(a), 0, math.sin(a)])

    def bacak(self, b, p, yB):
        ak, lk, ar, lr, R0 = self.bac[b]
        P0 = R0.copy()
        if b == "bacak B":
            P0[1] += yB - K.DY_MAX
        a = ak + (ar - ak) * min(p, 1.0); l = lk + (lr - lk) * max(0.0, min(p - 1.0, 1.0))
        return P0, P0 + l * np.array([math.sin(a), 0, math.cos(a)])

    def s(self, d):
        s = dict(d)
        s["kol"] = self.kol(d["kol"])
        s["bacA"] = self.bacak("bacak A", d["bacA"], d["yB"])
        s["bacB"] = self.bacak("bacak B", d["bacB"], d["yB"])
        return s


class Cizelge:
    def __init__(self):
        self.S = {"u1": ust_dur(ins=np.array([-1900.0, -1300.0, Z_ZEMIN + 54.0])),
                  "u2": ust_dur(ins=np.array([-1900.0, -1300.0, Z_ZEMIN + 54.0])),
                  "per": np.array([-1500.0, -1500.0, 90.0, 0.0]),       # x, y, yön°, kol kaldırma 0..1
                  "fl": np.array([-2600.0, 106.0]),                   # forklift dx, çatal üst yüzü z (dünya)
                  "altp": np.array([-2600.0, 150.0]),                 # alt palet dx, dz (çatalla taşınırken)
                  "ustp": np.array([0.0, 0.0])}
        self.gizli = set()
        self.seg = []
        self.t = 0.0

    def ekle(self, sure, adim, gizle=(), goster=(), bas_gizle=(), **hedef):
        """hedef: 'u1.yB'=…, 'per'=array, … — doğrusal ara değer. bas_gizle: yalnız bu segment boyunca gizli."""
        self.gizli |= set(gizle)
        bas = {k: (dict(v) if isinstance(v, dict) else v.copy()) for k, v in self.S.items()}
        for k, v in hedef.items():
            if "." in k:
                u, a = k.split(".", 1)
                self.S[u][a] = np.asarray(v, float) if a == "ins" else v
            else:
                self.S[k] = np.asarray(v, float)
        son = {k: (dict(v) if isinstance(v, dict) else v.copy()) for k, v in self.S.items()}
        sure = sure * ZAMAN
        self.seg.append({"t0": self.t, "sure": sure, "adim": adim, "bas": bas, "son": son,
                         "gizli": set(self.gizli) | set(bas_gizle)})
        self.t += sure
        self.gizli -= set(goster)


def ara(a, b, f):
    if isinstance(a, dict):
        return {k: ara(a[k], b[k], f) for k in a}
    if isinstance(a, (bool, np.bool_)):
        return a
    return a + (b - a) * f


# ----------------------------------------------------------------------------- sahne
class Sahne:
    def __init__(self):
        self.U = K.Unite(); self.Y = Yol(self.U)
        U = self.U
        self.obj = {}            # ad → (V_ref, T)
        def ad1(n, u):
            g, k = n.split(" / ", 1); return f"{g} (ü{u}) / {k}"
        self.u_ad = {1: {n: ad1(n, 1) for n in U.parca}, 2: {n: ad1(n, 2) for n in U.parca}}
        for n, a in U.parca.items():
            self.obj[self.u_ad[1][n]] = (a.V, a.T)
            V2 = a.V.copy(); V2[:, 0] = P.PALET_L - V2[:, 0]; V2[:, 1] = P.PALET_W - V2[:, 1]
            self.obj[self.u_ad[2][n]] = (V2, a.T)
        alt = M.palet(); ust = M.palet(z_ust=H + P.DK3_KAPAK_T + P.PALET_H)
        self.altp = [f"EUR palet / {a.ad} #{i}" for i, a in enumerate(alt)]
        self.ustp = [f"EUR palet / {a.ad} #{len(alt) + i}" for i, a in enumerate(ust)]
        for n, a in zip(self.altp + self.ustp, alt + ust):
            self.obj[n] = (a.V, a.T)
        self.ek = {}             # ek glb nesneleri: ad → trimesh
        self.per = {f"personel / {k}": m for k, m in personel().items()}
        g, c = forklift()
        self.fl_g = {f"forklift / {k}": m for k, m in g.items()}
        self.fl_c = {f"forklift / {k}": m for k, m in c.items()}
        self.ek.update(self.per); self.ek.update(self.fl_g); self.ek.update(self.fl_c)

    def yuk_kutulari(self, alt_lo, alt_hi):
        self.alt_yuk = (alt_lo, alt_hi)
        self.ek["yük / alt palet koli istifi"] = renkli(kutu(alt_lo, alt_hi), (0.78, 0.62, 0.40))
        z0 = Z_UST_ALT + P.PALET_H
        lx, ly, lz = UST_YUK
        self.ek["yük / üst palet koli istifi"] = renkli(kutu((600 - lx / 2, 400 - ly / 2, z0), (600 + lx / 2, 400 + ly / 2, z0 + lz)),
                                                      (0.72, 0.55, 0.35))
        for n in ("yük / alt palet koli istifi", "yük / üst palet koli istifi"):
            m = self.ek[n]; self.obj[n] = (np.asarray(m.vertices), np.asarray(m.faces))
        for n, m in {**self.fl_c, **{k: v for k, v in self.fl_g.items() if k.endswith(("gövde", "direk 0", "direk 1"))}}.items():
            self.obj[n] = (np.asarray(m.vertices), np.asarray(m.faces))

    def D(self, S):
        """S (ara durum) → {ad: 4×4}."""
        out = {}
        for u in (1, 2):
            s = self.Y.s(S[f"u{u}"])
            Ds = self.U.D(s)
            if u == 2:
                Ds = K.ikinci(Ds)
            for n, D in Ds.items():
                out[self.u_ad[u][n]] = D
        px, py, yaw, kk = S["per"]
        Dp = K.oteleme([px, py, Z_ZEMIN]) @ rotz(yaw)
        for n in self.per:
            if n.endswith(("kol sol", "kol sağ")):
                out[n] = Dp @ K.oteleme([0, 0, OMUZ_Z]) @ roty(-kk * 100.0) @ K.oteleme([0, 0, -OMUZ_Z])
            else:
                out[n] = Dp
        dx, fz = S["fl"]
        for n in self.fl_g:
            out[n] = K.oteleme([dx, 0, 0])
        for n in self.fl_c:
            out[n] = K.oteleme([dx, 0, fz])
        ax, az = S["altp"]
        for n in self.altp + ["yük / alt palet koli istifi"]:
            out[n] = K.oteleme([ax, 0, az])
        ux, uz = S["ustp"]
        for n in self.ustp + ["yük / üst palet koli istifi"]:
            out[n] = K.oteleme([ux, 0, uz])
        return out


def rotz(deg):
    D = np.eye(4); D[:3, :3] = trimesh.transformations.rotation_matrix(math.radians(deg), [0, 0, 1])[:3, :3]; return D


def roty(deg):
    D = np.eye(4); D[:3, :3] = trimesh.transformations.rotation_matrix(math.radians(deg), [0, 1, 0])[:3, :3]; return D


# ----------------------------------------------------------------------------- senaryo
def senaryo(Sc):
    U = Sc.U
    C = Cizelge()
    Zk = Z_ZEMIN + 54.0                      # katlı ünite zeminde (pençe alt ucu −54)
    up = lambda **k: k
    kat_pin = lambda u: [f"X kol-{i} (ü{u}) / {k}" for i in (1, 2) for k in U.gR[f"X kol-{i}"] if "SD-PM-13" in k]
    kol_uc_pin = lambda u: [f"yatay kol (ü{u}) / {k}" for k in U.gR["yatay kol"] if "kol uç" in k]
    kol_kilit = lambda u: [f"yatay kol (ü{u}) / {k}" for k in U.gR["yatay kol"] if "kol kilidi" in k]
    dugum = lambda u: [f"yatay kol (ü{u}) / {k}" for k in U.gR["yatay kol"] if "SD-PM-10 düğüm" in k]
    bac_pin = lambda u, b: [f"{b} (ü{u}) / {k}" for k in U.gR[b] if "SD-PM-13" in k]
    ust_gizli = Sc.ustp + ["yük / üst palet koli istifi"]
    fl_all = list(Sc.fl_g) + list(Sc.fl_c)
    C.gizli |= set(ust_gizli)
    W = lambda x, y, yaw=0.0, k=0.0: np.array([x, y, yaw, k])
    fz_alt = Z_ZEMIN + 150.0                  # alt paleti taşırken çatal (zemin + 150 + …)
    # ---- #1 alt palet (yüklü) forkliftle konur
    C.ekle(3.0, "#1 Forklift yüklü alt paleti rampada düz zemine getirir", fl=[0.0, 106.0], altp=[0.0, 150.0])
    C.ekle(1.2, "#1 Alt palet zemine indirilir", fl=[0.0, -44.0], altp=[0.0, 0.0])
    C.ekle(0.5, "#1 Çatal 30 mm daha indirilir", fl=[0.0, -74.0])
    C.ekle(2.0, "#1 Forklift çatalı çeker ve uzaklaşır (personel 1 m dışında bekler)", fl=[-3200.0, -74.0])
    # ---- ünite 1 (#2–#7) ve ünite 2 (#8–#13)
    for u, hz in ((1, 1.0), (2, 0.5)):
        no = (lambda n: n) if u == 1 else (lambda n: n + 6)
        tag = f"ü{u}"
        if u == 1:
            px, py, yaw = -480.0, 130.0, 0.0
        else:
            px, py, yaw = P.PALET_L + 480.0, P.PALET_W - 130.0, 180.0
        Wl = lambda dx, k=0.0: W(px + (dx if u == 1 else -dx), py, yaw, k)   # ünite önünde, palet dışına doğru dx
        gz = set(fl_all) if u == 1 else set()
        C.ekle(2.5 * hz, f"#{no(2)} Ünite {u} katlı getirilir (teker/elle; 59,6 kg — 25 kg hedefinin üstünde)",
               gizle=gz, per=Wl(-300.0, 0.6), **{f"u{u}.ins": [-750.0, 0.0, Zk]})
        C.ekle(0.8 * hz, f"#{no(3)} Ünite kaldırılır (palet üstü + 20 mm)", **{f"u{u}.ins": [-300.0, 0.0, 20.0]}, per=Wl(0.0, 0.7))
        C.ekle(1.0 * hz, f"#{no(3)} Ayaklar kısa uç köşesine sürülür (A köşede, pençe bacağı palet alnında)",
               **{f"u{u}.ins": [0.0, 0.0, 20.0]}, per=Wl(0.0, 0.7))
        C.ekle(0.6 * hz, f"#{no(3)} Ünite oturur", **{f"u{u}.ins": [0.0, 0.0, 0.0]}, per=Wl(0.0, 0.3))
        C.ekle(1.0 * hz, f"#{no(4)} A pençesi kapanır (tırnak enine tahta altına) — B pençesi B açılınca (TAHMİN sıra)",
               **{f"u{u}.penA": 1.0}, per=Wl(0.0, 0.2))
        C.ekle(0.6 * hz, f"#{no(5)} X katlı kilit pimleri (SD-PM-13) çekilir", bas_gizle=kat_pin(u), gizle=kat_pin(u),
               **{f"u{u}.xpin_katli": False})
        C.ekle(3.0 * hz, f"#{no(5)} B dikmesi y'de açılır (y 224 → 765), X makas açılır", per=W(px, (650.0 if u == 1 else 150.0), yaw, 0.4),
               **{f"u{u}.yB": K.DY_MAX})
        C.ekle(1.0 * hz, f"#{no(5)} B pençesi kapanır", **{f"u{u}.penB": 1.0}, per=W(px, (650.0 if u == 1 else 150.0), yaw, 0.2))
        for d, yy in (("A", 130.0), ("B", 670.0)):
            yw = yy if u == 1 else P.PALET_W - yy
            C.ekle(0.6 * hz, f"#{no(6)} {d}: pim halkası çekilir (SD-PM-01, strok 70)", per=W(px, yw, yaw, 0.6),
                   **{f"u{u}.pin{d}": 1.0})
            C.ekle(2.0 * hz, f"#{no(6)} {d}: iç boru başlık üstünden kaldırılır H1000 → H1750 (+750)", per=W(px, yw, yaw, 1.0),
                   **{f"u{u}.z{d}": K.DZ_MAX})
            C.ekle(0.5 * hz, f"#{no(6)} {d}: halka bırakılır, yay pimi deliğe yakalar", per=W(px, yw, yaw, 0.5),
                   **{f"u{u}.pin{d}": 0.0})
        C.ekle(1.0 * hz, f"#{no(7)} X boy pimleri ×2 dikme rengine göre takılır", goster=kat_pin(u), per=W(px, 400.0, yaw, 0.6))
    # ---- #14 y = 0 kenarı, #15 y = 800 kenarı
    for no, u_kol, kenar, yw in ((14, 1, "y = 0", -480.0), (15, 2, "y = 800", P.PALET_W + 480.0)):
        u_bA, u_bB = (1, 2) if u_kol == 1 else (2, 1)        # bu kenarın bacakları: ü_kol'ün bacak A'sı, öbürünün bacak B'si
        wx = lambda x: x if u_kol == 1 else P.PALET_L - x
        yaw = 90.0 if u_kol == 1 else -90.0
        pk = lambda x, k=0.3: W(wx(x), yw, yaw, k)
        gz = kol_uc_pin(u_kol) + kol_kilit(u_kol) + dugum(u_kol)
        if no == 15:
            C.ekle(2.0, "#15 Karşı uzun kenara yürünür", per=pk(300.0, 0.0))
        else:
            C.ekle(1.5, "#14 Uzun kenara geçilir", per=pk(300.0, 0.0))
        C.ekle(0.6, f"#{no} {kenar}: yatay kol park piminden çıkarılır", gizle=gz, **{f"u{u_kol}.kol": 0.0}, per=pk(250.0, 0.4))
        C.ekle(1.4, f"#{no} Kol düşey kaldırılır (alt uç pim halkasının üstüne, TAHMİN yol)", **{f"u{u_kol}.kol": 1.0}, per=pk(250.0, 0.8))
        C.ekle(0.8, f"#{no} Kol uzun kenar düzlemine (y 35) alınır", **{f"u{u_kol}.kol": 2.0}, per=pk(250.0, 0.8))
        C.ekle(2.0, f"#{no} Kol yataya çevrilir (pim yüksekliği z 1733)", **{f"u{u_kol}.kol": 3.0}, per=pk(450.0, 1.0))
        C.ekle(1.0, f"#{no} Kol ucu A başlık kulağına +x yönünden sokulur", **{f"u{u_kol}.kol": 4.0}, per=pk(350.0, 1.0))
        C.ekle(1.5, f"#{no} Teleskop uzatılır: kol ucu karşı ünitenin B başlık kulağına girer (645 → 1016)",
               **{f"u{u_kol}.kol": 5.0}, per=pk(650.0, 1.0))
        C.ekle(1.0, f"#{no} Kol uç pimleri ×2 + kol kilidi takılır", goster=kol_uc_pin(u_kol) + kol_kilit(u_kol), per=pk(650.0, 0.9))
        for ub, b in ((u_bA, "bacak A"), (u_bB, "bacak B")):
            bx = 300.0 if (ub == u_kol) else 900.0
            C.ekle(1.2, f"#{no} {b} (ü{ub}): alt burç etrafında düğüme doğru çevrilir", bas_gizle=bac_pin(ub, b),
                   gizle=bac_pin(ub, b), **{f"u{ub}.{'bacA' if b == 'bacak A' else 'bacB'}": 1.0}, per=pk(bx, 0.5))
            C.ekle(1.6, f"#{no} {b} (ü{ub}): teleskop uzatılır, dil kol düğümüne girer", per=pk(bx, 0.9),
                   **{f"u{ub}.{'bacA' if b == 'bacak A' else 'bacB'}": 2.0})
            C.ekle(0.8, f"#{no} {b} (ü{ub}): boy pimleri ×2 takılır", goster=bac_pin(ub, b), per=pk(bx, 0.5))
        C.ekle(0.8, f"#{no} Kol orta (düğüm) pimi takılır", goster=dugum(u_kol), per=pk(600.0, 0.9))
    C.ekle(2.0, "#16 Son kontrol: 4 dikme + 4 kol aynı renk, pim ve kam bantları yeşil", per=W(600.0, -1300.0, 90.0, 0.0))
    # ---- R17 üst palet
    zc = Z_UST_ALT + 50.0 + P.PALET_H + Z_CATAL_TASI      # 1. aşama: başlıkların 50 mm üstü
    C.ekle(0.1, "R17 Forklift üst paleti getirir", goster=fl_all + ust_gizli,
           fl=[-3000.0, zc + 500.0], ustp=[-3000.0, 550.0])
    C.ekle(3.0, "R17 Forklift yaklaşır (personel ≥ 1 m dışarıda)", fl=[0.0, zc + 500.0], ustp=[0.0, 550.0], per=W(600.0, -1500.0, 90.0, 0.0))
    C.ekle(1.5, "R17 1. aşama: başlıkların 50 mm üstünde DUR, hizala", fl=[0.0, zc], ustp=[0.0, 50.0])
    C.ekle(1.0, "R17 Hiza kontrolü (köşe başlığı pahı ±15 mm yakalar)")
    C.ekle(1.5, "R17 2. aşama: üst palet köşe başlıklarına oturur", fl=[0.0, zc - 50.0], ustp=[0.0, 0.0])
    C.ekle(1.0, "R17 Çatal 30 mm daha indirilir (palet serbest)", fl=[0.0, zc - 80.0])
    C.ekle(2.5, "R17 Forklift çatalı çeker", fl=[-2800.0, zc - 80.0])
    C.ekle(1.5, "Kurulum tamam · H1750 (etiket: şu an KULLANILMAZ, K-43; H1000–H1500 750 kg)", per=W(600.0, -1200.0, 90.0, 0.0))
    return C


# ----------------------------------------------------------------------------- çakışma
class Mesafe:
    """Rijit gövdeler (aynı D ve aynı gizlilik geçmişine sahip parçalar birleşik) için yüzey nokta bulutu + KD-ağacı.
    Nokta → parça etiketi tutulur (rapor parça adıyla)."""

    def __init__(self, obj, govde, aralik=3.0):
        self.govde = govde                       # [ [parça adı, …], … ]
        self.pts, self.tree, self.lab, self.kose, self.lo, self.hi = [], [], [], [], [], []
        self.obek = []
        for parts in govde:
            Qs, L = [], []
            for n in parts:
                V, T = obj[n]
                p = V[T]
                A = 0.5 * np.linalg.norm(np.cross(p[:, 1] - p[:, 0], p[:, 2] - p[:, 0]), axis=1)
                k = np.floor(A / aralik ** 2 + np.random.default_rng(len(T)).random(len(T))).astype(int)
                rng = np.random.default_rng(len(V))
                Q = [V]
                if k.sum() > 0:
                    tri = np.repeat(np.arange(len(T)), k)
                    r1, r2 = rng.random(len(tri)), rng.random(len(tri)); sq = np.sqrt(r1)
                    Q.append((1 - sq)[:, None] * p[tri, 0] + (sq * (1 - r2))[:, None] * p[tri, 1] + (sq * r2)[:, None] * p[tri, 2])
                Q = np.vstack(Q); Qs.append(Q); L.append(np.full(len(Q), len(L)))
            Q = np.vstack(Qs); lab = np.concatenate(L)
            # 60 mm hücrelere göre sırala → hücre (öbek) merkezi + yarıçapı: yerel ön eleme
            v = np.floor(Q / 60.0).astype(np.int64)
            key = (v[:, 0] * 1_000_003 + v[:, 1]) * 1_000_003 + v[:, 2]
            o = np.argsort(key, kind="stable"); Q, lab, key = Q[o], lab[o], key[o]
            br = np.r_[0, np.nonzero(np.diff(key))[0] + 1, len(Q)]
            cen = np.array([Q[a:b].mean(0) for a, b in zip(br[:-1], br[1:])])
            rad = np.array([np.linalg.norm(Q[a:b] - c, axis=1).max() for a, b, c in zip(br[:-1], br[1:], cen)])
            self.obek.append((br, cen, rad, cKDTree(cen)))
            self.pts.append(Q); self.lab.append(lab); self.tree.append(cKDTree(Q))
            lo, hi = Q.min(0), Q.max(0); self.lo.append(lo); self.hi.append(hi)
            self.kose.append(np.array([[x, y, z, 1.0] for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2], hi[2])]))
        self.kose = np.array(self.kose)

    def aabb(self, Darr):
        c = np.einsum("nij,nkj->nki", Darr, self.kose)[:, :, :3]
        return c.min(1), c.max(1)

    def d(self, i, j, Di, Dj, ust=SIKISMA + 5.0):
        """En küçük yüzey mesafesi (örnekleme; ≥ gerçek, hata ≲ 1,5 mm), dünya noktası, (parça i, parça j)."""
        if len(self.pts[i]) > len(self.pts[j]):
            i, j, Di, Dj = j, i, Dj, Di
        R = np.linalg.inv(Dj) @ Di
        bi, ci, ri, _ = self.obek[i]
        bj, cj, rj, tj = self.obek[j]
        C = ci @ R[:3, :3].T + R[:3, 3]
        dc, _ = tj.query(C, distance_upper_bound=ri.max() + rj.max() + ust)
        sec = np.nonzero(dc < ri + rj.max() + ust)[0]
        if len(sec) == 0:
            return np.inf, None, None
        # kaba geçiş: her öbekten seyrek noktalar → yalnız en yakın öbekler ince sorgulanır
        kab = np.concatenate([np.arange(bi[k], bi[k + 1], 7) for k in sec])
        kob = np.concatenate([np.full(len(range(bi[k], bi[k + 1], 7)), n) for n, k in enumerate(sec)])
        Qk = self.pts[i][kab] @ R[:3, :3].T + R[:3, 3]
        dk, _ = self.tree[j].query(Qk, distance_upper_bound=ust + 20.0)
        if not np.isfinite(dk).any():
            return np.inf, None, None
        om = np.full(len(sec), np.inf); np.minimum.at(om, kob, dk)
        sec = sec[np.argsort(om)[:10]]
        sec = sec[om[np.argsort(om)[:10]] < dk.min() + 12.0]
        ii = np.concatenate([np.arange(bi[k], bi[k + 1]) for k in sec])
        Q = self.pts[i][ii] @ R[:3, :3].T + R[:3, 3]
        dd, jj = self.tree[j].query(Q, distance_upper_bound=ust)
        k = int(np.argmin(dd))
        if not np.isfinite(dd[k]):
            return np.inf, None, None
        pw = Di[:3, :3] @ self.pts[i][ii[k]] + Di[:3, 3]
        return float(dd[k]), pw, (self.govde[i][self.lab[i][ii[k]]], self.govde[j][self.lab[j][jj[k]]])


def ozet_ad(n):
    return n.replace("EUR palet / ", "palet: ")


def govdeler(Sc, C):
    """Bütün segment uçlarında aynı D + aynı gizlilik → tek rijit gövde."""
    adlar = list(Sc.obj)
    imza = {n: [] for n in adlar}
    for sg in C.seg:
        for S in (sg["bas"], sg["son"]):
            Dd = Sc.D(S)
            for n in adlar:
                imza[n].append(np.round(Dd.get(n, np.eye(4)), 4).tobytes())
        for n in adlar:
            imza[n].append(b"g" if n in sg["gizli"] else b"v")
    gr = {}
    for n in adlar:
        gr.setdefault(hash(b"".join(imza[n])), []).append(n)
    return list(gr.values())


def cakisma(Sc, C, hizli=False):
    obj = Sc.obj
    G = govdeler(Sc, C)
    MS = Mesafe(obj, G, 5.0 if hizli else 3.5)
    N = len(G)
    tem = [g[0] for g in G]                   # gövdenin D'si = ilk parçasınınki
    gizli_g = lambda sg: {k for k, g in enumerate(G) if g[0] in sg["gizli"]}
    print("rijit gövde:", N, "(parça", len(obj), ")")
    I4 = np.eye(4)

    def Darr(S):
        Dd = Sc.D(S)
        return np.array([Dd.get(n, I4) for n in tem])

    def temaslar(Da):
        out = set()
        lo, hi = MS.aabb(Da)
        ov = np.all(lo[:, None] < hi[None] + 2.0, -1) & np.all(lo[None] < hi[:, None] + 2.0, -1)
        for i, j in zip(*np.nonzero(np.triu(ov, 1))):
            if MS.d(i, j, Da[i], Da[j], 2.0)[0] < 1.6:
                out.add((i, j))
        return out
    temas = temaslar(np.array([I4] * N))
    Sk = {"u1": ust_dur(penA=1.0, penB=1.0), "u2": ust_dur(penA=1.0, penB=1.0), "per": np.array([-5000.0, 0, 0, 0]),
          "fl": np.array([-5000.0, 0.0]), "altp": np.zeros(2), "ustp": np.zeros(2)}
    temas |= temaslar(Darr(Sk))
    print("bilinçli temas gövde çifti (H1750 + katlı):", len(temas))
    ciftler = {}
    adim_min = []
    n_ornek = 0
    T0 = time.time()
    for sg in C.seg:
        D0, D1 = Darr(sg["bas"]), Darr(sg["son"])
        hareket = np.nonzero(np.abs(D0 - D1).max((1, 2)) > 1e-6)[0]
        if len(hareket) == 0:
            continue
        Dm = Darr(ara(sg["bas"], sg["son"], 0.5))
        c0, cm, c1 = (np.einsum("nij,nkj->nki", X[hareket], MS.kose[hareket])[:, :, :3] for X in (D0, Dm, D1))
        yol = (np.linalg.norm(cm - c0, axis=2) + np.linalg.norm(c1 - cm, axis=2)).max()
        rot = max(np.degrees(np.arccos(np.clip((np.trace(D0[i][:3, :3].T @ D1[i][:3, :3]) - 1) / 2, -1, 1))) for i in hareket)
        n = int(min(300, max(2, math.ceil(max(yol / 4.0, rot / 1.5)))))
        if hizli:
            n = max(2, n // 5)
        mov = np.zeros(N, bool); mov[hareket] = True
        gz = gizli_g(sg)
        sabit = {}

        def sabit_mi(i, j):
            if (i, j) not in sabit:
                r0 = np.linalg.inv(D0[i]) @ D0[j]
                sabit[(i, j)] = (np.abs(r0 - np.linalg.inv(D1[i]) @ D1[j]).max() < 1e-6 and
                                 np.abs(r0 - np.linalg.inv(Dm[i]) @ Dm[j]).max() < 1e-6)
            return sabit[(i, j)]
        en = (np.inf, None)
        mh = np.nonzero(mov)[0]
        for si, f in enumerate(np.linspace(0, 1, n + 1)):
            Da = Darr(ara(sg["bas"], sg["son"], f))
            lo, hi = MS.aabb(Da)
            ov = np.all(lo[mh][:, None] < hi[None] + SIKISMA, -1) & np.all(lo[None] < hi[mh][:, None] + SIKISMA, -1)
            for a, j in zip(*np.nonzero(ov)):
                i = mh[a]
                if i == j or (mov[j] and j < i) or i in gz or j in gz:
                    continue
                key = (min(i, j), max(i, j))
                if sabit_mi(*key):
                    continue
                if key in temas and si % 8 and si != n:
                    continue          # mafsal/geçme çiftleri seyrek örneklenir (her 8. örnek)
                dd, pw, pp = MS.d(key[0], key[1], Da[key[0]], Da[key[1]])
                n_ornek += 1
                if not np.isfinite(dd):
                    continue
                r = ciftler.setdefault((key, sg["adim"]), {"min": np.inf, "ilk": dd if si == 0 else SIKISMA + 5.0})
                r["son"] = dd
                if dd < r["min"]:
                    r.update({"min": dd, "t": round(sg["t0"] + f * sg["sure"], 2), "yer": [round(float(x)) for x in pw],
                              "parca": pp, "D": (Da[key[0]].copy(), Da[key[1]].copy())})
                if key not in temas and dd < en[0]:
                    en = (dd, pp)
        adim_min.append((sg["adim"], en))
        if os.environ.get("KUR_IZ"):
            print(f"  {sg['adim'][:50]:50s} n {n:3d} sorgu {n_ornek:7d} {time.time() - T0:6.0f} s", flush=True)
    print("mesafe sorgusu:", n_ornek)
    return MS, temas, ciftler, adim_min


def rapor(Sc, C, MS, temas, ciftler, adim_min, yuk_rapor):
    obj = Sc.obj
    sat = []
    for (key, adim), r in ciftler.items():
        a, b = r["parca"]
        tur = "bilinçli temas (mafsal/geçme/oturma)" if key in temas else "hareket boşluğu"
        if "forklift / çatal" in a + b and "palet" in a + b:
            tur = "bilinçli temas (çatal taşıma)"
        sat.append({"a": ozet_ad(a), "b": ozet_ad(b), "adim": adim, "t_s": r["t"], "min_mm": round(r["min"], 1),
                    "ilk_mm": round(r["ilk"], 1), "son_mm": round(r["son"], 1), "yer_xyz": r["yer"], "tur": tur,
                    "_key": key, "_D": r["D"]})
    # çakışma doğrulaması: hareket boşluğu < 1,6 mm olanlarda hacim girişimi (AG.girisim)
    cak = []
    for s in sat:
        if not s["tur"].startswith("hareket") or s["min_mm"] >= 1.6:
            continue
        i, j = s["_key"]; Di, Dj = s["_D"]
        Vi = np.vstack([obj[n][0] for n in MS.govde[i]]); Ti = np.vstack([obj[n][1] + o for n, o in zip(MS.govde[i], np.cumsum([0] + [len(obj[n][0]) for n in MS.govde[i]])[:-1])])
        Vj = np.vstack([obj[n][0] for n in MS.govde[j]]); Tj = np.vstack([obj[n][1] + o for n, o in zip(MS.govde[j], np.cumsum([0] + [len(obj[n][0]) for n in MS.govde[j]])[:-1])])
        ai = AG.Ag(Vi @ Di[:3, :3].T + Di[:3, 3], Ti, "a")
        aj = AG.Ag(Vj @ Dj[:3, :3].T + Dj[:3, 3], Tj, "b")
        g = AG.girisim(ai, aj, 3000)
        s["girisim_nokta"] = int(g[0])
        cak.append(s)
    hb = sorted([s for s in sat if s["tur"].startswith("hareket")], key=lambda s: s["min_mm"])
    # sıkışma (EN 349 / ISO 13854: parmak 25): bağıl hareketle kapanan boşluk (ilk ≥ min + 5) ve min < 25
    sik = [s for s in sat if s["min_mm"] < SIKISMA and s["ilk_mm"] - s["min_mm"] >= 5.0
           and not any(x in s["a"] + s["b"] for x in ("personel", "forklift / gövde"))]
    sik = sorted(sik, key=lambda s: s["min_mm"])
    temiz = lambda L: [{k: v for k, v in s.items() if not k.startswith("_")} for s in L]
    yuk_g = [s for s in hb if "yük / alt" in s["a"] + s["b"]]
    r = {"aciklama": "Kurulum hareketi boyunca çakışma (Emre Kaya 2026-12-08). Yöntem: her parça yüzeyinden ≈ 3 mm aralıklı nokta "
                     "bulutu (köşeler + kenar ortaları dahil), hareketli parça çiftlerinde KD-ağacı ile en küçük mesafe; örnek adımı "
                     "≤ 4 mm köşe yer değiştirmesi ve ≤ 1,5° dönme. Örnekleme mesafeyi en çok ≈ 1,5 mm fazla gösterebilir. "
                     "'Bilinçli temas' = H1750 açık ya da katlı montajda zaten < 1,6 mm olan çift (pim–delik, teleskop, kulak, oturma). "
                     "Rijit birlikte hareket eden çiftler atlanır. Kinematik: cad/kurulum_kin.py. STEP YOK (numpy katı ağ).",
         "kare_sayisi": None, "sure_s": round(C.t, 1),
         "ozet": {"hareket_boslugu_en_kucuk": temiz(hb[:15]),
                  "cakisma_adaylari_lt_1_6mm": temiz(cak),
                  "sikisma_adaylari_EN349_25mm": temiz(sik[:40]),
                  "alt_yuk_kutusu": yuk_rapor,
                  "alt_yuke_yaklasma": temiz(yuk_g[:10])},
         "adim_bazinda_en_kucuk_hareket_boslugu": [{"adim": a, "min_mm": (round(e[0], 1) if np.isfinite(e[0]) else None),
                                                   "cift": ([ozet_ad(e[1][0]), ozet_ad(e[1][1])] if e[1] else None)}
                                                  for a, e in adim_min],
         "tum_ciftler_lt_25mm": temiz(sorted([s for s in sat if s["min_mm"] < SIKISMA], key=lambda s: s["min_mm"]))}
    return r


# ----------------------------------------------------------------------------- kurulum sırasında alt yük zarfı
def yuk_zarfi(Sc, C):
    """Kurulum boyunca (palet üstündeki her adımda) aparat parçalarının z 0…YUK_H bandındaki xy izi → §21 kutusundan
    (x 125–1075, y 67–733) içeri giren en derin noktalar → animasyonda çizilen yük kutusu (zarfı aşan yük çizilmez)."""
    x0, x1, y0, y1 = 125.0, 1075.0, 67.0, 733.0
    nx0, nx1 = x0, x1
    kaynak = {}
    ap = [n for n in Sc.obj if "(ü" in n]
    for sg in C.seg:
        for f in np.linspace(0, 1, 9):
            S = ara(sg["bas"], sg["son"], f)
            if abs(S["u1"]["ins"][0]) > 1 or abs(S["u1"]["ins"][2]) > 25:
                continue        # ünite 1 henüz palete konmadı
            Dd = Sc.D(S)
            for n in ap:
                if n in sg["gizli"]:
                    continue
                if "(ü2)" in n and (abs(S["u2"]["ins"][0]) > 1 or abs(S["u2"]["ins"][2]) > 25):
                    continue
                D = Dd[n]; V = Sc.obj[n][0] @ D[:3, :3].T + D[:3, 3]
                m = (V[:, 2] > 0.5) & (V[:, 2] < YUK_H) & (V[:, 0] > nx0) & (V[:, 0] < nx1) & (V[:, 1] > y0) & (V[:, 1] < y1)
                if not m.any():
                    continue
                Q = V[m]
                sol = Q[Q[:, 0] < 600]; sag = Q[Q[:, 0] >= 600]
                if len(sol) and sol[:, 0].max() > nx0:
                    nx0 = float(sol[:, 0].max()); kaynak["x_min"] = (n, sg["adim"])
                if len(sag) and sag[:, 0].min() < nx1:
                    nx1 = float(sag[:, 0].min()); kaynak["x_max"] = (n, sg["adim"])
    pay = 10.0
    lo = (math.ceil(nx0 + pay), y0 + pay, 0.0); hi = (math.floor(nx1 - pay), y1 - pay, YUK_H)
    return lo, hi, {"sartname_21_kutu_mm": {"x": [x0, x1], "y": [y0, y1]},
                    "kurulum_serbest_x_mm": [round(nx0, 1), round(nx1, 1)],
                    "belirleyen": {k: list(v) for k, v in kaynak.items()},
                    "cizilen_kutu_mm": {"x": [lo[0], hi[0]], "y": [lo[1], hi[1]], "z": [0, YUK_H], "pay_mm": pay},
                    "boyut_mm": [hi[0] - lo[0], hi[1] - lo[1], YUK_H],
                    "not": "Yük yüksekliği 1000 mm TAHMİN (örnek koli istifi). Kurulum sırasında katlı ünite ve hareketli "
                           "parçalar §21 kullanım zarfından daha fazla yer ister; kutu bu yüzden küçüldü."}


# ----------------------------------------------------------------------------- kareler
def kareler(Sc, C):
    out = []
    for k, sg in enumerate(C.seg):
        D0 = Sc.D(sg["bas"]); D1 = Sc.D(sg["son"])
        rot = 0.0
        for n in D0:
            if n.startswith("personel"):
                continue          # kol kaldırma görsel; kare sayısını belirlemez
            R = D0[n][:3, :3].T @ D1[n][:3, :3]
            rot = max(rot, np.degrees(np.arccos(np.clip((np.trace(R) - 1) / 2, -1, 1))))
        n = max(1, math.ceil(rot / 10.0))
        for f in np.linspace(0, 1, n + 1)[:-1]:
            Dd = Sc.D(ara(sg["bas"], sg["son"], f))
            out.append(kare(sg["t0"] + f * sg["sure"], sg["adim"], Dd, sg["gizli"]))
    son = C.seg[-1]
    out.append(kare(C.t, son["adim"], Sc.D(son["son"]), set()))
    return out


def sayi(v, nd):
    r = round(float(v), nd)
    return 0 if r == 0 else (int(r) if r == int(r) else r)


def kare(t, adim, Dd, gizli):
    D = {}
    for n, M4 in Dd.items():
        if np.abs(M4 - np.eye(4)).max() < 1e-6:
            continue
        D[n] = [sayi(M4[i, j], 1 if j == 3 else 5) for i in range(4) for j in range(4)]
    return {"t": round(float(t), 2), "adim": adim, "D": D, "gizli": sorted(gizli)}


def ek_glb(Sc):
    s = trimesh.Scene()
    for n, m in Sc.ek.items():
        s.add_geometry(m, node_name=n, geom_name=n)
    s.apply_transform(ZUP)
    return trimesh.exchange.gltf.export_glb(s)


def main():
    hizli = "--hizli" in sys.argv
    t0 = time.time()
    Sc = Sahne()
    C = senaryo(Sc)
    lo, hi, yr = yuk_zarfi(Sc, C)
    Sc.yuk_kutulari(lo, hi)
    print("alt yük kutusu", yr["cizilen_kutu_mm"], "belirleyen", yr["belirleyen"])
    K_ = kareler(Sc, C)
    glb = ek_glb(Sc)
    # 12-10: görüntüleyicide H1750.json artık DD-L8 pozu; paket B animasyonu kendi poz dosyasını "PB-H1750.json" adıyla kullanır.
    # web3d.py (varsayılan, paket B) cad/cikti/web3d/H1750.json üretir → buradan PB-H1750.json kopyası yazılır (yayında files'a eklenir).
    import shutil
    pb_kaynak = os.path.join(CAD, "cikti", "web3d", "H1750.json"); pb = os.path.join(CAD, "cikti", "web3d", "PB-H1750.json")
    if os.path.exists(pb_kaynak):
        shutil.copyfile(pb_kaynak, pb); print("paket B poz kopyası:", pb)
    json.dump({"model": "PB-H1750", "glb": base64.b64encode(glb).decode(),
               "surum": "2026-12-08 Emre — kinematik (katlı → H1750, 2 ünite) + R17; personel/forklift stilize (TAHMİN ölçüler)",
               "kareler": K_}, open(OUT, "w"), ensure_ascii=False, separators=(",", ":"))
    mb = os.path.getsize(OUT) / 1e6
    print(f"yazıldı {OUT}: {len(K_)} kare, {C.t:.1f} s, {mb:.2f} MB ({time.time() - t0:.0f} s)")
    if "--cakisma" not in sys.argv:
        print("çakışma kontrolü atlandı (≈ 8 dk; çalıştırmak için --cakisma). Son sonuç:", OUT_C)
        return
    MS, temas, ciftler, adim_min = cakisma(Sc, C, hizli)
    r = rapor(Sc, C, MS, temas, ciftler, adim_min, yr)
    r["kare_sayisi"] = len(K_); r["dosya_MB"] = round(mb, 2)
    json.dump(r, open(OUT_C, "w"), ensure_ascii=False, indent=1)
    print("hareket boşluğu en küçük:")
    for s in r["ozet"]["hareket_boslugu_en_kucuk"][:12]:
        print(f"  {s['min_mm']:6.1f} mm  {s['a']} × {s['b']}  | {s['adim']} | t {s['t_s']} | {s['yer_xyz']}")
    print("çakışma adayı (< 1,6 mm):", len(r["ozet"]["cakisma_adaylari_lt_1_6mm"]))
    print("sıkışma adayı:", len(r["ozet"]["sikisma_adaylari_EN349_25mm"]))
    print(f"toplam {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()

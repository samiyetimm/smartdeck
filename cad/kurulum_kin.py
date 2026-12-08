"""Kurulum kinematiği (Emre Kaya, 2026-12-08) — katlı → açık H1750, gerçek mafsal eksenleriyle rijit cisim dönüşümleri.
Referans konum = H1750 açık montajı (cad/web3d.py "H1750" sahnesi; parça adları "grup (üN) / parça").
Her parça için D (4×4, Z-yukarı mm): v_durum = D · v_H1750.

Mafsal modeli (montaj_urun.unite ile aynı geometri; katlı ve H1000 pozlarına Kabsch ile doğrulanır):
  - A dış (A, pim A, pençe A bacağı): sabit (köşeye oturur).          - A iç (iç boru A, başlık A): z ötelemesi zA.
  - B dış (B, pim B, pençe B): y ötelemesi (B ray/kızaksız kayar, arayuzler B-1). - B iç: y + zB.
  - X kol-1 (A alt ↔ B üst), X kol-2 (A üst ↔ B alt): iki uç pimi (SD-PM-10 uç alt/üst) arasında düzlemsel kol,
    normal +x. Teleskop kademeleri eksen boyunca kayar: kayma δ(L) katlı / H1000 / H1750 boylarından doğrusal ara değer.
  - bacak A/B: alt burç ekseni (A/B kulağı) etrafında dönme + teleskop (normal +y).
  - yatay kol: iki uç burcu arası (normal +y); park → açık yolu anahtar konumlarla (TAHMİN).
  - pençe tırnağı: kapalı = model konumu; açık = −x yönünde 70 mm geri çekik (TAHMİN; SD-AY-03 kam yolu tanımsız).
Çalıştır (doğrulama): python3 cad/kurulum_kin.py"""
import os, sys
import numpy as np

CAD = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CAD); sys.path.insert(0, os.path.join(CAD, "parcalar"))
import parametreler as P
import montaj as M
import montaj_urun as MU
import montaj_X as MX

H_REF = M.H_kademe(6)            # 1750
H_LO = M.H_kademe(0)             # 1000
DZ_MAX = H_REF - H_LO            # 750
YB_K = MX.POZ["katlı"][1]        # 259 (B ekseni + 35)
DY_MAX = P.PALET_W - YB_K        # 541
PENCE_GERI = 70.0                # TAHMİN
TC = np.diag([-1.0, -1.0, 1.0, 1.0]); TC[0, 3] = P.PALET_L; TC[1, 3] = P.PALET_W   # ü2 = 180° (600, 400)
TCi = np.linalg.inv(TC)


def kabsch(A, B):
    ca, cb = A.mean(0), B.mean(0)
    H = (A - ca).T @ (B - cb)
    U, S, Vt = np.linalg.svd(H)
    d = np.sign(np.linalg.det(Vt.T @ U.T))
    R = Vt.T @ np.diag([1, 1, d]) @ U.T
    D = np.eye(4); D[:3, :3] = R; D[:3, 3] = cb - R @ ca
    return D, float(np.abs((A @ R.T + D[:3, 3]) - B).max())


def oteleme(v):
    D = np.eye(4); D[:3, 3] = v; return D


def merkez(a):
    return 0.5 * (a.V.min(0) + a.V.max(0))


def cerceve(P0, P1, n, kacik=0.0, uzak=None):
    """Kol çerçevesi → (F, O): F sütunları e1 (eksen), e2, e3; O eksenin başlangıcı.
    kacik ≠ 0: _teleskop.cerceve ile aynı (eksen P0 + kacik·en → P1; en = uzak'ın eksene dik bileşeni)."""
    if kacik:
        es0 = (P1 - P0) / np.linalg.norm(P1 - P0)
        en0 = np.asarray(uzak, float) - np.dot(uzak, es0) * es0; en0 /= np.linalg.norm(en0)
        P0 = P0 + kacik * en0
    e1 = (P1 - P0) / np.linalg.norm(P1 - P0)
    e2 = np.cross(n, e1); e2 /= np.linalg.norm(e2)
    return np.column_stack([e1, e2, np.cross(e1, e2)]), P0


class Kol:
    """Düzlemsel teleskopik kol: parça → (yerel köşe, δ(L) tablosu)."""

    def __init__(self, ad, parcalar, uclar, n, kacik=0.0, uzak=None):
        self.ad, self.n, self.kacik, self.uzak = ad, np.asarray(n, float), kacik, uzak
        self.parcalar = parcalar            # ad → (V_ref, {poz: V})
        self.uclar = uclar                  # poz → (P0, P1)
        P0, P1 = uclar["ref"]
        self.F0, self.P00 = self.cf(P0, P1)
        P0 = self.P00
        self.dlt, self.hata = {}, {}
        for k, (Vr, Vp) in parcalar.items():
            Vl = (Vr - P0) @ self.F0
            tab = [(self.L(*uclar["ref"]), 0.0)]
            for poz, V in Vp.items():
                Q0, Q1 = uclar[poz]; F, Q0 = self.cf(Q0, Q1)
                W = (V - Q0) @ F
                d = float((W - Vl)[:, 0].mean())
                tab.append((self.L(*uclar[poz]), d))
                self.hata[(k, poz)] = float(np.abs(W - Vl - [d, 0, 0]).max())
            tab.sort()
            self.dlt[k] = (np.array([t[0] for t in tab]), np.array([t[1] for t in tab]))

    def cf(self, P0, P1):
        return cerceve(np.asarray(P0, float), np.asarray(P1, float), self.n, self.kacik, self.uzak)

    def L(self, P0, P1):
        return float(np.linalg.norm(np.asarray(P1, float) - self.cf(P0, P1)[1]))

    def D(self, k, P0, P1):
        F, O = self.cf(P0, P1)
        L = self.L(P0, P1)
        Ls, ds = self.dlt[k]
        d = float(np.interp(L, Ls, ds)) if len(Ls) > 1 else 0.0
        R = F @ self.F0.T
        D = np.eye(4); D[:3, :3] = R; D[:3, 3] = O + F[:, 0] * d - R @ self.P00
        return D


def _ad(g, k):
    return f"{g} / {k}"


class Unite:
    """Ünite 1 kinematiği (ü2 = TC · D · TC⁻¹)."""

    def __init__(self):
        self.gR, self.gK, self.g1 = MU.unite("H1750"), MU.unite("katlı"), MU.unite("H1000")
        g = self.gR
        self.parca = {_ad(gr, k): a for gr, d in g.items() for k, a in d.items()}
        self.grup = {_ad(gr, k): gr for gr, d in g.items() for k in d}
        # --- X kolları: uç pimleri
        self.kollar = {}
        for kol in ("X kol-1", "X kol-2"):
            uc = {}
            for poz, gg in (("ref", self.gR), ("katlı", self.gK), ("H1000", self.g1)):
                a, b = merkez(gg[kol]["SD-PM-10 uç alt"]), merkez(gg[kol]["SD-PM-10 uç üst"])
                # P0 = A tarafı (y küçük)
                uc[poz] = (a, b) if a[1] < b[1] else (b, a)
            self.kollar[kol] = Kol(kol, {k: (self.gR[kol][k].V, {"katlı": self.gK[kol][k].V, "H1000": self.g1[kol][k].V})
                                         for k in self.gR[kol]}, uc, [1, 0, 0])
        # A tarafı ucu A iç mi A dış mı? (kol-1: alt A dış; kol-2: üst A iç)
        # --- bacaklar: alt burç merkezi + üst uç (yerlestir P1)
        Hn = H_REF
        for bac, y in (("bacak A", P.DK1_B / 2), ("bacak B", P.PALET_W - P.DK1_B / 2)):
            yk = y if bac == "bacak A" else YB_K - P.DK1_B / 2
            uc = {"ref": (np.array([MU.KUL_X, y, P.Z_KULAK_BACAK]), np.array([P.KL_DUGUM_X, y, Hn - 57.0])),
                  "katlı": (np.array([MU.KUL_X, yk, P.Z_KULAK_BACAK]),
                            np.array([MU.KUL_X + P.BK1_KACIK, yk, P.Z_KULAK_BACAK + P.BC_KATLI]))}
            self.kollar[bac] = Kol(bac, {k: (self.gR[bac][k].V, {"katlı": self.gK[bac][k].V}) for k in self.gR[bac]},
                                   uc, [0, 1, 0], P.BK1_KACIK, [1.0, 0, 0])
        # --- yatay kol: uç burçları
        uc = {}
        for poz, gg in (("ref", self.gR), ("katlı", self.gK)):
            uc[poz] = (merkez(gg["yatay kol"]["SD-BK-01-1 burç (A)"]), merkez(gg["yatay kol"]["SD-BK-01-1 burç (B)"]))
        self.kollar["yatay kol"] = Kol("yatay kol", {k: (self.gR["yatay kol"][k].V, {"katlı": self.gK["yatay kol"][k].V})
                                                     for k in self.gR["yatay kol"]}, uc, [0, 1, 0])
        self.uc = {k: v.uclar for k, v in self.kollar.items()}
        self.Dk = {n: kabsch(self.parca[n].V, self.gK[gr][n.split(" / ", 1)[1]].V)[0] for n, gr in self.grup.items()}

    # ---------- durum → D
    def D(self, s):
        """s: dict — ins (3,), yB, zA, zB, pinA, pinB, penA, penB, kol (P0,P1), bacA (P0,P1), bacB (P0,P1)."""
        out = {}
        ins = oteleme(s.get("ins", np.zeros(3)))
        dy = s["yB"] - DY_MAX         # ref'e göre (ref: dy = DY_MAX)
        zA, zB = s["zA"] - DZ_MAX, s["zB"] - DZ_MAX
        for n, gr in self.grup.items():
            k = n.split(" / ", 1)[1]
            if gr in ("A",):
                D = np.eye(4)
            elif gr == "pim A":
                D = oteleme([s.get("pinA", 0.0) * P.PM1_STROK if not k.endswith(" 4") else 0.0, 0, 0])
            elif gr in ("iç boru A", "başlık A"):
                D = oteleme([0, 0, zA])
            elif gr == "B":
                D = oteleme([0, dy, 0])
            elif gr == "pim B":
                D = oteleme([s.get("pinB", 0.0) * P.PM1_STROK if not k.endswith(" 4") else 0.0, dy, 0])
            elif gr in ("iç boru B", "başlık B"):
                D = oteleme([0, dy, zB])
            elif gr == "pençe":
                ucB = k.startswith("B ")
                D = oteleme([0, dy if ucB else 0.0, 0])
                if "tırnak" in k:
                    D = oteleme([-PENCE_GERI * (1 - s["penB" if ucB else "penA"]), 0, 0]) @ D
            elif gr in ("X kol-1", "X kol-2"):
                if s.get("xpin_katli") and "SD-PM-13" in k:
                    D = self.Dk[n]          # katlı kilit pimi: katlı modeldeki deliğinde (kesin)
                else:
                    D = self.kollar[gr].D(k, *self.x_uclar(gr, s))
            elif gr in ("bacak A", "bacak B", "yatay kol"):
                key = {"bacak A": "bacA", "bacak B": "bacB", "yatay kol": "kol"}[gr]
                D = self.kollar[gr].D(k, *s[key])
            else:
                raise KeyError(gr)
            out[n] = ins @ D
        return out

    def x_uclar(self, kol, s):
        """X uç pimleri: A tarafı (A dış alt / A iç üst), B tarafı (B dış alt / B iç üst)."""
        P0, P1 = (np.array(v, float) for v in self.uc[kol]["ref"])
        dy = s["yB"] - DY_MAX
        zA, zB = s["zA"] - DZ_MAX, s["zB"] - DZ_MAX
        A_ust = P0[2] > 500.0; B_ust = P1[2] > 500.0
        P0 = P0 + [0, 0, zA if A_ust else 0.0]
        P1 = P1 + [0, dy, zB if B_ust else 0.0]
        return P0, P1


def ikinci(Ds):
    return {n: TC @ D @ TCi for n, D in Ds.items()}


def dogrula():
    U = Unite()
    # katlı durumu: yB 0, zA = zB = 0, kol/bacak katlı uçları
    sk = {"yB": 0.0, "zA": 0.0, "zB": 0.0, "penA": 1, "penB": 1, "xpin_katli": True,
          "kol": U.uc["yatay kol"]["katlı"], "bacA": U.uc["bacak A"]["katlı"], "bacB": U.uc["bacak B"]["katlı"]}
    sr = {"yB": DY_MAX, "zA": DZ_MAX, "zB": DZ_MAX, "penA": 1, "penB": 1,
          "kol": U.uc["yatay kol"]["ref"], "bacA": U.uc["bacak A"]["ref"], "bacB": U.uc["bacak B"]["ref"]}
    for ad, s, g in (("katlı", sk, U.gK), ("H1750", sr, U.gR)):
        Ds = U.D(s); en = (0, "")
        for n, D in Ds.items():
            gr, k = n.split(" / ", 1)
            V = U.parca[n].V @ D[:3, :3].T + D[:3, 3]
            e = float(np.abs(V - g[gr][k].V).max())
            if e > en[0]:
                en = (e, n)
        print(ad, "en büyük konum hatası %.3f mm" % en[0], en[1])
    return U


if __name__ == "__main__":
    dogrula()

#!/usr/bin/env python3
"""Gmsh (OCC) + CalculiX 2.21 ortak katı model FEA altyapısı (Deniz Arslan, 2026-12-10).

- Gövdeler gmsh OCC ile kurulur, `fragment` ile ortak arayüzler birleşir (temas eden yüzler bağlanır: pim ↔ delik).
  Temaslı olması gereken iki gövde arasında geometrik boşluk (ör. 0,02 mm) bırakılır ve CCX yüzey-yüzey temas çifti tanımlanır.
- C3D10 (ikinci derece tetra). Düğüm sırası gmsh → ccx: [0,1,2,3,4,5,6,7,9,8].
- Yükler: yüzey çekişi (traction) → ikinci derece üçgende tutarlı düğüm kuvveti (köşe 0, orta düğüm 1/3).
- Çıktı: .frd düğüm gerilmeleri (ccx ekstrapolasyonu, ortalamalı) → von Mises.
"""
import math, os, subprocess, re
import numpy as np
import gmsh

E_ST, NU_ST = 210000.0, 0.3
CCX_YUZ = {1: (0, 1, 2), 2: (0, 3, 1), 3: (1, 3, 2), 4: (2, 3, 0)}   # C3D10 yüz → köşe indisleri
GM2CCX = [0, 1, 2, 3, 4, 5, 6, 7, 9, 8]
TEMAS_TIP = os.environ.get("SD_TEMAS_TIP", "NODE TO SURFACE")   # 12-10: yüzey-yüzey 98k yay → spooles hatası
SOLVER = os.environ.get("SD_CCX_SOLVER", "")   # ör. ", SOLVER=PARDISO"


class Ag:
    """gmsh modelinden çıkarılmış ağ."""

    def __init__(self):
        gmsh.model.mesh.renumberNodes()
        tags, xyz, _ = gmsh.model.mesh.getNodes()
        self.nid = tags.astype(int)
        self.X = xyz.reshape(-1, 3)
        self.idx = {int(t): i for i, t in enumerate(self.nid)}
        self.vol_el = {}     # hacim tag → (eid dizisi, düğüm dizisi Nx10 ccx sırası)
        eid0 = 1
        for (dim, vt) in gmsh.model.getEntities(3):
            et, etags, enodes = gmsh.model.mesh.getElements(3, vt)
            for t, tg, nd in zip(et, etags, enodes):
                if t != 11:
                    raise RuntimeError(f"beklenmeyen eleman tipi {t}")
                conn = nd.reshape(-1, 10).astype(int)[:, GM2CCX]
                ids = np.arange(eid0, eid0 + len(conn)); eid0 += len(conn)
                self.vol_el[vt] = (ids, conn)
        self.n_el = eid0 - 1
        self._yuz = None

    def yuz_harita(self):
        if self._yuz is None:
            self._yuz = {}
            for vt, (ids, conn) in self.vol_el.items():
                for e, c in zip(ids, conn):
                    for f, (a, b, d) in CCX_YUZ.items():
                        key = tuple(sorted((c[a], c[b], c[d])))
                        self._yuz.setdefault(key, []).append((vt, int(e), f))
        return self._yuz

    def yuzey_ucgen(self, stag):
        """Yüzey varlığı → (N×6 düğüm) ikinci derece üçgenler."""
        et, etags, enodes = gmsh.model.mesh.getElements(2, stag)
        out = []
        for t, nd in zip(et, enodes):
            if t == 9:
                out.append(nd.reshape(-1, 6).astype(int))
        return np.vstack(out) if out else np.zeros((0, 6), int)

    def eleman_yuzleri(self, stags, hacim=None):
        """Yüzey varlıkları → [(eid, 'S#')]; hacim verilirse yalnız o hacmin elemanları."""
        h = self.yuz_harita(); out = []
        for s in stags:
            for tri in self.yuzey_ucgen(s):
                for vt, e, f in h.get(tuple(sorted(tri[:3])), []):
                    if hacim is None or vt in hacim:
                        out.append((e, f))
        return out

    def dugumler(self, stags):
        s = set()
        for t in stags:
            nd, _ = gmsh.model.mesh.getNodes(2, t, includeBoundary=True)[:2]
            s.update(int(x) for x in nd)
        return sorted(s)

    def cekis_yuk(self, stags, fonk):
        """fonk(xyz merkez, alan) → kuvvet vektörü (N) bu üçgene; orta düğümlere 1/3'er (tutarlı yük)."""
        F = {}
        for s in stags:
            for tri in self.yuzey_ucgen(s):
                P = self.X[[self.idx[n] for n in tri[:3]]]
                A = 0.5 * np.linalg.norm(np.cross(P[1] - P[0], P[2] - P[0]))
                f = np.asarray(fonk(P.mean(0), A), float)
                for n in tri[3:]:
                    F[n] = F.get(n, 0) + f / 3
        return F

    def alanlar(self, stags):
        out = []
        for s in stags:
            for tri in self.yuzey_ucgen(s):
                P = self.X[[self.idx[n] for n in tri[:3]]]
                out.append((P.mean(0), 0.5 * np.linalg.norm(np.cross(P[1] - P[0], P[2] - P[0]))))
        return out


def yuzey_sec(vols, kosul):
    """Hacimlerin sınır yüzeylerinden kosul(bbox, com) sağlayanlar."""
    out = set()
    for v in vols:
        for d, s in gmsh.model.getBoundary([(3, v)], oriented=False, combined=False):
            bb = gmsh.model.getBoundingBox(2, s)
            com = gmsh.model.occ.getCenterOfMass(2, s)
            if kosul(bb, com):
                out.add(s)
    return sorted(out)


def inp_yaz(yol, ag, sabit_dugum, yukler, temaslar=(), rijit=None, ek_dugum=None, ekstra=""):
    """yukler: {dugum: F(3)}; temaslar: [(ad, slave[(e,f)], master[(e,f)])];
    rijit: (nset dugum listesi, ref_id, rot_id, F(3), M(3))."""
    with open(yol, "w") as f:
        f.write("*HEADING\nSmartDeck DD-L8 FEA (Deniz Arslan)\n*NODE\n")
        for t, x in zip(ag.nid, ag.X):
            f.write(f"{t},{x[0]:.6f},{x[1]:.6f},{x[2]:.6f}\n")
        if rijit:
            for nid_, p in rijit["ek"]:
                f.write(f"{nid_},{p[0]:.6f},{p[1]:.6f},{p[2]:.6f}\n")
        for vt, (ids, conn) in ag.vol_el.items():
            f.write(f"*ELEMENT, TYPE=C3D10, ELSET=V{vt}\n")
            for e, c in zip(ids, conn):
                f.write(f"{e}," + ",".join(str(x) for x in c) + "\n")
        f.write("*ELSET, ELSET=TUM\n" + "\n".join(f"V{vt}" for vt in ag.vol_el) + "\n")
        f.write(f"*MATERIAL, NAME=S355\n*ELASTIC\n{E_ST},{NU_ST}\n*SOLID SECTION, ELSET=TUM, MATERIAL=S355\n")
        f.write("*NSET, NSET=SABIT\n" + "\n".join(str(n) for n in sabit_dugum) + "\n")
        f.write("*BOUNDARY\nSABIT,1,3,0.\n")
        for ad, sl, ma in temaslar:
            f.write(f"*SURFACE, NAME={ad}S, TYPE=ELEMENT\n" + "".join(f"{e},S{s}\n" for e, s in sl))
            f.write(f"*SURFACE, NAME={ad}M, TYPE=ELEMENT\n" + "".join(f"{e},S{s}\n" for e, s in ma))
            f.write(f"*CONTACT PAIR, INTERACTION=SI, TYPE={TEMAS_TIP}\n{ad}S,{ad}M\n")
        if temaslar:
            f.write("*SURFACE INTERACTION, NAME=SI\n*SURFACE BEHAVIOR, PRESSURE-OVERCLOSURE=LINEAR\n1.e5,0.1,0.01\n")
        if rijit:
            f.write("*NSET, NSET=RIJ\n" + "\n".join(str(n) for n in rijit["nset"]) + "\n")
            f.write(f"*RIGID BODY, NSET=RIJ, REF NODE={rijit['ref']}, ROT NODE={rijit['rot']}\n")
        f.write(ekstra)
        f.write("*STEP" + (", INC=200" if temaslar else "") + "\n*STATIC" + SOLVER + "\n" + ("0.25,1.,1.e-5,0.25\n" if temaslar else "") )
        f.write("*CLOAD\n")
        for n, F in yukler.items():
            for k in range(3):
                if abs(F[k]) > 1e-9:
                    f.write(f"{n},{k + 1},{F[k]:.6e}\n")
        if rijit:
            for k in range(3):
                f.write(f"{rijit['ref']},{k + 1},{rijit['F'][k]:.6e}\n{rijit['rot']},{k + 1},{rijit['M'][k]:.6e}\n")
        f.write("*NODE FILE\nU\n*EL FILE\nS\n")
        if temaslar:
            f.write("*CONTACT FILE\nCDIS,CSTR\n")
        f.write("*END STEP\n")


def ccx_kos(yol_inp, cpu=2):
    is_ = yol_inp[:-4]
    env = dict(os.environ, OMP_NUM_THREADS=str(cpu), CCX_NPROC_EQUATION_SOLVER=str(cpu))
    r = subprocess.run(["ccx", "-i", os.path.basename(is_)], cwd=os.path.dirname(yol_inp), env=env,
                       capture_output=True, text=True)
    if "Job finished" not in r.stdout:
        raise RuntimeError("ccx başarısız:\n" + r.stdout[-3000:] + r.stderr[-2000:])
    return r.stdout


def frd_oku(yol):
    """Son artımın DISP ve STRESS bloklarını oku → {nid: u(3)}, {nid: s(6)}."""
    U, S = {}, {}
    blok = None
    with open(yol) as f:
        for ln in f:
            if ln.startswith(" -4"):
                ad = ln.split()[1]
                blok = ad if ad in ("DISP", "STRESS") else None
                cur = {} if blok else None
                if blok == "DISP":
                    U = cur
                elif blok == "STRESS":
                    S = cur
                continue
            if blok and ln.startswith(" -1"):
                n = int(ln[3:13])
                vals = [float(ln[13 + 12 * i:25 + 12 * i]) for i in range((len(ln.rstrip()) - 13) // 12)]
                cur[n] = np.array(vals)
            elif ln.startswith(" -3"):
                blok = None
    return U, S


def von_mises(s):
    sx, sy, sz, txy, tyz, tzx = s[:6]
    return math.sqrt(0.5 * ((sx - sy) ** 2 + (sy - sz) ** 2 + (sz - sx) ** 2) + 3 * (txy ** 2 + tyz ** 2 + tzx ** 2))


def hacim_dugum(ag, vt):
    return set(np.unique(ag.vol_el[vt][1]).tolist())

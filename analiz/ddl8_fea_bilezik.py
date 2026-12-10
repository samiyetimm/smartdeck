#!/usr/bin/env python3
"""DD-L8 v0.2 oturak bileziği SD-DD-04 + ped + dikme üst parçası — Gmsh + CalculiX katı FEA (Deniz Arslan, 2026-12-10,
İ-42 burulma / ped bölgesi).

Geometri (Emre v0.2 BİLGİ 12-10; cad/parametreler.py; köşe A montaj koordinatı, topuk (−11, −10), H = 1750 konumu):
  Dikme L80×8 keskin köşe, z 1400…1810 (bilezik altından 165 mm); S-levhada Ø10,5 delikler y 40, K-64 → z 1465/1590/1715.
  Bilezik C: dış duvar t3 x −14,5…−11,5, iç duvar t2,5 x −2,5…0 (y −1,5…74,5), gövde t3 y 71,5…74,5, z H−185…H−10;
    gövdede x −10,5…−7 yarığı z H−85…H−10 (v0.2, kısa uç üst lama geçişi) → C halkası üstte açık.
  Ped t10: 80×80 (x −2,5…77, y −0,5…77) + uzun kenar uzantısı (x 69,5…142, y −6…20), z H−10…H; L çevresinde 0,5 boşluk.
  Bilezik dili (kısa uç, P düzlemi) x −7…−3, y 74…144, z H−95…H−10: X kısa lama pimi (y 84, z H−45), UB-01 kulak pimi (y 130, z H−29,5).
  Ped kulağı (uzun kenar, P düzlemi) y −6…−2, x 70…142, z H−95…H−10: X uzun lama pimi (x 82, z H−45), UB-02 pimi (x 128, z H−29,5).
  Bilezik pimleri 2 × Ø10 (modelde Ø10,5 dolu, BAĞLI) eksen x, y 40, z H−35 / H−160.
Duvar ↔ S-levha 0,5 mm boşluk; iki sınır model (temas yerine):
  "serbest": boşluk açık, yük yalnız pimlerden (pimler eksenel de taşır — x yönü kuvvette gerçekçi değil, üst sınır pim/duvar);
  "bagli"  : duvar iç yüzleri S-levhaya bağlı (boşluk kapalı, kayma yok — dikme/duvar için rijit sınır).
Yükler (ddl8_fea_yuk_v02.json, köşe-yerel): ped üst yüzü (F + z H+60 kolundan moment), delik yüzeylerine pim kuvvetleri.
Sınır: z 1400 ankastre. Ağ: bilezik kutusunda h 2,5 / 1,5, uzak 10, C3D10.
Çalıştırma: python3 analiz/ddl8_fea_bilezik.py kaba|ince [n_lc] [serbest|bagli|ikisi]
"""
import json, math, os, sys, time
import numpy as np
import gmsh
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fea_ortak as fo

FY = 350.0
H = 1750.0
TX, TY = -11.0, -10.0
Z0, ZT = 1400.0, 1810.0
ZA, ZB = H - 185.0, H - 10.0
KOK = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(KOK, "sonuclar", "fea")
IS = os.path.join(OUT, "is_bilezik")
os.makedirs(IS, exist_ok=True)
AG = {"kaba": 4.2, "ince": 3.8}
V02A = os.environ.get("SD_V02A", "1") == "1"   # Emre v0.2a (K-68): L biçimli iç kovan
V02B = os.environ.get("SD_V02B", "1") == "1"   # Emre v0.2b (643e9cd): kulak y −6…0 t6 + x 69…70 köprü (sürekli gövde)
DELIK_Z = [1465.0, 1590.0, 1715.0]
PIM_YUK = {  # ad: (merkez, eksen, uzunluk aralığı)
    "dil_kisa": ((-7.0, 84.0, H - 45), 0, (-7.0, -3.0)),
    "ub01": ((-7.0, 130.0, H - 29.5), 0, (-7.0, -3.0)),
    "uzun": ((82.0, -6.0, H - 45), 1, (-6.0, -2.0)),
    "ub02": ((128.0, -6.0, H - 29.5), 1, (-6.0, -2.0)),
}


def kutu(occ, x0, x1, y0, y1, z0, z1):
    return occ.addBox(x0, y0, z0, x1 - x0, y1 - y0, z1 - z0)


def geometri(varyant):
    occ = gmsh.model.occ
    a = kutu(occ, TX, TX + 8, TY, TY + 80, Z0, ZT); b = kutu(occ, TX, TX + 80, TY, TY + 8, Z0, ZT)
    L, _ = occ.fuse([(3, a)], [(3, b)])
    hol = [(3, occ.addCylinder(TX - 1, 40.0, z, 10, 0, 0, 5.25)) for z in DELIK_Z]
    if V02A:   # K-68: L-levhada da delik kolonu x 40
        hol += [(3, occ.addCylinder(40.0, TY - 1, z, 0, 10, 0, 5.25)) for z in DELIK_Z]
    L, _ = occ.cut(L, hol)
    # bilezik (iç duvar x −2,5…0; "bagli" varyantında duvarlar S-levhaya kadar uzatılır → boşluk kapalı)
    dx0, dx1 = (-14.5, -11.0) if varyant == "bagli" else (-14.5, -11.5)
    ix0 = -3.0 if varyant == "bagli" else -2.5
    p = [kutu(occ, dx0, dx1, TY, 74.5, ZA, ZB), kutu(occ, ix0, 0.0, -1.5, 74.5, ZA, ZB),
         kutu(occ, -14.5, 0.0, 71.5, 74.5, ZA, ZB),
         kutu(occ, -2.5, 77.0, -0.5, 77.0, H - 10, H), kutu(occ, 69.5, 142.0, -6.0, 20.0, H - 10, H),
         kutu(occ, -7.0, -3.0, 74.0, 144.0, H - 95, H - 10), kutu(occ, 70.0, 142.0, -6.0, -2.0, H - 95, H - 10)]
    if V02A:   # K-68 (Emre v0.2a): L-levha iç duvarı t1,5 y −1,5…0, x 0…69 (bagli: y −2'ye kadar, L-levhaya yapışık)
        p.append(kutu(occ, -0.5, 69.0, -2.0 if varyant == "bagli" else -1.5, 0.0, ZA, ZB))
    if V02B:
        p.append(kutu(occ, 69.0, 142.0, -6.0, 0.0, H - 95, H - 10))      # kulak t6 + köprü (birleşik gövde)
    B, _ = occ.fuse([(3, p[0])], [(3, q) for q in p[1:]])
    yarik = kutu(occ, -10.5, -7.0, 71.0, 75.0, H - 85, H - 9)
    # L çevresi 0,5 boşluk (ped ve bilezik L'den ayrık); "bagli"da duvar yüzleri S-levha yüzlerine değer
    Loff1 = kutu(occ, TX - 0.5, TX + 8.5, TY - 0.5, TY + 80.5, ZA - 1, H + 1)
    Loff2 = kutu(occ, TX - 0.5, TX + 80.5, TY - 0.5, TY + 8.5, ZA - 1, H + 1)
    if varyant == "bagli":
        Loff1 = kutu(occ, TX, TX + 8, TY - 0.5, TY + 80.5, ZA - 1, H + 1)   # x yönünde boşluk yok
        if V02A:
            Loff1 = kutu(occ, TX, TX + 8, TY, TY + 80.5, ZA - 1, H + 1)
            Loff2 = kutu(occ, TX, TX + 80.5, TY, TY + 8, ZA - 1, H + 1)
    deliks = [(3, occ.addCylinder(c[0] - (2 if ax == 0 else 0), c[1] - (2 if ax == 1 else 0), c[2],
                                  10 if ax == 0 else 0, 10 if ax == 1 else 0, 0, 5.25)) for c, ax, _ in PIM_YUK.values()]
    B, _ = occ.cut(B, [(3, yarik), (3, Loff1), (3, Loff2)] + deliks)
    pims = [(3, occ.addCylinder(-14.5, 40.0, H - dz, 14.5, 0, 0, 5.25)) for dz in (35.0, 160.0)]
    if V02A:
        pims += [(3, occ.addCylinder(40.0, TY, H - dz, 0, 10.0, 0, 5.25)) for dz in (35.0, 160.0)]
    occ.synchronize()
    occ.fragment(L + B, pims)
    occ.synchronize()
    return [t for d, t in gmsh.model.getEntities(3)]


def agla(h):
    f = gmsh.model.mesh.field
    f.add("Box", 1)
    for k, v in dict(VIn=h, VOut=14.0, XMin=-16, XMax=145, YMin=-12, YMax=146, ZMin=ZA - 15, ZMax=H + 2, Thickness=25).items():
        f.setNumber(1, k, v)
    f.setAsBackgroundMesh(1)
    for k, v in (("Mesh.MeshSizeExtendFromBoundary", 0), ("Mesh.MeshSizeFromPoints", 0), ("Mesh.MeshSizeFromCurvature", 0),
                 ("Mesh.ElementOrder", 2), ("Mesh.HighOrderOptimize", 1), ("Mesh.Algorithm3D", 10)):
        gmsh.option.setNumber(k, v)
    gmsh.model.mesh.generate(3)


def kos(lcs, ad_ag, varyant):
    gmsh.initialize(); gmsh.option.setNumber("General.Terminal", 0); gmsh.model.add("blz")
    vols = geometri(varyant); agla(AG[ad_ag]); ag = fo.Ag()
    sabit = ag.dugumler(fo.yuzey_sec(vols, lambda bb, c: abs(bb[2] - Z0) < 1e-6 and abs(bb[5] - Z0) < 1e-6))
    ped_ust = fo.yuzey_sec(vols, lambda bb, c: abs(bb[2] - H) < 1e-6 and abs(bb[5] - H) < 1e-6 and bb[0] < 0)
    delik_yuz = {}
    for ad, (c, ax, (u0, u1)) in PIM_YUK.items():
        def kos_(bb, com, c=c, ax=ax):
            o = [i for i in range(3) if i != ax]
            return (bb[ax + 3] - bb[ax] <= 6.51 and abs(com[o[0]] - c[o[0]]) < 0.5 and abs(com[o[1]] - c[o[1]]) < 0.5
                    and max(bb[o[0] + 3] - bb[o[0]], bb[o[1] + 3] - bb[o[1]]) < 11)
        delik_yuz[ad] = fo.yuzey_sec(vols, kos_)
        assert delik_yuz[ad], f"delik yüzeyi bulunamadı: {ad}"
    ped_al = ag.alanlar(ped_ust)
    A_ped = sum(a for _, a in ped_al); cp = sum(p * a for p, a in ped_al) / A_ped
    Ixx = sum(a * (p[1] - cp[1]) ** 2 for p, a in ped_al); Iyy = sum(a * (p[0] - cp[0]) ** 2 for p, a in ped_al)
    X = ag.X
    # sınıflar
    sinif = {}
    for v in vols:
        bb = gmsh.model.getBoundingBox(3, v)
        s = "pim" if (bb[3] - bb[0] < 16 and bb[5] - bb[2] < 12) else ("dikme" if bb[2] < Z0 + 1 else "bilezik")
        for n in fo.hacim_dugum(ag, v):
            sinif.setdefault(n, set()).add(s)
    yuk_d = {k: [ag.alanlar([s]) for s in v] for k, v in delik_yuz.items()}
    nn = len(ag.nid)
    # delik çevresi bölgesi (tekil yatak): bilezik pimleri + yük pimleri
    pim_eks = [((TX - 4, 40.0, H - dz), 0) for dz in (35.0, 160.0)] + [((TX - 4, 40.0, z), 0) for z in DELIK_Z] + \
              [(c, ax) for c, ax, _ in PIM_YUK.values()]
    d_pim = np.full(len(X), 1e9)
    for p, ax in pim_eks:
        dv = X - np.array(p); dv[:, ax] = 0; d_pim = np.minimum(d_pim, np.linalg.norm(dv, axis=1))
    keskin = ((np.abs(X[:, 0] - (TX + 8)) < 0.6) & (np.abs(X[:, 1] - (TY + 8)) < 0.6))
    yuk_def = {}
    for ad in delik_yuz:
        yuk_def[ad] = delik_yuz[ad]
    gmsh_y = {ad: s for ad, s in delik_yuz.items()}
    # tutarlı yükleri gmsh kapanmadan hazırla
    hazir = []
    for lc in lcs:
        F_ped = np.array(lc["ped_F"]); M_ped = np.array(lc["ped_M"])
        def ped_f(p, A, F=F_ped, M=M_ped):
            fz = (M[0] * (p[1] - cp[1]) / Ixx - M[1] * (p[0] - cp[0]) / Iyy) * A
            return F * A / A_ped + np.array([0, 0, fz])
        Y = ag.cekis_yuk(ped_ust, ped_f)
        for ad, kk in (("dil_kisa", "dil_kisa_F"), ("uzun", "uzun_F"), ("ub01", "ub01_F"), ("ub02", "ub02_F")):
            Fp = np.array(lc.get(kk, [0, 0, 0]), float)
            if np.linalg.norm(Fp) < 1e-6:
                continue
            Atot = sum(a for s in delik_yuz[ad] for _, a in ag.alanlar([s]))
            for n, f in ag.cekis_yuk(delik_yuz[ad], lambda p, A, Fp=Fp, Atot=Atot: Fp * A / Atot).items():
                Y[n] = Y.get(n, 0) + f
        hazir.append((lc, Y))
    gmsh.finalize()
    sonuc = []
    for lc, Y in hazir:
        ad = f"blz_{'v02b_' if V02B else ('v02a_' if V02A else '')}{varyant}_{ad_ag}_{lc['etiket']}"
        yol = os.path.join(IS, ad + ".inp")
        fo.inp_yaz(yol, ag, sabit, Y)
        t0 = time.time(); fo.ccx_kos(yol)
        U, S = fo.frd_oku(yol[:-4] + ".frd")
        ids = np.array([n for n in S if n in ag.idx]); vals = np.array([fo.von_mises(S[n]) for n in ids])
        ii = np.array([ag.idx[n] for n in ids]); dp = d_pim[ii]; ks = keskin[ii]
        sd = np.array(["dikme" in sinif.get(n, ()) for n in ids]); sb = np.array(["bilezik" in sinif.get(n, ()) for n in ids])
        zz = X[ii, 2]
        def mx(mask):
            if not mask.any():
                return None, None
            j = np.argmax(np.where(mask, vals, -1)); return round(float(vals[j]), 1), [round(float(v), 1) for v in X[ii[j]]]
        r = dict(lc=lc["etiket"], ag=ad_ag, varyant=varyant, dugum=nn, sure_s=round(time.time() - t0, 1))
        r["vM_tum"], r["yer_tum"] = mx(np.ones(len(vals), bool))
        r["vM_dikme_nom"], r["yer_dikme_nom"] = mx(sd & ~sb & (dp > 9.25) & ~ks & (zz > Z0 + 40))
        r["vM_dikme_delik"], r["yer_dikme_delik"] = mx(sd & (dp <= 9.25))
        r["vM_bilezik_nom"], r["yer_bilezik_nom"] = mx(sb & ~sd & (dp > 9.25))
        r["vM_bilezik_delik"], r["yer_bilezik_delik"] = mx(sb & (dp <= 9.25))
        r["vM_dikme_alt_kesit"], _ = mx(sd & (zz > Z0 + 60) & (zz < Z0 + 120) & ~ks)
        r["u_ped_max_mm"] = round(max(float(np.linalg.norm(U[n][:3])) for n in U), 3)
        for k in [k for k in r if k.startswith("vM_")]:
            r["S_" + k[3:]] = round(FY / r[k], 2) if r[k] else None
        sonuc.append(r); print(json.dumps(r, ensure_ascii=False), flush=True)
    return sonuc


def main():
    ag_ = sys.argv[1] if len(sys.argv) > 1 else "kaba"
    n_lc = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    vs = {"ikisi": ["serbest", "bagli"]}.get(sys.argv[3] if len(sys.argv) > 3 else "ikisi", [sys.argv[3] if len(sys.argv) > 3 else "serbest"])
    js = json.load(open(os.path.join(OUT, "ddl8_fea_yuk_v02.json")))
    lcs = []
    sec_ = js["bilezik_secim"][:n_lc]
    if os.environ.get("SD_LC"):
        sec_ = [r for r in sec_ if os.environ["SD_LC"] in r["lc"]]
    for r in sec_:
        r = dict(r); w = r["lc"].split()
        r["etiket"] = f"H{r['H']}_{w[0]}{w[-1] if w[-1] in '+−' else ''}{w[1] if 'K2b' in w[0] else ''}{w[-1] if 'K2b' in w[0] else ''}".replace("−", "m")
        lcs.append(r)
    out = []
    for v in vs:
        out += kos(lcs, ag_, v)
    json.dump(dict(lcs=lcs, sonuc=out), open(os.path.join(OUT, f"ddl8_fea_bilezik_{'v02b_' if V02B else ('v02a_' if V02A else 'v02_')}{ag_}.json"), "w"), ensure_ascii=False, indent=1, default=lambda o: o.tolist() if hasattr(o, "tolist") else str(o))


if __name__ == "__main__":
    main()

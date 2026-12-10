#!/usr/bin/env python3
"""DD-L8 orta katlanma eki SD-DD-01/02 yarım bindirme — Gmsh + CalculiX katı FEA (Deniz Arslan, 2026-12-10, İ-38).

Geometri (cad/parametreler.py, Emre v0.1 = v0.2 ek değişmedi): keskin köşe L80×80×8, topuk (−11, −10).
Bindirme z 680…800: alt parça (SD-DD-01) iç 4 mm'yi (x > −7 ve y > −6), üst parça (SD-DD-02) dış 4 mm'yi tutar.
Pimler Ø10 (delik Ø10,5; modelde Ø10,5 dolu, iki parçaya BAĞLI — boşluk ezilmesi el hesabında, EN 1993-1-8 T3.4):
  S-levhada eksen x, y 40, z 700 / 780; L-levhada eksen y, x 30, z 700 / 780  (4 pim).
Arayüzler: bindirme düzlemleri (x = −7, y = −6) 0,02 mm boşluk + sürtünmesiz yüzey-yüzey temas (ccx penaltı).
Omuzlar (z 680 / 800) 0,5 mm boşluk, TEMAS YOK (muhafazakâr: eksenel kuvvet de pimlerden geçer; tolerans garanti değil).
Model: dikme parçası z 500…1000; alt uç ankastre (z 500), üst uç rijit gövde (ref düğüm ağırlık merkezinde) ile
çerçeveden gelen kesit kuvvetleri (ddl8_fea_yuk.json, z 740 kesiti → üst uca taşınmış). Karşılaştırma: aynı yük, eksiz tam L.
Ağ: iki yoğunluk (ek bölgesi h 2,5 / 1,5 mm; uzak 8 mm), C3D10.
Çalıştırma: python3 analiz/ddl8_fea_ek.py [kaba|ince|hepsi]
"""
import json, math, os, sys, time
import numpy as np
import gmsh
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fea_ortak as fo

FY = 350.0
TX, TY = -11.0, -10.0
A_, T_ = 80.0, 8.0
Z0, Z1 = 500.0, 1000.0
EK0, EK1 = 680.0, 800.0
PIM_Z = (700.0, 780.0)
BAGLI = os.environ.get("SD_EK_BAGLI", "0") == "1"   # bindirme yüzleri bağlı (G = 0, fragment birleştirir): rijit üst sınır
G = 0.0 if BAGLI else 0.02           # temas boşluğu
TEMAS = os.environ.get("SD_TEMAS", "0") == "1"   # 12-10: ccx temas (98k yay) spooles hatası → varsayılan TEMASSIZ (pimler her şeyi taşır), girişim raporlanır
GO = 0.5           # omuz boşluğu
KOK = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(KOK, "sonuclar", "fea")
IS = os.path.join(OUT, "is_ek")
os.makedirs(IS, exist_ok=True)
AG = {"kaba": 3.0, "ince": 2.0, "orta": 2.5}


def L_kutu(occ, z0, z1):
    a = occ.addBox(TX, TY, z0, T_, A_, z1 - z0)
    b = occ.addBox(TX, TY, z0, A_, T_, z1 - z0)
    v, _ = occ.fuse([(3, a)], [(3, b)])
    return v


def geometri(ekli=True):
    occ = gmsh.model.occ
    if not ekli:
        v = L_kutu(occ, Z0, Z1)
        pims = []
    else:
        alt = L_kutu(occ, Z0, EK1 - GO)
        # alt: dış 4 mm (x < −7 ya da y < −6) z 680…800 alınır; temas boşluğu G
        k1 = occ.addBox(TX - 1, TY - 1, EK0, 4 + G + 1, A_ + 2, 200)
        k2 = occ.addBox(TX - 1, TY - 1, EK0, A_ + 2, 4 + G + 1, 200)
        alt, _ = occ.cut(alt, [(3, k1), (3, k2)])
        ust = L_kutu(occ, EK0 + GO, Z1)
        k3 = occ.addBox(TX + 4, TY + 4, EK0, A_, A_, EK1 - EK0)
        ust, _ = occ.cut(ust, [(3, k3)])
        pims = []
        for z in PIM_Z:
            pims.append(occ.addCylinder(TX, 40.0, z, T_, 0, 0, 5.25))
            pims.append(occ.addCylinder(30.0, TY, z, 0, T_, 0, 5.25))
        v = alt + ust
    occ.synchronize()
    tum, harita = occ.fragment(v, [(3, p) for p in pims])
    occ.synchronize()
    return [t for d, t in gmsh.model.getEntities(3)]


def agla(h, ekli):
    gmsh.model.mesh.field.add("Box", 1)
    for k, val in dict(VIn=h, VOut=10.0, XMin=TX - 1, XMax=TX + A_ + 1, YMin=TY - 1, YMax=TY + A_ + 1,
                       ZMin=EK0 - 40, ZMax=EK1 + 40, Thickness=40).items():
        gmsh.model.mesh.field.setNumber(1, k, val)
    gmsh.model.mesh.field.setAsBackgroundMesh(1)
    gmsh.option.setNumber("Mesh.MeshSizeExtendFromBoundary", 0)
    gmsh.option.setNumber("Mesh.MeshSizeFromPoints", 0)
    gmsh.option.setNumber("Mesh.MeshSizeFromCurvature", 0)
    gmsh.option.setNumber("Mesh.ElementOrder", 2)
    gmsh.option.setNumber("Mesh.HighOrderOptimize", 1)
    gmsh.option.setNumber("Mesh.Algorithm3D", 10)
    gmsh.model.mesh.generate(3)


def kos(lcs, ad_ag, ekli=True):
    h = AG[ad_ag]
    gmsh.initialize(); gmsh.option.setNumber("General.Terminal", 0)
    gmsh.model.add("ek")
    vols = geometri(ekli)
    agla(h, ekli)
    ag = fo.Ag()
    alt_yuz = fo.yuzey_sec(vols, lambda bb, c: abs(bb[2] - Z0) < 1e-6 and abs(bb[5] - Z0) < 1e-6)
    ust_yuz = fo.yuzey_sec(vols, lambda bb, c: abs(bb[2] - Z1) < 1e-6 and abs(bb[5] - Z1) < 1e-6)
    sabit = ag.dugumler(alt_yuz)
    rij = ag.dugumler(ust_yuz)
    temas = []
    if ekli and not BAGLI:
        # hacimleri sınıflandır: pimler (küçük), alt (z min 420), üst
        cls = {}
        for v in vols:
            bb = gmsh.model.getBoundingBox(3, v)
            cls[v] = "pim" if bb[5] - bb[2] < 12 else ("alt" if bb[2] < Z0 + 1 else "ust")
        alt = [v for v in vols if cls[v] == "alt"]; ust = [v for v in vols if cls[v] == "ust"]
        # temas yüzeyleri: alt iç parça yüzü x = −7+G (y −6…70) ve y = −6+G ; üst dış parça iç yüzü x = −7, y = −6
        def duz(vlist, eks, val):
            k = {"x": (0, 3), "y": (1, 4)}[eks]
            return fo.yuzey_sec(vlist, lambda bb, c: abs(bb[k[0]] - val) < 1e-4 and abs(bb[k[1]] - val) < 1e-4
                                and bb[2] > EK0 - 1 and bb[5] < EK1 + 1)
        sx_alt = duz(alt, "x", TX + 4 + G); sx_ust = duz(ust, "x", TX + 4)
        sy_alt = duz(alt, "y", TY + 4 + G); sy_ust = duz(ust, "y", TY + 4)
        temas = [("TX", ag.eleman_yuzleri(sx_alt, alt), ag.eleman_yuzleri(sx_ust, ust)),
                 ("TY", ag.eleman_yuzleri(sy_alt, alt), ag.eleman_yuzleri(sy_ust, ust))]
        for ad, s, m in temas:
            assert len(s) > 0 and len(m) > 0, f"temas yüzeyi boş: {ad}"
        # temas yüzü düğümleri (girişim kontrolü için): alt x = −7+G / üst x = −7, aynı y-z konumu
        tem_dug = dict(xa=ag.dugumler(sx_alt), xu=ag.dugumler(sx_ust), ya=ag.dugumler(sy_alt), yu=ag.dugumler(sy_ust))
        if not TEMAS:
            temas = []
    nn = len(ag.nid)
    xc, yc = 11.973 + TX, 13.973 + TY       # keskin L ağırlık merkezi (topuktan 22,97; ddl8_cerceve gross xc−k…)
    # NOT: ddl8_cerceve köşe-yerel xc/yc (11,97; 13,97) iç yüz referanslı (x = −k−t ...). Montaj koordinatına:
    xc, yc = TX + 22.95, TY + 22.95
    ref, rot = int(ag.nid.max()) + 1, int(ag.nid.max()) + 2
    sonuc = []
    # hacim → düğüm sınıfı (son işlem)
    dug_sinif = {}
    for v in vols:
        bb = gmsh.model.getBoundingBox(3, v)
        s = "pim" if bb[5] - bb[2] < 12 else ("alt" if bb[2] < Z0 + 1 else "ust")
        if not ekli:
            s = "L"
        for n in fo.hacim_dugum(ag, v):
            dug_sinif.setdefault(n, set()).add(s)
    pim_eks = [((TX, 40.0, z), 0) for z in PIM_Z] + [((30.0, TY, z), 1) for z in PIM_Z]
    X = ag.X
    # pim deliği çevresi bölgesi (r ≤ 5,25 + 2 mm): yatak bölgesi → ayrı raporlanır
    d_pim = np.full(len(X), 1e9)
    for p, ax in pim_eks:
        p = np.array(p); dvec = X - p; dvec[:, ax] = 0
        r = np.linalg.norm(dvec, axis=1)
        mask = np.abs((X - p)[:, ax] - T_ / 2) <= T_ / 2 + 0.1
        d_pim = np.where(mask, np.minimum(d_pim, r), d_pim)
    ic_kose = (np.abs(X[:, 0] - (TX + T_)) < 0.6) & (np.abs(X[:, 1] - (TY + T_)) < 0.6)   # keskin iç köşe çizgisi (tekil)
    gmsh.finalize()
    for lc in lcs:
        F = np.array(lc["ek_F"], float); M740 = np.array(lc["ek_M"], float)
        Mtop = M740 + np.cross(np.array([0, 0, 740.0 - Z1]), F)
        ad = f"ek_{('bagli' if BAGLI else 'ekli') if ekli else 'tamL'}_{ad_ag}_{lc['etiket']}"
        yol = os.path.join(IS, ad + ".inp")
        fo.inp_yaz(yol, ag, sabit, {}, temaslar=temas,
                   rijit=dict(nset=rij, ref=ref, rot=rot, ek=[(ref, (xc, yc, Z1)), (rot, (xc, yc, Z1))], F=F, M=Mtop))
        t0 = time.time()
        fo.ccx_kos(yol)
        U, S = fo.frd_oku(yol[:-4] + ".frd")
        vm = {n: fo.von_mises(s) for n, s in S.items() if n in ag.idx}
        ids = np.array(list(vm.keys())); vals = np.array(list(vm.values()))
        ii = np.array([ag.idx[n] for n in ids])
        zz = X[ii, 2]; dp = d_pim[ii]; ik = ic_kose[ii]
        bolge = (zz > EK0 - 40) & (zz < EK1 + 40)
        def mx(mask):
            if not mask.any():
                return None, None
            j = np.argmax(np.where(mask, vals, -1)); return float(vals[j]), [round(float(v), 1) for v in X[ii[j]]]
        r = dict(lc=lc["etiket"], ag=ad_ag, ekli=ekli, model=("bagli" if BAGLI else ("temas" if TEMAS else "temassiz")) if ekli else "tamL", dugum=nn, sure_s=round(time.time() - t0, 1))
        r["vM_ek_tum"], r["yer_ek_tum"] = mx(bolge)
        r["vM_ek_pim_disi"], r["yer_ek_pim_disi"] = mx(bolge & (dp > 7.25) & ~ik)
        r["vM_pim_yatak"], r["yer_pim_yatak"] = mx(bolge & (dp <= 7.25))
        r["vM_uzak"], r["yer_uzak"] = mx((zz > 560) & (zz < 620) & ~ik)
        # nominal: pim deliği çevresi 1 t (r ≤ 9,25) ve omuz köşeleri (z 680,5 / 799,5 ± 4) dışı — tekil noktalar hariç
        nom = bolge & (dp > 9.25) & ~ik & (np.abs(zz - (EK0 + GO)) > 4) & (np.abs(zz - (EK1 - GO)) > 4)
        r["vM_ek_nominal"], r["yer_ek_nominal"] = mx(nom)
        r["S_ek_nominal"] = round(FY / r["vM_ek_nominal"], 2) if r["vM_ek_nominal"] else None
        r["vM_ek_p99"] = float(np.percentile(vals[bolge], 99.5))
        r["vM_ic_kose"], _ = mx(bolge & ik)
        if ekli and not BAGLI:     # bindirme yüzlerinde girişim (temassız modelde): alt yüz düğümünün x'i üst yüzünkini geçerse
            def gir(a, u_, k):
                Pa = np.array([X[ag.idx[n]] + U[n][:3] for n in a if n in U]); Pu = np.array([X[ag.idx[n]] + U[n][:3] for n in u_ if n in U])
                from scipy.spatial import cKDTree
                kk = [i for i in range(3) if i != k]
                tr = cKDTree(Pu[:, kk]); dd, j = tr.query(Pa[:, kk])
                return float(np.max(Pu[j, k] - Pa[:, k]))       # > 0: girişim (alt, üstün dış tarafına geçti)
            r["girisim_x_mm"] = round(gir(tem_dug["xa"], tem_dug["xu"], 0), 4)
            r["girisim_y_mm"] = round(gir(tem_dug["ya"], tem_dug["yu"], 1), 4)
        uref = U.get(rot); r["rot_ust_rad"] = [float(x) for x in uref] if uref is not None else None
        r["u_ust_mm"] = [float(x) for x in U.get(ref)] if ref in U else None
        for k in ("vM_ek_tum", "vM_ek_pim_disi", "vM_pim_yatak", "vM_uzak"):
            r["S_" + k[3:]] = round(FY / r[k], 2) if r[k] else None
        sonuc.append(r)
        print(json.dumps(r, ensure_ascii=False), flush=True)
    return sonuc


def main():
    sec = sys.argv[1] if len(sys.argv) > 1 else "hepsi"
    n_lc = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    tamL = (sys.argv[3] == "tamL") if len(sys.argv) > 3 else True
    js = json.load(open(os.path.join(OUT, "ddl8_fea_yuk_v02.json")))
    lcs = []
    for r in js["ek_secim"]:
        r = dict(r); r["etiket"] = f"H{r['H']}_{r['lc'].split()[0]}{r['lc'].split()[-1]}_{r['lc'].split()[-2] if 'uç' in r['lc'] else ''}".replace(" ", "")
        lcs.append(r)
    lcs = lcs[:n_lc]
    if os.environ.get("SD_LC"):
        lcs = [l for l in lcs if os.environ["SD_LC"] in l["etiket"]]
    out = []
    ags = ["kaba", "ince"] if sec == "hepsi" else [sec]
    for a in ags:
        out += kos(lcs, a, ekli=True)
    lcs = lcs[:n_lc]
    if tamL:
        out += kos(lcs, "kaba", ekli=False)
    yol = os.path.join(OUT, f"ddl8_fea_ek_{sec}{'_temas' if TEMAS else ''}{'_bagli' if BAGLI else ''}.json")
    json.dump(dict(lcs=[{k: v for k, v in l.items()} for l in lcs], sonuc=out), open(yol, "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()

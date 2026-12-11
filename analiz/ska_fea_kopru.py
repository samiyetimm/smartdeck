#!/usr/bin/env python3
"""SK-a İÇ R4 — Al iç dikme pencere köprüsü, Gmsh + CalculiX (Deniz Arslan, 2026-12-12; K-84/K-85).

Geometri: iç boru □68×t (Al 6082-T6), dış köşe r_o 6, iç r_i max(t−? , 2) (EN 755 ekstrüzyon, TAHMİN), segment z 0…260.
Pencere 24 × h (h 11,5, K-84), köşe R1. Yerleşim:
  "ayni" (K-85 seçim i): iki sütun AYNI yüzde (±y modelde; gerçekte ±x), sütun merkezleri x = −13 (sıra A) / +13 (sıra B),
          ara şerit 2 mm; sıra A pencere üst kenarları z = 100 + 40k, sıra B 20 mm kaydırılmış; iki karşı yüzde aynı.
  "farkli" (K-79 metni): sıra A ±y yüzlerinde x = 0; sıra B ±x yüzlerinde, 20 mm kaydırılmış.
Yük: kaçırma-1 — tek sürgü 11,42 kN, sıra A +y yüzündeki pencerenin (üst kenar z 140) düz üst yüzüne yukarı doğru düzgün
çekiş (sürgü burnunun bastığı yüz, 22 × t). Mesnet: boru üst ucu z 260 ankastre (yük iç borudan yukarı, başlığa gider).
Tek malzeme + kuvvet kontrollü doğrusal statik → gerilme E'den bağımsız (fea_ortak S355 E kartı kullanılır; yer
değiştirmeler 3 × olur, raporlanmaz). Çift arıza (18,11 kN) doğrusal ölçekle (× 1,586).
Değerlendirme: köprü bölgesi (pencere üstü z 140 … bir sonraki A penceresi altı, x sütun ± 14) von Mises p99 / p99,5 / max;
S_el = f_o / σ_p99 (akma başlangıcı); ayrıca köprü iki yan düzleminde ortalama kesme τ_ort ve S_τ = f_u/√3/1,25 / τ_ort
(el hesabındaki yırtılma ile aynı tanım; FEA'dan τ dağılımının paylaşımı).
Ağ: köprü kutusunda h kaba 1,2 / ince 0,85; uzak 5.  Çalıştırma: python3 analiz/ska_fea_kopru.py <ayni|farkli> <t> <kaba|ince>
"""
import json, math, os, sys, time
import numpy as np
import gmsh
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fea_ortak as fo

KOK = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(KOK, "sonuclar", "fea")
IS = os.path.join(OUT, "is_ska_kopru")
os.makedirs(IS, exist_ok=True)
B, RO = 68.0, 6.0
PB, PH, PR = 24.0, 11.5, 1.0
F = 11420.0
Z1 = 260.0
ZT = 140.0          # yüklenen pencere üst kenarı
AG = {"kaba": 1.2, "ince": 0.95}
XS = float(os.environ.get("SD_SUTUN", "13"))   # sütun merkezi |x| (ara şerit 2·XS − 24; K-86: 14 → 4 mm)
FO, FU = 250.0, 290.0


def boru(occ, t):
    ri = max(RO - t, 1.0)
    d = occ.addRectangle(-B / 2, -B / 2, 0, B, B, roundedRadius=RO)
    i = occ.addRectangle(-B / 2 + t, -B / 2 + t, 0, B - 2 * t, B - 2 * t, roundedRadius=ri)
    s, _ = occ.cut([(2, d)], [(2, i)])
    v = occ.extrude(s, 0, 0, Z1)
    return [x for x in v if x[0] == 3]


def pencere(occ, yuz, xc, zt, t):
    """yuz: '+y','-y','+x','-x'; xc: yüz üzerinde yatay merkez; zt: üst kenar."""
    r = occ.addRectangle(-PB / 2, zt - PH, 0, PB, PH, roundedRadius=PR)    # (u, z) düzleminde
    v = occ.extrude([(2, r)], 0, 0, t + 4)
    vol = [x for x in v if x[0] == 3]
    # yerel (u, z, w) → global: önce x-y düzlemindeki dikdörtgeni x–z düzlemine döndür
    occ.rotate(vol, 0, 0, 0, 1, 0, 0, math.pi / 2)        # (u, z, w) → (u, −w, z) ... y = −w
    # şimdi u→x, z→z, kalınlık y ∈ [−(t+4), 0]
    if yuz == "+y":
        occ.translate(vol, xc, B / 2 + 2, 0)
    elif yuz == "-y":
        occ.translate(vol, xc, -B / 2 + t + 2, 0)
    elif yuz in ("+x", "-x"):
        occ.rotate(vol, 0, 0, 0, 0, 0, 1, -math.pi / 2)    # y-yüzü → x-yüzü
        occ.translate(vol, (B / 2 + 2) if yuz == "+x" else (-B / 2 + t + 2), xc, 0)
    return vol


def geometri(yer, t):
    occ = gmsh.model.occ
    v = boru(occ, t)
    kes = []
    for zt in np.arange(60.0, Z1 - 30, 40.0):           # sıra A üst kenarları 60, 100, 140, 180, 220
        for yz in ("+y", "-y"):
            if yer == "ayni":
                kes += pencere(occ, yz, -XS, zt, t) + pencere(occ, yz, XS, zt + 20.0, t)
            else:
                kes += pencere(occ, yz, 0.0, zt, t)
        if yer == "farkli":
            for xz in ("+x", "-x"):
                kes += pencere(occ, xz, 0.0, zt + 20.0, t)
    v, _ = occ.cut(v, kes)
    occ.synchronize()
    return [t_ for d, t_ in gmsh.model.getEntities(3)]


def calistir(yer, t, ag_ad):
    xc = -XS if yer == "ayni" else 0.0
    h = AG[ag_ad]
    ad = f"ska_kopru_{yer}_t{t:g}_{ag_ad}" + (f"_s{XS:g}" if XS != 13.0 else "")
    gmsh.initialize(); gmsh.option.setNumber("General.Terminal", 0)
    gmsh.model.add(ad)
    vols = geometri(yer, t)
    fld = gmsh.model.mesh.field
    fld.add("Box", 1)
    for k, val in dict(VIn=h, VOut=5.0, XMin=xc - 16, XMax=xc + 16 if yer == "farkli" else 28, YMin=B / 2 - t - 1, YMax=B / 2 + 1,
                       ZMin=ZT - 18, ZMax=ZT + 48, Thickness=10).items():
        fld.setNumber(1, k, val)
    fld.setAsBackgroundMesh(1)
    for k, val in (("Mesh.MeshSizeExtendFromBoundary", 0), ("Mesh.MeshSizeFromPoints", 0), ("Mesh.MeshSizeFromCurvature", 0),
                   ("Mesh.ElementOrder", 2), ("Mesh.HighOrderOptimize", 1), ("Mesh.Algorithm3D", 10)):
        gmsh.option.setNumber(k, val)
    t0 = time.time()
    gmsh.model.mesh.generate(3)
    ag = fo.Ag()
    # yüklenen yüz: z = ZT düzlemi, +y duvarı, düz kısım
    yuk_yuz = fo.yuzey_sec(vols, lambda bb, c: abs(bb[2] - ZT) < 1e-3 and abs(bb[5] - ZT) < 1e-3 and bb[1] > B / 2 - t - 0.1
                           and abs(c[0] - xc) < 12.5)
    ust = fo.yuzey_sec(vols, lambda bb, c: abs(bb[2] - Z1) < 1e-3 and abs(bb[5] - Z1) < 1e-3)
    A = sum(a for _, a in ag.alanlar(yuk_yuz))
    Y = ag.cekis_yuk(yuk_yuz, lambda p, a: np.array([0, 0, F * a / A]))
    sabit = ag.dugumler(ust)
    inp = os.path.join(IS, ad + ".inp")
    fo.inp_yaz(inp, ag, sabit, Y)
    fo.ccx_kos(inp)
    U, S = fo.frd_oku(inp[:-4] + ".frd")
    # köprü bölgesi: z ZT…ZT+28,5, x sütun ±12+2, +y duvarı
    e1 = 40.0 - PH
    vm, vm_g, tau_ic, tau_dis = [], [], [], []
    for nid, s in S.items():
        x = ag.X[ag.idx[nid]]
        if x[1] < B / 2 - t - 1e-3:
            continue
        if ZT - 0.01 <= x[2] <= ZT + e1 + 0.01 and abs(x[0] - xc) <= PB / 2 + XS - 12.0:
            vm.append(fo.von_mises(s))
            if x[2] >= ZT + 3.0:          # köprü gövdesi (yük yüzünden ≥ 3 mm uzak; temas ezilme bölgesi hariç)
                vm_g.append(fo.von_mises(s))
        # kesme düzlemleri: x = xc ± 12 (pencere yan kenarlarının uzantısı), z köprü boyunca; τ_xz (ccx sırası xx yy zz xy yz zx)
        if ZT + 1 <= x[2] <= ZT + e1 - 1:
            if abs(x[0] - (xc + PB / 2)) < 0.6:
                tau_ic.append(abs(s[5]))
            if abs(x[0] - (xc - PB / 2)) < 0.6:
                tau_dis.append(abs(s[5]))
    vm = np.array(vm); vm_g = np.array(vm_g)
    r = dict(yerlesim=yer, t=t, ag=ag_ad, h=h, eleman=int(ag.n_el), dugum=len(ag.nid), A_yuk=round(A, 1),
             F_kN=F / 1e3, vm_max=round(float(vm.max()), 1), vm_p995=round(float(np.percentile(vm, 99.5)), 1),
             vm_p99=round(float(np.percentile(vm, 99)), 1), vm_p95=round(float(np.percentile(vm, 95)), 1),
             govde_vm_max=round(float(vm_g.max()), 1), govde_vm_p99=round(float(np.percentile(vm_g, 99)), 1),
             tau_ic_ort=round(float(np.mean(tau_ic)), 1) if tau_ic else None,
             tau_dis_ort=round(float(np.mean(tau_dis)), 1) if tau_dis else None,
             sure_s=round(time.time() - t0, 1))
    r["S_el_p99_kac1"] = round(FO / r["vm_p99"], 2)
    r["S_el_p99_cift"] = round(FO / (r["vm_p99"] * 18.11 / 11.42), 2)
    r["S_govde_p99_kac1"] = round(FO / r["govde_vm_p99"], 2)
    r["S_govde_p99_cift"] = round(FO / (r["govde_vm_p99"] * 18.11 / 11.42), 2)
    tmax = max(x for x in (r["tau_ic_ort"], r["tau_dis_ort"]) if x is not None)
    r["S_tau_kac1"] = round(FU / math.sqrt(3) / 1.25 / tmax, 2)
    r["S_tau_cift"] = round(r["S_tau_kac1"] * 11.42 / 18.11, 2)
    gmsh.finalize()
    json.dump(r, open(os.path.join(OUT, ad + ".json"), "w"), ensure_ascii=False, indent=1)
    print(json.dumps(r, ensure_ascii=False))
    return r


if __name__ == "__main__":
    calistir(sys.argv[1], float(sys.argv[2]), sys.argv[3])

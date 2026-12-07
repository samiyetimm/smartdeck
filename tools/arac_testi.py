"""Araç zinciri testi: build123d -> STEP -> yeniden okuma; gmsh -> CalculiX konsol kiriş vs el hesabı.
Çıkış kodu 0 = zincir çalışıyor. Kullanım: python3 tools/arac_testi.py"""
import re, subprocess, sys, tempfile, os
from build123d import Box, Cylinder, export_step, import_step
import gmsh

d = tempfile.mkdtemp(); ok = True
# 1) CAD + STEP
p = Box(100, 50, 20) - Cylinder(8, 20)
export_step(p, f"{d}/t.step"); v = import_step(f"{d}/t.step").volume
ref = 100*50*20 - 3.141592653589793*64*20
s = abs(v/ref-1) < 1e-6; ok &= s
print(f"[{'OK' if s else 'HATA'}] STEP: hacim {v:.1f} / beklenen {ref:.1f}")

# 2) FEA: 20x20x200 çelik konsol, uçta 100 N
L, a, P, E = 200., 20., 100., 210000.
gmsh.initialize(); gmsh.option.setNumber("General.Terminal", 0)
gmsh.model.occ.addBox(0, 0, 0, L, a, a); gmsh.model.occ.synchronize()
fs = [t for _, t in gmsh.model.getBoundary([(3, 1)], oriented=False)]
x = lambda t: gmsh.model.occ.getCenterOfMass(2, t)[0]
gmsh.model.addPhysicalGroup(3, [1], name="HACIM")
gmsh.model.addPhysicalGroup(2, [t for t in fs if abs(x(t)) < 1e-6], name="SABIT")
gmsh.model.addPhysicalGroup(2, [t for t in fs if abs(x(t)-L) < 1e-6], name="UC")
gmsh.option.setNumber("Mesh.MeshSizeMax", 4); gmsh.option.setNumber("Mesh.ElementOrder", 2)
gmsh.option.setNumber("Mesh.SaveGroupsOfNodes", 1); gmsh.model.mesh.generate(3)
gmsh.write(f"{d}/ag.inp"); n = len(gmsh.model.mesh.getNodesForPhysicalGroup(2, 3)[0]); gmsh.finalize()
t = open(f"{d}/ag.inp").read()   # gmsh yüzey elemanlarını (CPS6) da yazar; CalculiX için atılır
t = re.sub(r"\*ELEMENT, type=CPS6.*?(?=\*ELEMENT, type=C3D10)", "", t, flags=re.S)
t = re.sub(r"\*ELSET,ELSET=(SABIT|UC)\n.*?(?=\*ELSET|\*NSET)", "", t, flags=re.S)
open(f"{d}/ag.inp", "w").write(t)
open(f"{d}/k.inp", "w").write(f"""*INCLUDE,INPUT=ag.inp
*MATERIAL,NAME=CELIK
*ELASTIC
{E},0.3
*SOLID SECTION,ELSET=HACIM,MATERIAL=CELIK
*STEP
*STATIC
*BOUNDARY
SABIT,1,3,0
*CLOAD
UC,3,{-P/n}
*NODE PRINT,NSET=UC
U
*END STEP
""")
subprocess.run(["ccx", "k"], cwd=d, capture_output=True)
uz = [float(l.split()[3]) for l in open(f"{d}/k.dat") if re.match(r"\s+\d+(\s+\S+){3}\s*$", l)]
u = -sum(uz)/len(uz) if uz else float("nan")
el = P*L**3/(3*E*a**4/12) + P*L/(E/2.6*a*a*5/6)   # Timoshenko (eğilme + kayma)
s = abs(u/el-1) < 0.05; ok &= s
print(f"[{'OK' if s else 'HATA'}] FEA: uç sehim {u:.5f} mm / el hesabı {el:.5f} mm ({100*(u/el-1):+.2f} %)")
sys.exit(0 if ok else 1)

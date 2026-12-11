"""Telefonda döndürülebilir 3B görüntüleyici için GLB üretici (Selin, 2026-12-07).
Her gece güncel montajdan pozisyon başına bir GLB yazar: cad/cikti/web3d/<poz>.json ({"glb": base64}) + model.json (kütle/özet).
Parça adı = GLB düğüm adı ("grup / parça no"), renk = modeldeki malzeme/kademe rengi. Z yukarı → glTF Y yukarı.
Çalıştır (repo kökünden): python3 cad/web3d.py && python3 cad/kurulum_anim.py
DD-L8 ince dış dikme (Emre 2026-12-09): python3 cad/web3d.py --varyant DD-L8 → cad/cikti/web3d/DD-L8/{H1750,H1000,katli,model}.json
(varsayılan davranış değişmez; DD-L8'in kurulum animasyonu henüz yok, kurulum.json paket B'den kalır).
build123d'ye geçilen parçalar geldiğinde aynı arayüzle (ad, V, T, renk) eklenir; görüntüleyici değişmez."""
import base64, json, os, sys, datetime
import numpy as np
import trimesh

CAD = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, CAD); sys.path.insert(0, os.path.join(CAD, "parcalar"))
import parametreler as P
import montaj as M
import montaj_X as MX
import montaj_urun as MU

OUT = os.path.join(CAD, "cikti", "web3d")
ZUP = trimesh.transformations.rotation_matrix(-np.pi / 2, [1, 0, 0])  # z-yukarı → y-yukarı


def _mesh(a, ad):
    m = trimesh.Trimesh(vertices=np.asarray(a.V, float), faces=np.asarray(a.T, np.int64), process=True)
    rgba = (np.r_[np.clip(a.renk, 0, 1), 1.0] * 255).astype(np.uint8)
    # tek renkli PBR malzeme (vertex rengi yerine) → küçük dosya
    m.visual = trimesh.visual.TextureVisuals(
        material=trimesh.visual.material.PBRMaterial(baseColorFactor=rgba, metallicFactor=0.35, roughnessFactor=0.55))
    return m


def sahne(gruplar, paletler):
    s = trimesh.Scene()
    for i, a in enumerate(paletler):
        s.add_geometry(_mesh(a, a.ad), node_name=f"EUR palet / {a.ad} #{i}", geom_name=f"palet{i}")
    for g, d in gruplar.items():
        for k, a in d.items():
            s.add_geometry(_mesh(a, k), node_name=f"{g} / {k}", geom_name=f"{g}/{k}")
    s.apply_transform(ZUP)
    return s


def main_ddl8():
    import montaj_DDL8 as MD
    out = os.path.join(OUT, "DD-L8"); os.makedirs(out, exist_ok=True)
    pozlar = {}
    for poz, ad in [("H1000", "DD-L8 açık en alçak (H1000)"), ("H1750", "DD-L8 açık en yüksek (H1750)"), ("katlı", "DD-L8 tek ünite katlı (3 modül)")]:
        g, pal = MD.web3d_gruplar(poz)
        dosya = "katli" if poz == "katlı" else poz
        glb = trimesh.exchange.gltf.export_glb(sahne(g, pal))
        json.dump({"bicim": "glb-base64", "glb": base64.b64encode(glb).decode()}, open(os.path.join(out, f"{dosya}.json"), "w"))
        pozlar[dosya] = {"ad": ad, "parca": sum(len(d) for d in g.values()), "kb": os.path.getsize(os.path.join(out, f"{dosya}.json")) // 1024}
        print(poz, pozlar[dosya])
    ozet = {"tarih": datetime.date.today().isoformat(), "varyant": "DD-L8", "pozlar": pozlar,
            "ozet_dosyasi": "cad/cikti/DD-L8/ozet_DDL8.json"}
    b = os.path.join(CAD, "web3d_bilgi.json")
    if os.path.exists(b):
        ozet.update(json.load(open(b)))
    json.dump(ozet, open(os.path.join(out, "model.json"), "w"), ensure_ascii=False, indent=1)


def main_sk(varyant="SK-a", yer="B"):
    """Senkron teleskop konsepti (Emre 2026-12-11, KONSEPT/TASLAK): python3 cad/web3d.py --varyant SK-a [--yer A|B]
    → cad/cikti/web3d/SK-a-<IC|DIS>/{H1750,H1000,katli,model}.json (H1000 dosyası = H1010 pozu, 20 mm ızgarası)."""
    sys.path.insert(0, os.path.join(CAD, "konsept_senkron"))
    import _ks as K
    import calistir as C
    M = C.KONSEPT[varyant]
    etiket = {"A": "İÇ", "B": "DIŞ"}[yer]
    out = os.path.join(OUT, f"{varyant}-{ {'A': 'IC', 'B': 'DIS'}[yer] }"); os.makedirs(out, exist_ok=True)
    pozlar = {}
    for dosya, H, katli, ad in (("H1000", K.H_ALT, False, f"{varyant} {etiket} açık en alçak (H{int(K.H_ALT)})"),
                                ("H1750", K.H_UST, False, f"{varyant} {etiket} açık en yüksek (H1750)"),
                                ("katli", K.H_ALT, True, f"{varyant} {etiket} tek ünite katlı")):
        if katli:
            ogeler = M.unite(H, yer, katli=True)[0]; pal = []
        else:
            ogeler = C.set_(M, H, yer)[0]; pal = K.palet(0.0, "alt") + K.palet(H + K.P.PALET_H, "üst")
        g = {}
        for e in ogeler:
            g.setdefault(e.grup, {})[e.ad] = C.ag(e)
        glb = trimesh.exchange.gltf.export_glb(sahne(g, [C.ag(e) for e in pal]))
        json.dump({"bicim": "glb-base64", "glb": base64.b64encode(glb).decode()}, open(os.path.join(out, f"{dosya}.json"), "w"))
        pozlar[dosya] = {"ad": ad, "parca": len(ogeler), "kb": os.path.getsize(os.path.join(out, f"{dosya}.json")) // 1024}
        print(dosya, pozlar[dosya])
    ozet = {"tarih": datetime.date.today().isoformat(), "varyant": f"{varyant}-{etiket}", "pozlar": pozlar, "durum": "KONSEPT/TASLAK",
            "ozet_dosyasi": f"cad/cikti/{varyant}/{yer}/ozet.json"}
    json.dump(ozet, open(os.path.join(out, "model.json"), "w"), ensure_ascii=False, indent=1)


def main():
    if "--varyant" in sys.argv and sys.argv[sys.argv.index("--varyant") + 1].upper() == "DD-L8":
        return main_ddl8()
    if "--varyant" in sys.argv and sys.argv[sys.argv.index("--varyant") + 1].upper().startswith("SK-"):
        yer = sys.argv[sys.argv.index("--yer") + 1] if "--yer" in sys.argv else "B"
        return main_sk(sys.argv[sys.argv.index("--varyant") + 1].replace("sk", "SK"), yer)
    os.makedirs(OUT, exist_ok=True)
    pozlar = {}
    for poz, ad in [("H1000", "Açık en alçak (H1000)"), ("H1750", "Açık en yüksek (H1750)"), ("katlı", "Katlanmış ünite")]:
        H = MX.POZ[poz][0]
        if poz == "katlı":
            g = MU.unite(poz); pal = M.palet()
        else:
            g = MU.urun(poz); pal = M.palet() + M.palet(z_ust=H + P.DK3_KAPAK_T + P.PALET_H)
        dosya = "katli" if poz == "katlı" else poz
        # Yapıt sunucusu .glb servis etmiyor ve sayfa data: adreslerini engelliyor →
        # GLB baytları base64 olarak {"glb": ...} JSON'una konur; sayfa çözüp GLTFLoader.parse ile açar.
        glb = trimesh.exchange.gltf.export_glb(sahne(g, pal))
        json.dump({"bicim": "glb-base64", "glb": base64.b64encode(glb).decode()}, open(os.path.join(OUT, f"{dosya}.json"), "w"))
        n = sum(1 for d in g.values() for _ in d)
        pozlar[dosya] = {"ad": ad, "parca": n, "kb": os.path.getsize(os.path.join(OUT, f"{dosya}.json")) // 1024}
        print(poz, pozlar[dosya])
    ozet = {"tarih": datetime.date.today().isoformat(), "paket": P.PAKET, "pozlar": pozlar}
    yol = os.path.join(CAD, "cikti", "V2", "paketB", "ozet_paketB.md")
    if os.path.exists(yol):
        ozet["ozet_dosyasi"] = "cad/cikti/V2/paketB/ozet_paketB.md"
    b = os.path.join(CAD, "web3d_bilgi.json")   # her gece Selin günceller (durum + temel ölçüler)
    if os.path.exists(b):
        ozet.update(json.load(open(b)))
    json.dump(ozet, open(os.path.join(OUT, "model.json"), "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()

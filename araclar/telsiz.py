#!/usr/bin/env python3
"""SmartDeck ekip telsizi: ajanlar arası kısa mesaj kanalı.

Kayıt: iletisim/telsiz.jsonl (satır başına bir mesaj, yalnız eklenir; kilitli yazma).
Kullanım:
  python3 araclar/telsiz.py gonder --kimden mekanik-tasarim --kime yapisal-analiz --tur SORU "Dikme pim deliği kenar mesafesi en az kaç mm?"
  python3 araclar/telsiz.py cevap  --kimden yapisal-analiz --no 12 "e1 >= 45 mm (sartname §13)"
  python3 araclar/telsiz.py oku    --kime mekanik-tasarim          # bana gelen açık mesajlar + cevaplar
  python3 araclar/telsiz.py oku    --hepsi --bugun                  # bugünün tüm trafiği
  python3 araclar/telsiz.py acik                                    # cevapsız sorular (röle için)
Türler: SORU (cevap bekler), BILGI (duyuru), ACIL (işi durduran sorun; cevap bekler), KARAR (Baş Mühendis kararı).
Kime: rol adı ya da "herkes".
"""
import argparse, fcntl, json, os, sys
from datetime import datetime
from zoneinfo import ZoneInfo

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOSYA = os.path.join(KOK, "iletisim", "telsiz.jsonl")
ROLLER = {"arge-lideri", "bas-muhendis", "mekanik-tasarim", "yapisal-analiz", "malzeme-metalurji",
          "endustriyel-tasarim", "imalat-uretim", "kalite-test", "pazar-gereksinim", "sami", "herkes"}
TURLER = {"SORU", "BILGI", "ACIL", "KARAR", "CEVAP"}


ISIM = {
    "arge-lideri": "Selin Aydın",
    "bas-muhendis": "Kerem Yıldız",
    "mekanik-tasarim": "Emre Kaya",
    "yapisal-analiz": "Deniz Arslan",
    "malzeme-metalurji": "Elif Demir",
    "endustriyel-tasarim": "Zeynep Çelik",
    "imalat-uretim": "Burak Şahin",
    "kalite-test": "Ayşe Koç",
    "pazar-gereksinim": "Can Öztürk",
    "sami": "Sami",
    "herkes": "herkes",
}


def ad(r):
    return f"{ISIM.get(r, r)}"


def simdi():
    return datetime.now(ZoneInfo("Europe/Amsterdam"))


def oku_hepsi():
    if not os.path.exists(DOSYA):
        return []
    with open(DOSYA, encoding="utf-8") as f:
        return [json.loads(s) for s in f if s.strip()]


def ekle(kayit):
    os.makedirs(os.path.dirname(DOSYA), exist_ok=True)
    with open(DOSYA, "a+", encoding="utf-8") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        f.seek(0)
        no = sum(1 for s in f if s.strip()) + 1
        kayit = {"no": no, **kayit}
        f.seek(0, 2)
        f.write(json.dumps(kayit, ensure_ascii=False) + "\n")
        f.flush()
        fcntl.flock(f, fcntl.LOCK_UN)
    return kayit


def rol_kontrol(r):
    if r not in ROLLER:
        sys.exit(f"Bilinmeyen rol: {r}. Geçerli: {', '.join(sorted(ROLLER))}")


def yaz(m, cevaplar=None):
    ok = {"SORU": "?", "ACIL": "!", "BILGI": "i", "KARAR": "K", "CEVAP": ">"}[m["tur"]]
    print(f"[{m['no']:>4}] {m['zaman'][5:16]} {ok} {m['tur']:<5} {ad(m['kimden'])} → {ad(m['kime'])}: {m['metin']}")
    for c in cevaplar or []:
        print(f"         ↳ [{c['no']}] {ad(c['kimden'])}: {c['metin']}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a = p.add_subparsers(dest="komut", required=True)
    g = a.add_parser("gonder"); g.add_argument("--kimden", required=True); g.add_argument("--kime", required=True)
    g.add_argument("--tur", default="SORU"); g.add_argument("metin")
    c = a.add_parser("cevap"); c.add_argument("--kimden", required=True); c.add_argument("--no", type=int, required=True); c.add_argument("metin")
    o = a.add_parser("oku"); o.add_argument("--kime"); o.add_argument("--hepsi", action="store_true"); o.add_argument("--bugun", action="store_true")
    a.add_parser("acik")
    x = p.parse_args()

    if x.komut == "gonder":
        rol_kontrol(x.kimden); rol_kontrol(x.kime)
        tur = x.tur.upper()
        if tur not in TURLER - {"CEVAP"}:
            sys.exit(f"Tür: {sorted(TURLER - {'CEVAP'})}")
        m = ekle({"zaman": simdi().isoformat(timespec="seconds"), "kimden": x.kimden, "kime": x.kime, "tur": tur, "metin": x.metin.strip()})
        print(f"Gönderildi #{m['no']}")
    elif x.komut == "cevap":
        rol_kontrol(x.kimden)
        hepsi = oku_hepsi()
        soru = next((m for m in hepsi if m["no"] == x.no), None)
        if not soru:
            sys.exit(f"#{x.no} yok")
        m = ekle({"zaman": simdi().isoformat(timespec="seconds"), "kimden": x.kimden, "kime": soru["kimden"], "tur": "CEVAP", "metin": x.metin.strip(), "cevap_no": x.no})
        print(f"Cevaplandı #{x.no} → #{m['no']}")
    else:
        hepsi = oku_hepsi()
        cevap = {}
        for m in hepsi:
            if m["tur"] == "CEVAP":
                cevap.setdefault(m["cevap_no"], []).append(m)
        bugun = simdi().date().isoformat()
        for m in hepsi:
            if m["tur"] == "CEVAP":
                continue
            if x.komut == "acik":
                if m["tur"] in ("SORU", "ACIL") and m["no"] not in cevap:
                    yaz(m)
                continue
            if x.bugun and not m["zaman"].startswith(bugun):
                continue
            if x.hepsi or m["kime"] in (x.kime, "herkes") or m["kimden"] == x.kime:
                yaz(m, cevap.get(m["no"]))


if __name__ == "__main__":
    main()

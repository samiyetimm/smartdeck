"""SmartDeck — tüm ölçüler ve tasarım katsayıları (tek kaynak).

Birimler: mm, N, MPa, kg.  Kaynaklar ve TAHMİN etiketleri: docs/sartname.md
Bu dosya hem cad/geometri.py hem analiz/ scriptleri tarafından kullanılır.
"""

# --- Palet (EUR, EPAL) ---------------------------------------------------
PALET_L = 1200.0      # x, uzun kenar
PALET_W = 800.0       # y, kısa kenar
PALET_H = 144.0       # yükseklik

# --- Yük ve ivmeler (sartname §5) ------------------------------------------
G = 9.81
M_UST = 750.0         # kg, üst palet + yük (TAHMİN: palet dahil — SAMİ KARARI)
C_ILERI = 0.8         # EN 12195-1, karayolu
C_GERI = 0.5
C_YANAL = 0.5
C_YANAL_DEVRILME = 0.6
C_DUSEY = 1.0
PHI_DIN = 2.0         # düşey dinamik katsayı (Ahlbeck 1971, hava süsp.)
PHI_DIN_DUYARLILIK = 2.75  # yaprak yay
E_X = 200.0           # eksantriklik, mm (TAHMİN, kenar/6)
E_Y = 133.0
H_G_MIN = 500.0       # üst yük ağırlık merkezi, üst palet tahtası üstünden (TAHMİN)
MU_SURTUNME = 0.20    # ahşap–galvanizli çelik (TAHMİN)
F_FORKLIFT = 2000.0   # N, LC7a (TAHMİN)

# --- Emniyet hedefleri (CLAUDE.md) -----------------------------------------
SF_STATIK = 2.0
SF_BURKULMA = 3.0
UNITE_MAKS_KG = 12.0

# --- Malzeme ---------------------------------------------------------------
E_MOD = 210000.0      # MPa
NU = 0.3
G_MOD = E_MOD / (2 * (1 + NU))
RHO = 7.85e-6         # kg/mm3
FY_BORU = 350.0       # S350GD+Z275 (EN 10346)
FY_PIM = 340.0        # C45+N pim (TAHMİN, malzeme sertifikasıyla doğrulanacak)

# --- Yükseklik kademeleri (sartname §3.3) ----------------------------------
H_KADEMELER = [1000, 1125, 1250, 1375, 1500, 1625, 1750]
RENKLER = ["beyaz", "sarı", "turuncu", "kırmızı", "mavi", "yeşil", "siyah"]

# --- Perforasyon -----------------------------------------------------------
PERF_D = 10.5         # mm delik çapı (Ø10 pim + 0,5)
PERF_ADIM = 25.0      # mm delik adımı (dört yüzde aynı seviyede)

# --- Bağlantı detay sabitleri (V1 geometrisi) -------------------------------
Z_X_ALT = 100.0       # X çaprazın dikmeye alt bağlantı yüksekliği
DZ_X_UST = 60.0       # X çapraz üst bağlantısı tepe altından
Z_DIYAG_ALT = 150.0   # uzun kenar diyagonal kolun A dikmesine alt bağlantısı
K_MENTESE = 1.0e3     # Nmm/rad, pim mafsalı yay sabiti (sayısal, ~serbest)

# --- Sabit parça kütleleri (TAHMİN; BOM'da kesinleşecek) --------------------
EK_KUTLE_UNITE = {
    "L köşe pabucu 50x50x3, 300 mm (A dikmesi)": 0.70,
    "ayak taban plakaları 2x (100x80x3)": 0.38,
    "pimler + klipsler (~12 adet)": 0.60,
    "kol mafsal braketleri / kulaklar": 0.50,
    "durdurucu takozlar (üst palet tutma)": 0.30,
}


def teleskop(b, t, kademe, bindirme=150.0):
    """Teleskopik eleman tanımı: dış borudan içe doğru kesitler."""
    return {"b0": b, "t": t, "n": kademe, "bindirme": bindirme}


# --- Varyantlar --------------------------------------------------------------
# Her teleskopta kesitler dış boru b0'dan başlayıp her kademede 5 mm küçülür
# (ör. 40/35/30). t sabit. Böylece ortak boru ailesi kullanılır.
VARYANTLAR = {
    "V1": {
        "aciklama": "Şartname v1 başlangıç kesitleri: 2 kademeli dikme ve yatay kol, "
                    "3 kademeli X çapraz ve diyagonal kol. Tüm çubuklar boru (basınç alır).",
        "dikme": teleskop(40, 2.0, 2),
        "x_capraz": teleskop(30, 1.5, 3),
        "yatay_kol": teleskop(40, 2.0, 2),
        "diyag_kol": teleskop(35, 1.5, 3),
        "pim_kademe_d": 10.0,
        "pim_kol_d": 12.0,
    },
}

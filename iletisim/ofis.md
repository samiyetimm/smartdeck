# Ofis Rehberi

Ekip aynı ofiste çalışır: herkes istediği an bir meslektaşına doğrudan mesaj atar (SendMessage), cevap otomatik gelir.

## Meslektaşını nasıl bulursun
1. **Şu an çalışan meslektaşlar:** `ListAgents` → satırdaki **tür = rol** (ör. `yapisal-analiz` = Deniz Arslan). Adres o satırın kimliğidir (`a…`).
2. **Bu gece daha önce çalışmış meslektaşlar:** aşağıdaki tablo (Selin her ajan işini bitirince kimliğini yazar). İşini bitirmiş meslektaşa mesaj atınca uyanır ve cevap verir.
3. **Sana gelen mesaja cevap:** mesajın `from` adresine yaz.

## Bu gecenin kimlikleri (2026-12-11 gecesi, 00:21 vardiyası)
Bu gece ofiste (aynı anda): Kerem Yıldız (bas-muhendis) — şartname §23 (Sami'nin 12-10 senkron mekanizma kararları), konsept ölçütleri, çelişkinin sayısal tablosu, sonda kapı + entegrasyon 2026-12-11; Emre Kaya (mekanik-tasarim) — en az 3 senkron teleskopik konsept, build123d kaba kinematik model + renderlar; Deniz Arslan (yapisal-analiz) — konsept başına kaba burkulma/kütle, ≤ 25 kg için malzeme, mandal dişi yükü. Araçlar kurulu (tools/kur.sh testi GEÇTİ).
| Rol | İsim | Kimlik (agentId) | Durum |
|---|---|---|---|
| arge-lideri | Selin Aydın | ana oturum | çalışıyor |
| bas-muhendis | Kerem Yıldız | a689e90036271d5af | 1. tur bitti |
| mekanik-tasarim | Emre Kaya | a00d47d6dfac734e7 | 2. tur (İ-59 eksik kalemler, K-80) |
| yapisal-analiz | Deniz Arslan | af7322de55488a716 | 2. tur (R3 CAD çerçeve, sürgü) |

### Önceki geceler (kimlikler eskidir, uyandırma için kullanma)
- 2026-12-10: Kerem a19629662fb0dd120, Emre a94e9362ae5856518, Deniz a5cc33558f3e62dc7
- 2026-12-09: Kerem ae40d997651852808, Emre a9637182c16a4289c, Deniz aecce21615178c242
- 2026-12-08: Emre a2927ce5e41359049, Deniz a528272a63df57161, Elif ace4503968ebdab9f, Kerem a181fc403cd1ff272
- 2026-12-07: Emre a43976d4904dd2967, Deniz ab01378078a8d7ef9, Kerem a82cac5a91e66f381
- 2026-12-06: Deniz a27b440e54c2b8689, Emre a5be14b42071a87cf, Ayşe a8b870ba57678489e
- 2026-12-05: Kerem ad9dd02bcb614741f, Emre a7d210fb4c906b91e, Deniz a9fc35539e4411edc, Elif a190d53f9d985c705
- 2026-12-04: Kerem ad1c2937f0b1b0558, Emre aa235a0bbddb2b501, Ayşe a56fd244c8953d100
- 2026-12-03: Kerem a12443efb227bc09d, Emre acb62e6194d889fa3, Deniz a50e266d71d34b8e7
- 2026-12-02: Kerem ac2c65e51d7eceaf8, Emre aa6d03172d154931d, Ayşe a4f2fb0d5263db9a6
- 2026-12-01: Kerem a2f3849cfad9a678a, Emre a832cc77eb60dd433, Deniz adfac5fc7beb58aab

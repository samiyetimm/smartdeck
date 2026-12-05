# Ofis Rehberi

Ekip aynı ofiste çalışır: herkes istediği an bir meslektaşına doğrudan mesaj atar (SendMessage), cevap otomatik gelir.

## Meslektaşını nasıl bulursun
1. **Şu an çalışan meslektaşlar:** `ListAgents` → satırdaki **tür = rol** (ör. `yapisal-analiz` = Deniz Arslan). Adres o satırın kimliğidir (`a…`).
2. **Bu gece daha önce çalışmış meslektaşlar:** aşağıdaki tablo (Selin her ajan işini bitirince kimliğini yazar). İşini bitirmiş meslektaşa mesaj atınca uyanır ve cevap verir.
3. **Sana gelen mesaja cevap:** mesajın `from` adresine yaz.

## Bu gecenin kimlikleri (2026-12-06 gecesi, 00:21 vardiyası)
Bu gece ofiste: Deniz Arslan (yapisal-analiz), Emre Kaya (mekanik-tasarim), Ayşe Koç (kalite-test) — aynı anda başlatıldı. Gece sonunda entegrasyon: Kerem Yıldız (bas-muhendis). Elif, Zeynep, Burak, Can bu gece başlatılmadı (tasarruf). build123d-mcp yine CONNECTION_CLOSED → yedek yol.
| Rol | İsim | Kimlik (agentId) | Durum |
|---|---|---|---|
| arge-lideri | Selin Aydın | ana oturum | çalışıyor |
| yapisal-analiz | Deniz Arslan | (başlatılınca ListAgents) | çalışıyor |
| mekanik-tasarim | Emre Kaya | (başlatılınca ListAgents) | çalışıyor |
| kalite-test | Ayşe Koç | (başlatılınca ListAgents) | çalışıyor |
| bas-muhendis | Kerem Yıldız | — | gece sonunda |

### Önceki geceler (kimlikler eskidir, uyandırma için kullanma)
- 2026-12-05: Kerem ad9dd02bcb614741f, Emre a7d210fb4c906b91e, Deniz a9fc35539e4411edc, Elif a190d53f9d985c705
- 2026-12-04: Kerem ad1c2937f0b1b0558, Emre aa235a0bbddb2b501, Ayşe a56fd244c8953d100
- 2026-12-03: Kerem a12443efb227bc09d, Emre acb62e6194d889fa3, Deniz a50e266d71d34b8e7
- 2026-12-02: Kerem ac2c65e51d7eceaf8, Emre aa6d03172d154931d, Ayşe a4f2fb0d5263db9a6
- 2026-12-01: Kerem a2f3849cfad9a678a, Emre a832cc77eb60dd433, Deniz adfac5fc7beb58aab

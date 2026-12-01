# Ofis Rehberi

Ekip aynı ofiste çalışır: herkes istediği an bir meslektaşına doğrudan mesaj atar (SendMessage), cevap otomatik gelir.

## Meslektaşını nasıl bulursun
1. **Şu an çalışan meslektaşlar:** `ListAgents` → satırdaki **tür = rol** (ör. `yapisal-analiz` = Deniz Arslan). Adres o satırın kimliğidir (`a…`).
2. **Bu gece daha önce çalışmış meslektaşlar:** aşağıdaki tablo (Selin her ajan işini bitirince kimliğini yazar). İşini bitirmiş meslektaşa mesaj atınca uyanır ve cevap verir.
3. **Sana gelen mesaja cevap:** mesajın `from` adresine yaz.

## Bu gecenin kimlikleri (2026-12-02 gecesi, 00:21 vardiyası)
Bu gece ofiste: Kerem Yıldız (bas-muhendis), Emre Kaya (mekanik-tasarim), Ayşe Koç (kalite-test) — aynı anda başlatıldı. Deniz, Elif, Zeynep, Burak, Can bu gece başlatılmadı (tasarruf); Deniz'e gerekirse Kerem'in sorusu sonraki gece aktarılır. Sami'nin 3 kararı (rapor-2026-12-01) henüz cevaplanmadı → geçici varsayımlar sürer.
| Rol | İsim | Kimlik (agentId) | Durum |
|---|---|---|---|
| arge-lideri | Selin Aydın | ana oturum | bitti |
| bas-muhendis | Kerem Yıldız | ac2c65e51d7eceaf8 | bitti (entegrasyon yazıldı) |
| mekanik-tasarim | Emre Kaya | aa6d03172d154931d | bitti |
| kalite-test | Ayşe Koç | a4f2fb0d5263db9a6 | bitti |

### Önceki geceler (kimlikler eskidir, uyandırma için kullanma)
- 2026-12-01: Kerem a2f3849cfad9a678a, Emre a832cc77eb60dd433, Deniz adfac5fc7beb58aab

# Kurulum (bir kez yapılır)

1. **GitHub:** Özel (private) bir repo aç, örneğin `smartdeck`. Bu klasörün içeriğini oraya yükle.
2. **Python 3.12:** build123d'nin bağımlılıkları henüz Python 3.13+ desteklemiyor, bu yüzden 3.12 kullan.
3. **uv:** https://docs.astral.sh/uv/ adresinden kur. `build123d-mcp` bununla çalışır.
4. **Kütüphaneler:** repo klasöründe `pip install -r requirements.txt` komutunu çalıştır.
5. **CalculiX:** `ccx` programını kur.
   - Windows: bConverged ya da FreeCAD ile birlikte gelen ccx
   - macOS: `brew install calculix-ccx`
   - Linux: `sudo apt install calculix-ccx`
6. **FreeCAD:** teknik resimler (TechDraw) için kur.
7. **Claude Code:** kur ve repo klasöründe aç. `.mcp.json` sayesinde build123d-mcp otomatik tanınır.
8. **İlk komut:** Claude Code'a şunu yaz:
   > arge-lideri ile Faz 1'i başlat. Önce şartnameyi ve ilk build123d modelini çıkar.

## Gece çalışması
Repo GitHub'a yüklendikten sonra Claude'dan her gece çalışan zamanlanmış bir görev kurmasını iste. Görev repoda arge-lideri'ni çalıştırır, sonuçları commit eder ve sabah raporu telefonuna gönderir.

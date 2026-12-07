#!/bin/bash
# SmartDeck araç kurulumu (Selin, 2026-12-07). Her vardiya başında BİR KEZ çalıştır:
#   bash tools/kur.sh && python3 tools/arac_testi.py
# Gerekli: Claude Ayarlar > Yetenekler > "Dosya oluştururken interneti kullan" AÇIK (standart indirme siteleri yeterli).
# Kurulum başarısızsa vardiya yedek yolla (numpy katı ağ + matplotlib A3) devam eder ve raporda yazar.
set -u
pip install --break-system-packages -q -r "$(dirname "$0")/../requirements.txt" || { echo "KUR: pip BAŞARISIZ"; exit 1; }
if ! command -v ccx >/dev/null || ! ldconfig -p | grep -q libGLU.so.1; then
  (apt-get update -qq && DEBIAN_FRONTEND=noninteractive apt-get install -y -qq \
     libglu1-mesa libxcursor1 libxinerama1 libxft2 calculix-ccx) >/dev/null 2>&1 \
     || { echo "KUR: apt BAŞARISIZ (gmsh/ccx yok)"; exit 1; }
fi
echo "KUR: tamam"

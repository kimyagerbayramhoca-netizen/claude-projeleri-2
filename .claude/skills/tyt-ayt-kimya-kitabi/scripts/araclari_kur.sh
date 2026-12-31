#!/usr/bin/env bash
# Baskı araçlarını kurar: pikepdf, numpy, Pillow, poppler ve CMYK renk profilleri (colord-data).
# Yeniden çalıştırmak zararsızdır; kurulu olanı atlar.
set -u
APT="apt-get"; [ "$(id -u)" = 0 ] || APT="sudo apt-get"
export DEBIAN_FRONTEND=noninteractive
kur() { $APT install -y -q --no-install-recommends "$@" >/dev/null 2>&1 \
        || { $APT update -q >/dev/null 2>&1; $APT install -y -q --no-install-recommends "$@" >/dev/null 2>&1; }; }
if ! python3 -c 'import pikepdf, numpy, PIL' 2>/dev/null; then
  python3 -m pip install -q pikepdf numpy pillow >/dev/null 2>&1 \
    || python3 -m pip install -q --break-system-packages pikepdf numpy pillow
fi
command -v pdffonts >/dev/null || kur poppler-utils
[ -f /usr/share/color/icc/colord/FOGRA39L_coated.icc ] || kur colord-data
python3 -c 'import pikepdf, numpy, PIL; print("pikepdf", pikepdf.__version__, "· numpy", numpy.__version__, "· Pillow", PIL.__version__)' || exit 1
if ls /usr/share/color/icc/colord/FOGRA*.icc >/dev/null 2>&1; then
  echo "CMYK profilleri: $(cd /usr/share/color/icc/colord && ls FOGRA*.icc | tr '\n' ' ')"
else
  echo "UYARI: CMYK profili kurulamadı. baskiya_hazirla.py için --profil ile matbaanın ICC dosyasını ver."; exit 1
fi

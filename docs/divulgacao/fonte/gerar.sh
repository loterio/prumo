#!/bin/sh
# Gera as imagens de divulgação a partir de pecas.html com o Chrome sem janela.
# Uso: sh docs/divulgacao/fonte/gerar.sh   (precisa de internet para as fontes do Google)
set -eu
AQUI=$(cd "$(dirname "$0")" && pwd)
SAIDA="$AQUI/../imagens"
CHROME=${CHROME:-"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"}
mkdir -p "$SAIDA"

foto() { # peca largura altura arquivo
  "$CHROME" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 \
    --virtual-time-budget=8000 --window-size="$2,$3" \
    --screenshot="$SAIDA/$4" "file://$AQUI/pecas.html?peca=$1" >/dev/null 2>&1
  echo "ok $4"
}

foto capa 1280 640 capa.png
for n in 1 2 3 4 5 6 7 8; do foto "$n" 1080 1350 "carrossel-$n.png"; done

# PDF do carrossel (LinkedIn publica carrossel como documento)
"$CHROME" --headless=new --disable-gpu --no-pdf-header-footer \
  --print-to-pdf="$SAIDA/carrossel.pdf" "file://$AQUI/carrossel-pdf.html" >/dev/null 2>&1
echo "ok carrossel.pdf"

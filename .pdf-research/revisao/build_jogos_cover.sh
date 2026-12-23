#!/usr/bin/env bash
set -euo pipefail
ROOT=/opt/dgvibe-data/projects/site-como-catalogo-kam9
SRC="$ROOT/.pdf-research/revisao/jogos-crops"
OUT="$ROOT/.pdf-research/revisao/jogos-cover-build"
mkdir -p "$OUT"
cd "$OUT"

BOLD="DejaVu-Sans-Bold"
REG="DejaVu-Sans"
HEAD="URW-Gothic-Demi"

tw() { convert -font "$1" -pointsize "$2" label:"$3" -format '%w' info:; }

# Fundo creme com gradiente suave e trama de pontos
convert -size 16x16 xc:'#FBF4EA' -fill '#EFE1CD' -draw 'circle 2,2 2,3.1' "$OUT/dot.png"
convert -size 1600x1200 tile:"$OUT/dot.png" "$OUT/bg.png"
convert -size 1400x1400 radial-gradient:'rgba(246,211,170,0.55)-rgba(246,211,170,0)' "$OUT/glow.png"
convert "$OUT/bg.png" "$OUT/glow.png" -gravity southeast -compose over -composite "$OUT/bg.png"

# Círculo laranja e anéis decorativos
convert -size 1600x1200 xc:none \
  -fill none -stroke '#F8DFC5' -strokewidth 2 -draw 'circle 1170,610 1170,1005' \
  -stroke '#F4C596' -strokewidth 2 -draw 'circle 1170,610 1170,965' \
  -stroke none -fill '#F27618' -draw 'circle 1170,610 1170,925' \
  "$OUT/circle.png"
convert "$OUT/bg.png" "$OUT/circle.png" -composite "$OUT/base.png"

make_card() {
  local src=$1 w=$2 h=$3 b=$4 outer=$5 angle=$6 out=$7
  local cw=$((w + 2*b)) ch=$((h + 2*b)) ir=$((outer - 14))
  convert "$src" -resize "${w}x${h}^" -gravity center -extent "${w}x${h}" \
    \( -size "${w}x${h}" xc:black -fill white -draw "roundrectangle 0,0 $((w-1)),$((h-1)) $ir,$ir" \) \
    -alpha off -compose CopyOpacity -composite "$OUT/${out}-inner.png"
  convert -size "${cw}x${ch}" xc:white \
    \( -size "${cw}x${ch}" xc:black -fill white -draw "roundrectangle 0,0 $((cw-1)),$((ch-1)) $outer,$outer" \) \
    -alpha off -compose CopyOpacity -composite \
    -compose over "$OUT/${out}-inner.png" -geometry +$b+$b -composite "$OUT/${out}-flat.png"
  convert "$OUT/${out}-flat.png" -background none -rotate "$angle" \
    \( +clone -background '#4A2C14' -shadow 42x12+10+16 \) +swap -background none -layers merge +repage "$OUT/${out}.png"
}

place() {
  local file=$1 cx=$2 cy=$3
  local w h x y
  w=$(identify -format '%w' "$file")
  h=$(identify -format '%h' "$file")
  x=$((cx - w / 2))
  y=$((cy - h / 2))
  convert "$OUT/canvas.png" "$file" -gravity northwest -geometry +$x+$y -composite "$OUT/canvas.png"
}

make_card "$SRC/familia.png"   540 380 16 40 -4 family_card
make_card "$SRC/mala.png"      300 200 14 34  4 box_card
make_card "$SRC/tabuleiro_v4.png" 440 320 14 34 -3 board_card
make_card "$SRC/trio.png"      430 150 14 30  2 trio_card

cp "$OUT/base.png" "$OUT/canvas.png"
place "$OUT/family_card.png" 1020 380
place "$OUT/box_card.png"    1350 460
place "$OUT/board_card.png"  960 780
place "$OUT/trio_card.png"   1210 930

# Pontos e sinal decorativos
convert "$OUT/canvas.png" \
  -fill '#F5A75C' -draw 'circle 1505,560 1505,567' \
  -stroke '#EE6D1F' -strokewidth 3 -draw 'line 1470,1024 1494,1024 line 1482,1012 1482,1036' \
  "$OUT/canvas.png"

# Selo circular preto
convert -size 184x184 xc:none \
  -fill '#111111' -draw 'circle 92,92 92,176' \
  -fill none -stroke '#FFFFFF' -strokewidth 6 -draw 'circle 92,92 92,166' \
  -stroke none -gravity center \
  -fill '#F58220' -font "$HEAD" -pointsize 54 -annotate +0-14 '6' \
  -fill '#FFFFFF' -font "$BOLD" -pointsize 13 -annotate +0+32 'JOGOS EM 1' \
  "$OUT/badge.png"
convert "$OUT/canvas.png" "$OUT/badge.png" -gravity northwest -geometry +1324+104 -composite "$OUT/canvas.png"

# Etiqueta superior
kicker="LINHA PEDAGÓGICA  ·  GRUPO MOZZER"
kw=$(tw "$BOLD" 21 "$kicker")
pill_w=$((kw + 78))
convert "$OUT/canvas.png" \
  -fill '#FFFFFF' -draw "roundrectangle 90,236 $((90 + pill_w)),290 27,27" \
  -fill '#F27618' -draw 'circle 120,263 120,271' \
  -fill '#1A1A1A' -font "$BOLD" -pointsize 21 -gravity northwest -annotate +144+252 "$kicker" \
  "$OUT/canvas.png"

# Título
convert "$OUT/canvas.png" \
  -gravity northwest -font "$HEAD" -fill '#111111' -stroke '#111111' -strokewidth 2 -pointsize 132 -annotate +88+284 'Aprender' \
  -fill '#E8600C' -stroke '#E8600C' -annotate +88+420 'jogando.' \
  -stroke none -fill '#E8600C' -draw 'roundrectangle 92,612 190,620 4,4' \
  "$OUT/canvas.png"

# Texto de apoio
convert "$OUT/canvas.png" -gravity northwest -font "$REG" -fill '#2B2B2B' -pointsize 30 \
  -annotate +94+655 'Jogos de tabuleiro que desenvolvem' \
  -annotate +94+699 'raciocínio, estratégia e convivência' \
  -annotate +94+743 'na escola.' \
  "$OUT/canvas.png"

# Chips
chip_y=806
chip_h=52
chip_x=92
for label in 'TABULEIRO' 'ESTRATÉGIA' 'CONVIVÊNCIA'; do
  w=$(tw "$BOLD" 17 "$label")
  cw=$((w + 46))
  convert "$OUT/canvas.png" \
    -fill '#FFFFFF' -stroke '#E9D9C4' -strokewidth 2 -draw "roundrectangle $chip_x,$chip_y $((chip_x + cw)),$((chip_y + chip_h)) 26,26" \
    -stroke none -fill '#1A1A1A' -font "$BOLD" -pointsize 17 -gravity northwest -annotate +$((chip_x + 23))+$((chip_y + 15)) "$label" \
    "$OUT/canvas.png"
  chip_x=$((chip_x + cw + 14))
done

# Etiqueta preta e assinatura
convert "$OUT/canvas.png" \
  -fill '#111111' -draw 'roundrectangle 92,890 408,948 29,29' \
  -fill '#F27618' -draw 'circle 126,919 126,927' \
  -fill '#FFFFFF' -font "$BOLD" -pointsize 22 -gravity northwest -annotate +148+907 'GRUPO MOZZER' \
  -fill '#6B6259' -font "$BOLD" -pointsize 16 -annotate +438+913 'SELEÇÃO BLANC’IE' \
  "$OUT/canvas.png"

convert "$OUT/canvas.png" -strip -quality 92 "$ROOT/images/mozzer/jogos-cover.webp"
identify "$ROOT/images/mozzer/jogos-cover.webp"

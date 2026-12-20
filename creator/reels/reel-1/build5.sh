#!/bin/zsh
# Reel 1 v5: same as v4 on a plain dark background (no crayon texture)
cd "$(dirname "$0")"; B=bg/plain-1080x840.png
./ck src/IMG_7761.MOV $B frames5/ck 0.0 9.75 30 > probe/ck5.log 2>&1
./pages2 $B panels5 pages_flat/p*.jpg > probe/pages5.log 2>&1
./lap $B frames4/laptop frames5/lapP > probe/lap5.log 2>&1
node timeline5.mjs && ./compose4 timeline5.json out/reel-1-v5.mp4 2>&1 | grep -v warning | tail -1
ls frames5/ck | wc -l; ls panels5 | wc -l; ls frames5/lapP | wc -l

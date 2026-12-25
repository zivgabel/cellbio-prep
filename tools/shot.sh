#!/bin/bash
# full-page screenshots of docs pages, split into slices:  tools/shot.sh OUTDIR page.html [width] [height]
C="/c/Program Files/Google/Chrome/Application/chrome.exe"; O="$1"; P="$2"; W="${3:-820}"; H="${4:-14000}"
mkdir -p "$O"; R="$(cd "$(dirname "$0")/.." && pwd -W)"
"$C" --headless=new --disable-gpu --hide-scrollbars --user-data-dir="$(cygpath -w "$O")\\prof" --window-size=$W,$H --virtual-time-budget=5000 --screenshot="$(cygpath -w "$O")\\full.png" "file:///$R/docs/$P" >/dev/null 2>&1
python - "$(cygpath -w "$O")" <<'PY'
import sys
from PIL import Image
o=sys.argv[1]; a=Image.open(o+"/full.png").convert("RGB"); h=2000; n=(a.height+h-1)//h
for k in range(0,n,3):
    im=Image.new("RGB",(a.width*3,h),"white")
    for j in range(3):
        if k+j<n: im.paste(a.crop((0,(k+j)*h,a.width,min(a.height,(k+j+1)*h))),((2-j)*a.width,0))
    im.save(f"{o}/s{k//3}.jpg",quality=80)
print(a.size,n)
PY

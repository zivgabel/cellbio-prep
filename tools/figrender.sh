#!/bin/bash
# render figures with Blender (separate background process) into docs/img:  tools/figrender.sh [ch01-1 ch02 ...]
R="$(cd "$(dirname "$0")/.." && pwd -W)"; T="$(mktemp -d)"; mkdir -p "$R/docs/img"
"/c/Program Files/Blender Foundation/Blender 5.3/blender.exe" -b --factory-startup -P "$R/tools/blender/render.py" -- "$(cygpath -m "$T")" "$@" 2>&1 | grep -E "FIG|Error|error|File|line" 
python - "$(cygpath -m "$T")" "$R/docs/img" <<'PY'
import sys,glob,os
from PIL import Image
for p in glob.glob(sys.argv[1]+"/*.png"):
    q=os.path.join(sys.argv[2],os.path.basename(p)[:-4]+".webp"); Image.open(p).save(q,quality=86,alpha_quality=90,method=6); print(os.path.basename(q),os.path.getsize(q)//1024,"KB")
PY
rm -rf "$T"

#!/bin/bash
# usage: build.sh wN file.pptx  -> build, fix, validate, render contact sheets
S=${PPTX_SKILL:?set PPTX_SKILL to the pptx tools folder}; cd "$(dirname "$0")/$1" || exit 1
NODE_PATH=$(npm root -g) node build.js $S && python3 ../fixpp.py $2 && python3 $S/scripts/office/validate.py $2 | tail -1
rm -rf r; mkdir r; cp $2 r/d.pptx; cd r; python3 $S/scripts/office/soffice.py --headless --convert-to pdf d.pptx >/dev/null 2>&1; pdftoppm -jpeg -r 66 d.pdf s 2>/dev/null
python3 - <<'PY'
from PIL import Image;import glob
fs=sorted(glob.glob('s-*.jpg')); print(len(fs),"slides")
for g in range(0,len(fs),6):
    ims=[Image.open(f) for f in fs[g:g+6]]; w,h=ims[0].size
    c=Image.new('RGB',(w*2+10,(h+10)*3),'#888')
    for k,i in enumerate(ims): c.paste(i,((k%2)*(w+10),(k//2)*(h+10)))
    c.save(f'g{g//6}.jpg',quality=88)
PY

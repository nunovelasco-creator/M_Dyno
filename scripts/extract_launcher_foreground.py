"""Extract only the existing launcher foreground artwork; remove the plate and external glow."""
from PIL import Image
from pathlib import Path
import math,sys
src=Image.open(sys.argv[1]).convert('RGBA')
assert src.size==(140,140)
mask=Image.new('RGBA',(140,140))
for y in range(140):
    for x in range(140):
        r,g,b,a=src.getpixel((x,y))
        peak=max(r,g,b)
        chroma=peak-min(r,g,b)
        # Keep the wordmark, graph lines and dial; reject decorative M-coloured backplate.
        word=24<=x<=116 and 32<=y<=51
        graph=22<=x<=115 and 57<=y<=94
        dial=46<=x<=96 and 96<=y<=123
        if not (word or graph or dial): continue
        low=113 if graph else 120
        if graph and chroma>65 and not (r>125 or b>150): continue
        if dial and chroma>75 and peak<190: continue
        strength=max(0,min(1,(peak-low)/(225-low)))
        alpha=round(a*strength)
        if alpha>10: mask.putpixel((x,y),(r,g,b,alpha))
bounds=mask.getbbox()
assert bounds
fg=mask.crop(bounds)
fg.thumbnail((104,104),Image.Resampling.LANCZOS)
out=Image.new('RGBA',(140,140),(0,0,0,0))
out.alpha_composite(fg,((140-fg.width)//2,(140-fg.height)//2))
a=out.getchannel('A')
box=a.getbbox()
assert box and box[0]>=17 and box[1]>=17 and box[2]<=123 and box[3]<=123
assert sum(v>0 for v in a.getdata())<140*140*0.42
assert sum(v>160 for v in a.getdata())>180
out.save(sys.argv[2],optimize=True)
print('Launcher foreground only, real alpha, no opaque plate, 17px minimum clear margin:',box)

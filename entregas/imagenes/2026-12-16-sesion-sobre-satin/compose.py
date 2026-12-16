import sys, numpy as np
from PIL import Image, ImageFilter, ImageOps
D='material/visual/fotos/sesion-2026-12-16/recortes/'
OUT='entregas/imagenes/2026-12-16-sesion-sobre-satin/'
bg0=Image.open('/tmp/claude-0/s/309678713591/scratchpad/v2/bg-sin-lirios.png').convert('RGB')
W,H=1080,1350; s=max(W/bg0.width,H/bg0.height)
bg0=bg0.resize((round(bg0.width*s),round(bg0.height*s)),Image.LANCZOS)
cx=round(448*s); left=max(0,min(bg0.width-W,cx-W//2)); top=max(0,(bg0.height-H)//2)
bg0=bg0.crop((left,top,left+W,top+H))
PY=892
lily=Image.open('/tmp/claude-0/s/309678713591/scratchpad/v2/lilyA.png').convert('RGBA')
def addlily(img,h,ang,x,yb,flip=False):
    l=lily.transpose(Image.FLIP_LEFT_RIGHT) if flip else lily
    l=l.resize((round(l.width*h/l.height),h),Image.LANCZOS).rotate(ang,expand=True,resample=Image.BICUBIC)
    a=l.split()[-1].filter(ImageFilter.GaussianBlur(10)).point(lambda v:int(v*0.35))
    img.paste(Image.new('RGB',l.size,(110,60,70)),(x+8,yb-l.height+18),a)
    img.paste(l,(x,yb-l.height),l)
L=bg0.copy(); addlily(L,300,25,-70,1060); addlily(L,220,-20,870,1040,True); bg0=L
for n,name,maxw,maxh in [a.split(':')[0:1]+a.split(':')[1:2]+[int(a.split(':')[2]),int(a.split(':')[3])] for a in sys.argv[1:]]:
    p=Image.open(D+n+'.png').convert('RGBA'); k=min(maxw/p.width,maxh/p.height)
    p=p.resize((round(p.width*k),round(p.height*k)),Image.LANCZOS)
    bg=bg0.copy(); x=(W-p.width)//2; y=PY+40-p.height
    al=np.array(p.split()[-1]); sh=Image.new('L',(W,H),0)
    ell=Image.new('L',(W,H),0); from PIL import ImageDraw
    ImageDraw.Draw(ell).ellipse((x+p.width*0.05,PY+40-18,x+p.width*0.95,PY+40+14),fill=150)
    ell=ell.filter(ImageFilter.GaussianBlur(14))
    dark=Image.new('RGB',(W,H),(90,50,60)); bg=Image.composite(dark,bg,ell.point(lambda v:int(v*0.55)))
    bg.paste(p,(x,y),p); bg.save(OUT+name+'.jpg',quality=92); print(name,p.size)

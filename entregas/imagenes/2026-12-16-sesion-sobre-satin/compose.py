import sys
from PIL import Image, ImageDraw, ImageFilter
V='/tmp/claude-0/s/309678713591/scratchpad/v2/'
D='material/visual/fotos/sesion-2026-12-16/recortes/'
OUT='entregas/imagenes/2026-12-16-sesion-sobre-satin/'
W,H=1080,1350
bg=Image.open('material/visual/referencias/2026-12-16-fondo-carrusel-satin-dorado.png').convert('RGB').resize((1080,1440),Image.LANCZOS).crop((0,45,1080,1395))
# podium from the earlier approved background, geometric mask
src=Image.open('material/visual/referencias/2026-12-15-fondo-podio-satin-lirios.png').convert('RGB')
cx,rx,ry,yt,yb=449,275,76,706,826
m=Image.new('L',src.size,0); d=ImageDraw.Draw(m)
d.ellipse((cx-rx,yt-ry,cx+rx,yt+ry),fill=255); d.rectangle((cx-rx,yt,cx+rx,yb),fill=255); d.ellipse((cx-rx,yb-ry,cx+rx,yb+ry),fill=255)
m=m.filter(ImageFilter.GaussianBlur(1.5)); pod=src.copy(); pod.putalpha(m); pod=pod.crop((cx-rx-2,yt-ry-2,cx+rx+2,yb+ry+2))
PW=660; k=PW/pod.width; pod=pod.resize((PW,round(pod.height*k)),Image.LANCZOS)
PX=(W-PW)//2; PB=1210; PT=PB-pod.height; TOPC=PT+round((ry+2)*k)
def shadow(img,box,alpha,blur):
    s=Image.new('L',(W,H),0); ImageDraw.Draw(s).ellipse(box,fill=alpha); s=s.filter(ImageFilter.GaussianBlur(blur))
    return Image.composite(Image.new('RGB',(W,H),(120,70,85)),img,s)
base=shadow(bg,(PX-10,PB-60,PX+PW+10,PB+25),120,22)
base.paste(pod,(PX,PT),pod)
lily=Image.open(V+'lilyA.png').convert('RGBA')
def addlily(img,h,ang,x,yb,flip=False):
    l=lily.transpose(Image.FLIP_LEFT_RIGHT) if flip else lily
    l=l.resize((round(l.width*h/l.height),h),Image.LANCZOS).rotate(ang,expand=True,resample=Image.BICUBIC)
    a=l.split()[-1].filter(ImageFilter.GaussianBlur(10)).point(lambda v:int(v*0.3))
    img.paste(Image.new('RGB',l.size,(120,70,85)),(x+8,yb-l.height+16),a); img.paste(l,(x,yb-l.height),l)
for a in sys.argv[1:]:
    n,name,mw,mh=a.split(':'); mw,mh=int(mw),int(mh)
    p=Image.open(D+n+'.png').convert('RGBA'); s=min(mw/p.width,mh/p.height)
    p=p.resize((round(p.width*s),round(p.height*s)),Image.LANCZOS)
    img=base.copy(); x=(W-p.width)//2; yb=TOPC+round(18*k); y=yb-p.height
    img=shadow(img,(x+p.width*0.04,yb-14,x+p.width*0.96,yb+12),150,10)
    img.paste(p,(x,y),p)
    addlily(img,250,25,PX-150,PB+10); addlily(img,200,-20,PX+PW-70,PB+20,True)
    img.save(OUT+name+'.jpg',quality=92); print(name,p.size)

import sys
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
V='/tmp/claude-0/s/309678713591/scratchpad/v2/'
D='material/visual/fotos/sesion-2026-12-16/recortes/'
OUT='entregas/imagenes/2026-12-16-sesion-sobre-satin/'
W,H=2160,2700; F=2
bg=Image.open(V+'bgc2.png').convert('RGB').resize((2160,2880),Image.LANCZOS).crop((0,90,2160,2790))
src=Image.open(V+'podsrc4.png').convert('RGB')
cx,rx,ry,yt,yb=(449-150)*4,275*4,76*4,(706-600)*4,(826-600)*4
m=Image.new('L',src.size,0); d=ImageDraw.Draw(m)
d.ellipse((cx-rx,yt-ry,cx+rx,yt+ry),fill=255); d.rectangle((cx-rx,yt,cx+rx,yb),fill=255); d.ellipse((cx-rx,yb-ry,cx+rx,yb+ry),fill=255)
m=m.filter(ImageFilter.GaussianBlur(4)); pod=src.copy(); pod.putalpha(m); pod=pod.crop((cx-rx-8,max(0,yt-ry-8),cx+rx+8,min(src.height,yb+ry+8)))
PW=660*F; k=PW/pod.width; pod=pod.resize((PW,round(pod.height*k)),Image.LANCZOS)
PX=(W-PW)//2; PB=1210*F; PT=PB-pod.height; TOPC=PT+round((ry+8)*k)
def shadow(img,box,alpha,blur):
    s=Image.new('L',(W,H),0); ImageDraw.Draw(s).ellipse(box,fill=alpha); s=s.filter(ImageFilter.GaussianBlur(blur))
    return Image.composite(Image.new('RGB',(W,H),(120,70,85)),img,s)
base=shadow(bg,(PX-20,PB-120,PX+PW+20,PB+50),120,44)
base.paste(pod,(PX,PT),pod)
lily=Image.open(V+'lilyA4.png').convert('RGBA')
def addlily(img,h,ang,x,yb,flip=False):
    l=lily.transpose(Image.FLIP_LEFT_RIGHT) if flip else lily
    l=l.resize((round(l.width*h/l.height),h),Image.LANCZOS).rotate(ang,expand=True,resample=Image.BICUBIC)
    a=l.split()[-1].filter(ImageFilter.GaussianBlur(20)).point(lambda v:int(v*0.3))
    img.paste(Image.new('RGB',l.size,(120,70,85)),(x+16,yb-l.height+32),a); img.paste(l,(x,yb-l.height),l)
def enhance(p):
    rgb=p.convert('RGB'); a=p.split()[-1]
    rgb=ImageEnhance.Contrast(rgb).enhance(1.06); rgb=ImageEnhance.Color(rgb).enhance(1.05)
    rgb=ImageEnhance.Brightness(rgb).enhance(1.03)
    rgb=rgb.filter(ImageFilter.UnsharpMask(radius=2,percent=70,threshold=3))
    rgb.putalpha(a); return rgb
for arg in sys.argv[1:]:
    n,name,mw,mh=arg.split(':'); mw,mh=int(mw)*F,int(mh)*F
    import os; f=D+'alta-resolucion/'+n+'.png'; p=Image.open(f if os.path.exists(f) else D+n+'.png').convert('RGBA'); s=min(mw/p.width,mh/p.height)
    p=enhance(p.resize((round(p.width*s),round(p.height*s)),Image.LANCZOS))
    img=base.copy(); x=(W-p.width)//2; yb=TOPC+round(18*F); y=yb-p.height
    img=shadow(img,(x+p.width*0.04,yb-28,x+p.width*0.96,yb+24),150,20)
    img.paste(p,(x,y),p)
    addlily(img,500,25,PX-300,PB+20); addlily(img,400,-20,PX+PW-140,PB+40,True)
    img.save(OUT+name+'.jpg',quality=95,subsampling=0); print(name,p.size,'scale',round(s,2))

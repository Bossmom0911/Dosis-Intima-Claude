import numpy as np, subprocess, math, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D='/tmp/claude-0/s/309678713591/scratchpad/'
W,H,FPS=1080,1920,25
DUR=24.2
GOLD=(183,154,96); BORD=(150,110,178); ROSE=(201,130,148); CREAM=(255,248,246)
# background
bg=Image.open('/home/user/dosis-intima-claude/material/visual/referencias/2026-12-15-fondo-podio-satin-lirios.png').convert('RGB')
s=H/bg.height; bg=bg.resize((round(bg.width*s),H),Image.LANCZOS)
cx=round(448*s); bg=bg.crop((cx-540,0,cx+540,H))
# soft pink wash at top and bottom so text reads
wash=Image.new('RGBA',(W,H)); wd=np.zeros((H,W,4),np.uint8)
y=np.arange(H)[:,None]
top=np.clip(1-(y/620),0,1)*0.55; bot=np.clip((y-1250)/500,0,1)*0.45
wd[...,0]=245;wd[...,1]=222;wd[...,2]=226;wd[...,3]=((top+bot)*255).astype(np.uint8)[:,:].repeat(W,1)
bg=Image.alpha_composite(bg.convert('RGBA'),Image.fromarray(wd,'RGBA'))
# hearts
def degreen(c):
    a=np.array(c).astype(float); r,g,b=a[:,:,0],a[:,:,1],a[:,:,2]
    gm=np.clip((g-np.maximum(r,b))/40,0,1)
    nr=np.maximum(r,g); ng=np.minimum(g,(r+b)/2); nb=np.maximum(b,ng)
    a[:,:,0]=r*(1-gm)+nr*gm; a[:,:,1]=g*(1-gm)+ng*gm; a[:,:,2]=b*(1-gm)+nb*gm
    return Image.fromarray(np.clip(a,0,255).astype('uint8'),'RGBA')
hc=degreen(Image.open(D+'v2/hearts-cut.png').convert('RGBA'))
hw=600; hc=hc.resize((hw,round(hc.height*hw/hc.width)),Image.LANCZOS)
# soft shadow
sh=Image.new('RGBA',(W,H)); sd=ImageDraw.Draw(sh); sd.ellipse((300,1235,780,1300),fill=(170,110,130,90)); sh=sh.filter(ImageFilter.GaussianBlur(22))
logo=Image.open(D+'fix/canva-logo.png').convert('RGBA').resize((170,170),Image.LANCZOS)
F=lambda f,n: ImageFont.truetype(D+'v1/'+f,n)
fT=F('pfi.ttf',96); fS=F('pfi.ttf',46); fSm=F('mont.ttf',30); fSub=F('mont.ttf',58); fC=F('mont.ttf',40); fP=F('pf.ttf',44)
def ctext(d,y,t,f,fill,shadow=None,sp=0):
    w=d.textlength(t,font=f); x=(W-w)/2
    if shadow: d.text((x+2,y+3),t,font=f,fill=shadow)
    d.text((x,y),t,font=f,fill=fill)
static=bg.copy(); d=ImageDraw.Draw(static)
static.alpha_composite(logo,(455,70))
gl=Image.new('RGBA',(W,H)); gd=ImageDraw.Draw(gl)
for yy,tt,ff_ in ((262,'Ese jabón es el final',fT),(390,'Así lo cuenta una clienta',fS)):
    ww=gd.textlength(tt,font=ff_); gd.text(((W-ww)/2,yy),tt,font=ff_,fill=(255,250,248,255),stroke_width=10,stroke_fill=(255,250,248,255))
static.alpha_composite(gl.filter(ImageFilter.GaussianBlur(14))); d=ImageDraw.Draw(static)
ctext(d,262,'Ese jabón es el final',fT,(160,128,70),shadow=(201,130,148,110))
ctext(d,390,'Así lo cuenta una clienta',fS,BORD)
# bottom: product + CTA button
ctext(d,1585,'Caricia de Temporada · RD$250',fP,BORD)
bt='Escríbeme CARICIA'; bw=d.textlength(bt,font=fC)+90
d.rounded_rectangle(((W-bw)/2,1660,(W+bw)/2,1750),radius=45,fill=BORD)
ctext(d,1683,bt,fC,CREAM)
ctext(d,1790,'DOSIS ÍNTIMA · UNA ESENCIA DEJA HUELLA',fSm,BORD)
static.alpha_composite(sh)
SUBS=[(0.0,2.55,'Y ya tú sabes, este jabón'),(2.7,4.65,'es el final'),(4.75,6.9,'buenísimo, deja una sensación'),(6.9,8.7,'de suavidad muy rica'),(9.5,11.9,'y el olor ni se diga,'),(12.0,14.2,'una fragancia tremenda,'),(14.95,16.45,'una suavidad,'),(16.85,18.6,'oye, y te queda como'),(18.6,20.4,'ese olorcito en el cuerpo'),(20.65,21.9,'me encantó'),(22.15,24.2,'De verdad que me encantó,\nmuchas gracias')]
def wrap(d,t):
    if '\n' in t or d.textlength(t,font=fSub)<900: return t.split('\n')
    ws=t.split(); best=None
    for i in range(1,len(ws)):
        a,b=' '.join(ws[:i]),' '.join(ws[i:]); m=max(d.textlength(a,font=fSub),d.textlength(b,font=fSub))
        if best is None or m<best[0]: best=(m,[a,b])
    return best[1]
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
  '-ss','11.2','-i','/home/user/dosis-intima-claude/entregas/videos/2026-12-17-testimonio-caricia-voz.mp4','-map','0:v','-map','1:a','-t',str(DUR),
  '-c:v','libx264','-profile:v','main','-level','4.0','-crf','23','-maxrate','4M','-bufsize','8M','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-af','afade=t=out:st=23.6:d=0.6','-movflags','+faststart',sys.argv[1]],stdin=subprocess.PIPE)
N=round(DUR*FPS)
for i in range(N):
    t=i/FPS
    fr=static.copy()
    bob=math.sin(t*2*math.pi/3.2)*9
    sc=1+0.04*min(t/DUR,1)              # slow push-in on hearts
    h=hc.resize((round(hc.width*sc),round(hc.height*sc)),Image.BILINEAR)
    intro=min(1,t/0.5)                  # quick rise in the first half second
    y=1285-h.height+bob+(1-intro)*60
    fr.alpha_composite(h,(round((W-h.width)/2),round(y)))
    d=ImageDraw.Draw(fr)
    for a,b,txt in SUBS:
        if a<=t<b:
            lines=wrap(d,txt); lh=74; top=1395-(len(lines)-1)*lh/2
            mw=max(d.textlength(l,font=fSub) for l in lines)+70
            ov=Image.new('RGBA',(W,H)); od=ImageDraw.Draw(ov)
            od.rounded_rectangle(((W-mw)/2,top-18,(W+mw)/2,top+lh*len(lines)+4),radius=30,fill=ROSE+(235,))
            fr.alpha_composite(ov); d=ImageDraw.Draw(fr)
            for k,l in enumerate(lines): ctext(d,top+k*lh,l,fSub,(255,255,255),shadow=(150,80,100,120))
    ff.stdin.write(fr.convert('RGB').tobytes())
ff.stdin.close(); ff.wait()

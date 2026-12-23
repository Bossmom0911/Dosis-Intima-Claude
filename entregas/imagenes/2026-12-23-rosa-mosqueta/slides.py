import sys, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
V='/tmp/claude-0/s/309678713591/scratchpad/'
R='/home/user/dosis-intima-claude/material/visual/fotos/sesion-2026-12-16/recortes/'
BGF='/home/user/dosis-intima-claude/material/visual/referencias/2026-12-16-fondo-carrusel-satin-dorado.png'
GOLD=(160,124,66); TXT=(118,56,72)
pf=lambda s:ImageFont.truetype(V+'v1/pfi.ttf',s); mo=lambda s:ImageFont.truetype(V+'v1/mont.ttf',s)
def bg(W,H):
    b=Image.open(BGF).convert('RGB'); s=max(W/b.width,H/b.height)
    b=b.resize((round(b.width*s),round(b.height*s)),Image.LANCZOS); x=(b.width-W)//2; y=(b.height-H)//2
    return b.crop((x,y,x+W,y+H))
def prod(n):
    p=Image.open(R+n+'.png').convert('RGBA'); rgb=p.convert('RGB'); a=p.split()[-1]
    rgb=ImageEnhance.Contrast(rgb).enhance(1.05); rgb=rgb.filter(ImageFilter.UnsharpMask(2,60,3)); rgb.putalpha(a); return rgb
def group(items,h):
    # items: list of (name, relative height)
    ims=[]
    for n,rh in items:
        p=prod(n); hh=round(h*rh); ims.append(p.resize((round(p.width*hh/p.height),hh),Image.LANCZOS))
    gap=30; W=sum(i.width for i in ims)+gap*(len(ims)-1); g=Image.new('RGBA',(W,h),(0,0,0,0)); x=0
    for i in ims: g.paste(i,(x,h-i.height),i); x+=i.width+gap
    return g
def wrap(d,t,f,w):
    out=[]
    for para in t.split('\n'):
        line=''
        for word in para.split():
            tr=(line+' '+word).strip()
            if d.textlength(tr,font=f)<=w: line=tr
            else: out.append(line); line=word
        out.append(line)
    return out
def glowtext(img,xy,t,f,fill,anchor='mm'):
    g=Image.new('L',img.size,0); ImageDraw.Draw(g).text(xy,t,font=f,fill=255,anchor=anchor); g=g.filter(ImageFilter.GaussianBlur(10))
    img.paste(Image.new('RGB',img.size,(255,246,242)),(0,0),g.point(lambda v:int(v*0.85))); ImageDraw.Draw(img).text(xy,t,font=f,fill=fill,anchor=anchor)
def render(spec,out):
    W,H=spec.get('size',(1080,1350)); im=bg(W,H); d=ImageDraw.Draw(im); cx=W//2
    logo=Image.open(V+'fix/canva-logo.png').convert('RGBA').resize((150,150),Image.LANCZOS); im.paste(logo,(cx-75,spec.get('top',40)),logo)
    y=spec.get('top',40)+175
    if spec.get('label'): d.text((cx,y),spec['label'].upper(),font=mo(28),fill=TXT,anchor='mm'); y+=50
    tf=pf(spec.get('tsize',86))
    for ln in wrap(d,spec['title'],tf,W-160): glowtext(im,(cx,y+45),ln,tf,GOLD); y+=round(spec.get('tsize',86)*1.12)
    d=ImageDraw.Draw(im); y+=34
    d.line((cx-170,y,cx-25,y),fill=GOLD,width=2); d.line((cx+25,y,cx+170,y),fill=GOLD,width=2); d.text((cx,y),'♥',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',26),fill=GOLD,anchor='mm'); y+=40
    bf=mo(spec.get('bsize',40))
    for ln in wrap(d,spec.get('body',''),bf,W-180):
        d.text((cx,y),ln,font=bf,fill=TXT,anchor='ma'); y+=round(spec.get('bsize',40)*1.4)
    if spec.get('pills'):
        y+=20
        for p in spec['pills']:
            f=mo(40); w=d.textlength(p,font=f); d.rounded_rectangle((cx-w/2-50,y,cx+w/2+50,y+80),40,fill=(176,82,99)); d.text((cx,y+40),p,font=f,fill='white',anchor='mm'); y+=100
    if spec.get('prod'):
        base=H-110; avail=base-y-30; h=min(spec.get('ph',560),avail)
        if h>150:
            g=group(spec['prod'],h); x=cx-g.width//2
            s=Image.new('L',(W,H),0); ImageDraw.Draw(s).ellipse((x+g.width*0.05,base-14,x+g.width*0.95,base+14),fill=140); s=s.filter(ImageFilter.GaussianBlur(12))
            im=Image.composite(Image.new('RGB',(W,H),(120,70,85)),im,s); im.paste(g,(x,base-g.height),g); d=ImageDraw.Draw(im)
    if spec.get('num'): d.text((W-60,H-55),spec['num'],font=mo(26),fill=TXT,anchor='rm')
    d.text((cx,H-55),'DOSIS ÍNTIMA · UNA ESENCIA DEJA HUELLA',font=mo(24),fill=TXT,anchor='mm')
    im.save(out,quality=94)
if __name__=='__main__':
    specs=json.load(open(sys.argv[1]))
    for s in specs: render(s,s['out']); print(s['out'])

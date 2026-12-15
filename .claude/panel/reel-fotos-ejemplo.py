from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
import random, math, sys
F='/tmp/claude-0/s/309678713591/scratchpad/v1/'; P='/home/user/dosis-intima-claude/material/visual/fotos/'; O='/tmp/claude-0/s/309678713591/scratchpad/reel/'
W,H=1080,1920
def font(n,s): return ImageFont.truetype(F+n,s)
def background(seed):
    random.seed(seed)
    bg=Image.new('RGB',(W,H)); px=bg.load()
    top=(247,229,233); mid=(234,199,207); bot=(217,173,181); lila=(214,196,226)
    for y in range(H):
        t=y/H
        c=[top[i]+(mid[i]-top[i])*min(t*2,1) if t<.5 else mid[i]+(bot[i]-mid[i])*(t-.5)*2 for i in range(3)]
        for x in range(0,W):
            k=max(0,1-math.hypot(x-W*(0.15 if seed%2 else 0.9),y-H*0.1)/700)*0.35
            px[x,y]=tuple(int(c[i]*(1-k)+lila[i]*k) for i in range(3))
    bg=bg.convert('RGBA'); d=ImageDraw.Draw(bg)
    for _ in range(36):
        x=random.randint(0,W); y=random.choice([random.randint(0,110),random.randint(1450,H)]) if random.random()<.7 else random.randint(0,H)
        s=random.choice([2,2,3,4]); d.line([x-s*2,y,x+s*2,y],fill=(183,154,96,210)); d.line([x,y-s*2,x,y+s*2],fill=(183,154,96,210))
    return bg
def heart(cx,cy,s):
    return [(cx+16*math.sin(t)**3*s, cy-(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))*s) for t in [i/100*2*math.pi for i in range(100)]]
def sticker(d,cx,cy,s,col):
    d.polygon(heart(cx,cy,s+0.9),fill=(255,255,255)); d.polygon(heart(cx,cy,s),fill=col)
def polaroid(img,w,h,cap,ang):
    img=ImageOps.fit(img,(w,h),centering=(0.5,0.5))
    pol=Image.new('RGBA',(w+50,h+(150 if cap else 50)),(255,255,255,255)); pol.paste(img,(25,25))
    if cap:
        pd=ImageDraw.Draw(pol); f=font('pfi.ttf',50); tw=pd.textlength(cap,font=f); pd.text(((w+50-tw)/2,h+55),cap,font=f,fill=(101,47,64))
    return pol.rotate(ang,expand=True,resample=Image.BICUBIC)
def place(bg,rot,ox,oy):
    sh=Image.new('RGBA',rot.size,(0,0,0,0)); sh.paste((80,30,45,90),mask=rot.split()[3]); sh=sh.filter(ImageFilter.GaussianBlur(18))
    bg.alpha_composite(sh,(ox+14,oy+22)); bg.alpha_composite(rot,(ox,oy))
def ctr(d,t,f,y,fill=(101,47,64),sp=False):
    if sp: t=' '.join(t)
    d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=fill)
def load(n,box=None):
    im=ImageOps.exif_transpose(Image.open(P+n)).convert('RGB')
    return im.crop(box) if box else im
fm=font('mont.ttf',34); fs=font('mont.ttf',28); ft=font('pf.ttf',120); fi=font('pfi.ttf',64)
# slide 1
bg=background(1); d=ImageDraw.Draw(bg)
ctr(d,'DOSIS ÍNTIMA',fs,150,sp=True); ctr(d,'Mi ritual',ft,200); ctr(d,'de labios',fi,345)
im=load('kit-duo-besos-cielo.jpg'); w,h=im.size; im=im.crop((int(w*.12),int(h*.12),int(w*.92),int(h*.72)))
place(bg,polaroid(im,780,860,'parte 2',-3),110,470); sticker(d,900,520,3.4,(101,47,64)); bg.convert('RGB').save(O+'s1.png')
# slide 2: Besos close-up
bg=background(2); d=ImageDraw.Draw(bg)
ctr(d,'Besos',ft,170); ctr(d,'Scrub labial',fm,320)
im=load('mia-besos-muro.jpg'); w,h=im.size; im=im.crop((int(w*.43),int(h*.33),int(w*.72),int(h*.60)))
place(bg,polaroid(im,780,780,'un mimo antes de tu labial',2.5),110,440); sticker(d,170,1330,4,(217,140,155))
ctr(d,'Un momento chiquito, solo para ti',fm,1540); bg.convert('RGB').save(O+'s2.png')
# slide 3: Duo Besos card
bg=background(3); d=ImageDraw.Draw(bg)
ctr(d,'Con fragancia,',fi,170); ctr(d,'es Dúo Besos',fi,250)
im=load('kit-duo-besos-cielo.jpg'); w,h=im.size; im=im.crop((int(w*.20),int(h*.30),int(w*.85),int(h*.68)))
place(bg,polaroid(im,780,700,'Mía + Besos',-2),110,420)
ctr(d,'Dúo Besos · RD$750',fm,1460); sticker(d,910,470,3,(101,47,64)); bg.convert('RGB').save(O+'s3.png')
# slide 4 end
bg=background(4); d=ImageDraw.Draw(bg)
im=load('kit-experiencia-cielo.jpg'); w,h=im.size; im=im.crop((int(w*.18),int(h*.25),int(w*.86),int(h*.66)))
place(bg,polaroid(im,700,620,None,3),150,330)
ctr(d,'Besos · RD$200',font('pf.ttf',90),1150); ctr(d,'Escríbeme',fi,1300); ctr(d,'RUTINA',font('pf.ttf',110),1380)
ctr(d,'y te armo tu ritual',fm,1530); sticker(d,190,380,3.4,(217,140,155)); bg.convert('RGB').save(O+'s4.png')

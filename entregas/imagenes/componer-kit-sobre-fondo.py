import sys
from PIL import Image, ImageFilter, ImageDraw, ImageFont, ImageEnhance, ImageChops
V="/tmp/claude-0/s/309678713591/scratchpad/v1/"
bg=Image.open("/home/user/dosis-intima-claude/material/visual/referencias/2026-12-15-fondo-podio-satin-lirios.png").convert("RGB")
bg=bg.resize((1080,round(1120*1080/895)),Image.LANCZOS).crop((0,0,1080,1350)).convert("RGBA")
def grade(im):
    rgb=im.convert("RGB"); a=im.split()[-1]
    rgb=ImageEnhance.Contrast(rgb).enhance(0.92)
    rgb=ImageEnhance.Brightness(rgb).enhance(1.04)
    tint=Image.new("RGB",rgb.size,(246,214,222))
    rgb=Image.blend(rgb,ImageChops.multiply(rgb,tint),0.18)
    # rim light: soft pink glow on edges
    out=rgb.convert("RGBA"); out.putalpha(a); return out
def fit(im,h):
    w=round(im.width*h/im.height); return im.resize((w,h),Image.LANCZOS)
mia=grade(fit(Image.open("comp/../cut/mia.png"),int(sys.argv[1]) if len(sys.argv)>1 else 560))
bes=grade(fit(Image.open("comp/../cut/besos.png"),390))
def place(canvas,im,cx,base):
    x=cx-im.width//2; y=base-im.height
    # contact shadow
    sh=Image.new("L",canvas.size,0); d=ImageDraw.Draw(sh)
    d.ellipse((cx-im.width*0.55,base-16,cx+im.width*0.55,base+18),fill=120)
    sh=sh.filter(ImageFilter.GaussianBlur(14))
    dark=Image.new("RGBA",canvas.size,(120,60,75,255)); canvas=Image.composite(dark,canvas,sh.point(lambda v:int(v*0.55)))
    # cast shadow to the right-back
    a=im.split()[-1].resize((im.width, im.height//5))
    cs=Image.new("L",canvas.size,0); cs.paste(a.point(lambda v:int(v*0.35)),(x+25,base-im.height//5+6))
    cs=cs.filter(ImageFilter.GaussianBlur(10))
    canvas=Image.composite(dark,canvas,cs)
    # reflection
    r=im.transpose(Image.FLIP_TOP_BOTTOM).crop((0,0,im.width,int(im.height*0.18)))
    ra=r.split()[-1]; grad=Image.linear_gradient("L").resize(r.size).point(lambda v:int((255-v)*0.22))
    r.putalpha(ImageChops.multiply(ra,grad)); canvas.alpha_composite(r,(x,base-2))
    canvas.alpha_composite(im,(x,y)); return canvas
c=bg.copy()
c=place(c,mia,445,868)
c=place(c,bes,680,918)
# glow overlay soft
d=ImageDraw.Draw(c)
gold=(183,154,96); bord=(101,47,64)
ft=ImageFont.truetype(V+"pfi.ttf",104); fs=ImageFont.truetype(V+"pf.ttf",40); fb=ImageFont.truetype(V+"mont.ttf",34)
def ctext(txt,font,cx,y,fill,shadow=True):
    w=d.textlength(txt,font=font)
    if shadow:
        s=Image.new("RGBA",c.size,(0,0,0,0)); ImageDraw.Draw(s).text((cx-w/2+2,y+3),txt,font=font,fill=(110,50,60,90))
        c.alpha_composite(s.filter(ImageFilter.GaussianBlur(3)))
    ImageDraw.Draw(c).text((cx-w/2,y),txt,font=font,fill=fill)
ctext("Dúo Besos",ft,790,80,(176,140,74))
ctext("Mía + Besos",fs,790,205,bord,False)
# bottom pill
pw,ph=640,84; px=(1080-pw)//2; py=1180
pill=Image.new("RGBA",c.size,(0,0,0,0)); pd=ImageDraw.Draw(pill)
pd.rounded_rectangle((px,py,px+pw,py+ph),radius=42,fill=bord+(235,),outline=gold+(255,),width=3)
c.alpha_composite(pill)
ctext("RD$750 · Escríbeme BESOS",fb,540,py+22,(236,214,170),False)
c.convert("RGB").save("comp/duo-besos.png")

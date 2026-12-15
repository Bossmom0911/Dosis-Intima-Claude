from PIL import Image, ImageDraw, ImageFont, ImageFilter
V="/tmp/claude-0/s/309678713591/scratchpad/v1/"
gold=(160,118,50); bord=(101,47,64)
def ctext(c,txt,font,cx,y,fill,shadow=True):
    d=ImageDraw.Draw(c); w=d.textlength(txt,font=font)
    if shadow:
        s=Image.new("RGBA",c.size,(0,0,0,0)); ImageDraw.Draw(s).text((cx-w/2+2,y+3),txt,font=font,fill=(255,240,240,0))
        s=Image.new("RGBA",c.size,(0,0,0,0)); ImageDraw.Draw(s).text((cx-w/2+2,y+3),txt,font=font,fill=(90,35,50,150))
        c.alpha_composite(s.filter(ImageFilter.GaussianBlur(2.5)))
    ImageDraw.Draw(c).text((cx-w/2,y),txt,font=font,fill=fill)
def make(src,dst,title,sub,pill,tx,ty,tsize=100,py=1330):
    im=Image.open(src).convert("RGB")
    if im.size!=(1080,1440): im=im.resize((1080,1440),Image.LANCZOS)
    c=im.convert("RGBA")
    ctext(c,title,ImageFont.truetype(V+"pfi.ttf",tsize),tx,ty,gold)
    if sub: ctext(c,sub,ImageFont.truetype(V+"pf.ttf",40),tx,ty+tsize+18,bord,False)
    fb=ImageFont.truetype(V+"mont.ttf",34); d=ImageDraw.Draw(c); pw=int(d.textlength(pill,font=fb))+90; ph=80; px=(1080-pw)//2
    p=Image.new("RGBA",c.size,(0,0,0,0)); ImageDraw.Draw(p).rounded_rectangle((px,py,px+pw,py+ph),radius=40,fill=bord+(235,),outline=gold+(255,),width=3)
    c.alpha_composite(p); ctext(c,pill,fb,540,py+21,(236,214,170),False)
    c.convert("RGB").save(dst)
O="/home/user/dosis-intima-claude/entregas/imagenes/"
make("ai/1-fixed.png",O+"2026-12-31-kit-experiencia.png","Experiencia Dosis Íntima","Despide el año oliendo a ti","RD$1,400 · Escríbeme REGALO",540,60,86)
make("ai/2-tres-deseos.png",O+"2026-12-30-ritual-tres-deseos.png","Ritual Tres Deseos","Mía + Roce + Caricia","RD$1,200 · Escríbeme TRES DESEOS",735,60,80)
make("ai/3-fixed.png",O+"2027-01-03-kit-duo-besos.png","Dúo Besos","Mía + Besos","RD$750 · Escríbeme BESOS",540,80,104)
make("ai/4-duo-sensual.png",O+"2027-01-01-kit-duo-sensual.png","Dúo Sensual","Año nuevo, ritual nuevo","RD$1,000 · Escríbeme REGALO",660,40,96)
make("ai/5-piel.png",O+"2027-01-02-kit-piel-de-tentacion.png","Piel de Tentación","Mía + Caricia","RD$800 · Escríbeme REGALO",600,70,96)

import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
V='/tmp/claude-0/s/309678713591/scratchpad/'
src,out,title,sub,price=sys.argv[1:6]
im=Image.open(src).convert('RGB'); W,H=im.size
pf=lambda s:ImageFont.truetype(V+'v1/pfi.ttf',s); mo=lambda s:ImageFont.truetype(V+'v1/mont.ttf',s)
GOLD=(160,124,66); LILA=(150,110,178); TXT=(110,78,92)
logo=Image.open(V+'fix/canva-logo.png').convert('RGBA'); logo=logo.resize((330,330),Image.LANCZOS)
im.paste(logo,((W-330)//2,70),logo)
def ctext(img,y,t,f,fill,glow=None):
    d=ImageDraw.Draw(img); w=d.textlength(t,font=f); x=(W-w)/2
    if glow:
        g=Image.new('L',img.size,0); ImageDraw.Draw(g).text((x,y),t,font=f,fill=255); g=g.filter(ImageFilter.GaussianBlur(14))
        img.paste(Image.new('RGB',img.size,glow),(0,0),g.point(lambda v:int(v*0.8)))
        d=ImageDraw.Draw(img)
    d.text((x,y),t,font=f,fill=fill)
ctext(im,420,title,pf(170),GOLD,glow=(255,245,240))
ctext(im,640,sub,mo(64),TXT,glow=(255,245,240))
# price pill
d=ImageDraw.Draw(im); f=mo(78); w=d.textlength(price,font=f); pw,ph=w+150,140; x0=(W-pw)/2; y0=2445
sh=Image.new('L',im.size,0); ImageDraw.Draw(sh).rounded_rectangle((x0,y0+12,x0+pw,y0+ph+12),70,fill=110); sh=sh.filter(ImageFilter.GaussianBlur(16))
im.paste(Image.new('RGB',im.size,(120,80,110)),(0,0),sh); d=ImageDraw.Draw(im)
d.rounded_rectangle((x0,y0,x0+pw,y0+ph),70,fill=LILA)
d.text((W/2,y0+ph/2),price,font=f,fill='white',anchor='mm')
ctext(im,2620,'DOSIS ÍNTIMA · UNA ESENCIA DEJA HUELLA',mo(40),TXT)
im.save(out,quality=95,subsampling=0)
im.resize((540,675)).save(V+'v2/dprev.jpg')

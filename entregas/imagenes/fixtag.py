from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageStat
def _var(f):
    try: f.get_variation_axes(); return True
    except Exception: return False
V="/tmp/claude-0/s/309678713591/scratchpad/v1/"
def fix(src,dst,box,fs,crop):
    im=Image.open(src).convert("RGB"); im=im.resize((1080,1440),Image.LANCZOS)
    x0,y0,x1,y1=box
    above=im.crop((x0,y0-4,x1,y0)); below=im.crop((x0,y1,x1,y1+3))
    c=tuple(int((a+b)/2) for a,b in zip(ImageStat.Stat(above).median,ImageStat.Stat(below).median))
    m=Image.new("L",im.size,0); ImageDraw.Draw(m).rounded_rectangle(box,radius=5,fill=255); m=m.filter(ImageFilter.GaussianBlur(2))
    im=Image.composite(Image.new("RGB",im.size,c),im,m)
    t=Image.new("RGBA",im.size,(0,0,0,0)); d=ImageDraw.Draw(t)
    f=ImageFont.truetype(V+"pfi.ttf",fs); f.set_variation_by_axes([700]) if hasattr(f,"get_variation_axes") and _var(f) else None; txt="Una esencia que deja huella."
    w=d.textlength(txt,font=f); cx=(x0+x1)/2; cy=(y0+y1)/2
    d.text((cx-w/2,cy),txt,font=f,fill=(92,38,40,255),anchor="lm",stroke_width=0)
    t=t.filter(ImageFilter.GaussianBlur(0.35))
    im=im.convert("RGBA"); im.alpha_composite(t); im=im.convert("RGB"); im.save(dst)
    im.crop(crop).resize(((crop[2]-crop[0])*2,(crop[3]-crop[1])*2)).save(dst.replace(".png","-zoom.png"))
fix("ai/3-duo-besos.png","ai/3-fixed.png",(586,1012,728,1029),14,(500,930,820,1080))
fix("ai/1-experiencia.png","ai/1-fixed.png",(611,1038,724,1056),11,(530,960,800,1100))

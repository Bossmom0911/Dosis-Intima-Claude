from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
F='/tmp/claude-0/s/309678713591/scratchpad/v1/'
P='/home/user/dosis-intima-claude/material/visual/fotos/'
bord=(101,47,64); gold=(183,154,96); cream=(252,240,242)
pf=lambda s:ImageFont.truetype(F+'pf.ttf',s); pfi=lambda s:ImageFont.truetype(F+'pfi.ttf',s); mo=lambda s:ImageFont.truetype(F+'mont.ttf',s)
ITEMS={'Caricia':("jabón de corazón","Con feromonas y vitamina E. Deja tu piel suave y con un aroma delicioso."),
 'Roce':("aceite afrodisíaco","Con feromonas y vitamina E, conocida por ayudar a mantener tu piel hidratada."),
 'Mía':("fragancia roll-on","Con feromonas. Dulce, cálida y práctica para llevar en tu cartera."),
 'Besos':("exfoliante labial","Un mimo para tus labios: el ritual antes de tu labial favorito.")}
def make(photo,box,title,sub,items,steps,price,out):
    src=ImageOps.exif_transpose(Image.open(P+photo)).convert('RGB')
    W,H=1080,1350; bg=Image.new('RGB',(W,H)); d=ImageDraw.Draw(bg)
    top=(242,214,221); mid=(217,173,181); bot=(150,82,100)
    for y in range(H):
        t=y/H
        c=[int(top[i]*(1-t/0.6)+mid[i]*(t/0.6)) for i in range(3)] if t<0.6 else [int(mid[i]*(1-(t-0.6)/0.4)+bot[i]*((t-0.6)/0.4)) for i in range(3)]
        d.line([(0,y),(W,y)],fill=tuple(c))
    ov=Image.new('L',(W,H),0); od=ImageDraw.Draw(ov)
    for x,y in [(-150,-200),(600,150),(100,700)]: od.ellipse([x,y,x+700,y+500],fill=55)
    bg=Image.composite(Image.new('RGB',(W,H),(255,242,245)),bg,ov.filter(ImageFilter.GaussianBlur(130)))
    bg=Image.blend(bg,Image.effect_noise((W,H),12).convert('RGB'),0.035); d=ImageDraw.Draw(bg)
    def ct(y,t,f,fill,x0=0,x1=W):
        w=d.textlength(t,font=f); d.text((x0+(x1-x0-w)/2,y),t,font=f,fill=fill)
    def wrap(t,f,w):
        out=[];cur=''
        for wd in t.split():
            if d.textlength((cur+' '+wd).strip(),font=f)<=w: cur=(cur+' '+wd).strip()
            else: out.append(cur);cur=wd
        out.append(cur);return out
    ct(40,title,pf(76 if len(title)<20 else 64),bord); ct(135,sub,pfi(34),bord)
    pw,ph=500,650; im=src.crop(box).resize((pw,ph),Image.LANCZOS); px,py=50,215
    m=Image.new('L',(pw,ph),0); ImageDraw.Draw(m).rounded_rectangle([0,0,pw-1,ph-1],30,fill=255)
    d.rounded_rectangle([px-5,py-5,px+pw+4,py+ph+4],34,fill=gold); bg.paste(im,(px,py),m)
    x0=585; d.text((x0,215),"Incluye:",font=pfi(44),fill=bord)
    n4=len(items)==4; fs=19 if n4 else 21; lh=25 if n4 else 28; gap=10 if n4 else 16
    y=285
    for n in items:
        s,txt=ITEMS[n]; lines=wrap(txt,mo(fs),405); h=(74 if n4 else 88)+len(lines)*lh
        d.rounded_rectangle([x0,y,x0+445,y+h],22,fill=cream,outline=gold,width=2)
        d.text((x0+20,y+10),n,font=pf(32 if n4 else 34),fill=bord); d.text((x0+22+d.textlength(n,font=pf(32 if n4 else 34))+10,y+22),"· "+s,font=pfi(23),fill=bord)
        for i,l in enumerate(lines): d.text((x0+20,y+(56 if n4 else 62)+i*lh),l,font=mo(fs),fill=(80,45,55))
        y+=h+gap
    assert y<900, y
    by=905; d.rounded_rectangle([40,by,W-40,by+250],30,fill=bord,outline=gold,width=3)
    ct(by+18,f"Tu ritual en {len(steps)} pasos",pfi(40),cream)
    cw=(W-80)/len(steps)
    for i,(a,b) in enumerate(steps):
        cx0=40+i*cw
        if i: d.line([(cx0,by+90),(cx0,by+225)],fill=gold,width=2)
        ct(by+80,str(i+1),pf(44),gold,cx0,cx0+cw); ct(by+140,a,mo(20 if len(steps)==4 else 22),cream,cx0,cx0+cw); ct(by+176,b,pf(32),cream,cx0,cx0+cw)
    ct(1185,f"{price} · Escríbeme REGALO",pf(40),cream)
    ct(1250,"DOSIS ÍNTIMA · UNA ESENCIA DEJA HUELLA",mo(21),(240,222,190))
    bg.save(out); print(out,y)
f=lambda a,b,c,e:tuple(int(v*4.83) for v in (a,b,c,e))
make('kit-duo-besos-cielo.jpg',f(42,5,372,434),"Ritual Dúo Besos","de tu fragancia a tus labios",['Mía','Besos'],[("Antes de tu labial","Besos"),("Antes de salir","Mía")],"RD$750",'ad/kit-duo-besos.png')
make('kit-piel-de-tentacion-cielo.jpg',f(20,15,350,444),"Piel de Tentación","edición de temporada · con vitamina E",['Caricia','Mía'],[("En la ducha","Caricia"),("Antes de salir","Mía")],"RD$800",'ad/kit-piel-de-tentacion.png')
make('kit-duo-sensual-cielo.jpg',f(45,35,375,464),"Ritual Dúo Sensual","edición de temporada · con vitamina E",['Roce','Mía'],[("Con la piel aún tibia","Roce"),("Antes de salir","Mía")],"RD$1,000",'ad/kit-duo-sensual.png')
make('kit-experiencia-cielo.jpg',f(40,45,370,474),"Experiencia Dosis Íntima","edición de temporada · con vitamina E",['Caricia','Roce','Besos','Mía'],[("En la ducha","Caricia"),("Piel tibia","Roce"),("Tus labios","Besos"),("Al salir","Mía")],"RD$1,400",'ad/kit-experiencia.png')

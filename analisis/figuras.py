"""Figuras de la página, a partir de las fotos de la BNE. Uso: python3 -I analisis/figuras.py ."""
import sys, io, pathlib, pymupdf
from PIL import Image, ImageDraw, ImageFont
R=pathlib.Path(sys.argv[1]); out=R/'docs/img'; out.mkdir(parents=True,exist_ok=True)
F=lambda t: ImageFont.truetype('/System/Library/Fonts/Supplemental/Georgia Bold.ttf',t)
def pagina(n):
    d=pymupdf.open(R/f'datos/raw/bne_mss2364_img{n}.pdf'); return Image.open(io.BytesIO(d.extract_image(d[0].get_images()[0][0])['image'])).convert('RGB')
A,B,C=pagina(79),pagina(80),pagina(83); ROJO=(190,20,20)
def linea(c,caja,valores,k=2.6):
    c=c.crop(caja); c=c.resize((int(c.width*k),int(c.height*k)),Image.LANCZOS); S=Image.new('RGB',(c.width,c.height+56),'white'); S.paste(c,(0,0)); d=ImageDraw.Draw(S)
    for x,v in valores: d.text(((x-caja[0])*k,c.height+26),v,fill=ROJO,font=F(32),anchor='mm')
    return S
def junta(nombre,*fs):
    W=max(f.width for f in fs); S=Image.new('RGB',(W,sum(f.height for f in fs)+12*(len(fs)-1)),'white'); y=0
    for f in fs: S.paste(f,(0,y)); y+=f.height+12
    S.save(out/nombre,quality=88); print(nombre,S.size)
# f. 69r, última línea en cifra: «el frances quanto pudiere»
p=lambda x: 1440+x/2
junta('linea.jpg',linea(B,(1440,358,2140,416),[(p(x),t) for x,t in zip((35,115,215,270,312,383,448,498,540,615,670,718,787,820,890,995,1060,1118,1155,1208,1260,1318),'elfrancesquantopudiere')]))
# cartilla: un ejemplo de cada signo
SIG=[('a',B,(1583,372,1609,402)),('b, v',A,(1948,984,1974,1024)),('c, ç',B,(1650,366,1676,402)),('d',B,(1990,366,2011,400)),('e',B,(1444,376,1472,406)),('f',B,(1534,372,1560,406)),('g',B,(1528,120,1556,158)),('h',A,(1852,990,1876,1028)),
 ('i',B,(2011,370,2029,414)),('j',B,(858,1200,896,1276)),('l',B,(1482,364,1512,406)),('m',A,(1918,998,1952,1026)),('n',B,(1616,374,1644,400)),('o',B,(1880,370,1908,414)),('p',B,(1916,374,1964,400)),('q',B,(1734,360,1764,414)),
 ('r',B,(1562,356,1588,398)),('s',B,(1696,372,1724,414)),('t',B,(1838,372,1880,400)),('u, v',B,(1766,368,1788,402)),('x',B,(418,1168,462,1200)),('z',B,(824,1274,868,1310)),
 ('que',B,(824,888,878,936)),('ll',A,(1754,1466,1814,1526)),('ñ',A,(1818,1026,1858,1078)),('rr',B,(588,1088,634,1142))]
lado,col=150,9; fil=-(-len(SIG)//col); S=Image.new('RGB',(lado*col,(lado+48)*fil),'white'); d=ImageDraw.Draw(S)
for i,(v,im,b) in enumerate(SIG):
    x,y=i%col*lado,i//col*(lado+48); c=im.crop(b); k=min((lado-14)/c.width,(lado-14)/c.height,3); c=c.resize((int(c.width*k),int(c.height*k)),Image.LANCZOS)
    S.paste(c,(x+(lado-c.width)//2,y+(lado-c.height)//2)); d.rectangle((x+2,y+2,x+lado-3,y+lado-3),outline=(200,200,200)); d.text((x+lado/2,y+lado+20),v,fill=ROJO,font=F(28),anchor='mm')
S.save(out/'cartilla.jpg',quality=90); print('cartilla.jpg',S.size)
# la página: f. 68r, con «El otro dia llego…» señalado
a=A.crop((1190,30,2290,1760)); d=ImageDraw.Draw(a); d.rectangle((1420-1190,1472-30,2235-1190,1546-30),outline=(200,20,20),width=4); a.save(out/'carta_siruela.jpg',quality=82); print(a.size)
# el nombre de la carta de julio y la nota de la época
n=C.crop((1190,960,2150,1085)); n.resize((1920,250),Image.LANCZOS).save(out/'sturani.jpg',quality=88)

"""Fotos do Emanuel (sem EXIF). Uso: python preparar_retratos.py <pasta das fotos>"""
import os,sys
from PIL import Image,ImageOps,ImageEnhance
P=sys.argv[1]
def g(k): return ImageOps.exif_transpose(Image.open(os.path.join(P,next(x for x in os.listdir(P) if k in x)))).convert('RGB')
def s(i,n,box,w,cor=1):
    a,b=i.size;i=i.crop((int(a*box[0]),int(b*box[1]),int(a*box[2]),int(b*box[3])))
    if i.width>w:i=i.resize((w,round(i.height*w/i.width)),Image.LANCZOS)
    if cor!=1:i=ImageEnhance.Color(i).enhance(cor)
    i.save(f'site/img/{n}.webp',quality=82,method=6);print(n,i.size)
s(g('J81A3719'),'retrato',(.22,.0,.88,.44),480)
s(g('7d8e4eaa'),'campo',(0,0,1,1),1200)

s(g('J81A0851'),'guapore',(0,0,1,1),1400,.6)
s(g('J81A0842'),'barco',(0,0,1,1),1100,.65)
s(g('J81A3714'),'defesa',(0,.0,1,.42),1200)

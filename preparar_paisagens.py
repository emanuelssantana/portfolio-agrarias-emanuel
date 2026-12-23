"""Paisagens do Guaporé: recorte, WebP leve e nenhum metadado (EXIF/XMP/IPTC). Uso: python preparar_paisagens.py <pasta Paisagem_e_tarta>"""
import sys,os
from PIL import Image,ImageOps,ImageEnhance
P=sys.argv[1]
F={'0940':('mata',1400),'0526':('praia',1200),'0586':('ave',1000),'0239':('jacare',1000),'0202':('galhos',1200),'0322':('quelonio',1000),'0888':('florada',760),'0576':('largo',1400)}
for k,(n,w) in F.items():
    i=ImageOps.exif_transpose(Image.open(f'{P}/J81A{k}_@Manu.Fotografia.Esportiva.JPG')).convert('RGB')
    if i.width>w:i=i.resize((w,round(i.height*w/i.width)),Image.LANCZOS)
    i=ImageEnhance.Color(i).enhance(.8);o=f'site/img/p-{n}.webp';q=80
    limpa=Image.new('RGB',i.size);limpa.paste(i)
    while True:
        limpa.save(o,quality=q,method=6)
        if os.path.getsize(o)<125000 or q<50:break
        q-=6
    b=open(o,'rb').read();print(n,limpa.size,len(b)//1024,'KB q',q,'metadados:',any(t in b for t in(b'EXIF',b'XMP ',b'Exif')))

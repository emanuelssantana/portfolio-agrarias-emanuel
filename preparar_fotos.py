"""Fotos do site com a cor exata do JPG original de Emanuel. Só recorta, reduz, converte o perfil para sRGB e remove metadados.
Não usar ajuste de saturação, branco ou gama: em 23/12/2026 isso deixou a pele opaca. Uso: python preparar_fotos.py"""
import io,glob,os
from PIL import Image,ImageOps,ImageCms
B='X:/#ENTREGA_FOTOS_26_SSD447_X-B550/';SR=ImageCms.createProfile('sRGB')
P={'t':B+'#FINAL-JPG-TCC/','e':B+'Porto Rolim - Tartarugas/emanuel/','p':B+'Porto Rolim - Tartarugas/Paisagem_e_tarta/'}
def abre(k,n):
    i=ImageOps.exif_transpose(Image.open(glob.glob(f'{P[k]}J81A{n}_*')[0]));c=i.info.get('icc_profile')
    if c:
        try:i=ImageCms.profileToProfile(i,ImageCms.ImageCmsProfile(io.BytesIO(c)),SR,outputMode='RGB')
        except ImageCms.PyCMSError:pass
    return i.convert('RGB')
def salva(i,o,w,q=86,lim=None):
    if i.width>w:i=i.resize((w,round(i.height*w/i.width)),Image.LANCZOS)
    j=Image.new('RGB',i.size);j.paste(i)
    while True:
        j.save(o,quality=q,method=6)
        if not lim or os.path.getsize(o)<lim or q<58:break
        q-=6
    return j.size
def corta(i,b):return i.crop((int(i.width*b[0]),int(i.height*b[1]),int(i.width*b[2]),int(i.height*b[3])))
if __name__=='__main__':
    D='site/img/'
    for n,(k,t) in enumerate({'3720':0,'3718':0,'3719':.02,'3715':0,'3716':.02,'3714':0}.items(),1):
        i=abre('t',k);h=int(i.width*.6);y=int(i.height*t);print(n,k,salva(i.crop((0,y,i.width,y+h)),f'{D}tcc-{n}.webp',1200))
    print(salva(corta(abre('t','3719'),(.22,0,.88,.44)),D+'retrato.webp',480))
    print(salva(abre('e','0849'),D+'guapore.webp',1400),salva(corta(abre('e','0839'),(.2,0,1,1)),D+'barco.webp',1100))
    for k,(n,w) in {'0940':('mata',1400),'0526':('praia',1200),'0586':('ave',1000),'0239':('jacare',1000),'0202':('galhos',1200),'0322':('quelonio',1000),'0888':('florada',760),'0576':('largo',1400)}.items():print(n,salva(abre('p',k),f'{D}p-{n}.webp',w,84,170000))

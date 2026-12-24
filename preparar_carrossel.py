"""Seis fotos do dia do TCC: equilíbrio de branco pelo painel branco da UNIR, sem mexer em traços. Uso: python preparar_carrossel.py <pasta> [saida_cv.jpg]"""
import os,sys,numpy as np
from PIL import Image,ImageOps,ImageEnhance
P=sys.argv[1];K=['3720','3718','3719','3715','3716','3714']
# recorte 5:3 por foto: topo (fração da altura) e largura usada
R={'3720':(.0,1),'3718':(.0,1),'3719':(.02,1),'3715':(.0,1),'3716':(.02,1),'3714':(.0,1)}
def cor(i):
    a=np.asarray(i).astype(float);m=a.max(2);s=(m-a.min(2))/np.maximum(m,1);y=a.mean(2);w=(s<.28)&(y>np.percentile(y,72))&(m<250)
    b=a[w].mean(0);g=b.mean()/b;g=1+(g-1)*.82;a=np.clip(a*g,0,255)
    a=255*(a/255)**.88;j=Image.fromarray(a.astype('uint8'));print(' ganho',g.round(3));return ImageEnhance.Color(j).enhance(1.04)
for n,k in enumerate(K,1):
    f=next(x for x in os.listdir(P) if 'J81A'+k in x);i=cor(ImageOps.exif_transpose(Image.open(os.path.join(P,f))).convert('RGB'));W,H=i.size;t=int(H*R[k][0]);c=i.crop((0,t,W,t+int(W*.6)));c=c.resize((1200,720),Image.LANCZOS);c.save(f'site/img/tcc-{n}.webp',quality=82,method=6)
    if k=='3720':
        i.save(sys.argv[2] if len(sys.argv)>2 else os.devnull,'JPEG',quality=95)

# Junta os quadros do Blender (bNN.png bicho, sNN.png sombra) no WebP animado.
# uso: python monta.py <pasta dos quadros> [qualidade]
import sys,io
from PIL import Image
import numpy as np
from scipy.ndimage import gaussian_filter
d=sys.argv[1]; NF=32; L=640
def comp(f):
    b=Image.open(f'{d}/b{f:02d}.png').convert('RGBA'); s=Image.open(f'{d}/s{f:02d}.png').convert('RGBA').resize(b.size,Image.BICUBIC)
    a=np.array(s)[...,3].astype(float)/255; a=gaussian_filter(a,2.5); H,W=a.shape
    a=np.clip((a-.27)/.73,0,1)**1.15*.62
    m=lambda n,k: np.clip(np.minimum(np.arange(n),np.arange(n)[::-1])/k,0,1)
    a=a*m(W,60)[None]*m(H,30)[:,None]
    o=np.zeros(a.shape+(4,),'uint8'); o[...,:3]=(14,16,15); o[...,3]=a*255; r=Image.fromarray(o); r.alpha_composite(b); return r
F=[comp(f) for f in range(NF)]
bb=[f.getbbox() for f in F]; x0=min(b[0] for b in bb);y0=min(b[1] for b in bb);x1=max(b[2] for b in bb);y1=max(b[3] for b in bb); print('caixa',x0,y0,x1,y1,F[0].size)
x0=max(0,x0-12);y0=max(0,y0-10);x1=min(F[0].width,x1+12);y1=min(F[0].height,y1+6)
def red(i):
    i=i.crop((x0,y0,x1,y1)); h=round(i.height*L/i.width); return i.convert('RGBa').resize((L,h),Image.LANCZOS).convert('RGBA')
F=[red(f) for f in F]
S=Image.new('RGB',(4*L//2*1,8*(F[0].height//2)),(245,240,232))
for k,f in enumerate(F):
    g=f.resize((L//2,F[0].height//2),Image.LANCZOS); S.paste(g,((k%4)*(L//2),(k//4)*(F[0].height//2)),g)
S.save(f'{d}/folha.jpg',quality=90)
q=int(sys.argv[2]) if len(sys.argv)>2 else 80
F[0].save(f'{d}/tartaruga.webp',save_all=True,append_images=F[1:],duration=70,loop=0,quality=q,alpha_quality=80,method=6)
F[5].save(f'{d}/tartaruga-parada.webp',quality=88,method=6,alpha_quality=90)
import os; print(F[0].size,os.path.getsize(f'{d}/tartaruga.webp')//1024,'KB',os.path.getsize(f'{d}/tartaruga-parada.webp')//1024,'KB','escala',L/(x1-x0))

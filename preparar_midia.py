"""Prepara fotos (cortes sem rosto de terceiros, sem EXIF/GPS) e os dados das praias."""
import json,math,sys,urllib.request
from PIL import Image,ImageOps
SP=sys.argv[1]; O='site/img/'
G={}
for k in('sedam','coleta','perfil'):
    for l in open(f'{SP}/fotos/{k}.txt',encoding='utf-8'):
        i,r=l.split(' ',1); G[k,int(i)]=r.split(') ',1)[1].strip()
def s(src,n,box=None,w=1000):
    im=ImageOps.exif_transpose(Image.open(src)).convert('RGB')
    if box: a,b=im.size; im=im.crop((int(a*box[0]),int(b*box[1]),int(a*box[2]),int(b*box[3])))
    if im.width>w: im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    im.save(O+n+'.webp',quality=80,method=6); print(n,im.size)
s(G['perfil',0],'retrato',None,560)
s(G['sedam',16],'rio',(0,0,.8,1),1100)
s(G['sedam',25],'ficha',(.12,.645,.95,1),900)
s(G['sedam',0],'arvore',(0.1,.08,.95,.8),900)
s(f'{SP}/shot/obs.png','proj-guapore'); s(f'{SP}/shot/jogo.png','proj-trilha')
import fitz
b=urllib.request.urlopen(urllib.request.Request('https://periodicos.unir.br/index.php/rolimdemoura/article/download/7399/1390/29124',headers={'User-Agent':'Mozilla/5.0'}),timeout=60).read()
fitz.open(stream=b,filetype='pdf')[0].get_pixmap(dpi=110).save(f'{SP}/ev/art.png'); s(f'{SP}/ev/art.png','proj-artigo',(0,0,1,.52))
for i,n in(('q7EDrSjf_z0','proj-viveiro'),('LITwlj-lcrA','proj-praca')):
    open(f'{SP}/ev/{n}.jpg','wb').write(urllib.request.urlopen(f'https://i.ytimg.com/vi/{i}/hqdefault.jpg',timeout=20).read()); s(f'{SP}/ev/{n}.jpg',n,(0,.125,1,.875))
d=json.load(open(f'{SP}/web/praias.json',encoding='utf-8')); Y=[str(y) for y in range(2018,2027)]
KX=math.cos(math.radians(12.5)); px=lambda lon,lat:(round((lon+66.9)*KX*111.2,1),round((-7.9-lat)*111.2,1))
P=[[*px(p['lon'],p['lat']),*[round((p['anos'].get(y) or {}).get('area_ha') or 0,1) for y in Y]] for p in sorted(d['praias'],key=lambda p:p['km_rio'])]
ro=json.load(open(f'{SP}/web/ro.json'))['features'][0]['geometry']['coordinates'][0]
pin=[('Rolim de Moura',-61.778,-11.727),('Alta Floresta d’Oeste',-61.999,-11.935),('Terra Indígena Sete de Setembro',-61.2,-11.1),('Rio Guaporé',-64.23,-12.43)]
json.dump({'anos':[int(y) for y in Y],'resumo':[[r['praias_visiveis_count'],r['area_total_calha_ha']] for r in d['resumo_anual']],'praias':P,'ro':[px(*c[:2]) for c in ro],'pinos':[[n,*px(a,b)] for n,a,b in pin]},open('site/dados/guapore.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
xs=[p[0] for p in P];ys=[p[1] for p in P];print('praias',len(P),min(xs),max(xs),min(ys),max(ys)); r=[px(*c[:2]) for c in ro]; print('RO',min(a for a,_ in r),max(a for a,_ in r),min(b for _,b in r),max(b for _,b in r))

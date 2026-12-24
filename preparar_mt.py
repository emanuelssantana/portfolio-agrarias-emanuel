"""Junta o contorno de Mato Grosso (IBGE, malhas v3, qualidade minima) ao dados/guapore.json, na mesma projecao de preparar_midia.py.
Uso: python preparar_mt.py mt.json"""
import json,math,sys
KX=math.cos(math.radians(12.5)); px=lambda lon,lat:[round((lon+66.9)*KX*111.2,1),round((-7.9-lat)*111.2,1)]
g=json.load(open(sys.argv[1],encoding='utf-8'))['features'][0]['geometry']; a=g['coordinates']
r=a[0] if g['type']=='Polygon' else max((p[0] for p in a),key=len)
F='site/dados/guapore.json'; D=json.load(open(F,encoding='utf-8')); D['mt']=[px(*c[:2]) for c in r]
json.dump(D,open(F,'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':')); print(len(D['mt']))

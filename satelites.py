"""Desenha a mesma curva de rio como cada fonte da pesquisa a enxerga. Ilustrativo: nao usa dado real."""
import math,random
W,H=30,15
def classe(x,y):
    c=7.4+3.1*math.sin(x/30*2*math.pi*.95-.5); d=y-c
    if abs(d)<2.7:
        # areia no lado de dentro das duas curvas
        if ((x-8)/6.2)**2+((y-8.6)/2.3)**2<1 and d<.4 or ((x-22)/5.6)**2+((y-6.4)/2.1)**2<1 and d>-.4: return 'a'
        return 'g'
    return 'm'
G=[[classe(x+.5,y+.5) for x in range(W)] for y in range(H)]
def junta(cor,w,h,s=1):
    """um caminho por cor, juntando pontos vizinhos da mesma linha"""
    P={}
    for y in range(h):
        x=0
        while x<w:
            k=x
            while k<w and cor[y][k]==cor[y][x]: k+=1
            P.setdefault(cor[y][x],[]).append(f'M{x*s} {y*s}h{(k-x)*s}v{s}h-{(k-x)*s}z'); x=k
    return ''.join(f'<path fill="{c}" stroke="{c}" stroke-width=".06" d="{"".join(v)}"/>' for c,v in P.items())
def svg(corpo,alt,extra=''): return f'<svg class="cena" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice" role="img" aria-label="{alt}"><g shape-rendering="crispEdges">{corpo}</g>{extra}</svg>'
NUV='M17.2 6.3a2.1 2.1 0 0 1 .5-4.1 2.9 2.9 0 0 1 5.3-.3 2.2 2.2 0 0 1 3.4 1.7 1.5 1.5 0 0 1-.3 2.7z'
def cenas():
    r=random.Random(7); T={'a':['#ead3a0','#e2c88f','#f0dcb0'],'g':['#2f7480','#2b6c79'],'m':['#2f6b3f','#285f38','#377648','#235532']}
    s2=[[r.choice(T[c]) for c in l] for l in G]
    rgb=lambda c:[int(c[i:i+2],16) for i in(1,3,5)]
    l8=[[ '#%02x%02x%02x'%tuple(sum(rgb(s2[y*3+j][x*3+i])[k] for i in range(3) for j in range(3))//9//6*6 for k in range(3)) for x in range(10)] for y in range(5)]
    R={'a':['#56676a','#4c5c5f'],'g':['#0a1518','#0d1a1e'],'m':['#8fa1a3','#a9b9ba','#7c8e90','#c0cdcd']}
    s1=[[r.choice(R[c]) for c in l] for l in G]
    Dw={'a':['#ecd29b','#dfc182'],'g':['#123c48'],'m':['#0b2b31']}
    viz=lambda x,y:all(0<=x+i<W and 0<=y+j<H and G[y+j][x+i]=='a' for i,j in((1,0),(-1,0),(0,1)))
    dw=[[r.choice(Dw[c if c!='a' or viz(x,y) else 'g']) for x,c in enumerate(l)] for y,l in enumerate(G)]
    b=''.join(f'<rect x="{.6+i*.45:.2f}" y="{7.5-v:.2f}" width=".3" height="{2*v:.2f}" fill="{r.choice(["#b7ff45","#ecd29b","#7fb0b8"])}"/>' for i,v in enumerate(.6+5.6*r.random()**1.3 for _ in range(64)))
    return dict(s2=svg(junta(s2,W,H),'Desenho de uma curva de rio com areia clara, água e mata, em pontos pequenos',f'<path d="{NUV}" fill="#fff"/>'),
     l8=svg(junta(l8,10,5,3),'A mesma curva de rio em pontos três vezes maiores',f'<path d="{NUV}" fill="#fff"/>'),
     dw=svg(junta(dw,W,H),'A mesma curva de rio, com a areia acesa, o resto apagado e uma falha onde havia nuvem',f'<path d="{NUV}" fill="#04171c" stroke="#ffffff55" stroke-width=".12"/>'),
     s1=svg(junta(s1,W,H),'A mesma curva de rio em tons de cinza, com a água escura e a nuvem apenas contornada',f'<path d="{NUV}" fill="none" stroke="#fff" stroke-width=".18" stroke-dasharray=".5 .4"/>'),
     em=f'<svg class="cena em" viewBox="0 0 {W} {H}" role="img" aria-label="64 barras de alturas diferentes, uma para cada valor">{b}</svg>')

"""Gera site/index.html a partir de curriculo.json. Uso: python gerar.py"""
import json,html,re,pathlib
C=json.load(open('curriculo.json',encoding='utf-8')); D=json.load(open('site/dados/guapore.json',encoding='utf-8')); e=html.escape
def ic(n): return re.sub(r'\s+',' ',re.sub(r'<!--.*?-->|class="[^"]*"|width="24"|height="24"','',pathlib.Path(f'icones/{n}.svg').read_text(),flags=re.S)).replace('<svg','<svg class="ic" aria-hidden="true"').strip()
from PIL import Image
def img(n,alt,lazy=True):
    w,h=Image.open(f'site/img/{n}.webp').size; return f'<img src="img/{n}.webp" alt="{e(alt)}" width="{w}" height="{h}"'+(' loading="lazy"' if lazy else '')+'>'
def d3(n,c='',k=0):
    w,h=Image.open(f'site/img/d-{n}.webp').size; return f'<img class="d3 {c}" style="--d:{k}" src="img/d-{n}.webp" alt="" width="{w}" height="{h}" loading="lazy">'
# desenhos animados próprios: icones/animados.json. Parado, cada um já mostra o estado final
AN=json.load(open('icones/animados.json',encoding='utf-8'));_v=[0]
def an(k,c=''):
    _v[0]+=1;x=re.sub(r"class='([^']*\bxtr\b[^']*)'",r"class='\1' pathLength='1'",AN[k])
    return f'<svg class="an {c}" viewBox="0 0 {"96 72" if k[:5]=="campo" else "48 48"}" aria-hidden="true" style="--i:{_v[0]*3%7}">{x}</svg>'
tem=lambda f: pathlib.Path('site/img/'+f).exists()
br=lambda v:f'{v:,.0f}'.replace(',','.')
ext='target="_blank" rel="noopener"'
mx=max(a for _,a in D['resumo'])
bar=lambda: '<ol class="barras">'+''.join(f'<li style="--v:{a/mx:.3f}"><b>{br(a)}</b><i></i><span>{y}</span></li>' for y,(n,a) in zip(D['anos'],D['resumo']))+'</ol><p class="fonte">Hectares nas praias do inventário, ano a ano. Fonte: base do painel Guaporé GeoAI, 2026.</p>'
def bento(a):
    m=img(a['img'],a['alt']) if 'img' in a else bar() if a.get('grafico') else d3({'mapas':'camadas','modelos':'modelo'}[a['id']],'',1)
    return f'<article class="tile t-{a["id"]}" data-q><div class="tx"><h3>{e(a["nome"])}</h3><p>{e(a["texto"])}</p></div>{d3("satelite","sat") if a["id"]=="satelite" else ""}<div class="md">{m}</div></article>'
URL='https://agenciacriativoprime.com.br/portfolios/engenheiroflorestalemanueljosenerisantana/'
COR=dict(googleearthengine='4285F4',qgis='589632',python='3776AB',scikitlearn='F7931E',googlecolab='E37400',googlebigquery='4285F4',nasa='0B3D91',javascript='B59E00',html5='E34F26',wordpress='21759B',sketchup='005F9E',adobelightroom='0B6FB8',adobephotoshop='0B6FB8')
def lg(n):
    if n[0]=='*': return ic(n[1:]).replace('class="ic"','class="ic lg"')
    v=re.search(r'<path[^>]*/>',pathlib.Path(f'logos/{n}.svg').read_text(encoding='utf-8'))[0]
    return f'<svg class="lg" viewBox="0 0 24 24" aria-hidden="true" fill="#{COR[n]}">{v}</svg>'
def link(t,u,c='bt'): return f'<a class="{c}" href="{e(u)}" {"" if u[0]=="#" or u.startswith("mailto") else ext}>{e(t)}</a>'
def capa(p):
    # imagem embaixo, vídeo por cima: sem o vídeo, sem script ou com pouco movimento, fica a imagem
    c='capa-'+p['capa'];v=f'<video src="img/{c}.mp4" muted loop playsinline preload="none" tabindex="-1" aria-hidden="true"></video>' if tem(c+'.mp4') else ''
    return f'<div class="pi">{img(c if tem(c+".webp") else p["img"],"")}{v}</div>'
def proj(p):
    b=''.join(link(t,u,'bt' if k==0 else 'bt2') for k,(t,u) in enumerate(p['botoes']))
    return f'<li data-q>{capa(p)}<div class="pb"><h3>{an("p-"+p["capa"])}<span>{e(p["nome"])}</span></h3><span class="ano">{e(p["ano"])}</span><dl data-dobra="-1"><div><dt>Problema</dt><dd>{e(p["problema"])}</dd></div><div><dt>O que fiz</dt><dd>{e(p["fiz"])}</dd></div><div><dt>Resultado</dt><dd>{e(p["resultado"])}</dd></div></dl><div class="lgs">{"".join(map(lg,p["logos"]))}</div><p class="bts">{b}</p></div></li>'
def galeria():
    # ideia da Elastic Gallery de Daiwiik Harihar (21st.dev), refeita sem React
    P=''.join(f'<li{" class=on" if k==0 else ""}><button type="button" aria-pressed="{"true" if k==0 else "false"}">{img("p-"+n,"")}<span>{e(t)}</span></button></li>' for k,(n,t) in enumerate(C['paisagens']))
    return f'<div class="eg" role="group" aria-label="Fotos do rio Guaporé"><ul>{P}</ul><button type="button" class="egp" aria-pressed="false">{ic("pause")}{ic("play")}<span>Pausar as fotos</span></button></div>'
def passo(p):
    l=p['logo'];m='<b class="un">UNIR</b>' if l=='UNIR' else img(l,'') if l.startswith('i-') else lg(l)
    return f'<li data-q><div class="pl{" es" if l=="UNIR" or l.startswith("i-") else ""}">{m}</div><div><span>{e(p["quando"])}</span><h3>{e(p["nome"])}</h3><p>{e(p["texto"])}</p>{link(*p["botao"],"bt2") if "botao" in p else ""}</div></li>'
# mapa em perspectiva: eixo vertical achatado, com espessura
K3=.52;t3=lambda x,y:(round(x,1),round(y*K3+190,1))
topo3=' '.join('%s,%s'%t3(x,y) for x,y in D['ro'])
rio3=''.join('<circle cx="%s" cy="%s" r="1.7"/>'%t3(p[0],p[1]) for p in D['praias'][::3])
PIN={'Rolim de Moura':('retrato',10,-262,'Rolim de Moura'),'Alta Floresta d’Oeste':('ficha',-165,-205,'Alta Floresta d’Oeste'),'Terra Indígena Sete de Setembro':('i-reseba',62,-175,'TI Sete de Setembro'),'Rio Guaporé':('campo',-70,-150,'Rio Guaporé')}
def alfinete(k,n,x,y):
    f,dx,dy,rot=PIN[n];R=30 if f[:2]=='i-' else 44;a,b=t3(x,y);X,Y=a+dx,b+dy;im=f'<image href="img/{f}.webp" x="{X-R}" y="{Y-R}" width="{2*R}" height="{2*R}" preserveAspectRatio="xMidYMid {"meet" if f[:2]=="i-" else "slice"}" clip-path="url(#c{k})"/>'
    return f'<g class="al" style="--k:{k}"><line x1="{a}" y1="{b}" x2="{X}" y2="{Y+44}"/><ellipse cx="{a}" cy="{b}" rx="9" ry="5"/><clipPath id="c{k}"><circle cx="{X}" cy="{Y}" r="44"/></clipPath><circle class="fd" cx="{X}" cy="{Y}" r="44"/>{im}<circle class="ar" cx="{X}" cy="{Y}" r="44"/><text x="{X}" y="{Y+72 if n[:5]=="Terra" else Y-56}" text-anchor="middle">{e(rot)}</text></g>'
mapa3='<svg viewBox="-40 55 900 600" role="img" aria-label="Mapa de Rondônia em perspectiva com Rolim de Moura, Alta Floresta d’Oeste, Terra Indígena Sete de Setembro e o rio Guaporé"><polygon class="s2" points="'+topo3+'" transform="translate(0 26)"/><polygon class="s1" points="'+topo3+'"/><g class="r">'+rio3+'</g>'+''.join(alfinete(k,*q) for k,q in enumerate(D['pinos']))+'</svg>'
# grafico do corredor: medido ate 2026, cenario depois
def corredor():
    M=12415;o=''.join(f'<li class="me" style="--v:{v/M:.4f}"><b>{br(v)}</b><i></i><span>{y}</span></li>' for y,v in D['medido'])
    c=''.join(f'<li class="ce" style="--v:{v/M:.4f};--a:{a/M:.4f};--z:{z/M:.4f}"><b>{br(v)}</b><i></i><u></u><span>{2027+k}</span></li>' for k,(v,a,z) in enumerate(D['cenarios']['Neutro']))
    return f'<div class="cor"><div class="cg"><p class="cl me">Medido até outubro de 2026</p><p class="cl ce">Cenário depois de 2026</p><ol class="cb">{o}{c}</ol></div><div class="cs" role="group" aria-labelledby="csr"><p id="csr">Escolha um cenário para 2027 a 2030</p>'+''.join(f'<button type="button" aria-pressed="{"true" if k==0 else "false"}">{an(f"c{k}")}<span>{e(n)}</span></button>' for k,n in enumerate(D['cenarios']))+'</div><p class="fonte">Hectares de areia somados nos oito setores do rio. É outra medida, maior que a soma praia a praia de “O que eu faço”. No cenário neutro, o clima entra igual em todos os anos, por isso o valor central se repete. 2024 pode ter sobreposição entre setores. O traço vertical mostra a faixa de P10 a P90. Fonte: monografia, UNIR, 2026, tabelas 10 e 18.</p></div>'
seta=lambda c='':f'<span class="st {c}" aria-hidden="true"></span>'
N3=['satelite','clima','rio','modelo','validacao','cenarios','painel']
def no(n,t,x,l): return f'<div class="no">{d3(N3[n-1],"",n)}{"<div class=\"lgs\">"+"".join(map(lg,l))+"</div>" if l else ""}<h4>{e(t)}</h4><p>{e(x)}</p></div>'
metodo='<div class="mt"><div class="cj">'+no(1,'Satélites','Sentinel-2: B2, B3, B4, B8 e B11. Sentinel-1: radar VV e VH. Landsat 8/9: B2 a B6. Dynamic World: solo exposto.',['googleearthengine','nasa'])+no(2,'Rio e clima','Nível do rio, chuva, El Niño e Atlântico.',[])+'</div>'+seta()+no(3,'Praias','1.234 praias com identificação fixa, acompanhadas ano a ano.',[])+seta()+'<div class="cj">'+no(4,'Modelos','SVM, Random Forest e ExtraTrees leem os 64 valores do Satellite Embedding. Gradient Boosting estima a área.',['python','scikitlearn','googlecolab'])+seta('dd')+no(5,'Validação','Teste no ano seguinte e conferência visual de 200 pontos.',[])+'</div>'+seta()+no(6,'Cenários','Quatro cenários, de 2027 a 2030.',[])+seta()+no(7,'Painel aberto','Mapas e gráficos na web. Tabelas no BigQuery.',['javascript','html5','googlebigquery'])+'</div>'
import satelites
CE=satelites.cenas()
# jeito de ver de cada fonte, por cima do desenho da curva de rio (30 x 15)
_s=lambda x:f'<svg class="an ve" viewBox="0 0 30 15" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{x}</svg>'
VE=dict(s2=_s("<path class='passa' fill='#fff' opacity='.22' d='M0 0h3.4v15H0z'/><path class='passa' stroke='#fff' stroke-width='.14' d='M3.400 0v15'/>"),
 l8=_s("<path class='salta' stroke='#fff' stroke-width='.28' d='M12 6h3v3h-3z'/>"),
 dw=_s("<path class='passa' stroke='#b7ff45' stroke-width='.22' d='M3.400 0v15'/><g class='xpk' fill='#04171c' stroke='#b7ff45' stroke-width='.14'><rect x='4.600' y='10.700' width='5.600' height='2.100' rx='1'/></g><text x='7.400' y='12.200' text-anchor='middle' font-size='1.250' font-weight='600' fill='#fff'>areia</text>"),
 s1=_s("<g stroke='#b7ff45' stroke-width='.2'><path class='pulso' d='M2 3q13 4 26 0'/><path class='pulso' style='--w:.4s' d='M2 3q13 4 26 0'/><path class='pulso' style='--w:.8s' d='M2 3q13 4 26 0'/></g>"),em='')
def sat(k,n,tp,ve,fez):
    return f'<li data-q class="s-{k}"><div class="ce2">{CE[k]}{VE[k]}</div><div class="sx"><h4>{an(k)}<b>{e(n)}</b></h4><span>{e(tp)}</span><dl data-dobra="1"><div><dt>Na pesquisa</dt><dd>{e(fez)}</dd></div><div><dt>O que enxerga</dt><dd>{e(ve).replace("Sentinel-2",'<b class="nb">Sentinel-2</b>')}</dd></div></dl></div></li>'
def satelite5():
    S=C['tcc']['satelites'];pz=''.join(f'<li style="--p:{v}"><b>{v}%</b><span>{e(n)}</span></li>' for n,v in C['pesos'])
    return '<p class="lead ls">A mesma curva de rio em quatro fontes. Na quinta, os 64 números de um único ponto.</p><div class="s5"><ul class="s3">'+''.join(sat(*q) for q in S[:3])+f'</ul><div class="pz"><p>As três medidas formam a área de referência das quatro áreas focais</p><ol>{pz}</ol></div><ul class="s2l">'+''.join(sat(*q) for q in S[3:])+'</ul></div><p class="fonte">Desenhos ilustrativos. Os pesos são uma escolha minha, feita antes da modelagem. Em ano sem Landsat, vale só o Sentinel-2. Fonte: monografia, UNIR, 2026, seções 3.2 e 3.3.</p>'
L=C['links'];T=C['tcc'];K=C['campo'];OG='https://agenciacriativoprime.com.br/wp-content/plugins/portfolio-agrarias-emanuel/site/img/compartilhar.jpg'
CV='https://docs.google.com/document/d/1ayxF9_ZGUQ4vFrmKkthMnDN0kGr6D1yL/preview'
dock=''.join(f'<a href="{u}" {"" if u.startswith("mailto") else ext}>{ic(i)}<span>{n}</span></a>' for n,u,i in(('Lattes',L['Lattes'],'lattes'),('LinkedIn',L['LinkedIn'],'linkedin'),('ORCID',L['ORCID'],'orcid'),('GitHub',L['GitHub'],'github'),('E-mail',L['E-mail'],'mail'),('Currículo',e(CV),'file-down')))
ld={"@context":"https://schema.org","@type":"Person","name":C['nomeCompleto'],"alternateName":C['nome'],"address":{"@type":"PostalAddress","addressLocality":"Rolim de Moura","addressRegion":"RO","addressCountry":"BR"},"alumniOf":"Universidade Federal de Rondônia","knowsAbout":C['ferramentas'],"sameAs":[L[k] for k in('Lattes','LinkedIn','ORCID')]}
GT=[('qgis','QGIS','Mapas, perímetros e pontos'),('googleearthengine','Google Earth Engine','Séries de satélite na nuvem'),('googlecolab','Google Colab','Análises em Python'),('python','Python','Modelos e gráficos')]
ferr=''.join(f'<li>{lg(a)}{e(b)}</li>' for a,b in C['faixa'])
FIM=''.join(f'<a class="lk{" pri" if k==0 else ""}" href="{e(u)}" {"" if u.startswith("mailto") else ext}>{an(f"f{k}")}<span>{t}</span></a>' for k,(t,u) in enumerate((('Escrever para Emanuel',L['E-mail']),('Abrir o currículo',CV),('LinkedIn',L['LinkedIn']),('Lattes',L['Lattes']),('ORCID',L['ORCID']),('GitHub',L['GitHub']))))
# tartaruga que anda (img/tartaruga.webp). Sem o arquivo, usa a ilustração parada
if tem('tartaruga.webp'): _w,_h=Image.open('site/img/tartaruga.webp').size;TAR=f'<div class="tar"><img class="viva" src="img/tartaruga.webp" alt="Tartaruga caminhando" width="{_w}" height="{_h}" loading="lazy"></div>'
else: TAR='<div class="tar">'+d3('tartaruga')+'</div>'
H=f'''<!doctype html><html lang="pt-BR"><head><!--META--><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="canonical" href="{URL}"><title>Emanuel Santana: engenharia florestal com satélite, mapas e dados</title><meta name="description" content="{e(C['intro'])}"><link rel="icon" href="img/retrato.webp"><meta name="theme-color" content="#04171c">
<meta property="og:title" content="Emanuel Santana: engenharia florestal com satélite, mapas e dados"><meta property="og:description" content="{e(C['intro'])}"><meta property="og:type" content="profile"><meta property="og:url" content="{URL}"><meta property="og:image" content="{OG}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Emanuel Santana em um barco no rio Guaporé"><meta name="twitter:card" content="summary_large_image">
<!--/META--><link rel="preload" href="fontes/montserrat.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="estilo.css"><script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script></head><body style="margin:0"><!--PAE--><div class="pae">
<a class="pular" href="#conteudo">Pular para o conteúdo</a>
<header class="topo"><a class="marca" href="#inicio">Emanuel Santana</a><nav aria-label="Seções"><a href="#atuacao">Atuação</a><a href="#campo">Campo</a><a href="#projetos">Projetos</a><a href="#pesquisa">Pesquisa</a><a href="#tecnologias">Tecnologias</a><a href="#percurso">Percurso</a><a href="#formacao">Formação</a></nav><button class="buscar" type="button" aria-haspopup="dialog">{ic('search')}<span>Buscar</span></button></header>
<div id="conteudo"><section class="capa" id="inicio"><canvas aria-hidden="true"></canvas>
<div class="quem">{img('retrato','Retrato de Emanuel Santana',False)}<p><b>{e(C['nome'])}</b><br><strong>Engenheiro Florestal e Desenvolvedor Full Stack Geoespacial</strong><br>{e(C['local'])}, <time id="hora"></time></p></div>
<h1>{e(C['titulo'])}</h1><p class="intro">{e(C['intro'])}</p><ul class="esp">{''.join(f'<li><b>{e(a)}</b> {e(b)}</li>' for a,b in C['especialidades'])}</ul><p class="bts"><a class="bt" href="#pesquisa">Assistir à apresentação</a>{link("Ler a pesquisa",T["riunir"],"bt2")}{link("Ler o artigo",next(p for p in C["projetos"] if "rtigo" in p["botoes"][0][0])["botoes"][0][1],"bt2")}{link("Mapa de fogo ao vivo","https://agenciacriativoprime.com.br/engenhariaflorestal/mapadefogonortebrasil/","bt2")}<a class="bt2" href="#projetos">Ver os projetos</a></p>
<div class="rio"><p id="leitura" aria-live="off">Em 2024, 820 das 1.234 praias do inventário somaram 4.738 hectares no rio Guaporé.</p><div class="ctrl"><button id="tocar" type="button" aria-label="Animar os anos">{ic('play')}{ic('pause')}</button><input id="ano" type="range" min="0" max="8" step="1" value="6" aria-label="Ano" aria-valuetext="2024"><output id="anotxt" for="ano">2024</output></div><p class="fonte">Cada ponto é uma praia do inventário da pesquisa. O tamanho acompanha a área em cada ano.</p></div></section>
<section class="gt" aria-labelledby="gt"><h2 id="gt">Minhas principais ferramentas de geotecnologia</h2><ul>{"".join(f"<li>{lg(a)}<b>{b}</b><span>{x}</span></li>" for a,b,x in GT)}</ul></section>
<section class="faixa" aria-label="Ferramentas que uso"><div class="corre"><ul>{ferr}</ul><ul aria-hidden="true">{ferr}</ul></div><button type="button" id="parar" aria-pressed="false">Pausar</button></section>
<section class="papel" id="atuacao"><h2 class="ti">{ic("layers")}O que eu faço</h2><div class="bento">{''.join(map(bento,C['atuacao']))}</div></section>
<section class="papel" id="campo"><h2 class="ti">{ic("trees")}No campo</h2><div class="cp"><figure class="cr">{img('campo',K['foto'])}{img('barco','Emanuel sorri dentro do barco, de colete salva-vidas')}{img('guapore','Emanuel sentado na proa do barco, no rio Guaporé')}<figcaption>{e(K['legenda'])}</figcaption></figure><div><p class="cpi">{e(K['intro'])}</p><ul class="cl5" data-dobra="3" data-rot="mais 2 atividades">{''.join(f'<li data-q>{an(f"campo{k}")}<div><h3>{e(a)}</h3><p>{e(b)}</p></div></li>' for k,(a,b) in enumerate(K['itens']))}</ul></div></div>
<div class="tit">{d3("camera")}<div><h3 class="cur">Paisagens do Guaporé, fotografadas por mim</h3><p class="fonte">Fotos: Emanuel Santana, outubro de 2026.</p></div></div>{galeria()}</section>
<section class="papel" id="projetos"><h2 class="ti">{ic("briefcase")}Projetos</h2><ul class="lista" data-dobra="4" data-rot="mais 3 projetos">{''.join(map(proj,C['projetos']))}</ul></section>
<section class="noite" id="pesquisa"><div class="tc"><div><h2>{e(T['titulo'])}</h2><p class="lead">{e(T['texto'])}</p><p class="acoes"><a class="bt" href="{T['riunir']}" {ext}>Ler a pesquisa na UNIR</a><a href="{T['mapa']}" {ext}>Abrir o mapa</a><a href="{T['cenarios']}" {ext}>Ver os cenários</a>{link("Vídeos da apresentação","https://www.youtube.com/playlist?list="+T["playlist"],"")}</p></div>
<div class="vd" data-l="{T['playlist']}"><button type="button" class="vp"><span class="car">{''.join(img(f'tcc-{n}','') for n in range(1,7))}</span><span class="vb">{ic('play')}Assistir à apresentação</span></button><p class="fonte">Lista de vídeos da pesquisa.</p></div></div>
<dl class="num">{''.join(f'<div data-q><dt>{e(b)}</dt><dd>{an(f"n{k}")}<span class="nu">{e(a)}</span></dd></div>' for k,(a,b) in enumerate(T['numeros']))}</dl><p class="fonte">Fonte dos números: <a href="{T['riunir']}" {ext}>monografia, UNIR, 2026</a>.</p><h3 class="sb ca">{an("areia")}<span>Quanto de areia aparece nos oito setores do rio</span></h3>{corredor()}<p class="limite">{e(T['limite'])}</p>
<h3 class="sb">As quatro áreas focais do estudo</h3><div class="pn"><div class="pc1"><canvas role="img" aria-label="Praias em volta de cada área de estudo, ano a ano"></canvas></div><div class="pi1"><div class="pt1" role="group" aria-label="Área de estudo">{''.join(f'<button type="button" aria-pressed="{"true" if k==0 else "false"}">{q[0]}</button>' for k,q in enumerate(D['polos']))}</div><h4>{D['polos'][0][0]}: {D['polos'][0][1]}</h4><dl><div><dt>Tipo de trecho</dt><dd>{D['polos'][0][3]}</dd></div><div><dt>Areia média, 2017 a 2026</dt><dd>{D['polos'][0][4]} ha</dd></div><div><dt>Na seca de 2024</dt><dd>{D['polos'][0][5]} ha</dd></div></dl></div></div>
<p class="fonte lp">Traçado aproximado do rio, ligando as praias do inventário. O círculo cresce com a área e está ampliado para aparecer.</p>
<h3 class="sb" id="satelites">O papel de cada satélite</h3>{satelite5()}
<h3 class="sb">Como o estudo funciona</h3><div data-dobra="0" data-rot="o passo a passo">{metodo}</div>
<h3 class="sb">O que outros estudos encontraram</h3><ul class="cmp" data-dobra="2" data-rot="mais 2 estudos">{''.join(f'<li data-q>{d3(i,"",k)}<div><h4>{e(a)}</h4><span>{e(b)}</span><dl><div><dt>Lá</dt><dd>{e(c)}</dd></div><div><dt>No Guaporé</dt><dd>{e(d)}</dd></div></dl></div></li>' for k,(i,a,b,c,d) in enumerate(T['comparacao']))}</ul><p class="fonte">Cada estudo mede uma coisa diferente. Os números servem de contexto e não formam um ranking. Fonte: monografia, UNIR, 2026, seções 4.3 e 4.4.</p></section>
<section class="papel" id="tecnologias"><h2 class="ti">{ic("monitor")}O que usei e para quê</h2><ul class="sk" data-dobra="5" data-rot="mais 7 ferramentas">{''.join(f'<li data-q>{lg(l)}<div><h3>{e(a)}</h3><p>{e(b)}</p></div></li>' for l,a,b in C['stack'])}</ul></section>
<section class="papel" id="percurso"><h2 class="ti">{ic("map-pinned")}Percurso</h2><figure class="mapa">{mapa3}<figcaption>Lugares em que trabalhei ou pesquisei. Posições aproximadas. Contorno: IBGE.</figcaption></figure><ol class="linha" data-dobra="-5" data-rot="os 4 primeiros passos">{''.join(map(passo,C['percurso']))}</ol></section>
<section class="papel" id="formacao"><h2 class="ti">{ic("graduation-cap")}Formação e habilidades</h2><p class="grad" data-q><b>Engenharia Florestal, UNIR, campus Rolim de Moura.</b> Curso concluído em 2026. {e(C['situacao'])}</p>
<div class="tit">{d3("muda")}<div><h3 class="cur c1">Base em ciências agrárias</h3><p class="fonte">Disciplinas em que fui aprovado na UNIR. Passe o mouse ou toque para ver a ligação com satélites e campo.</p></div></div><div class="hab ha" data-dobra="2" data-rot="mais 2 grupos">{''.join(f'<div data-q><h3>{an(f"g{j}")}{e(g)}</h3><ul>{"".join(f'<li>{an(f"d{j}{k}")}<button type="button" class="dq" aria-describedby="q{sum(map(ord,x))}">{e(x)}</button><span role="tooltip" id="q{sum(map(ord,x))}">{e(C["porque"][x])}</span></li>' for k,x in enumerate(v))}</ul></div>' for j,(g,v) in enumerate(C['agrarias'].items()))}</div>
<div class="tit">{d3("celular","",2)}<div><h3 class="cur">Tecnologia e ferramentas</h3><p class="fonte">Passe o mouse ou toque para ver como usei cada uma.</p></div></div><div class="hab hi" data-dobra="2" data-rot="mais 2 grupos">{''.join(f'<div data-q><h3>{e(g)}</h3><ul>{"".join(f'<li>{lg(C["dicas"][x][0])}<button type="button" class="dq" aria-describedby="h{sum(map(ord,x))}">{e(x)}</button><span role="tooltip" id="h{sum(map(ord,x))}">{e(C["dicas"][x][1])}</span></li>' for x in v)}</ul></div>' for g,v in C['habilidades'].items())}</div>
<h3 class="cur">Geotecnologia e cursos</h3><ul class="cursos" data-dobra="3" data-rot="mais 3 cursos">{''.join(f'<li data-q>{an(f"u{k}")}<div><b>{e(a)}</b><span>{e(b)}</span></div></li>' for k,(a,b) in enumerate(C['cursos']))}</ul></section></div>
<section class="fecho" id="contato">{TAR}<p>Tem um rio, uma área ou uma planilha que precisa virar mapa?</p><span class="disp">Estou disponível para vagas, projetos, consultoria e pesquisa em ciências agrárias, ambientais e geotecnologia.</span><div class="fim">{FIM}</div><small>Projeto, conteúdo, fotos e direção: Emanuel Santana. As marcas pertencem aos seus donos.</small></section>
<nav class="dock" aria-label="Perfis e contato">{dock}</nav>
<dialog id="busca" aria-label="Buscar no portfólio"><form method="dialog"><label for="q">Buscar em projetos, cursos e habilidades</label><div><input id="q" type="search" autocomplete="off" placeholder="Ex.: QGIS"><button>Fechar</button></div></form><ul id="res"></ul><p id="vazio" hidden>Nada encontrado. Tente uma ferramenta, como QGIS, ou um lugar, como Guaporé.</p></dialog></div><!--/PAE-->
<script src="app.js" defer></script></body></html>'''
def escopo(c,pre='.pae'):
    o='';i=0;c=re.sub(r'/\*.*?\*/','',c,flags=re.S)
    while i<len(c):
        a=c.find('{',i)
        if a<0: break
        h=c[i:a].strip();n=1;k=a+1
        while n: n+={'{':1,'}':-1}.get(c[k],0);k+=1
        corpo=c[a+1:k-1];i=k
        if h.startswith(('@media','@supports')): o+=h+'{'+escopo(corpo,pre)+'}\n'
        elif h[0]=='@': o+=h+'{'+corpo+'}\n'
        else:
            q=[x.strip() for x in re.split(r',(?![^(]*\))',h)]
            o+=','.join(pre if x in(':root','body') else x if x=='html' else pre+' '+x for x in q)+'{'+corpo+'}\n'
    return o
pathlib.Path('site/estilo.css').write_text('/* Gerado de estilo.src.css. Faixa adaptada de Magic UI Marquee (MIT, (c) Magic UI) */\n'+escopo(pathlib.Path('estilo.src.css').read_text(encoding='utf-8')),encoding='utf-8',newline='\n')
pathlib.Path('site/index.html').write_text(H,encoding='utf-8'); json.dump(C,open('site/dados/curriculo.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print('ok',len(H))

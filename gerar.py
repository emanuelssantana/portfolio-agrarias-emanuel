"""Gera site/index.html a partir de curriculo.json. Uso: python gerar.py"""
import json,html,re,pathlib
C=json.load(open('curriculo.json',encoding='utf-8')); D=json.load(open('site/dados/guapore.json',encoding='utf-8')); e=html.escape
def ic(n): return re.sub(r'\s+',' ',re.sub(r'<!--.*?-->|class="[^"]*"|width="24"|height="24"','',pathlib.Path(f'icones/{n}.svg').read_text(),flags=re.S)).replace('<svg','<svg class="ic" aria-hidden="true"').strip()
from PIL import Image
def img(n,alt,lazy=True):
    w,h=Image.open(f'site/img/{n}.webp').size; return f'<img src="img/{n}.webp" alt="{e(alt)}" width="{w}" height="{h}"'+(' loading="lazy"' if lazy else '')+'>'
br=lambda v:f'{v:,.0f}'.replace(',','.')
ext='target="_blank" rel="noopener"'
mx=max(a for _,a in D['resumo'])
bar=lambda: '<ol class="barras">'+''.join(f'<li style="--v:{a/mx:.3f}"><b>{br(a)}</b><i></i><span>{y}</span></li>' for y,(n,a) in zip(D['anos'],D['resumo']))+'</ol><p class="fonte">Hectares de praia por ano. Fonte: base do painel do TCC, 2026.</p>'
def bento(a):
    m=img(a['img'],a['alt']) if 'img' in a else bar() if a.get('grafico') else ic(a['icone'])
    return f'<article class="tile t-{a["id"]}" data-q><div class="tx"><h3>{e(a["nome"])}</h3><p>{e(a["texto"])}</p></div><div class="md">{m}</div></article>'
def proj(p):
    a=f'<a href="{p["url"]}" {ext}>{e(p["acao"])}<span class="sr"> de {e(p["nome"])}</span></a>' if 'url' in p else '<span class="semlink">Sem demonstração pública</span>'
    return f'<li data-q><div class="pt"><h3>{e(p["nome"])}</h3><span class="ano">{e(p["ano"])}</span></div><p>{e(p["texto"])}</p>{a}<div class="pi">{img(p["img"],"")}</div></li>'
pts=' '.join(f'{x},{y}' for x,y in D['ro'])
rio=''.join(f'<circle cx="{p[0]}" cy="{p[1]}" r="1.6"/>' for p in D['praias'][::4])
ROT={'Rolim de Moura':(14,-10,'start'),'Alta Floresta d’Oeste':(-14,22,'end'),'Terra Indígena Sete de Setembro':(-14,-12,'end'),'Rio Guaporé':(-6,60,'middle')}
pin=''.join(f'<g transform="translate({x} {y})"><circle r="8"/><text x="{ROT[n][0]}" y="{ROT[n][1]}" text-anchor="{ROT[n][2]}">{e(n)}</text></g>' for n,x,y in D['pinos'])
L=C['links'];T=C['tcc'];K=C['campo'];OG='https://agenciacriativoprime.com.br/wp-content/plugins/portfolio-agrarias-emanuel/site/img/compartilhar.jpg'
dock=''.join(f'<a href="{u}" {"" if u.startswith("mailto") else ext}>{ic(i)}<span>{n}</span></a>' for n,u,i in(('Lattes',L['Lattes'],'graduation-cap'),('LinkedIn',L['LinkedIn'],'linkedin'),('ORCID',L['ORCID'],'id-card'),('GitHub',L['GitHub'],'github'),('E-mail',L['E-mail'],'mail'),('Currículo','Curriculo_Emanuel_Santana.pdf','file-down')))
ld={"@context":"https://schema.org","@type":"Person","name":C['nomeCompleto'],"alternateName":C['nome'],"address":{"@type":"PostalAddress","addressLocality":"Rolim de Moura","addressRegion":"RO","addressCountry":"BR"},"alumniOf":"Universidade Federal de Rondônia","knowsAbout":C['ferramentas'],"sameAs":[L[k] for k in('Lattes','LinkedIn','ORCID')]}
ferr=''.join(f'<li>{e(f)}</li>' for f in C['ferramentas'])
H=f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="canonical" href="https://agenciacriativoprime.com.br/emanuel-santana/"><title>Emanuel Santana: engenharia florestal com satélite e dados</title><meta name="description" content="{e(C['intro'])}"><meta name="theme-color" content="#04171c">
<meta property="og:title" content="Emanuel Santana: engenharia florestal com satélite, mapas e dados"><meta property="og:description" content="{e(C['intro'])}"><meta property="og:type" content="profile"><meta property="og:url" content="https://agenciacriativoprime.com.br/emanuel-santana/"><meta property="og:image" content="{OG}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Emanuel Santana em um barco no rio Guaporé"><meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="fontes/montserrat.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="estilo.css"><script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script></head><body>
<a class="pular" href="#conteudo">Pular para o conteúdo</a>
<header class="topo"><a class="marca" href="#inicio">Emanuel Santana</a><nav aria-label="Seções"><a href="#atuacao">Atuação</a><a href="#campo">Campo</a><a href="#projetos">Projetos</a><a href="#tcc">TCC</a><a href="#percurso">Percurso</a><a href="#formacao">Formação</a></nav><button class="buscar" type="button" aria-haspopup="dialog">{ic('search')}<span>Buscar</span></button></header>
<main id="conteudo"><section class="capa" id="inicio"><canvas aria-hidden="true"></canvas>
<div class="quem">{img('retrato','Retrato de Emanuel Santana',False)}<p><b>{e(C['nome'])}</b><br>{e(C['local'])}, <time id="hora"></time></p></div>
<h1>{e(C['titulo'])}</h1><p class="intro">{e(C['intro'])}</p>
<div class="rio"><p id="leitura" aria-live="off">Em 2024, 820 praias somaram 4.738 hectares no rio Guaporé.</p><div class="ctrl"><button id="tocar" type="button" aria-label="Animar os anos">{ic('play')}{ic('pause')}</button><input id="ano" type="range" min="0" max="8" step="1" value="6" aria-label="Ano" aria-valuetext="2024"><output id="anotxt" for="ano">2024</output></div><p class="fonte">Cada ponto é uma praia do inventário do meu TCC. O tamanho acompanha a área em cada ano.</p></div></section>
<section class="faixa" aria-label="Ferramentas que uso"><div class="corre"><ul>{ferr}</ul><ul aria-hidden="true">{ferr}</ul></div><button type="button" id="parar" aria-pressed="false">Pausar</button></section>
<section class="papel" id="atuacao"><h2>O que eu faço</h2><div class="bento">{''.join(map(bento,C['atuacao']))}</div></section>
<section class="papel" id="campo"><h2>No campo</h2><div class="cp"><figure>{img('campo',K['foto'])}<figcaption>{e(K['legenda'])}</figcaption></figure><div><p class="cpi">{e(K['intro'])}</p><ul>{''.join(f'<li data-q><h3>{e(a)}</h3><p>{e(b)}</p></li>' for a,b in K['itens'])}</ul></div></div></section>
<section class="papel" id="projetos"><h2>Projetos</h2><ul class="lista">{''.join(map(proj,C['projetos']))}</ul></section>
<section class="noite" id="tcc"><div class="tc"><div><h2>{e(T['titulo'])}</h2><p class="lead">{e(T['texto'])}</p><p class="acoes"><a class="bt" href="{T['riunir']}" {ext}>Ler o TCC na UNIR</a><a href="{T['mapa']}" {ext}>Abrir o mapa</a><a href="{T['cenarios']}" {ext}>Ver os cenários</a></p></div>
<!-- vídeo da defesa entra no lugar desta foto --><figure class="tf">{img('guapore','Emanuel sentado na proa de um barco, olhando para a margem do rio Guaporé')}<figcaption>Rio Guaporé, em Porto Rolim, outubro de 2026.</figcaption></figure></div>
<dl class="num">{''.join(f'<div data-q><dt>{e(b)}</dt><dd>{e(a)}</dd></div>' for a,b in T['numeros'])}</dl><p class="fonte">Fonte dos números: <a href="{T['riunir']}" {ext}>TCC, UNIR, 2026</a>.</p><p class="limite">{e(T['limite'])}</p></section>
<section class="papel" id="percurso"><h2>Percurso</h2><div class="pc"><ol class="linha">{''.join(f'<li data-q><span>{e(p["quando"])}</span><h3>{e(p["nome"])}</h3><p>{e(p["texto"])}</p></li>' for p in C['percurso'])}</ol>
<figure class="mapa"><svg viewBox="-40 -20 860 860" role="img" aria-label="Mapa de Rondônia com Rolim de Moura, Alta Floresta d’Oeste, Terra Indígena Sete de Setembro e o rio Guaporé"><polygon points="{pts}"/><g class="r">{rio}</g><g class="p">{pin}</g></svg><figcaption>Lugares em que trabalhei ou pesquisei. Posições aproximadas. Contorno: IBGE.</figcaption></figure></div></section>
<section class="papel" id="formacao"><h2>Formação e habilidades</h2><p class="grad" data-q><b>Engenharia Florestal, UNIR, campus Rolim de Moura.</b> Curso concluído em 2026. {e(C['situacao'])}</p>
<h3 class="cur c1">Base em ciências agrárias</h3><p class="fonte">Disciplinas em que fui aprovado na UNIR.</p><div class="hab">{''.join(f'<div data-q><h3>{e(g)}</h3><ul>{"".join(f"<li>{e(x)}</li>" for x in v)}</ul></div>' for g,v in C['agrarias'].items())}</div>
<h3 class="cur">Tecnologia e ferramentas</h3><div class="hab">{''.join(f'<div data-q><h3>{e(g)}</h3><ul>{"".join(f"<li>{e(x)}</li>" for x in v)}</ul></div>' for g,v in C['habilidades'].items())}</div>
<h3 class="cur">Geotecnologia e cursos</h3><ul class="cursos">{''.join(f'<li data-q><b>{e(a)}</b><span>{e(b)}</span></li>' for a,b in C['cursos'])}</ul></section></main>
<footer><p>Tem um rio, uma área ou uma planilha que precisa virar mapa?</p><span class="disp">Tenho interesse em projetos, consultoria e pesquisa em ciências agrárias e ambientais.</span><div class="fim"><a class="bt" href="{L['E-mail']}">Escrever para Emanuel</a><a href="Curriculo_Emanuel_Santana.pdf">Baixar o currículo</a><a href="{L['LinkedIn']}" {ext}>LinkedIn</a><a href="{L['Lattes']}" {ext}>Lattes</a><a href="{L['ORCID']}" {ext}>ORCID</a><a href="{L['GitHub']}" {ext}>GitHub</a></div><small>Código desenvolvido com assistentes de IA e revisão do autor. Fontes Montserrat e Inter. Ícones Lucide. Faixa e barra adaptadas da Magic UI (MIT).</small></footer>
<nav class="dock" aria-label="Perfis e contato">{dock}</nav>
<dialog id="busca" aria-label="Buscar no portfólio"><form method="dialog"><label for="q">Buscar em projetos, cursos e habilidades</label><div><input id="q" type="search" autocomplete="off" placeholder="Ex.: QGIS"><button>Fechar</button></div></form><ul id="res"></ul><p id="vazio" hidden>Nada encontrado. Tente uma ferramenta, como QGIS, ou um lugar, como Guaporé.</p></dialog>
<script src="app.js" defer></script></body></html>'''
pathlib.Path('site/index.html').write_text(H,encoding='utf-8'); json.dump(C,open('site/dados/curriculo.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print('ok',len(H))

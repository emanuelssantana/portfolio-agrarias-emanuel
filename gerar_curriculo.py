import html,re,os,subprocess,sys,pathlib
from docx import Document
from docx.shared import Pt,Cm,RGBColor
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
sys.stdout.reconfigure(encoding='utf-8')
OUT=pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True,exist_ok=True)
NOME='Emanuel José Neri Santana de Lima'
SUB='Engenharia florestal, geotecnologias e dados ambientais'
SITE='https://agenciacriativoprime.com.br/engenhariaflorestal/praias-guapore-geoai/observado-2022-2026.html'
CEN='https://agenciacriativoprime.com.br/engenhariaflorestal/praias-guapore-geoai/projecao-2027-2030.html'
RI='https://ri.unir.br/handle/123456789/7525'
ART='https://periodicos.unir.br/index.php/rolimdemoura/article/download/7399/1390/29124'
CONT='Rolim de Moura (RO) | [Portfólio](https://agenciacriativoprime.com.br/portfolios/engenheiroflorestalemanueljosenerisantana/) | [emanuelnerilima@gmail.com](mailto:emanuelnerilima@gmail.com) | [Lattes](http://lattes.cnpq.br/7449308433477418) | [LinkedIn](https://www.linkedin.com/in/emanuelnsantana) | [ORCID 0009-0004-4390-1674](https://orcid.org/0009-0004-4390-1674)'
B=[
('h','Perfil'),
('p','Uno trabalho de campo, sensoriamento remoto e programação para produzir mapas, painéis e ferramentas de coleta. Concluí a graduação em Engenharia Florestal na UNIR em 2026; a colação de grau e o diploma estão em tramitação. Tenho interesse em projetos, consultoria e pesquisa em ciências agrárias e ambientais.'),
('h','Experiência'),
('t','Estágio na SEDAM/RO, Alta Floresta d’Oeste (set. a dez. 2026, 320 horas, sob supervisão)'),
('b','Manejo florestal: registrei número, CAP, altura e coordenadas de árvores em vistoria de plano de manejo.'),
('b','Outorga e licenciamento: acompanhei vistorias e cruzei perímetros, pontos cadastrais e imagens no QGIS.'),
('b','Madeira e vegetação: apoiei a documentação de cubagem (Smalian) e de anatomia da madeira e organizei registros botânicos, mapas e chave de identificação de unidades de conservação.'),
('b','Fauna: acompanhei equipes nas praias de desova de quelônios do rio Guaporé e fiz o registro fotográfico.'),
('b','Criei o protótipo de uma ficha digital de outorga, com 37 perguntas, que funciona sem internet e registra coordenadas e fotos. O órgão não a adotou oficialmente.'),
('t','Guaporé GeoAI Hub: do satélite ao painel (TCC, 2026)'),
('b','Reuni Sentinel-1, Sentinel-2, Landsat 8/9, Dynamic World, chuva CHIRPS, índices climáticos da NOAA e cotas da ANA no Google Earth Engine e em Python.'),
('b','Comparei SVM, Random Forest e ExtraTrees na classificação de areia, água e vegetação. A classificação retrospectiva teve 95,22% de acurácia e 69,58% de IoU para areia.'),
('b','Inventariei 1.234 praias em 1.436,87 km de rio e publiquei o [mapa interativo de 2022 a 2026]('+SITE+') e os [cenários até 2030]('+CEN+').'),
('t','Ecoporé/RESEBA, atividade voluntária (início em set. 2025)'),
('b','Apoiei atividades com sementes nativas, viveiro e cartilha técnica, com expedição à Terra Indígena Sete de Setembro, do povo Paiter Suruí.'),
('b','Criei a Trilha RESEBA, [jogo web](https://agenciacriativoprime.com.br/portfolio/jogos/trilha-ecologica/) sobre análise de sementes florestais, para uso em sala de aula.'),
('t','Atuação independente'),
('b','Freelancer em design, multimídia e programação na Workana, a partir de 2015. Fotografia e edição desde 2009.'),
('h','Publicações'),
('b','LIMA, E. J. N. S. Modelagem da dinâmica espaço-temporal de bancos de areia no rio Guaporé (Amazônia Sul-Ocidental). TCC, UNIR, 2026. [ri.unir.br/handle/123456789/7525]('+RI+') e [vídeo da defesa](https://www.youtube.com/watch?v=35KTS_-EYzc).'),
('b','Coautor de “Hidrogeomorfometria da microbacia do rio Lagarto, Amazônia Ocidental, Brasil”. Revista Brasileira de Ciências da Amazônia, v. 13, n. 1, 2024. [Artigo]('+ART+').'),
('h','Formação e cursos'),
('b','Engenharia Florestal, Universidade Federal de Rondônia (UNIR), campus Rolim de Moura. Curso concluído em 2026, colação de grau e diploma em tramitação. Ainda sem registro no CREA.'),
('b','Geotecnologias: Geoprocessamento I e II (160 horas, nota 10 no segundo), Sensoriamento Remoto (60 horas) e Topografia I e II (120 horas).'),
('b','Ciências agrárias: fertilidade e manejo de solos, sementes e viveiros, sistemas agroflorestais, dendrometria, inventário, manejo de florestas nativas, bacias hidrográficas, recuperação de áreas degradadas e legislação florestal.'),
('b','Cursos: Formação Metodológica do SENAR para Instrutores (20 horas, 2025), Excel com Inteligência Artificial, Santander/DIO (26 horas, 2025), Gestão de Projetos e Métodos Agile, Santander (8 horas, 2025) e Inteligência Artificial e Produtividade, Google/Santander (4 horas, 2024).'),
('h','Ferramentas'),
('p','Google Earth Engine, Python, Google Colab, QGIS, BigQuery (consulta de tabelas), HTML, CSS, JavaScript e WordPress. Uso assistentes de código com IA e reviso o resultado.'),
]
L=re.compile(r'\[([^\]]+)\]\(([^)]+)\)')
def H(s):
    o='';p=0
    for m in L.finditer(s): o+=html.escape(s[p:m.start()])+f'<a href="{m[2]}">{html.escape(m[1])}</a>';p=m.end()
    return o+html.escape(s[p:])
body='';ul=False
for k,s in B:
    if k!='b' and ul: body+='</ul>';ul=False
    if k=='b':
        if not ul: body+='<ul>';ul=True
        body+=f'<li>{H(s)}</li>'
    else: body+={'h':'<h2>%s</h2>','t':'<h3>%s</h3>','p':'<p>%s</p>'}[k]%H(s)
if ul: body+='</ul>'
css='@page{size:A4;margin:12mm 17mm}body{font:10pt/1.34 Calibri,Arial,sans-serif;color:#1c1c1c;margin:0}h1{font-size:20pt;margin:0;color:#1f4d3a}.s{font-size:11.5pt;margin:1mm 0}.c{font-size:9.6pt;margin:0 0 2mm}h2{font-size:12pt;color:#1f4d3a;border-bottom:.6pt solid #1f4d3a;margin:2.9mm 0 1.1mm;break-after:avoid}h3{font-size:10.6pt;margin:1.6mm 0 .4mm;break-after:avoid}p{margin:0 0 1mm}ul{margin:0;padding-left:5mm}li{margin:.35mm 0;break-inside:avoid}a{color:#175a8c}'
base='Curriculo_Emanuel_Santana'
hp=pathlib.Path('cv/cv.html').resolve()
hp.write_text(f'<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>Currículo - {NOME}</title><style>{css}</style><h1>{NOME}</h1><div class="s">{SUB}</div><div class="c">{H(CONT)}</div>{body}</html>',encoding='utf-8')
subprocess.run(['C:/Program Files/Google/Chrome/Application/chrome.exe','--headless=new','--disable-gpu','--no-pdf-header-footer',f'--user-data-dir={pathlib.Path("cv/prof").resolve()}',f'--print-to-pdf={OUT/(base+".pdf")}',hp.as_uri()],timeout=60,capture_output=True)
d=Document();x=d.sections[0];x.page_width,x.page_height=Cm(21),Cm(29.7);x.top_margin=x.bottom_margin=Cm(1.2);x.left_margin=x.right_margin=Cm(1.8)
st=d.styles['Normal'];st.font.name='Calibri';st.font.size=Pt(10);st.paragraph_format.space_after=Pt(1.5)
G=RGBColor(0x1f,0x4d,0x3a)
for n,z in(('Title',20),('Heading 1',12),('Heading 2',10.6)):
    q=d.styles[n];q.font.name='Calibri';q.font.size=Pt(z);q.font.bold=True;q.font.color.rgb=G if n!='Heading 2' else RGBColor(28,28,28);q.paragraph_format.space_before=Pt(0 if n=='Title' else 6 if n=='Heading 1' else 3);q.paragraph_format.space_after=Pt(2)
    rf=q.element.get_or_add_rPr().get_or_add_rFonts()
    for a in list(rf.attrib):
        if 'Theme' in a: del rf.attrib[a]
    rf.set(qn('w:hAnsi'),'Calibri');rf.set(qn('w:ascii'),'Calibri')
def add(p,s):
    i=0
    for m in L.finditer(s):
        p.add_run(s[i:m.start()]);h=OxmlElement('w:hyperlink');h.set(qn('r:id'),d.part.relate_to(m[2],'http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink',is_external=True))
        r=OxmlElement('w:r');pr=OxmlElement('w:rPr');co=OxmlElement('w:color');co.set(qn('w:val'),'175A8C');u=OxmlElement('w:u');u.set(qn('w:val'),'single');pr.append(co);pr.append(u);r.append(pr);t=OxmlElement('w:t');t.text=m[1];r.append(t);h.append(r);p._p.append(h);i=m.end()
    p.add_run(s[i:])
d.add_paragraph(NOME,style='Title');d.add_paragraph(SUB);add(d.add_paragraph(),CONT)
for k,s in B: add(d.add_paragraph(style={'h':'Heading 1','t':'Heading 2','p':'Normal','b':'List Bullet'}[k]),s)
d.core_properties.title='Currículo - '+NOME;d.core_properties.author=NOME;d.core_properties.language='pt-BR'
d.save(OUT/(base+'.docx'))
import fitz
f=fitz.open(OUT/(base+'.pdf'));print('paginas',len(f),'links',sum(len(p.get_links()) for p in f))
for i,p in enumerate(f): p.get_pixmap(dpi=85).save(f'cv/p{i+1}.png')
t=' '.join(' '.join(p.get_text() for p in f).split())
print('proibidos:',[w for w in('SEDAM_CRM','NBO','75214','ART ','CPF') if w in t],'| palavras',len(t.split()))
dt=' '.join(p.text for p in Document(OUT/(base+'.docx')).paragraphs);print('docx ok','Guaporé GeoAI Hub' in dt)

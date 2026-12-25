# Contraste do texto contra o fundo mais claro ao redor, em todo o video. Titulo grande pede 3, apoio pede 4,5.
import subprocess,numpy as np
def L(a):
    a=a/255.;a=np.where(a<=.03928,a/12.92,((a+.055)/1.055)**2.4);return a@np.array([.2126,.7152,.0722])
T={'titulo':((245,240,232),[(376,384)],3),'apoio':((236,210,155),[(456,462),(497,503)],4.5)}
W={'guapore':(380,560),'fogo':(290,330),'viveiro':(530,410),'praca':(480,460),'artigo':(300,400),'trilha':(300,360),'ficha':(310,330)}
for n,(lt,la) in W.items():
    r=subprocess.run(['ffmpeg','-v','error','-i',f'../site/img/capa-{n}.mp4','-vf','fps=4','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    a=np.frombuffer(r,np.uint8).reshape(-1,540,960,3);o=[]
    for k,(cor,fx,_) in T.items():
        z=np.concatenate([a[:,y0:y1,48:(lt if k=='titulo' else la)].reshape(-1,3) for y0,y1 in fx]);l=np.percentile(L(z.astype(float)),95);o.append(f'{k} {(L(np.array(cor,float))+.05)/(l+.05):.1f}')
    print(n,o)

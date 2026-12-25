# Confere o laco: diferenca ultimo->primeiro quadro contra a maior diferenca entre quadros vizinhos.
import subprocess,sys,numpy as np
for n in 'guapore fogo viveiro praca artigo trilha ficha'.split():
    r=subprocess.run(['ffmpeg','-v','error','-i',f'../site/img/capa-{n}.mp4','-vf','scale=320:180','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
    a=np.frombuffer(r,np.uint8).reshape(-1,180,320).astype(float);d=np.abs(np.diff(a,axis=0)).mean((1,2))
    j=(a[-1]-a[0]);print(n,len(a),'emenda',round(np.abs(j).mean(),2),'mediana',round(np.median(d),2),'maximo',round(d.max(),2))

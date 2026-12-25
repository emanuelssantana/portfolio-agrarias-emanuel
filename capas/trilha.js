// Cena refeita com a arte do proprio jogo: tabuleiro, dado e bonecos.
CENA={dur:9,cruza:.55,ini:2.2,crf:23,async prepara(d){this.tab=await imagem(d.tabuleiro);this.b=await Promise.all(d.bonecos.map(imagem));this.dd=await Promise.all(d.dados.map(imagem));this.k=d.casas.casas.map(p=>[p[0],p[1]-74]);this.k.unshift([347,300])},
 pos(ini,n,t){// anda casa a casa, com pulo
  const u=lim(t/.42,0,n),i=Math.min(n-1,Math.floor(u)),f=u>=n?1:u-i,a=this.k[ini+i],b=this.k[ini+i+1],e=suave(f);return[mix(a[0],b[0],e),mix(a[1],b[1],e)-Math.sin(Math.PI*f)*(u>=n?0:26),f<1&&u>0?1:0]},
 dado(x,t,v){if(t<0||t>1.75)return;const a=trecho(t,0,.16)*(1-trecho(t,1.5,1.75)),r=t<.75;const n=r?this.dd[Math.floor(t*14)%6]:this.dd[v-1],s=132*(r?1:1+.12*Math.max(0,1-(t-.75)*5));
  x.save();x.globalAlpha=a;x.translate(M+66,M+66);x.rotate(r?Math.sin(t*22)*.28:.06);x.shadowColor='rgba(0,0,0,.5)';x.shadowBlur=18;x.shadowOffsetY=8;x.drawImage(n,14,14,228,228,-s/2,-s/2,s,s);x.restore()},
 quadro(x,t){// Acaizeiro tira 4; Sumauma tira 2
  const A=this.pos(15,4,t-1.0),B=this.pos(13,2,t-5.2);
  const u=Math.sin(t*Math.PI/9)**2,z=1.27+.06*u,cx=732-10*u,cy=283+16*u;
  const ox=W/2-cx*z,oy=H/2-cy*z;x.fillStyle=C.petroleo;x.fillRect(0,0,W,H);x.save();x.translate(ox,oy);x.scale(z,z);x.drawImage(this.tab,0,0,1314,770);
  const luz=(p,cor)=>{x.save();x.globalAlpha=.55;x.fillStyle=cor;x.beginPath();x.ellipse(p[0],p[1]+8,34,14,0,0,7);x.fill();x.restore()};
  const bon=(i,p,h)=>{const im=this.b[i],w=h*im.width/im.height;x.save();x.shadowColor='rgba(0,0,0,.45)';x.shadowBlur=10;x.shadowOffsetY=5;x.drawImage(im,p[0]-w/2,p[1]+14-h,w,h);x.restore()};
  const vezA=t<4.2;luz(vezA?A:B,C.lima);const l=[[0,A],[1,B]].sort((p,q)=>p[1][1]-q[1][1]);for(const[i,p]of l)bon(i,p,132);x.restore();
  {x.save();x.translate(0,H);x.scale(1,.62);x.translate(0,-H);const l=x.createRadialGradient(60,H,60,60,H,640);l.addColorStop(0,'rgba(4,23,28,.96)');l.addColorStop(.62,'rgba(4,23,28,.84)');l.addColorStop(1,'rgba(4,23,28,0)');x.fillStyle=l;x.fillRect(0,-H,W,2*H);x.restore()}this.dado(x,t-.15,4);this.dado(x,t-4.35,2);
  if(vezA)legenda(x,t>.95?'Dado: 4':'Sua vez',t>.95?'Açaizeiro anda 4 casas':'Açaizeiro joga o dado',1,66);else legenda(x,t>5.15?'Dado: 2':'Sua vez',t>5.15?'Sumaúma anda 2 casas':'Sumaúma joga o dado',1,66)}};

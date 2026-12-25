// 1.234 praias, de 2018 a 2026. Tamanho do circulo: raiz da area do ano.
CENA={dur:9,ini:6.55,crf:20,async prepara(d){const D=d.guapore;this.D=D;
 const s=1.09,cx=532,cy=616;this.px=x=>W/2+(x-cx)*s+6;this.py=y=>H/2+(y-cy)*s-14;
 // eixo do rio: mediana das praias por trecho de 14 km
 const P=[...D.praias].sort((a,b)=>a[11]-b[11]),q=[];for(let k=0;k<1440;k+=14){const f=P.filter(p=>p[11]>=k-7&&p[11]<k+21);if(f.length<(k<330?1:2))continue;const m=i=>f.map(p=>p[i]).sort((a,b)=>a-b)[f.length>>1];q.push([m(0),m(1)])}
 this.rio=q;
 this.nome={1:'Vila Bela',2:'Cabixi e Comodoro',3:'Pimenteiras do Oeste',4:'Cerejeiras',5:'São Francisco do Guaporé',6:'Costa Marques',7:'Forte Príncipe da Beira',8:'Surpresa'};
 this.top=D.anos.map((_,i)=>{const s={};for(const p of P)s[p[12]]=(s[p[12]]||0)+p[2+i];return+Object.entries(s).sort((a,b)=>b[1]-a[1])[0][0]});
 this.cen={};for(let s=1;s<9;s++){const f=P.filter(p=>p[12]==s);this.cen[s]=[f.reduce((a,p)=>a+p[0],0)/f.length,Math.min(...f.map(p=>p[1]))]}
 const b=this.base=nova(),x=b.getContext('2d');const gr=x.createRadialGradient(W*.55,H*.4,40,W*.5,H*.5,700);gr.addColorStop(0,'#08303a');gr.addColorStop(1,C.petroleo);x.fillStyle=gr;x.fillRect(0,0,W,H);
 const pol=(a,cor,li)=>{x.beginPath();a.forEach((p,i)=>x[i?'lineTo':'moveTo'](this.px(p[0]),this.py(p[1])));x.closePath();x.fillStyle=cor;x.fill();x.strokeStyle=li;x.lineWidth=2;x.lineJoin='round';x.stroke()};
 pol(D.mt,'rgba(12,117,95,.20)','rgba(183,255,69,.28)');pol(D.ro,'rgba(12,117,95,.50)','rgba(183,255,69,.55)');
 x.fillStyle='rgba(245,240,232,.80)';x.font=Mo(29,700);x.textAlign='center';x.fillText('Rondônia',592,182);x.fillText('Mato Grosso',812,262);
 x.beginPath();q.forEach((p,i)=>{if(!i)return x.moveTo(this.px(p[0]),this.py(p[1]));const o=q[i-1];x.quadraticCurveTo(this.px(o[0]),this.py(o[1]),this.px((o[0]+p[0])/2),this.py((o[1]+p[1])/2))});
 x.lineCap='round';x.strokeStyle='rgba(74,190,205,.20)';x.lineWidth=20;x.stroke();x.strokeStyle='rgba(98,205,216,.75)';x.lineWidth=3.4;x.stroke();
 },
 quadro(x,t){const D=this.D,n=9,i=Math.floor(t)%n,k=suave((t-i-.5)/.5),j=(i+1)%n;x.drawImage(this.base,0,0);
 const vis=(s)=>(this.top[i]==s?1-k:0)+(this.top[j]==s?k:0);
 // trecho em destaque
 for(let s=1;s<9;s++){const v=vis(s);if(v<.01)continue;const f=D.praias.filter(p=>p[12]==s);x.save();x.globalAlpha=.20*v;x.strokeStyle=C.lima;x.lineWidth=46;x.lineCap='round';x.lineJoin='round';x.beginPath();let pr=1;for(const p of this.rio){const km=p;if(f.some(o=>Math.abs(o[0]-km[0])<4&&Math.abs(o[1]-km[1])<8)){x[pr?'moveTo':'lineTo'](this.px(p[0]),this.py(p[1]));pr=0}}x.stroke();x.restore()}
 x.fillStyle=C.areia;for(const p of D.praias){const a=mix(p[2+i],p[2+j],k);if(a<.02)continue;const r=1.1+Math.sqrt(a)*1.5;x.globalAlpha=.80;x.beginPath();x.arc(this.px(p[0]),this.py(p[1]),r,0,7);x.fill();if(r>4){x.globalAlpha=.55;x.strokeStyle='#5a4420';x.lineWidth=1;x.stroke()}}x.globalAlpha=1;
 for(let s=1;s<9;s++){const v=vis(s);if(v<.01)continue;const a=lim((v-.5)*2);x.save();x.globalAlpha=a;x.font=In(28,700);const tx=this.nome[s],w=x.measureText(tx).width+34;let X=this.px(this.cen[s][0]),Y=this.py(this.cen[s][1])-66;X=lim(X-w/2,this.px(296),W-M-w);Y=Math.max(M-10,Y);if(s==8){X=this.px(258);Y=this.py(447)-18}
  x.fillStyle=C.lima;rr(x,X,Y,w,44,22);x.fill();x.fillStyle=C.petroleo;x.textBaseline='middle';x.fillText(tx,X+17,Y+23);x.restore()}
 const m=k<.5?i:j,[b,h]=D.resumo[m];
 legenda(x,String(D.anos[m]),`${nf.format(b)} praias, ${nf.format(h)} hectares${D.anos[m]==2026?', até outubro':''}`,1,104)}};

// 60 dias de focos nos sete estados do Norte. O brilho acumula e some.
CENA={dur:10,ini:4.98,crf:24,ordem:true,async prepara(d){this.dias=d.dias;const e=24.6,cx=-59.8,cy=-4.25;this.px=o=>W/2+(o-cx)*e+58;this.py=a=>H/2-(a-cy)*e-2;
 const b=this.base=nova(),x=b.getContext('2d');const gr=x.createRadialGradient(W*.5,H*.45,60,W*.5,H*.5,640);gr.addColorStop(0,'#08272e');gr.addColorStop(1,C.petroleo);x.fillStyle=gr;x.fillRect(0,0,W,H);
 this.bordas=nova();const y=this.bordas.getContext('2d');for(const f of d.estados.features){const p=f.geometry.type=='Polygon'?[f.geometry.coordinates]:f.geometry.coordinates;for(const q of p)for(const[z,alvo]of[[x,1],[y,0]]){z.beginPath();q.forEach(r=>{r.forEach((c,i)=>z[i?'lineTo':'moveTo'](this.px(c[0]),this.py(c[1])));z.closePath()});if(alvo){z.fillStyle='rgba(12,117,95,.42)';z.fill('evenodd')}else{z.strokeStyle='rgba(245,240,232,.50)';z.lineWidth=1.5;z.lineJoin='round';z.stroke()}}}
 // calor em numero, pintado depois por uma rampa: brasa, laranja, amarelo, creme
 this.I=new Float32Array(W*H);const r=6;this.nuc=[];for(let j=-r;j<=r;j++)for(let i=-r;i<=r;i++){const d=i*i+j*j;if(d<=r*r)this.nuc.push([j*W+i,.42*Math.exp(-d/2.2)+.050*Math.exp(-d/14)])}
 const cp=[[0,200,72,28,0],[.10,200,72,28,.34],[.40,226,98,36,.86],[1.0,250,166,62,1],[2.6,255,222,132,1],[7,255,248,222,1]];this.ramp=[];for(let q=0;q<=700;q++){const v=q/100;let k=0;while(k<cp.length-2&&cp[k+1][0]<v)k++;const f=lim((v-cp[k][0])/(cp[k+1][0]-cp[k][0]));this.ramp.push([1,2,3,4].map(z=>mix(cp[k][z],cp[k+1][z],f)))}
 this.ac=nova();this.a=this.ac.getContext('2d');this.im=this.a.createImageData(W,H);this.ult=-1;
 this.mes=['jan','fev','mar','abr','mai','jun','jul','ago','set','out','nov','dez']},
 quadro(x,t){const n=this.dias.length,pd=9.2/n,i=Math.min(n-1,Math.floor(t/pd)),fim=trecho(t,9.2,9.95);
 const I=this.I,cai=t>9.2?.78:.945;for(let k=0;k<I.length;k++)I[k]*=cai;
 const dia=this.dias[i];if(t<9.2){const f=(t/pd)-i,passo=1/(24*pd);dia.f.forEach((p,k)=>{const h=((k*7919)%997)/997;if(h>=f&&h<f+passo||(i!=this.ult&&h<f)){const X=Math.round(this.px(p[1])),Y=Math.round(this.py(p[0]));if(X<8||Y<8||X>W-9||Y>H-9)return;const o=Y*W+X,s=.55+Math.log10(1+p[2])*.45;for(const[d,v]of this.nuc)I[o+d]+=v*s}});this.ult=i}
 const D=this.im.data;for(let k=0;k<I.length;k++){const r=this.ramp[Math.min(700,I[k]*100|0)],o=k*4;D[o]=r[0];D[o+1]=r[1];D[o+2]=r[2];D[o+3]=r[3]*255}this.a.putImageData(this.im,0,0);
 x.drawImage(this.base,0,0);x.drawImage(this.ac,0,0);x.drawImage(this.bordas,0,0);
 const l=x.createRadialGradient(0,H,40,0,H,430);l.addColorStop(0,'rgba(4,23,28,.9)');l.addColorStop(.6,'rgba(4,23,28,.55)');l.addColorStop(1,'rgba(4,23,28,0)');x.fillStyle=l;x.fillRect(0,0,W,H);
 const dt=dia.d;legenda(x,`${+dt.slice(6)} ${this.mes[+dt.slice(4,6)-1]}`,`${nf.format(dia.f.length)} focos no dia`,1,70);
 // linha dos 60 dias
 x.fillStyle='rgba(245,240,232,.18)';rr(x,W-M-120,M+34,120,6,3);x.fill();x.fillStyle=C.lima;rr(x,W-M-120,M+34,Math.max(6,120*(i+1)/n*(1-fim)),6,3);x.fill();
 x.font=In(26);x.fillStyle=C.papel;x.textAlign='right';x.fillText('60 dias',W-M,M+20);x.textAlign='left'}};

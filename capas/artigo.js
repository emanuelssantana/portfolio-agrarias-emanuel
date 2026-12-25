// Ilustracao: relevo inventado, com drenagem calculada de verdade (D8 e ordem de Strahler).
CENA={dur:9,cruza:.7,ini:7.2,crf:22,async prepara(){const n=300,m=190,N=n*m,R=sorte(7),h=new Float64Array(N);
 // ruido suave
 const oct=[];for(let o=0;o<5;o++){const s=6*2**o,g=new Float64Array((s+2)*(s+2));for(let i=0;i<g.length;i++)g[i]=R();oct.push([s,g])}
 const ru=(u,v)=>{let r=0,a=1;for(const[s,g]of oct){const x=u*s,y=v*s*.63,i=x|0,j=y|0,f=suave(x-i),q=suave(y-j),w=s+2;r+=a*mix(mix(g[j*w+i],g[j*w+i+1],f),mix(g[(j+1)*w+i],g[(j+1)*w+i+1],f),q);a*=.52}return r};
 const el=(i,j)=>{const u=(i/n-.54)/.40,v=(j/m-.46)/.40;const a=Math.atan2(v,u);return Math.hypot(u,v)/(1+.09*Math.sin(3*a+1)+.06*Math.sin(5*a))};
 const sx=Math.round(n*.92),sy=Math.round(m*.60);
 for(let j=0;j<m;j++)for(let i=0;i<n;i++){const e=el(i,j),d=Math.hypot(i-sx,(j-sy))/n;h[j*n+i]=ru(i/n,j/m)*.10+(e<.7?0:e<1?.42*suave((e-.7)/.3):Math.max(0,.42-(e-1)*1.1))}
 for(let q=0;q<9;q++)h[(sy)*n+Math.min(n-1,sx+q*4)]=0;
 const viz=[-1,1,-n,n,-n-1,-n+1,n-1,n+1],ds=[1,1,1,1,1.414,1.414,1.414,1.414];
 const rec=new Int32Array(N),dis=new Float32Array(N);let ord;
 const borda=k=>{const i=k%n,j=k/n|0;return i==0||j==0||i==n-1||j==m-1};
 const saida=sy*n+sx;
 const fluxo=(ac=0)=>{// enchimento por prioridade: garante que toda agua sai
  const vis=new Uint8Array(N),heap=[];const push=(k,v)=>{heap.push([v,k]);let i=heap.length-1;while(i){const p=i-1>>1;if(heap[p][0]<=heap[i][0])break;[heap[p],heap[i]]=[heap[i],heap[p]];i=p}};const pop=()=>{const t=heap[0],l=heap.pop();if(heap.length){heap[0]=l;let i=0;for(;;){let a=2*i+1;if(a>=heap.length)break;if(a+1<heap.length&&heap[a+1][0]<heap[a][0])a++;if(heap[i][0]<=heap[a][0])break;[heap[a],heap[i]]=[heap[i],heap[a]];i=a}}return t};
  ord=[];for(let k=0;k<N;k++)if(borda(k)||k==saida){vis[k]=1;rec[k]=k;push(k,h[k])}
  while(heap.length){const[v,k]=pop();ord.push(k);if(borda(k)){}const i0=k%n;for(let q=0;q<8;q++){const z=k+viz[q];if(z<0||z>=N||Math.abs(z%n-i0)>1||vis[z])continue;vis[z]=1;rec[z]=k;dis[z]=ds[q];const pa=v+1e-5+ac*R()*R()*2;if(h[z]<=pa)h[z]=pa;push(z,h[z])}}
  // descida mais ingreme
  for(const k of ord){if(rec[k]==k)continue;let b=0,r=rec[k],dd=dis[k];const i0=k%n;for(let q=0;q<8;q++){const z=k+viz[q];if(z<0||z>=N||Math.abs(z%n-i0)>1)continue;const s=(h[k]-h[z])/ds[q];if(s>b){b=s;r=z;dd=ds[q]}}rec[k]=r;dis[k]=dd}
  ord.sort((a,b)=>h[a]-h[b]);const A=new Float32Array(N).fill(1);for(let q=N-1;q>=0;q--){const k=ord[q];if(rec[k]!=k)A[rec[k]]+=A[k]}return A};
 const dur=new Float32Array(N);for(let k=0;k<N;k++)dur[k]=.35+1.5*R();let A;for(let it=0;it<170;it++){A=fluxo(it<2?.0045:0);for(const k of ord){if(rec[k]==k)continue;const f=.075*dur[k]*Math.sqrt(A[k])/dis[k];h[k]=(h[k]+.0085+f*h[rec[k]])/(1+f)}
  const c=h.slice();for(let k=0;k<N;k++)if(!borda(k)){h[k]=c[k]+.045*(c[k-1]+c[k+1]+c[k-n]+c[k+n]-4*c[k])}}
 h[saida]=Math.min(h[saida],h[saida-1]);A=fluxo();
 const bac=new Uint8Array(N);bac[saida]=1;for(const k of ord)if(rec[k]!=k&&bac[rec[k]])bac[k]=1;
 // ordem de Strahler nos canais
 const lim0=70,S=new Uint8Array(N),mx=new Uint8Array(N),cn=new Uint8Array(N);for(let q=N-1;q>=0;q--){const k=ord[q];if(A[k]<lim0)continue;S[k]=mx[k]==0?1:cn[k]>1?mx[k]+1:mx[k];const r=rec[k];if(r!=k){if(S[k]>mx[r]){mx[r]=S[k];cn[r]=1}else if(S[k]==mx[r])cn[r]++}}
 let hm=0;for(const v of h)hm=Math.max(hm,v);this.maxO=0;let nb=0;for(let k=0;k<N;k++)if(bac[k]){nb++;this.maxO=Math.max(this.maxO,S[k])}
 this.info=`celulas na bacia ${nb}/${N}, ordem maxima ${this.maxO}`;
 // projecao obliqua
 const ex=W/(n-1),ey=2.62,K=104;const PX=i=>W/2+(i*ex-W/2)*1.02,PY=(j,v)=>j*ey+62-v/hm*K+18;this.p=k=>[PX(k%n),PY(k/n|0,h[k])];
 const pinta=(dentro)=>{const b=nova(),x=b.getContext('2d');x.fillStyle=C.petroleo;x.fillRect(0,0,W,H);
  // malha 3x mais fina, para o relevo sair liso
  const q=3,cr=(a,b,c,d,f)=>b+.5*f*(c-a+f*(2*a-5*b+4*c-d+f*(3*(b-c)+d-a))),H_=(u,v)=>{const i=lim(u|0,1,n-3),j=lim(v|0,1,m-3),f=u-i,w=v-j,r=[];for(let z=-1;z<3;z++){const o=(j+z)*n+i;r.push(cr(h[o-1],h[o],h[o+1],h[o+2],f))}return cr(r[0],r[1],r[2],r[3],w)};
  const nn=(n-3)*q,mm=(m-3)*q,G=new Float32Array(nn*mm);for(let j=0;j<mm;j++)for(let i=0;i<nn;i++)G[j*nn+i]=H_(1+i/q,1+j/q);
  for(let j=1;j<mm-1;j++)for(let i=1;i<nn-1;i++){const o=j*nn+i,k=Math.round(1+j/q)*n+Math.round(1+i/q),gx=(G[o+1]-G[o-1])/hm*q*15,gy=(G[o+nn]-G[o-nn])/hm*q*15,nz=1/Math.hypot(gx,gy,1);let s=.34+.86*Math.max(0,(gx*.55+gy*.45+.72)*nz);const v=lim(G[o]/hm);
   let r=mix(26,240,Math.pow(v,1.25)),g_=mix(120,212,Math.pow(v,1.05)),bb=mix(98,158,v);if(dentro&&!bac[k]){r=mix(r,14,.78);g_=mix(g_,44,.78);bb=mix(bb,50,.78);s*=.8}
   x.fillStyle=`rgb(${r*s|0},${g_*s|0},${bb*s|0})`;const y0=PY(1+j/q,G[o]);x.fillRect(PX(1+i/q)-.3,y0-.5,ex/q+.8,Math.max(1.6,PY(1+(j+1)/q,G[o+nn])-y0+1.2))}return b};
 this.rel=pinta(false);this.den=pinta(true);
 // caminhos dos canais, da nascente a foz
 const cam=[];const feito=new Uint8Array(N);const ini=[];for(let k=0;k<N;k++)if(bac[k]&&S[k]&&mx[k]==0)ini.push(k);
 const dm=new Float32Array(N);for(const k of ord)if(rec[k]!=k)dm[k]=dm[rec[k]]+dis[k];this.dmax=0;for(const k of ini)this.dmax=Math.max(this.dmax,dm[k]);
 ini.sort((a,b)=>dm[b]-dm[a]);for(const s of ini){const l=[s];feito[s]=1;let k=s;while(rec[k]!=k&&k!=saida){k=rec[k];l.push(k);if(feito[k])break;feito[k]=1}cam.push(l)}
 const sua=l=>{let p=l.map(k=>this.p(k));for(let q=0;q<3;q++)p=p.map((a,i)=>i&&i<p.length-1?[(p[i-1][0]+2*a[0]+p[i+1][0])/4,(p[i-1][1]+2*a[1]+p[i+1][1])/4]:a);return p};
 this.seg=[];for(const l of cam){const p=sua(l);for(let i=1;i<l.length;i++)this.seg.push([p[i-1],p[i],S[l[i-1]],dm[l[i-1]]])}
 // gotas
 const todos=[];for(let k=0;k<N;k++)if(bac[k]&&dm[k]>30)todos.push(k);this.gota=[];for(let q=0;q<420;q++){let k=todos[R()*todos.length|0];const l=[k];while(rec[k]!=k&&k!=saida){k=rec[k];l.push(k)}this.gota.push({p:sua(l),f:R(),v:34+R()*16})}
 // divisor de aguas: contorno da bacia
 const V=[];const dent=(i,j)=>i>=0&&j>=0&&i<n&&j<m&&bac[j*n+i];const ar=new Map();for(let j=0;j<m;j++)for(let i=0;i<n;i++)if(dent(i,j)){const add=(a,b)=>ar.set(a[0]+','+a[1],[...(ar.get(a[0]+','+a[1])||[]),b]);if(!dent(i,j-1))add([i,j],[i+1,j]);if(!dent(i+1,j))add([i+1,j],[i+1,j+1]);if(!dent(i,j+1))add([i+1,j+1],[i,j+1]);if(!dent(i-1,j))add([i,j+1],[i,j])}
 let mel=[];while(ar.size){let[k0]=ar.keys(),a=k0,l=[];while(ar.has(a)){const o=ar.get(a),b=o.pop();if(!o.length)ar.delete(a);l.push(b);a=b[0]+','+b[1]}if(l.length>mel.length)mel=l}
 let pc=mel.map(([i,j])=>{const a=lim(i,0,n-1),b=lim(j,0,m-1);return[PX(a-.5),PY(b-.5,h[b*n+a])]});for(let q=0;q<9;q++)pc=pc.map((a,i)=>{const b=pc[(i+pc.length-1)%pc.length],d=pc[(i+1)%pc.length];return[(b[0]+2*a[0]+d[0])/4,(b[1]+2*a[1]+d[1])/4]});
 const ks=pc.reduce((b,p,i)=>Math.hypot(p[0]-this.p(saida)[0],p[1]-this.p(saida)[1])<Math.hypot(pc[b][0]-this.p(saida)[0],pc[b][1]-this.p(saida)[1])?i:b,0);this.div=[...pc.slice(ks),...pc.slice(0,ks+1)];this.foz=this.p(saida)},
 quadro(x,t){x.drawImage(this.rel,0,0);const kd=trecho(t,5.6,6.7);if(kd>0){x.save();x.globalAlpha=kd;x.drawImage(this.den,0,0);x.restore()}
 // canais crescem da nascente para a foz
 const kc=lim((t-2.3)/2.5);if(kc>0){const lm=this.dmax*(1-kc);const cor=['','#8fe3ea','#5fd0dc','#2fb4c8','#1593b0','#0f7f9e'];x.lineCap='round';for(let o=1;o<=this.maxO;o++){x.beginPath();for(const s of this.seg)if(s[2]==o&&s[3]>=lm){x.moveTo(s[0][0],s[0][1]);x.lineTo(s[1][0],s[1][1])}x.strokeStyle='rgba(4,23,28,.45)';x.lineWidth=1.4+o*2+2.4;x.stroke();x.strokeStyle=cor[o];x.lineWidth=.8+o*2;x.stroke()}}
 // agua
 const ag=trecho(t,.9,1.5);if(ag>0){x.strokeStyle='#e9fdff';x.lineCap='round';x.lineWidth=2.6;x.globalAlpha=.85*ag;x.beginPath();for(const o of this.gota){const d=((t*o.v+o.f*400)%(o.p.length+30));const i=Math.floor(d);if(i<1||i>=o.p.length)continue;const a=o.p[Math.max(0,i-5)],b=o.p[i];x.moveTo(a[0],a[1]);x.lineTo(o.p[Math.max(0,i-2)][0],o.p[Math.max(0,i-2)][1]);x.lineTo(b[0],b[1])}x.stroke();x.globalAlpha=1}
 const kb=trecho(t,4.9,6.5);if(kb>0){const n=Math.max(2,Math.floor(this.div.length*kb));x.beginPath();for(let i=0;i<n;i++)x[i?'lineTo':'moveTo'](...this.div[i]);x.lineJoin='round';x.strokeStyle='rgba(4,23,28,.6)';x.lineWidth=9;x.stroke();x.strokeStyle=C.lima;x.lineWidth=4.5;x.stroke();const p=trecho(t,6.3,6.7);if(p>0){x.fillStyle=C.lima;x.beginPath();x.arc(...this.foz,10*p,0,7);x.fill();x.fillStyle=C.petroleo;x.beginPath();x.arc(...this.foz,4*p,0,7);x.fill()}}
 sombraTexto(x,.95);const F=t<1.1?['Relevo','A forma do terreno']:t<2.5?['Água','O caminho da chuva']:t<5.1?['Canais',`Da 1ª à ${this.maxO}ª ordem`]:['Bacia','Tudo drena para um só rio'];legenda(x,...F);selo(x,'Ilustração')}};

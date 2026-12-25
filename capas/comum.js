// Base comum das capas: mesma margem, mesma letra, mesmas cores.
const W=960,H=540,M=48;
const C={petroleo:'#04171c',mata:'#0c755f',lima:'#b7ff45',areia:'#ecd29b',papel:'#f5f0e8',brasa:'#c8481c'};
const c=document.getElementById('c'),g=c.getContext('2d',{willReadFrequently:true});
const lim=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),mix=(a,b,k)=>a+(b-a)*k;
const suave=k=>{k=lim(k);return k*k*(3-2*k)},trecho=(t,a,b)=>suave((t-a)/(b-a));
const mola=k=>{k=lim(k);return k>=1?1:1-Math.pow(1-k,3)*Math.cos(k*4.2)};
function sorte(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
const nf=new Intl.NumberFormat('pt-BR',{maximumFractionDigits:0});
const Mo=(px,p=800)=>`${p} ${px}px Montserrat`,In=(px,p=600)=>`${p} ${px}px Inter`;
const nova=(w=W,h=H)=>{const k=document.createElement('canvas');k.width=w;k.height=h;return k};
const imagem=src=>new Promise((ok,er)=>{const i=new Image;i.onload=()=>ok(i);i.onerror=er;i.src=src});
function rr(x,a,b,w,h,r){x.beginPath();x.roundRect(a,b,w,h,r)}
function sombraTexto(x,forca=.92){ // escurece so o canto do texto
  const l=x.createLinearGradient(0,H,0,H-230);l.addColorStop(0,`rgba(4,23,28,${forca})`);l.addColorStop(.5,`rgba(4,23,28,${forca*.62})`);l.addColorStop(1,'rgba(4,23,28,0)');
  x.fillStyle=l;x.fillRect(0,H-230,W,230)}
// Legenda da familia: tracinho lima, numero ou palavra grande, uma linha de apoio.
function legenda(x,grande,apoio,a=1,px=74){
  x.save();x.globalAlpha*=a;x.textBaseline='alphabetic';x.textAlign='left';
  x.fillStyle=C.lima;rr(x,M,H-M-46-px*.86-20,48,6,3);x.fill();
  x.font=Mo(px);x.letterSpacing='-1.5px';x.fillStyle=C.papel;x.fillText(grande,M-px*.05,H-M-46);
  x.letterSpacing='0px';x.font=In(31);x.fillStyle=C.areia;x.fillText(apoio,M,H-M-4);x.restore()}
function selo(x,txt){ // aviso no alto, a direita
  x.save();x.font=In(24);const w=x.measureText(txt).width+36;rr(x,W-M-w,M-8,w,46,23);x.fillStyle='rgba(4,23,28,.82)';x.fill();x.strokeStyle='rgba(236,210,155,.55)';x.lineWidth=1.5;x.stroke();
  x.fillStyle=C.papel;x.textBaseline='middle';x.fillText(txt,W-M-w+18,M+16);x.restore()}

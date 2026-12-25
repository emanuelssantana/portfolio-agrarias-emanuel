// uso: node video.cjs viveiro|praca   Recorta os videos originais de Emanuel e emenda em laco.
const fs=require('fs'),path=require('path'),{spawnSync}=require('child_process');
const TMP=process.env.CAPAS_TMP;if(!TMP)throw Error('defina CAPAS_TMP');const {chromium}=require(process.env.PLAYWRIGHT||'playwright-core');
const R=path.join(__dirname,'..'),IMG=path.join(R,'site/img'),nome=process.argv[2],DR='G:/Meu Drive/';
const fac=()=>{const b=DR+fs.readdirSync(DR).find(n=>n.startsWith('#facul_Eng'));const f=fs.readdirSync(b).find(n=>n.startsWith('2023 facul ferias'));return`${b}/${f}/voluntario_paisagismo_bkp/#pre_final_video_2_praca_imigrantes/`};
// [arquivo, inicio, duracao na origem, recorte]
const V=DR+'_Fotos_Manu.Fotografias.RO/viveiro-v4.mp4',cv='crop=1401:788:260:140,';
const cfg={viveiro:{t:['Viveiro em 3D','Projeto visto antes da obra'],c:[[V,52.6,2.6,cv],[V,94.8,2.6,cv],[V,35,2.6,cv],[V,139.4,2.6,cv]]},
 praca:{t:['Praça em 3D','Proposta para Rolim de Moura'],c:(()=>{const p=nome=='praca'?fac():'';return[[p+'5.mp4',5.2,1.5,''],[p+'5.mp4',8.7,2.0,''],[p+'2.mp4',1.2,5.2,'']]})()}}[nome];
const FPS=24,D=62/FPS,X=10/FPS,n=cfg.c.length,b64=f=>'data:font/woff2;base64,'+fs.readFileSync(f).toString('base64');
(async()=>{const b=await chromium.launch({channel:'chrome',headless:true});const p=await b.newPage();const F=R+'/site/fontes';
 await p.setContent(`<style>@font-face{font-family:Montserrat;src:url(${b64(F+'/montserrat.woff2')});font-weight:100 900}@font-face{font-family:Inter;src:url(${b64(F+'/inter.woff2')});font-weight:100 900}</style><canvas id=c width=960 height=540></canvas>`);
 await p.evaluate(()=>Promise.all([document.fonts.load('800 30px Montserrat'),document.fonts.load('600 30px Inter')]));await p.addScriptTag({content:fs.readFileSync(__dirname+'/comum.js','utf8')});
 const u=await p.evaluate(t=>{sombraTexto(g,.94);sombraTexto(g,.55);legenda(g,...t);return c.toDataURL('image/png')},cfg.t);await b.close();
 const leg=`${TMP}/leg_${nome}.png`;fs.writeFileSync(leg,Buffer.from(u.split(',')[1],'base64'));
 // o fim do ultimo trecho se funde com o comeco do primeiro: por isso o laco nao salta
 const inp=cfg.c.flatMap(([f,s,d])=>['-ss',s,'-t',d,'-i',f]);let fc=cfg.c.map(([,,d,cr],i)=>`[${i}:v]${cr}scale=960:540:flags=lanczos,setpts=(PTS-STARTPTS)*${D/d},fps=${FPS},hqdn3d=2:1.5:4:3,format=yuv420p,trim=end_frame=62,settb=1/${FPS}[v${i}]`).join(';');
 fc+=`;[v0]split[p][q];[p]trim=start_frame=10,setpts=PTS-STARTPTS[s0];[q]trim=end_frame=10,setpts=PTS-STARTPTS[cab]`;let L=D-X,prev='s0';for(let i=1;i<n;i++){fc+=`;[${prev}][v${i}]xfade=transition=fade:duration=${X}:offset=${(L-X).toFixed(5)}[s${i}]`;prev='s'+i;L+=D-X}
 fc+=`;[${prev}][cab]xfade=transition=fade:duration=${X}:offset=${(L-X).toFixed(5)}[z];[z][${n}:v]overlay=format=auto,format=yuv420p[o]`;
 const m=`${TMP}/mestre_${nome}.mkv`;const r=spawnSync('ffmpeg',['-v','error','-y',...inp.map(String),'-i',leg,'-filter_complex',fc,'-map','[o]','-an','-c:v','libx264','-qp','6','-preset','veryfast',m]);if(r.status)throw Error(r.stderr+'');
 const o=`${IMG}/capa-${nome}`;for(let crf=24;;crf++){const r=spawnSync('ffmpeg',['-v','error','-y','-i',m,'-an','-c:v','libx264','-preset','slower','-crf',crf,'-profile:v','high','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',o+'.mp4']);if(r.status)throw Error(r.stderr+'');const s=fs.statSync(o+'.mp4').size;console.log('crf',crf,s);if(s<=7e5)break;if(s>1.2e6)crf+=2}
 for(let q=86;;q-=4){spawnSync('ffmpeg',['-v','error','-y','-i',m,'-frames:v','1','-c:v','libwebp','-quality',q,'-compression_level','6',o+'.webp']);const s=fs.statSync(o+'.webp').size;if(s<=6e4){console.log('webp',q,s);break}}
})().catch(e=>{console.error(e);process.exit(1)});

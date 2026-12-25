// uso: node render.cjs <cena> [--teste]   Rascunhos e quadros ficam em CAPAS_TMP.
const fs=require('fs'),path=require('path'),{spawnSync}=require('child_process');
const TMP=process.env.CAPAS_TMP;if(!TMP)throw Error('defina CAPAS_TMP');
const {chromium}=require(process.env.PLAYWRIGHT||'playwright-core');
const R=path.join(__dirname,'..'),E=path.join(__dirname,'entradas'),IMG=path.join(R,'site','img'),nome=process.argv[2],teste=process.argv.includes('--teste');
const b64=(f,m)=>`data:${m};base64,`+fs.readFileSync(f).toString('base64'),js=f=>JSON.parse(fs.readFileSync(f,'utf8'));
const FOGO=process.env.FOGO_DADOS||'X:/Local_Ciencias_agrarias_mapa-de-calor-sdd447-b550/mapa-fogo-norte/dados';
const dados={guapore:()=>({guapore:js(path.join(R,'site/dados/guapore.json'))}),
 fogo:()=>({estados:js(FOGO+'/estados.json'),dias:fs.readdirSync(FOGO+'/dias').filter(f=>/^\d{8}\.json$/.test(f)).sort().slice(-60).map(f=>({d:f.slice(0,8),f:js(FOGO+'/dias/'+f).map(p=>[p[0],p[1],p[4]||0])}))}),
 trilha:()=>({tabuleiro:b64(E+'/tabuleiro.webp','image/webp'),casas:js(E+'/casas.json'),bonecos:[1,2].map(i=>b64(`${E}/player-${i}.webp`,'image/webp')),dados:[1,2,3,4,5,6].map(i=>b64(`${E}/RESEBA_P18_DADO_0${i}.webp`,'image/webp'))}),
 ficha:()=>({}),artigo:()=>({})}[nome]();
const FPS=24;
(async()=>{const b=await chromium.launch({channel:'chrome',headless:true});try{const p=await b.newPage({viewport:{width:960,height:540}});p.on('pageerror',e=>console.log('ERRO',e.message));
 const F=path.join(R,'site/fontes');await p.setContent(`<style>@font-face{font-family:Montserrat;src:url(${b64(F+'/montserrat.woff2','font/woff2')});font-weight:100 900}@font-face{font-family:Inter;src:url(${b64(F+'/inter.woff2','font/woff2')});font-weight:100 900}body{margin:0}</style><canvas id=c width=960 height=540></canvas>`);
 await p.evaluate(()=>Promise.all([600,700,800].flatMap(w=>[document.fonts.load(w+' 30px Montserrat','çãé'),document.fonts.load(w+' 30px Inter','çãé')])));
 await p.addScriptTag({content:fs.readFileSync(__dirname+'/comum.js','utf8')+'\nlet CENA;\n'+fs.readFileSync(`${__dirname}/${nome}.js`,'utf8')});
 const m=await p.evaluate(async d=>{await CENA.prepara(d);return{dur:CENA.dur,ini:CENA.ini,crf:CENA.crf,ordem:!!CENA.ordem,cruza:CENA.cruza||0,info:CENA.info}},dados);if(m.info)console.log(m.info);
 const N=m.dur*FPS;const q=async i=>Buffer.from((await p.evaluate(({t,cz,T})=>{g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;CENA.quadro(g,t);if(t<cz){const k=nova();CENA.quadro(k.getContext('2d'),T+t);g.save();g.globalAlpha=1-suave(t/cz);g.drawImage(k,0,0);g.restore()}return c.toDataURL('image/jpeg',.97)},{t:i/FPS+m.cruza*0,cz:m.cruza,T:m.dur})).split(',')[1],'base64');
 const D=path.join(TMP,'q_'+nome);fs.mkdirSync(D,{recursive:true});
 if(teste){const l=[];for(let i=0;i<N;i++){if(!m.ordem&&i%(N/12|0))continue;const bf=await q(i);if(i%(N/12|0)==0&&l.length<12){const f=`${D}/t${l.length}.jpg`;fs.writeFileSync(f,bf);l.push(f)}}
  spawnSync('ffmpeg',['-v','error','-y','-i',D+'/t%d.jpg','-vf','scale=640:-1,tile=3x4','-frames:v','1',`${TMP}/folha_${nome}.png`],{stdio:'inherit'});return}
 const k0=Math.round(m.ini*FPS);const fr=[];for(let i=0;i<N;i++)fr.push(await q(i));const seq=[...fr.slice(k0),...fr.slice(0,k0)];
 const tudo=Buffer.concat(seq);const saida=`${IMG}/capa-${nome}`;let crf=m.crf;
 for(;;){const r=spawnSync('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-framerate',FPS,'-i','-','-an','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-preset','slower','-crf',crf,'-profile:v','high','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv','-movflags','+faststart',saida+'.mp4'],{input:tudo,maxBuffer:1e9});if(r.status)throw Error(r.stderr+'');const s=fs.statSync(saida+'.mp4').size;console.log('crf',crf,s);if(s<=700*1000)break;crf+=1}
 fs.writeFileSync(D+'/capa.jpg',seq[0]);let ql=86;for(;;){spawnSync('ffmpeg',['-v','error','-y','-i',D+'/capa.jpg','-c:v','libwebp','-quality',ql,'-compression_level','6',saida+'.webp']);const s=fs.statSync(saida+'.webp').size;if(s<=60*1000){console.log('webp',ql,s);break}ql-=4}
 }finally{await b.close()}})().catch(e=>{console.error(e);process.exit(1)});

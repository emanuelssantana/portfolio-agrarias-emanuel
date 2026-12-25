const {chromium}=require(process.env.PLAYWRIGHT||'playwright-core');
// Captura limpa do tabuleiro publico. Nada e enviado: tudo que nao e GET fica bloqueado.
(async()=>{const b=await chromium.launch({channel:'chrome',headless:true});const p=await b.newPage({viewport:{width:1600,height:900},deviceScaleFactor:2});
await p.route('**/*',r=>r.request().method()==='GET'?r.continue():r.abort());
await p.goto('https://agenciacriativoprime.com.br/portfolio/jogos/trilha-ecologica/',{waitUntil:'load',timeout:40000});await p.waitForTimeout(2500);
await p.click('#btn-tour-skip');
await p.addStyleTag({content:'.board-final-geysiara,.guardian-speech,.player-base,[class*=token],.effects,[id^=house-card-] *,iframe{visibility:hidden!important;opacity:0!important}'});
await p.waitForTimeout(800);
const e=await p.$('#board');const bb=await e.boundingBox();await e.screenshot({path:__dirname+'/entradas/tabuleiro.png'});
const info=await p.evaluate(()=>({casas:[...document.querySelectorAll('[id^=house-card-]')].map(e=>{const r=e.getBoundingClientRect();return[r.x+r.width/2,r.y+r.height/2]}),imgs:[...new Set([...document.images].map(i=>i.currentSrc))].filter(s=>/avatar|dice|DADO|_P10/i.test(s))}));
info.bb=bb;require('fs').writeFileSync(__dirname+'/entradas/casas.json',JSON.stringify(info));console.log(bb,info.imgs.join('\n'));
await b.close()})()

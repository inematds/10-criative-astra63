// Reproduz uma sessão com comandos do navegador. O relógio avança um quadro por vez,
// para que a duração de cada screenshot não interfira na física nem no som.
const {chromium}=require('playwright');
const {spawn,execFileSync}=require('node:child_process');
const fs=require('node:fs'),{once}=require('node:events');
const fps=30,duracao=30;
const clamp=x=>Math.max(0,Math.min(x,1));
const s=(a,b,t)=>{let k=clamp((t-a)/(b-a));return k*k*(3-2*k)};
const seg=(t,a,b)=>s(a,a+.18,t)-s(b-.18,b,t);
const caminho=[
  [0,1450,310],[.79,1766,84],[1.02,1766,84],[2.3,1540,445],[6,1214,714],
  [7,1421,850],[10.8,1413,393],[13.2,542,305],[15.3,865,815],[18.9,1355,766],
  [19.62,754,744],[20.5,464,750],[20.9,464,750],[21.65,628,940],[23,900,665],
  [27.1,1080,549],[28.2,468,676],[28.47,468,676],[29.5,727,841],[30,890,789]
];
function posicao(t){
  let ix=caminho.findIndex(a=>a[0]>t);
  const [[a,x,y],[b,x2,y2]]=caminho.slice(ix-1,ix+1),q=s(a,b,t);
  return [x+(x2-x)*q,y+(y2-y)*q+Math.sin(Math.PI*q)*(x===x2?0:t<1?20:-54)]
}
const teclas=[
  [1.6,1.98,'ArrowLeft'],[1.55,5.9,'Space'],[2.09,2.86,'ArrowRight'],[2.56,2.86,'ArrowUp'],
  [3.11,4.3,'ArrowLeft'],[3.48,3.82,'ArrowDown'],[4.35,5.17,'ArrowRight'],
  [5.44,5.75,'ArrowLeft'],[6.06,6.18,'1'],
  [21,21.36,'ArrowRight'],[21.55,21.75,'Space'],[22.45,22.77,'ArrowLeft'],
  [23.73,23.96,'Space'],[25.47,25.65,'Space'],[26.4,26.56,'p'],[27.08,27.21,'p'],
  [27.77,27.95,'Space']
];
const clicks=[25,619,850];
async function gravar(){
 const {sintetizar,taxa}=await import('../src/som.mjs');
 const browser=await chromium.launch({args:['--no-sandbox','--disable-dev-shm-usage','--enable-unsafe-swiftshader','--hide-scrollbars']});
 const erros=[];
 const page=await browser.newPage({viewport:{width:1920,height:1080},deviceScaleFactor:1});
 page.on('pageerror',e=>{console.error(e);erros.push(e)});
 const cdp=await page.context().newCDPSession(page);
 await page.addInitScript(()=>{
   let tempo=0,id=0,quadros=new Map;
   Object.defineProperty(performance,'now',{value:()=>tempo});
   window.requestAnimationFrame=f=>{quadros.set(++id,f);return id};
   window.cancelAnimationFrame=n=>quadros.delete(n);
   window.agora=t=>tempo=t;
   window.avancar=()=>{
     const fila=Array.from(quadros.values());quadros.clear();for(const f of fila)f(tempo);
     for(let a of document.getAnimations()){
       if(a.base===undefined){a.base=tempo;a.pause()}
       a.currentTime=tempo-a.base;
     }
   };
 });
 const cod=spawn('ffmpeg',['-hide_banner','-loglevel','error','-y','-f','image2pipe','-framerate',String(fps),'-vcodec','mjpeg','-i','pipe:0','-an','-c:v','libx264','-threads','6','-preset','fast','-crf','14','-pix_fmt','yuv420p','-vf','scale=out_color_matrix=bt709:in_range=full:out_range=tv','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709','revisao/captura.mp4'],{stdio:['pipe','inherit','inherit']});
 try{
  await page.goto('http://127.0.0.1:8107/');
  await page.evaluate(async()=>{
    window.jogos=await import('./src/jogos.js');window.som=await import('./src/som.mjs');
    let el=document.createElement('div');
    el.id='ponteiro';el.style.cssText='position:fixed;left:0;top:0;width:24px;height:32px;pointer-events:none;z-index:5;filter:drop-shadow(1px 2px 2px #021052ba)';
    el.innerHTML='<svg viewBox="0 0 24 32"><path fill="white" stroke="#132e7b" stroke-width="1.7" d="M2 2v24l6-6 5 10 5-2-5-10 9-1z"/></svg>';
    document.body.appendChild(el);
  });
  let start=Date.now();
  for(let frame=0;frame<duracao*fps;frame++){
    const t=frame/fps;
    let [x,y]=posicao(t);
    let op=seg(t,.16,1.65)+seg(t,19.15,21.6)+seg(t,27.3,29.25);
    let press=clicks.some(f=>frame>=f&&frame<f+4);
    let deslocamento=s(6.1,11.94,t)-s(14.78,19.96,t);
    await page.evaluate(({t,x,y,op,press,deslocamento})=>{
      agora(t*1000);
      let el=document.querySelector('#ponteiro');
      el.style.transform='translate('+x+'px,'+y+'px) scale('+(press?.82:1)+')';
      el.style.opacity=op;
      scrollTo(0,Math.round(deslocamento*(document.documentElement.scrollHeight-innerHeight)));
    },{t,x,y,op,press,deslocamento});
    await page.mouse.move(x,y);
    if(clicks.includes(frame)){
      const alvo=await page.evaluate(({x,y})=>document.elementFromPoint(x,y)?.closest('button')?.textContent.trim(),{x,y});
      console.log('Clique em',x,y,alvo);
      if(!alvo)throw Error('Clique fora do botão');
      await page.mouse.click(x,y)
    }
    for(let [de,ate,k] of teclas){
      if(frame===Math.round(de*fps))await page.keyboard.down(k);
      if(frame===Math.round(ate*fps))await page.keyboard.up(k);
    }
    await page.evaluate(()=>avancar());
    if(erros.length)throw erros[0];
    if(frame%30===0){
      const [jogo,ligado]=await page.evaluate(()=>[jogos.estado(),document.querySelector('#som').getAttribute('aria-pressed')]);
      console.log(t+'s · '+((Date.now()-start)/1000).toFixed(1)+'s reais · jogo '+jogo.jogo+' · '+(jogo.demo?'auto':'teclado')+' · '+jogo.pontos+' pts · '+jogo.vida+' vidas'+(jogo.pausado?' · pausa':''));
      if(t>=1&&ligado!=='true')throw Error('Som não ativado');
      if((t>=21&&t<28&&jogo.jogo!==1)||(t===29&&jogo.jogo!==0))throw Error('Seleção incorreta');
    }
    const {data}=await cdp.send('Page.captureScreenshot',{format:'jpeg',quality:98,optimizeForSpeed:true});
    if(!cod.stdin.write(Buffer.from(data,'base64')))await once(cod.stdin,'drain');
  }
  let log=await page.evaluate(()=>som.registro);fs.writeFileSync('revisao/notas-sonoras.json',JSON.stringify(log));
  let audio=sintetizar(log,duracao);
  fs.writeFileSync('revisao/som.f32',Buffer.from(audio.buffer));
  cod.stdin.end();let [exit]=await once(cod,'exit');if(exit!==0)throw Error('ffmpeg '+exit);
  execFileSync('ffmpeg',['-y','-v','error','-i','revisao/captura.mp4','-f','f32le','-ar',String(taxa),'-ac','1','-i','revisao/som.f32','-c:v','copy','-c:a','aac','-b:a','160k','-movflags','+faststart','demo.mp4']);
 }finally{await browser.close();if(cod.exitCode===null)cod.stdin.end()}
}
gravar().catch(e=>{console.error(e);process.exitCode=1})

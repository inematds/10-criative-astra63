const {chromium}=require('playwright');
const assert=require('node:assert/strict');
(async()=>{
const b=await chromium.launch({args:['--no-sandbox','--enable-unsafe-swiftshader','--disable-dev-shm-usage']});
try{
 const p=await b.newPage({viewport:{width:1920,height:1080}});
 const erros=[];p.on('pageerror',e=>erros.push(e.message));
 await p.goto('http://127.0.0.1:8107/');
 const log=()=>p.evaluate(async()=> (await import('./src/jogos.js')).estado());
 const medir=async(rolar=false)=>p.evaluate(rolar=>new Promise(resolve=>{
   let tempos=[];
   function loop(t){
     tempos.push(t);if(rolar)scrollTo(0,innerHeight*2*tempos.length/120);
     if(tempos.length===121){
       let d=tempos.slice(1).map((t,i)=>t-tempos[i]).sort((a,b)=>a-b);
       resolve({fps:+(120000/(t-tempos[0])).toFixed(1),mediana:d[60].toFixed(2),p95:d[114].toFixed(2),max:d[119].toFixed(2)})
     }else requestAnimationFrame(loop)
   }
   requestAnimationFrame(loop)
 }),rolar);
 await p.waitForTimeout(500);
 console.log('início',await log());
 await p.click('#som');assert.equal(await p.getAttribute('#som','aria-pressed'),'true');
 let x0=(await log()).x;
 await p.keyboard.down('ArrowLeft');await p.keyboard.down('Space');await p.waitForTimeout(500);
 await p.keyboard.up('ArrowLeft');await p.keyboard.up('Space');
 assert((await log()).x<x0-15);assert(!(await log()).demo);
 await p.keyboard.press('p');let t0=(await log()).tempo;
 await p.waitForTimeout(160);assert.equal((await log()).tempo,t0);
 await p.keyboard.press('p');
 console.log('órbita',await log());
 await p.locator('.jogo').last().click();await p.keyboard.press('Space');await p.waitForTimeout(290);
 console.log('salto',await log());assert((await log()).y<85);assert.equal((await log()).jogo,1);
 await p.keyboard.press('1');assert.equal((await log()).jogo,0);
 console.log('Frente',await medir());console.log('Rolagem',await medir(true));await p.waitForTimeout(500);
 console.log('Explodido',await medir());
 assert.equal(await p.textContent('#vista'),'Vista explodida');await p.click('#rolar');await p.waitForTimeout(1700);
 assert.equal(await p.textContent('#vista'),'Vista frontal');
 await p.click('#som');assert.equal(await p.getAttribute('#som','aria-pressed'),'false');
 await p.click('#tela');await p.waitForTimeout(200);assert(await p.evaluate(()=>!!document.fullscreenElement));await p.click('#tela');
 console.log('erros', erros);assert.equal(erros.length,0);
}finally{await b.close()}
})()

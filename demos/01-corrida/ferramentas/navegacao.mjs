import {mkdirSync} from 'node:fs';
mkdirSync('verificacao',{recursive:true});
import {spawn} from 'node:child_process';
import assert from 'node:assert/strict';
import navegador from './navegador.cjs';
const srv=spawn('python3',['-m','http.server','8143','--bind','127.0.0.1'],{stdio:'ignore'});
let p,b;
try{
 ({p,b}=await navegador('vulkan'));
 const erros=[],fora=[];
 p.on('pageerror',e=>erros.push(e.message));
 p.on('request',r=>{if(!r.url().startsWith('http://127.0.0.1:8143/'))fora.push(r.url())});
 await p.setViewportSize({width:1366,height:768});
 await p.addInitScript(()=>{
  const original=AudioNode.prototype.connect;
  AudioNode.prototype.connect=function(dst,...opt){
   if(dst instanceof AudioDestinationNode){
    const a=this.context.createAnalyser();
    window.aud=a;original.call(this,a)
   }
   return original.call(this,dst,...opt)
  }
 });
 await p.goto('http://127.0.0.1:8143/');
 await p.waitForFunction(()=>window.ready);
 const hash=()=>p.evaluate(()=>document.querySelector('#painel').toDataURL().slice(-4000));
 const shot=async name=>p.screenshot({path:'verificacao/'+name+'.jpg',quality:91});
 const menu=await hash();
 await p.keyboard.press('Enter');await p.keyboard.down('ArrowUp');await p.waitForTimeout(480);
 let a=await hash();await p.keyboard.down('ArrowLeft');await p.waitForTimeout(320);
 await p.keyboard.up('ArrowLeft');await p.keyboard.down('Space');await p.waitForTimeout(220);await p.keyboard.up('Space');
 assert((await hash())!==menu);
 const rms=await p.evaluate(()=>{
  const a=window.aud,b=new Float32Array(a.fftSize);
  a.getFloatTimeDomainData(b);return Math.sqrt(b.reduce((s,x)=>s+x*x,0)/b.length)
 });
 console.log('Áudio em execução, nível eficaz',rms);
 assert(rms>.001);
 await shot('jogando');
 await p.keyboard.press('KeyP');const pause=await hash();await p.waitForTimeout(310);
 assert.equal(pause,await hash());await shot('pausa');
 await p.keyboard.press('KeyP');await p.waitForTimeout(360);assert.notEqual(await hash(),pause);
 await p.keyboard.press('KeyM');await p.keyboard.press('KeyR');await p.waitForTimeout(300);
 await p.keyboard.up('ArrowUp');
 await shot('reinicio');
 await p.keyboard.press('KeyM');await p.waitForTimeout(300);
 console.log({fora,erros});assert.equal(fora.length+erros.length,0)
}finally{if(b)await b.close();srv.kill()}

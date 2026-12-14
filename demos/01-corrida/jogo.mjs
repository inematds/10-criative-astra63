import * as T from './assets/three.module.min.js';
import {manager} from './geometria.mjs';
import {carro,place} from './carros.mjs';
import {environment} from './ambiente.mjs';
import {cameraRace} from './camera.mjs';
import {inicio,step,dt} from './corrida.mjs';
import {efeitos} from './efeitos.mjs';
import {painel} from './painel.mjs';
import {som,telemetria} from './som.mjs';
const gravar=new URLSearchParams(location.search).has('captura');
const web=document.getElementById('cena'),hud=document.getElementById('painel');
const renderer=new T.WebGLRenderer({canvas:web,antialias:true,preserveDrawingBuffer:gravar,powerPreference:'high-performance'});
renderer.shadowMap.enabled=true;
renderer.shadowMap.type=T.PCFShadowMap;
const scene=new T.Scene(), camera=new T.PerspectiveCamera(58,16/9,.15,1700);
const world=environment(scene),cars=Array.from({length:8},(_,i)=>carro(i));
scene.add(...cars);
const effects=efeitos(scene,cars[0]),draw=painel(hud);
let game=inicio(),state='ready',clock=0,ready=false;
let touch=matchMedia('(pointer:coarse)').matches;
const keys=new Set(),pointers=new Map(),audio=som(()=>game);
const down=(...names)=>names.some(k=>keys.has(k)||[...pointers.values()].includes(k));
function tick(){
 if(state!='run')return;
 const cmd={turn:Number(down('KeyD','ArrowRight'))-Number(down('KeyA','ArrowLeft')),gas:down('KeyW','ArrowUp')||touch,brake:down('KeyS','ArrowDown'),drift:down('Space'),turbo:down('ShiftLeft','ShiftRight'),use:down('KeyE')};
 step(game,cmd);
 if(game.ended){state='fim';audio.pause()}
}
function resize(){
 const d=gravar?1:Math.min(window.devicePixelRatio||1,1920/innerWidth,1200/innerHeight);
 renderer.setSize(Math.round(innerWidth*d),Math.round(innerHeight*d),false);
 hud.width=web.width;hud.height=web.height;
 if(ready)render()
}
resize();window.addEventListener('resize',resize);
function render(){
 let p=game.p;
 place(cars[0],p);
 for(let a of game.rivais)place(cars[a.id],a);
 world(p.s,clock);
 const up=cameraRace(camera,p,clock,web.width/web.height);
 if(state=='ready'){camera.translateX(-1.34);camera.rotateY(.053)}
 effects(game,clock,up);
 renderer.render(scene,camera);draw(game,state,clock,up,touch)
}
let last=0,unused=0;
function update(now){
 if(!ready)return;
 let elapsed=last?Math.min(.125,(now-last)/1000):0;last=now;
 if(state=='run'||state=='ready'){
  unused+=elapsed;
  while(unused>=dt){tick();unused-=dt;clock+=dt}
  if(state=='run')audio.tick();render()
 }
 requestAnimationFrame(update)
}
function start(){
 if(!ready)return;
 if(state=='fim'){game=inicio();clock=0}
 state='run';last=0;unused=0;if(!gravar)audio.start();
}
function pause(){
 state='pause';audio.pause();keys.clear();pointers.clear();render()
}
window.addEventListener('keydown',e=>{
 const code=e.code;
 if(['ArrowUp','ArrowDown','ArrowLeft','ArrowRight','Space','Enter','ShiftLeft','ShiftRight'].includes(code))e.preventDefault();
 keys.add(code);
 if(e.repeat||!ready)return;
 if(code==='KeyR'){game=inicio();clock=0;start();return}
 if(code==='KeyM'&&state=='run'&&!gravar)audio.toggle();
 if(code==='KeyP'||code==='Escape'){if(state=='run')pause();else if(state=='pause')start();return}
 if(code==='Enter'||code==='KeyW'||code==='ArrowUp'){if(state!='run')start()}
});
window.addEventListener('keyup',e=>keys.delete(e.code));
window.addEventListener('blur',()=>{keys.clear();pointers.clear();if(!gravar&&state=='run')pause()});
function handlePointer(e){
 if(e.pointerType==='touch')touch=true;
 if(state!='run'){if(e.type=='pointerdown')start();return}
 if(!touch)return;
 let scale=Math.min(innerHeight/1080,innerWidth/1490),x=e.clientX/scale,y=(innerHeight-e.clientY)/scale,w=innerWidth/scale;
 if(y>890&&e.type=='pointerdown'){pause();return}
 const binds=[[97,'ArrowLeft'],[252,'ArrowRight'],[428,'KeyE'],[w-112,'ArrowDown'],[w-290,'Space'],[w-468,'ShiftLeft']];
 pointers.delete(e.pointerId);
 if(y<=255)for(let [pt,name] of binds)if(Math.abs(x-pt)<80)pointers.set(e.pointerId,name)
}
window.addEventListener('pointerdown',handlePointer);
window.addEventListener('pointermove',e=>{if(e.buttons)handlePointer(e)});
for(let ev of ['pointerup','pointercancel'])window.addEventListener(ev,e=>pointers.delete(e.pointerId));
manager.onLoad=()=>{
 document.getElementById('carregando').remove();ready=true;render();window.ready=true;
 if(!gravar){requestAnimationFrame(update);return}
 const frame=document.createElement('canvas');frame.width=web.width;frame.height=web.height;
 const ctx=frame.getContext('2d',{alpha:false});
 let idx=0;
 window.foto=()=>{ctx.drawImage(web,0,0);ctx.drawImage(hud,0,0);return frame.toDataURL('image/jpeg',.972).split(',')[1]};
 window.avancar=(exibir=true)=>{
  for(let i=0;i<4;i++){tick();clock+=dt}
  if(exibir)render();
  const {p,tempo,lap,events}=game;
  let ev=events.slice(idx);idx=events.length;
  return {p,tempo,lap,ev,audio:telemetria(game),status:state,quadro:exibir?window.foto():null}
 };
}

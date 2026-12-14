import assert from 'node:assert/strict';
import * as T from '../assets/three.module.min.js';
import {inicio,step,dt,objetos,barreiras,posBarreira} from '../corrida.mjs';
import {aerial,cameraRace} from '../camera.mjs';
import {controla} from './piloto.mjs';
import {L} from '../pista.mjs';
const cam=new T.PerspectiveCamera();
let a=inicio(),b=inicio(),aerea=0,drift=0,boosts=0;
for(let i=0;i<5000&&!a.ended;i++){
 const {s,x,v,yaw,steer,energy,boost,item,shield}=a.p;
 const key=controla(s,x,v,yaw,steer,a.tempo,energy,boost,item,shield);
 for(let j=0;j<4&&!a.ended;j++){
  let prev={...a.p};
  step(a,key);step(b,key);
  let up=cameraRace(cam,a.p,a.tempo,16/9);
  if(up==1)aerea+=dt;
  assert(cam.position.toArray().every(Number.isFinite));
  assert(a.p.s>=prev.s && a.p.s-prev.s<.8);
  assert(Math.abs(prev.x-a.p.x)<.75);
  if(a.lap===1){
   assert(Math.abs(prev.v-a.p.v)<.4);
   assert(Math.abs(prev.yaw-a.p.yaw)<.02)
  }
 }
 assert.deepEqual(a.p,b.p);
}
assert(a.ended);assert.equal(a.lap,3);assert(aerea>8);
console.log('Corrida completa',a.tempo.toFixed(3),'s, vista aérea',aerea.toFixed(2),'s. Sem mudanças na simulação pela câmera.');
for(let tipo of ['item','escudo','turbo','cheio','volta']){let n=a.events.filter(e=>e.type==tipo).length;assert(n);console.log(tipo,n)}
let hit=inicio();hit.p.s=barreiras[0].s-1;hit.p.x=posBarreira(barreiras[0],0);
step(hit,{turn:0});assert(hit.p.v<17);
let esc=inicio();esc.p.s=barreiras[0].s-1;esc.p.x=posBarreira(barreiras[0],0);esc.p.item='escudo';
step(esc,{turn:0,use:true});assert(esc.p.v>29);assert(esc.p.shield>0);
for(let s of [2,655,701,875,925,1039]){
 let esq=inicio(),dir=inicio();esq.p.s=dir.p.s=s;
 for(let i=0;i<45;i++){step(esq,{turn:-1,gas:true});step(dir,{turn:1,gas:true})}
 assert.equal(esq.events.length+dir.events.length,0)
 assert(esq.p.x<dir.p.x-1.25)
}
console.log('Controle, colisão com barreira e uso de escudo verificados.');

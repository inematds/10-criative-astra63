import {marcha} from './corrida.mjs';
import {Sintese} from './sintese.mjs';
export {Sintese};
export function telemetria(g){
 const p=g.p;let near=0,pan=0;
 for(let rival of g.rivais){
  let d=rival.s-p.s,vol=Math.max(0,1-Math.abs(d)/22);
  if(vol>near){near=vol;pan=(rival.x-p.x)/11}
 }
 return {v:p.v,slip:Math.abs(p.slip),flame:p.flame,gear:marcha(p.v),near,pan}
}

export function som(read){
 let context,processor,last=0,mute=false;
 function next(){
  const g=read();
  if(last>g.events.length)last=0;
  const ev=g.events.slice(last).map(e=>e.type);
  last=g.events.length;
  return {param:telemetria(g),ev}
 }
 async function conectar(){
  if(context.audioWorklet){
   try{
    await context.audioWorklet.addModule('./sintese.mjs');
    processor=new AudioWorkletNode(context,'pista-sonora',{numberOfInputs:0,numberOfOutputs:1,outputChannelCount:[2]});
    processor.port.postMessage(next())
   }catch(e){console.warn('Usando o processamento de áudio compatível.',e.message)}
  }
  if(!processor){
   const audio=new Sintese(context.sampleRate);
   processor=context.createScriptProcessor(2048,0,2);
   processor.onaudioprocess=e=>{
    const {ev,param}=next();
    for(let name of ev)audio.event(name);
    audio.render(e.outputBuffer.getChannelData(0),e.outputBuffer.getChannelData(1),param)
   }
  }
  processor.connect(context.destination)
 }
 return {
  start(){
   if(!context){context=new AudioContext();conectar()}
   if(!mute)context.resume()
  },
  tick(){if(processor?.port&&!mute)processor.port.postMessage(next())},
  pause(){context?.suspend()},
  toggle(){mute=!mute;if(mute)this.pause();else this.start()}
 }
}

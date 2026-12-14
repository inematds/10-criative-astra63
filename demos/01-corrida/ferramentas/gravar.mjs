import {mkdirSync} from 'node:fs';
mkdirSync('verificacao',{recursive:true});
import navegador from './navegador.cjs';
import {controla} from './piloto.mjs';
import {Sintese} from '../som.mjs';
import {once} from 'node:events';
import {spawn} from 'node:child_process';
import {writeFileSync} from 'node:fs';
const teste=process.argv.includes('--teste'), fotos=process.argv.slice(3).map(Number);
const servidor=spawn('python3',['-m','http.server','8143','--bind','127.0.0.1'],{stdio:'ignore'});
let b,p,filme;
try{
 ({b,p}=await navegador('vulkan'));
 await p.goto('http://127.0.0.1:8143/?captura');
 await p.waitForFunction(()=>window.ready,null,{timeout:15000});
 if(teste)writeFileSync('verificacao/menu.jpg',Buffer.from(await p.evaluate(()=>foto()),'base64'));
 let estado={p:{s:0,x:0,v:30,yaw:0,steer:0},tempo:0};
 const keys=new Set(),sintese=new Sintese(48000),audio=[],t0=performance.now();
 const frames=teste?Math.max(...fotos)+1:875;
 let log=[];
 if(!teste){
  filme=spawn('ffmpeg',['-hide_banner','-loglevel','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','medium','-crf','19','-vf','scale=in_range=full:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-threads','8','verificacao/corrida.mp4'],{stdio:['pipe','inherit','inherit']});
 }
 await p.keyboard.press('Enter');
 for(let i=0;i<frames;i++){
  let {s,x,v,yaw,steer,energy,boost,item,shield}=estado.p;
  let key=controla(s,x,v,yaw,steer,estado.tempo,energy,boost,item,shield);
  const buttons={ArrowUp:key.gas,ArrowDown:key.brake,ArrowLeft:key.turn<0,ArrowRight:key.turn>0,Space:key.drift,ShiftLeft:key.turbo,KeyE:key.use};
  for(let [code,value] of Object.entries(buttons))if(!!value!=keys.has(code)){
   if(value){await p.keyboard.down(code);keys.add(code)}else{await p.keyboard.up(code);keys.delete(code)}
  }
  const render=!teste||fotos.includes(i);
  estado=await p.evaluate(visible=>avancar(visible),render);
  if(estado.status!='run'||Math.abs((i+1)/30-estado.tempo)>1e-4)throw Error('Relógio inconsistente no quadro '+i);
  if(estado.ev.length)console.log(i,estado.ev.map(e=>e.type).join(', '));
  if(teste&&render)writeFileSync('verificacao/f'+i+'.jpg',Buffer.from(estado.quadro,'base64'));
  if(!teste){
   if(!filme.stdin.write(Buffer.from(estado.quadro,'base64')))await once(filme.stdin,'drain');
   for(let ev of estado.ev)sintese.event(ev.type);
   const a=new Float32Array(1600),b=new Float32Array(1600),data=new Float32Array(3200);
   sintese.render(a,b,estado.audio);
   for(let j=0;j<1600;j++){
    const env=Math.min(1,((frames-i)*1600-j)/21600);
    data[j*2]=a[j]*env;data[j*2+1]=b[j]*env
   }
   audio.push(Buffer.from(data.buffer));
   if(i%90==0)console.log(i,'quadros',((performance.now()-t0)/1000).toFixed(1),'s');
  }
  delete estado.quadro;log.push({i,key,...estado});
 }
 if(!teste){
  filme.stdin.end();
  const [exit]=await once(filme,'exit');if(exit)throw Error('Falha na codificação');
  writeFileSync('verificacao/estereo.f32',Buffer.concat(audio));
  writeFileSync('verificacao/telemetria.json',JSON.stringify(log));
  let mix=spawn('ffmpeg',['-v','error','-y','-i','verificacao/corrida.mp4','-f','f32le','-ar','48000','-ac','2','-i','verificacao/estereo.f32','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','224k','-af','volume=-2.8dB','-movflags','+faststart','demo.mp4'],{stdio:'inherit'});
  if((await once(mix,'exit'))[0])throw Error('Falha na mixagem')
 }
 console.log('Volta',estado.lap,'tempo',estado.tempo)
}finally{if(b)await b.close();servidor.kill();if(filme&&!filme.killed&&filme.exitCode==null)filme.kill()}

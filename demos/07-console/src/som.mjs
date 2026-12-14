// Sintetizador de pulsos, triângulos e ruído. O mesmo gerador atende ao navegador e à captura.
export const taxa=48000;
export const registro=[];
let ligado=false,ctx,master,inicio=0,beat=0;
const cache=new Map();
function onda(tipo,f,d,vol,ate=f,p=0.36){
  const key=[tipo,f,d,vol,ate,p].join('/');
  if(cache.has(key))return cache.get(key);
  const a=new Float32Array(Math.ceil(taxa*d));let fase=0,rnd=51;
  for(let i=0;i<a.length;i++){
    const t=i/a.length;
    fase=(fase+(f+(ate-f)*t)/taxa)%1;
    const val=tipo===0?(fase<p?.8:-.65):tipo===1?1-Math.abs(fase-.5)*4:tipo===2?Math.sin(fase*6.283185):((rnd=(rnd*16807)%2147483647)/1073741824-1);
    a[i]=val*vol*(1-t)**1.4*Math.min(i/130,1);
  }
  cache.set(key,a);return a;
}
function tocar(...args){
  if(!ligado)return;
  registro.push([performance.now()/1000,...args]);
  const amostras=onda(...args),buffer=ctx.createBuffer(1,amostras.length,taxa);
  buffer.copyToChannel(amostras,0);
  let fonte=ctx.createBufferSource();fonte.buffer=buffer;fonte.connect(master);fonte.start();
}
export function alternar(){
  if(!ctx){ctx=new AudioContext();master=ctx.createGain();master.connect(ctx.destination)}
  ctx.resume();ligado=!ligado;
  master.gain.setTargetAtTime(ligado?1:0,ctx.currentTime,.012);
  if(ligado){inicio=performance.now()/1000;beat=0;efeito('troca')}
  else registro.push([performance.now()/1000,'corte']);
  return ligado
}
export function efeito(nome){
  if(!ligado)return;
  if(nome==='troca'){tocar(0,392,.19,.125,784);tocar(2,784,.28,.13,1568)}
  if(nome==='salto')tocar(0,263,.21,.135,930);
  if(nome==='tiro')tocar(0,980,.11,.056,192,.19);
  if(nome==='dano'){tocar(3,0,.24,.098);tocar(1,260,.28,.2,42)}
  if(nome==='ponto'){tocar(1,1320,.15,.127);tocar(2,1760,.17,.065)}
  if(nome==='pausa')tocar(0,660,.15,.088,330)
}
export function musica(jogo,pausa){
  if(!ligado)return;
  let t=performance.now()/1000-inicio;
  let n=Math.floor(t*8);
  if(n<beat)return;beat=n+1;
  if(pausa)return;
  let i=n%16,b=(n>>4)%4;
  let root=(jogo?[55,60,57,53]:[45,41,48,43])[b];
  let harm=(jogo?b===2:!b)?3:4;
  let freq=k=>440*2**((k+root-69)/12);
  if(i%4===0){tocar(2,145,.16,.26,32);tocar(1,freq(-12),.38,.19)}
  if(i%8===4){tocar(3,0,.135,.108);tocar(2,196,.12,.14,102)}
  if(i%2===0)tocar(3,0,.049,.042);
  if(i%4===2)tocar(1,freq(i===10?7:0),.22,.17);
  let tono=[12,19,12+harm,24,19,12+harm,19,24][i%8];
  tocar(0,freq(tono),.13,i%2?.04:.055,freq(tono),.23);
  let l=(jogo?[19,null,24,26,28,null,24,null,21,19,null,16,14,null,19,null]:[24,null,null,19,26,null,24,null,null,19,12+harm,null,19,null,null,null])[i];
  if(l!==null){tocar(1,freq(l),.344,.145);tocar(0,freq(l)*1.003,.255,.041)}
}
export function sintetizar(log,duracion){
  let out=new Float32Array(Math.ceil(taxa*duracion));
  for(const [t,...args] of log){
    if(args[0]==='corte'){const i=Math.floor(t*taxa);out.fill(0,i);continue}
    let wav=onda(...args);
    for(let j=0,i=Math.round(t*taxa);j<wav.length&&i<out.length;j++,i++)if(i>=0)out[i]+=wav[j];
  }
  for(let i=0;i<out.length;i++)out[i]=Math.tanh(out[i]*1.72)*Math.min(1,(out.length-i)/14000);
  return out
}

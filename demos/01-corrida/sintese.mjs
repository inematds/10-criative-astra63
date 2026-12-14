// Síntese estéreo sem dependências do navegador ou do motor gráfico.
const TAU=2*Math.PI,clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
function randomizer(seed){return ()=>((seed=(Math.imul(1664525,seed)+1013904223)>>>0)/4294967296)}
const sin=t=>Math.sin(TAU*t),frac=x=>x-Math.floor(x),nota=n=>440*Math.pow(2,(n-69)/12);
const acordes=[[38,45,53,57,60],[34,41,50,53,57],[41,48,55,57,60],[36,43,52,55,58]];
export class Sintese{
 constructor(hz){
  this.hz=hz;this.clock=0;this.fx=[];this.rnd=randomizer(244);
  this.motor=0;this.adversario=0;this.f=119;this.ruido=0;this.baixo=0;
  this.slip=0;this.boost=0;this.env=0
 }
 event(name){this.fx.push({name,t:this.clock})}
 render(l,r,p){
  const dt=1/this.hz;
  const freq=83+Math.min(7,p.gear)*8+clamp(((3.6*p.v-5)/34+1-p.gear),0,1)*43;
  const {near,pan}=p;
  for(let i=0;i<l.length;i++){
   const t=this.clock;
   this.clock+=dt;
   let n=this.rnd()*2-1;
   this.ruido+=.205*(n-this.ruido);this.baixo+=.028*(n-this.baixo);
   this.f+=(freq-this.f)*dt*19;
   this.slip+=(p.slip-this.slip)*dt*12;this.boost+=(p.flame-this.boost)*dt*15;
   this.motor+=dt*this.f*(1+.007*sin(t*28)+.02*this.baixo);
   let m=this.motor;
   const motor=.065*sin(m)+.027*sin(2*m+.2)+.034*sin(m*3.01)+.035*sin(4*m+.17*sin(m))+.012*sin(8*m)+.023*sin(m*.5);
   this.adversario+=dt*(140+near*46);
   let rival=(.042*sin(this.adversario*2)+.024*sin(this.adversario*3.007)+.03*this.ruido)*near;
   let road=this.ruido*(.09+p.v*.001)+this.baixo*.30;
   const drift=this.slip*(.64*this.ruido+.22*n+.16*sin(1060*t+.6*sin(t*12))+.13*sin(943*t+1.6*sin(t*15)));
   const jet=this.boost*(.36*this.ruido+.41*this.baixo+.023*sin(t*73));
   // Pulsação eletrônica a 132 batidas por minuto.
   const beat=t*2.2,step=Math.floor(beat*4),bar=Math.floor(beat/4),notes=acordes[bar%4];
   let k=frac(beat)/2.2;
   const kick=.25*Math.exp(-k*14)*sin(47*k+3.7*(1-Math.exp(-k*29)));
   const snare=bar>=0&&Math.floor(beat)%2===1?(.13*n+.1*sin(187*k))*Math.exp(-k*17):0;
   let ch=frac(beat*2)/4.4;
   let hats=(n-this.ruido)*.081*Math.exp(-ch*(step%4<2?72:29));
   const low=nota(notes[0]-12+(step%16==14?7:0));
   const bass=(.14*sin(low*t)+.058*sin(2*low*t)+.027*sin(3*low*t))*Math.min(1,18*ch)*Math.exp(-ch*4);
   const sn=frac(beat*4)/8.8;
   const a=nota(notes[[1,2,4,2,3,1,2,3][step%8]]+(bar%4==3?12:0));
   let pluck=(sin(a*t)+.28*sin(2*a*t)+.23*sin(a*1.007*t))*.053*Math.exp(-sn*17)*Math.min(1,sn*200);
   const pad=(.018*sin(nota(notes[2])*t)+.016*sin(nota(notes[4])*t+.22*sin(t*3)))*(1-Math.exp(-k*9));
   let fx=0;
   for(let a of this.fx){
    let z=t-a.t,f;
    if(z<0||z>1.3)continue;
    if(a.name=='turbo')fx+=(this.ruido*.53+.12*sin(75*z+48*z*z)+.062*sin(321*z+412*z*z))*Math.exp(-z*3.7);
    if(a.name=='toque')fx+=(this.ruido*.67+.23*sin(68*z-56*z*z))*Math.exp(-z*10);
    if(['item','cheio','volta','escudo'].includes(a.name)){
     let seq=a.name=='volta'?[69,73,76,81,85]:a.name=='item'?[76,83]:a.name=='escudo'?[69,76,81]:[72,79,84];
     for(let j=0;j<seq.length;j++){
      let u=z-j*.077;
      if(u>=0&&u<.45){f=nota(seq[j]);fx+=.113*(sin(u*f)+.23*sin(2*u*f))*Math.exp(-u*10)*Math.min(1,u*270)}
     }
    }
   }
   let music=.74*(kick+snare+hats+bass+pad);
   let mix=motor*.94+road+drift+jet+fx+music;
   let balance=sin(t*.74)*.39;
   const env=Math.min(1,t*10);
   l[i]=Math.tanh((mix+pluck*(1-balance)+rival*(1-pan))*1.34)*env;
   r[i]=Math.tanh((mix+pluck*(1+balance)+rival*(1+pan))*1.34)*env;
  }
  this.fx=this.fx.filter(a=>this.clock-a.t<1.3);
 }
}

if(typeof AudioWorkletProcessor!=='undefined'){
 class PistaSonora extends AudioWorkletProcessor{
  constructor(){
   super();this.synth=new Sintese(sampleRate);
   this.port.onmessage=({data})=>{
    this.state=data.param;
    for(const name of data.ev)this.synth.event(name)
   }
  }
  process(inputs,outputs){
   if(this.state)this.synth.render(outputs[0][0],outputs[0][1],this.state);
   return true
  }
 }
 registerProcessor('pista-sonora',PistaSonora)
}

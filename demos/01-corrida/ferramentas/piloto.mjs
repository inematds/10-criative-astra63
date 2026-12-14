// Controle da gravação. Todas as ações são entradas de teclado.
import {L,track,clamp,mod,mix,smooth} from '../pista.mjs';
import {inicio,step,barreiras,posBarreira,posicao} from '../corrida.mjs';
export function controla(s,x,v,yaw,steer,tempo,energy,boost,item,shield){
 const curva=track(s+11).k;
 let t=mod(s,L);
 const linha=[[0,-.77],[72,.25],[144,.25],[182,1.35],[220,.5],[266,.18],[304,-1.45],[344,-.87],[402,-.68],[467,-.99],[508,-2.7],[545,3.5],[594,4.6],[623,1.5],[689,0],[740,-.5],[789,-.4],[820,.45],[865,2],[911,4.7],[948,.3],[1005,0],[1054,-1],[1120,-.7],[1178,-5.45],[1224,-4.1],[1280,-3],[1339,0],[1400,-.69],[1443,-.93],[1500,-2],[1567,-.7]];
 let alvo=0;
 for(let i=1;i<linha.length;i++){
  let [a,z]=linha[i-1],[b,w]=linha[i];
  if(t>=a&&t<b)alvo=mix(z,w,smooth(a,b,t));
 }
 let goal=clamp((alvo-x)*.095,-.23,.23);
 let force=(yaw-goal)*5.4+steer*.39-curva*v*.7;
 return {turn:Math.abs(force)<.221?0:-Math.sign(force),gas:true,brake:false,
 drift:(t>229&&t<367||t>697&&t<838||t>1110&&t<1249||t>1422&&t<1516),
 use:!!item&&(t>190&&t<215||t>506&&t<538||t>755&&t<770||t>1060&&t<1108||t>1390&&t<1410),
 turbo:energy>=.99&&!boost&&(t>366&&t<420||t>850&&t<900||t>1231&&t<1281)};
}
if(process.argv[1]?.endsWith('piloto.mjs')){
 let g=inicio(),pos=8,idx=0;
 for(let i=0;i<39*30;i++){
  let {s,x,v,yaw,steer,energy,boost,item,shield}=g.p;
  let key=controla(s,x,v,yaw,steer,g.tempo,energy,boost,item,shield);
  for(let k=0;k<4;k++)step(g,key);
  let bar=barreiras.find(b=>s<=b.s&&g.p.s>=b.s);
  let ev=g.events.slice(idx).map(e=>e.type).join(' ');idx=g.events.length;
  if(i%30==0||bar||ev||pos!=posicao(g)){
   pos=posicao(g);console.log((i/30).toFixed(2),s.toFixed(0),x.toFixed(1),Math.round(v*3.6),pos, energy.toFixed(2),item,ev,bar?'BARREIRA '+posBarreira(bar,g.tempo).toFixed(1):'');
  }
  if(g.lap>1&&g.tempo>g.split+1.6)break
 }
}

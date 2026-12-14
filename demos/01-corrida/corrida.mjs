import {L,delta,track,mod,mix,clamp,smooth} from './pista.mjs';
export const dt=1/120,voltas=3;
export const objetos=[
 [146,[-5,0,5]],[471,[-5,0,5]],[690,[-5,0,5]],[1006,[-5,0,5]],[1340,[-5,0,5]]
].flatMap(([s,p],i)=>p.map((x,j)=>({s,x,type:((i+j)%2==0?'escudo':'pulso')})));
export const barreiras=[{s:348,f:1.38,a:4.63},{s:783,f:1.71,a:1.1},{s:910,f:1.98,a:2.7},{s:1181,f:1.43,a:2.4},{s:1442,f:1.62,a:2.1}];
export const posBarreira=(o,t)=>6.24*Math.sin(t*o.f+o.a);
export const posicao=g=>1+g.rivais.filter(c=>c.s>g.p.s).length;
export const marcha=v=>Math.min(7,Math.max(1,Math.ceil((3.6*v-5)/34)));
export function inicio(){
 const p={s:0,x:0,v:30,yaw:0,slip:0,drift:false,energy:0,boost:0,flame:0,shake:0,item:'',shield:0,inv:0,steer:0};
 const rivais=Array.from({length:7},(_,i)=>({s:10+i*9,x:[3.35,-3.65,1.2,-4.1,4.5,-1.5,2.4][i],v:29+i*.71,yaw:0,base:[40,43.3,44.3,47,49.7,55.7,58.8][i],id:i+1}));
 return {p,rivais,tempo:0,lap:1,split:0,best:0,last:0,caught:objetos.map(()=>-5),ended:false,events:[],alert:'',alertTime:0}
}
function aviso(g,txt,t=.98){g.alert=txt;g.alertTime=t}
function emit(g,type){g.events.push({t:g.tempo,type})}
function impact(g,side,slow){
 let {p}=g;if(p.inv>0||p.shield>0)return;
 p.v*=slow;p.yaw=side*.23;p.shake=1;p.inv=.78;emit(g,'toque')
}
function bot(c,g){
 let {p,rivais}=g;
 let curva=track(c.s+9).k;
 let alvo=clamp((c.id%2==0?-3.5:3.66)+Math.sin(c.s/44+c.id*5)*1.6+curva*63,-5.66,5.66);
 let vel=c.base-220*Math.abs(curva)+Math.sin(c.s/55+2.27*c.id)*1.35;
 for(let o of barreiras){
  let ds=delta(o.s,c.s);
  if(ds>-5&&ds<68){
   let bx=posBarreira(o,g.tempo+ds/Math.max(c.v,20));
   let goal=bx>0?-5.55:5.55;
   alvo=mix(alvo,goal,smooth(0,38,68-ds))
  }
 }
 for(let a of [...rivais,p]){
  if(c===a)continue;
  let ds=delta(a.s,c.s),dx=c.x-a.x;
  if(ds>0&&ds<21&&Math.abs(dx)<3.22){
   vel=Math.min(vel,a.v+Math.max(-5,(ds-7)*1.38));
   if(ds<13)alvo=a.x+(dx>=0?3.87:-3.87)
  }
 }
 c.v+=clamp((vel-c.v)*1.26,-11,6)*dt;
 let dx=clamp((alvo-c.x)*2.2,-7.55,7.55)*dt;
 c.x=clamp(c.x+dx,-8.7,8.7);
 c.yaw=mix(c.yaw,dx/(dt*Math.max(13,c.v)),dt*6);
 c.s+=dt*c.v;
}
export function step(g,key){
 if(g.ended)return;
 let {p,rivais}=g;
 g.tempo+=dt;g.alertTime-=dt;
 p.shake=Math.max(0,p.shake-2.25*dt);
 p.inv=Math.max(0,p.inv-dt);
 p.shield=Math.max(0,p.shield-dt);
 p.boost=Math.max(0,p.boost-dt);
 if(key.use&&p.item){
  if(p.item=='escudo'){p.shield=3.85;emit(g,'escudo');aviso(g,'ESCUDO ATIVO')}
  else{p.boost=Math.min(4,p.boost+1.56);emit(g,'turbo');aviso(g,'PULSO ATIVO')}
  p.item=''
 }
 if(key.turbo&&p.energy>=.99&&!p.boost){
  p.boost=2.22;p.energy=0;emit(g,'turbo');aviso(g,'TURBO',1.4)
 }
 let {k}=track(p.s);
 p.steer+=(key.turn-p.steer)*(1-Math.exp(-dt*12.6));
 let drift=key.drift&&p.v>15&&(Math.abs(p.steer)>.22||Math.abs(k)>.0042||Math.abs(p.slip)>.052);
 if(drift&&!p.drift)emit(g,'derrapagem');
 p.drift=drift;
 if(drift){
  p.energy=Math.min(1,p.energy+dt*(.38+Math.min(.24,Math.abs(k)*16)+Math.abs(p.steer)*.14));
  if(p.energy==1&&!p.filled){aviso(g,'TURBO PRONTO');p.filled=true;emit(g,'cheio')}
 }else if(p.energy<.99)p.filled=false;
 // O ângulo em relação à tangente persiste entre os passos. O arrasto reduz a guinada.
 const torque=(drift?1.48:1.32)*p.steer-.62*k*p.v;
 p.yaw+=dt*(torque-p.yaw*(drift?3.32:4.34));
 p.slip+=((drift?clamp(k*19+p.steer*.164,-.36,.36):0)-p.slip)*(1-Math.exp(-dt*6.5));
 let acc=key.gas?10.8:0;
 if(p.boost>0)acc+=24;
 if(key.brake)acc-=25;
 const drag=.016*p.v+.00343*p.v*p.v+1.08+Math.abs(k)*119+(drift?1.2:0)+(Math.abs(p.x)>9.1?13:0);
 p.v=clamp(p.v+dt*(acc-drag),0,p.boost>0?70:Math.max(54,p.v-dt*10));
 p.flame+=((p.boost>0?1:0)-p.flame)*(1-Math.exp(-dt*9));
 p.s+=Math.cos(p.yaw)*p.v*dt/(1-k*p.x);
 p.x+=Math.sin(p.yaw)*p.v*dt;
 if(Math.abs(p.x)>10.04){
  p.x=Math.sign(p.x)*10.04;impact(g,-Math.sign(p.x),.76);p.yaw=-Math.sign(p.x)*.135
 }
 for(let a of rivais)bot(a,g);
 for(let i=0;i<objetos.length;i++){
  let a=objetos[i];
  if(!p.item&&g.tempo>=g.caught[i]&&Math.abs(delta(a.s,p.s))<1.45&&Math.abs(a.x-p.x)<2.09){
   p.item=a.type;g.caught[i]=g.tempo+4;emit(g,'item');aviso(g,a.type=='escudo'?'ESCUDO':'PULSO')
  }
  if(g.tempo>=g.caught[i]&&rivais.some(c=>Math.abs(delta(a.s,c.s))<2.7&&Math.abs(a.x-c.x)<2.04)){
   g.caught[i]=g.tempo+.45
  }
 }
 for(let o of barreiras){
  let x=posBarreira(o,g.tempo);
  if(Math.abs(delta(p.s,o.s))<2.64&&Math.abs(p.x-x)<3.25)impact(g,p.x>x?1:-1,.52)
 }
 // A separação lateral evita que dois carros ocupem o mesmo espaço.
 let all=[p,...rivais];
 for(let i=0;i<all.length;i++)for(let j=i+1;j<all.length;j++){
  let a=all[i],b=all[j],dz=delta(a.s,b.s),dx=a.x-b.x;
  if(Math.abs(dz)>5.52||Math.abs(dx)>2.56)continue;
  let width=2.56-Math.max(0,Math.abs(dz)-3.65)*.34;
  if(Math.abs(dx)>width)continue;
  let sep=width-Math.abs(dx),sign=dx>=0?1:-1;
  if(i==0&&p.shield<=0&&sep>.14)impact(g,sign,.81);
  a.x=clamp(a.x+sep*sign*(i===0?.16:.5),-10,10);b.x=clamp(a.x-sign*width,-10,10)
 }
 if(p.s>=g.lap*L){
  g.last=g.tempo-g.split;g.best=g.best?Math.min(g.best,g.last):g.last;g.split=g.tempo;emit(g,'volta');
  if(g.lap==voltas){g.ended=true;return}
  g.lap++;aviso(g,'VOLTA '+g.lap,1.6);
 }
}

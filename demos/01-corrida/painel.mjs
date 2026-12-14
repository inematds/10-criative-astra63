import {L,TAU,clamp,mod,track,randomizer} from './pista.mjs';
import {voltas,marcha,posicao} from './corrida.mjs';
import {icone} from './efeitos.mjs';
const ouro='#ffca14',branco='#f7fbff',gelo='#67f5ff',escuro='#091526',cinza='#ccdae5',vidro='rgba(5,16,30,.88)';
export function cronometro(t){
 let a=Math.floor(t*1000+.0001);
 return String(Math.floor(a/60000)).padStart(2,'0')+':'+String(Math.floor(a/1000)%60).padStart(2,'0')+'.'+String(a%1000).padStart(3,'0')
}
const pontos=Array.from({length:381},(_,i)=>track(L*i/380).p);
const rnd=randomizer(694),raios=Array.from({length:98},()=>[rnd()*TAU,rnd(),rnd()*3.5+1,rnd()]);
export function painel(canvas){
 const c=canvas.getContext('2d',{alpha:true});let w,h,esc;
 function shape(pts,color,stroke=0){
  c.beginPath();for(let [x,y] of pts)c.lineTo(x,y);c.closePath();
  if(stroke){c.strokeStyle=color;c.lineWidth=stroke;c.stroke()}else{c.fillStyle=color;c.fill()}
 }
 function circle(x,y,r,color,width=0){
  c.beginPath();c.arc(x,y,r,0,TAU);
  if(width){c.lineWidth=width;c.strokeStyle=color;c.stroke()}else{c.fillStyle=color;c.fill()}
 }
 function rect(x,y,width,height,color){c.fillStyle=color;c.fillRect(x,y,width,height)}
 function panel(x,y,width,height,color=vidro,offset=19){
  shape([[x+offset,y],[x+width,y],[x+width-offset,y+height],[x,y+height]],color)
 }
 function txt(s,x,y,sz,color=branco,italic=false,align='left',weight=900){
  c.save();c.translate(x,y);if(italic)c.transform(1,0,-.155,1,0,0);
  c.font=weight+' '+sz+'px Arial, sans-serif';c.fillStyle=color;
  c.textBaseline='middle';c.textAlign=align;c.fillText(s,0,0);c.restore()
 }
 function stroke(x,y,x2,y2,color,width){
  c.beginPath();c.moveTo(x,y);c.lineTo(x2,y2);c.strokeStyle=color;c.lineWidth=width;c.stroke()
 }
 function clock(x,y,r,color){
  circle(x,y,r,color,2.7);stroke(x,y-6,x,y+1,color,2.4);stroke(x,y,x+6,y+3,color,2.4);
  stroke(x-4,y-r-4,x+4,y-r-4,color,3);stroke(x+r-4,y-r+1,x+r-1,y-r-2,color,2.7)
 }
 function flag(x,y){
  for(let i=0;i<6;i++)for(let j=0;j<4;j++)if((i+j)%2==0)rect(x+i*4.3-j*.8,y+j*4.3,4.42,4.42,ouro)
 }
 function placar(g){
  c.save();c.translate(47,43);
  panel(0,0,366,105,vidro,22);panel(0,0,30,105,ouro,22);
  txt('POSIÇÃO',53,24,18,cinza,true);txt('VOLTA',234,24,18,cinza,true);flag(196,15);
  stroke(182,16,167,88,'#4e6072',2);
  for(let [i,n,v] of [[0,posicao(g),8],[160,g.lap,voltas]]){
   txt(String(n),44+i,69,62,i==0?branco:ouro,true);
   txt('/',92+i,72,34,ouro,true);txt(String(v),113+i,75,30,branco,true)
  }
  c.restore();c.save();c.translate(w-349,43);
  panel(0,0,302,105,vidro,22);panel(272,0,30,105,ouro,22);
  clock(60,26,10,ouro);txt('TEMPO',82,25,18,cinza,true);
  txt(cronometro(g.tempo),36,70,43,branco,true);
  if(g.best>0){
   panel(3,109,274,39,vidro,9);txt('MELHOR',22,129,16,gelo,true);txt(cronometro(g.best),247,129,22,branco,true,'right')
  }
  c.restore()
 }
 function mapa(g){
  c.save();c.translate(190,h-282);const rx=.488,rz=.414;
  let local=a=>[(a.x+115)*rx,a.z*rz];
  c.lineJoin='round';c.lineCap='round';
  c.shadowColor='rgba(0,10,24,.9)';c.shadowBlur=11;
  for(let [line,co,inicio,fim] of [[15,'#0a192a',0,380],[7,'#f1f8ff',0,380],[7,'#1fe3ed',133,251]]){
   c.beginPath();for(let i=inicio;i<=fim;i++)c.lineTo(...local(pontos[i]));c.lineWidth=line;c.strokeStyle=co;c.stroke()
  }
  c.shadowBlur=0;
  let [x,y]=local(pontos[0]);rect(x-11,y-4,22,8,escuro);
  for(let j=0;j<2;j++)for(let k=0;k<5;k++)if((j+k)%2==0)rect(x-10+k*4,y-4+j*4,4,4,branco);
  for(let a of g.rivais){let p=local(track(a.s).p);circle(...p,6.35,escuro);circle(...p,4.5,'#fa6249')}
  let a=track(g.p.s);
  c.translate(...local(a.p));c.rotate(Math.atan2(a.f.x,-a.f.z));
  let arrow=[[0,-16],[12,12],[0,8],[-12,12]];
  shape(arrow,escuro,6);shape(arrow,ouro);c.restore()
 }
 function item(g){
  let p=g.p;const tipo=p.item||(p.shield?'escudo':''),cor=tipo=='escudo'?gelo:ouro;
  let active=p.shield>0&&!p.item;
  c.save();c.translate(49,h-133);
  panel(0,0,317,87,vidro,18);
  panel(1,0,108,87,tipo?cor:'#28384b',18);
  if(tipo)icone(c,tipo,54,44,60,escuro);
  else{
   c.strokeStyle='#a4b3c1';c.lineWidth=3;c.beginPath();for(let i=0;i<6;i++)c.lineTo(54+Math.cos((i+.5)*TAU/6)*25,44+Math.sin((i+.5)*TAU/6)*25);c.closePath();c.stroke();
   txt('–',54,43,27,cinza)
  }
  txt('ITEM',120,24,17,cinza,true);
  if(!active){panel(249,11,39,28,tipo?cor:'#425368',6);txt('E',268,27,19,tipo?escuro:branco,true,'center')}
  else txt(p.shield.toFixed(1).replace('.',',')+' s',276,25,18,gelo,true,'right');
  txt(tipo?tipo=='pulso'?'PULSO':'ESCUDO':'VAZIO',113,58,30,tipo?cor:branco,true);
  if(active)panel(0,83,294*p.shield/3.85+3,4,gelo,2);
  c.restore()
 }
 function velocimetro(g){
  const p=g.p,speed=Math.round(p.v*3.6),gear=marcha(p.v);
  c.save();c.translate(w-432,h-285);
  let grad=c.createLinearGradient(15,0,380,0);
  grad.addColorStop(0,'rgba(2,10,19,.02)');grad.addColorStop(.46,'rgba(2,12,25,.65)');grad.addColorStop(1,'rgba(2,12,25,.89)');
  panel(18,4,377,148,grad,32);
  const ratio=clamp((speed/252),0,1);
  for(let i=0;i<27;i++){
   let x=73+i*11.44;
   panel(x,3,12.3,16,i<27*ratio?(i>22?'#ff6240':p.boost?gelo:ouro):'#52606e',4.2)
  }
  c.shadowColor='rgba(0,0,0,.6)';c.shadowBlur=12;
  txt(String(speed).padStart(3,'0'),251,93,111,branco,true,'right');
  c.shadowBlur=0;
  txt('km/h',307,123,24,branco,true,'center');
  panel(284,39,67,57,ouro,12);
  txt(String(gear),317,71,48,escuro,true,'center');
  panel(-3,157,365,83,vidro,18);
  const boost=p.boost>0,ready=p.energy>.99,co=(boost||ready)?gelo:ouro;
  icone(c,'turbo',44,193,41,co);
  txt('TURBO',77,184,21,branco,true);
  if(ready&&!boost){
   panel(174,168,75,27,gelo,6);txt('SHIFT',211,183,16,escuro,true,'center')
  }
  let f=boost?Math.min(1,p.boost/2.22):p.energy;
  txt(boost?'ATIVO':Math.floor(f*100+.01)+'%',322,184,21,co,true,'right');
  for(let j=0;j<19;j++){let x=66+j*13.45;panel(x,207,14.8,13,j<f*19?co:'#394a5e',3.78)}
  c.restore()
 }
 function aviso(g,up){
  let {p,alert,alertTime}=g;
  const show=alertTime>0,drift=p.drift&&!p.boost&&p.energy<1;
  let texto=show?alert:drift?'DERRAPAGEM':up>.86?'PONTE  •  2D':'';
  if(!texto)return;
  const color=texto.includes('ESCUDO')||up>.86||texto.includes('TURBO')?gelo:ouro;
  c.save();c.translate(w/2,61);
  c.globalAlpha=show?clamp(alertTime*5,0,1):1;
  if(texto=='PONTE  •  2D')c.globalAlpha=clamp((up-.86)/.14,0,1);
  const width=texto.length*15+86;
  panel(-width/2,0,width,52,vidro,12);
  panel(-width/2-8,0,17,52,color,12);panel(width/2-9,0,17,52,color,12);
  txt(texto,0,28,24,color,true,'center');
  c.restore()
 }
 function vinheta(g,time,up){
  let p=g.p;
  let grad=c.createRadialGradient(w*.5,h*.49,Math.min(w,h)*.325,w*.5,h*.51,w*.686);
  grad.addColorStop(0,'rgba(7,19,38,0)');grad.addColorStop(.63,'rgba(6,16,31,.13)');grad.addColorStop(1,'rgba(3,8,21,.57)');
  rect(0,0,w,h,grad);
  if(p.flame>.03){
   c.save();c.translate(w/2,h*.417);
   for(let [a,t,k,r] of raios){
    let f=(t+time*1.73)%1,l=.28+.49*f;
    let x=Math.cos(a)*w,y=Math.sin(a)*h;
    c.globalAlpha=p.flame*(.21+r*.39)*Math.sin(f*Math.PI)*(1-.76*up);
    stroke(x*l,y*l,x*(l+k*.04),y*(l+k*.04),r>.38?gelo:branco,k*.7)
   }
   c.restore()
  }
  if(p.shake)rect(0,0,w,h,'rgba(255,74,32,'+p.shake*.15+')')
 }
 function menu(g,state,touch){
  let first=state=='ready',fim=g.ended;
  const size=Math.min(1,w/1600);
  let grad=c.createLinearGradient(0,0,w*.62,0);grad.addColorStop(0,'rgba(5,14,30,.98)');grad.addColorStop(.5,'rgba(5,14,30,.81)');grad.addColorStop(1,'rgba(5,14,30,0)');
  rect(0,0,w,h,grad);
  c.save();c.translate(w*.063,h*.5-256*size);c.scale(size,size);
  flag(20,0);txt('GRANDE PRÊMIO     /     3 VOLTAS',69,10,21,branco,true);
  if(first){
   txt('COSTA',0,102,112,branco,true);txt('ÂMBAR',-11,215,121,ouro,true)
  }else{
   txt(fim?'CHEGADA':'PAUSA',0,111,97,branco,true);
   txt(fim?posicao(g)+'º LUGAR':'VOLTA '+g.lap,-6,213,89,ouro,true);
  }
  panel(-4,314,488,77,ouro,18);
  txt(first?'LARGAR':fim?'CORRER DE NOVO':'CONTINUAR',31,356,33,escuro,true);
  txt(touch?'TOQUE':'ENTER  ↵',439,356,22,escuro,true,'right');
  if(!fim&&!touch){
   txt('W A S D   /   SETAS     Dirigir e frear',0,441,23,branco,false,'left',700);
   txt('ESPAÇO   Derrapar e carregar o turbo',0,482,23,branco,false,'left',700);
   txt('SHIFT   Turbo      E   Usar item      P   Pausa',0,523,23,branco,false,'left',700)
  }else if(fim){txt('Melhor volta    '+cronometro(g.best),0,452,28,branco,true)}
  else txt('Vire a tela na horizontal para jogar.',0,449,22,branco);
  c.restore()
 }
 function botoes(){
  c.save();c.globalAlpha=.9;
  for(let [x,y,t] of [[97,h-146,'◀'],[252,h-146,'▶'],[w-112,h-146,'FREIO'],[w-290,h-146,'DERRAPAR'],[w-468,h-146,'TURBO'],[428,h-146,'ITEM']]){
   circle(x,y,74,escuro);circle(x,y,72,ouro,3);txt(t,x,y+3,t.length>1?21:44,branco,true,'center')
  }
  c.restore()
 }
 return (g,state,time,up,touch)=>{
  esc=Math.min(canvas.height/1080,canvas.width/1490);
  w=canvas.width/esc;h=canvas.height/esc;
  c.setTransform(esc,0,0,esc,0,0);c.clearRect(0,0,w,h);
  vinheta(g,time,up);
  if(state=='run'){
   placar(g);aviso(g,up);
   c.save();if(touch)c.translate(0,-214);
   mapa(g);item(g);velocimetro(g);c.restore();
   if(touch)botoes()
  }else menu(g,state,touch)
 }
}

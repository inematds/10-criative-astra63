import {sorte} from './jogos.js';
const rnd=sorte(31337),TAU=2*Math.PI;
const branco='#f1fbff',gelo='#b7e5ff',ceu='#88cfff',azul='#0637c6',escuro='#032281';
let c;
function usar(ctx){c=ctx;c.lineCap='round';c.lineJoin='round'}
function caminho(p,f,s,w=1){
  if(f){c.fillStyle=f;c.fill(p,'evenodd')}
  if(s){c.lineWidth=w;c.strokeStyle=s;c.stroke(p)}
}
function ret(x,y,w,h,r=0){let p=new Path2D;p.roundRect(x,y,w,h,r);return p}
function rect(x,y,l,a,r,f,s,w){caminho(ret(x,y,l,a,r),f,s,w)}
function arco(x,y,r,ry=r){let p=new Path2D;p.ellipse(x,y,r,ry,0,0,TAU);return p}
function circulo(x,y,r,f,s,w){caminho(arco(x,y,r),f,s,w)}
function pol(l,fechar=true){
  let p=new Path2D();p.moveTo(l[0],l[1]);for(let i=2;i<l.length;i+=2)p.lineTo(l[i],l[i+1]);if(fechar)p.closePath();return p
}
function linha(l,s=branco,w=1){caminho(pol(l,false),null,s,w)}
function tinta(x,y,a,b,...cs){let grad=c.createLinearGradient(x,y,a,b);cs.forEach((cor,i)=>grad.addColorStop(i/(cs.length-1),cor));return grad}
function texto(txt,x,y,tam,cor=branco,sep=0,font='monospace',peso=600,align='center'){
  c.save();c.fillStyle=cor;c.textAlign=align;c.textBaseline='middle';c.font=peso+' '+tam+'px '+font;c.letterSpacing=sep+'px';c.fillText(txt,x,y);c.restore()
}
function desloca(x,y,rad,fn){c.save();c.translate(x,y);c.rotate(rad);fn();c.restore()}
function opacidade(a,fn){c.save();c.globalAlpha*=a;fn();c.restore()}
function parafuso(x,y,r=6){
  circulo(x,y,r+2,'#2c73f633','#9cdcffb8',.9);
  circulo(x,y,r,'#1749c6',branco,1.35);
  desloca(x,y,.65,()=>{linha([-r*.57,0,r*.57,0],gelo,1.25);linha([0,-r*.57,0,r*.57],gelo,1.25)})
}
function trama(x,y,w,h,cor='#d0ecff77',passo=5){
  c.save();c.clip(ret(x,y,w,h,0));for(let i=-h;i<w;i+=passo)linha([x+i,y+h,x+i+h,y],cor,.85);c.restore();
}
function borda(x,y,w,h,r,cor=branco,esp=1.7){rect(x,y,w,h,r,null,cor,esp)}
// Trilhas de cobre, ilhas, vias e terminais.
function trilhas(x,y,w,h,n,cor,seed=1){
  let rand=sorte(seed);
  c.save();c.clip(ret(x,y,w,h,6));
  for(let i=0;i<n;i++){
    let a=x+rand()*w,b=y+rand()*h,dir=rand()<.5?1:-1,dy=rand()>.5?1:-1;
    let len=9+rand()*46,m=6+rand()*21,len2=5+rand()*65,q=1+Math.floor(rand()*4);
    for(let j=0;j<q;j++){
      const ax=a+j*3.8*dir,bx=b+j*1.75*dy;
      linha([ax,bx,ax,bx+dy*len,ax+dir*m,bx+dy*(len+m),ax+dir*(m+len2),bx+dy*(len+m)],cor,j===0?1.1:.8);
      circulo(ax,bx,1.6,null,cor,.95);circulo(ax+dir*(m+len2),bx+dy*(len+m),1.85,null,cor,1);
    }
  }c.restore()
}
function chip(x,y,w,h,n=10){
  for(let j=0;j<n;j++){
    for(let lado of [0,1]){
      rect(x-6+lado*(w+6),y+3+(h-6)*j/n,6,2,0,ceu,branco,.5);
      rect(x+4+(w-6)*j/n,y-6+lado*(h+6),2,6,0,ceu,branco,.5)
    }
  }
  rect(x,y,w,h,3,'#103dbb',branco,1.6);borda(x+3,y+3,w-6,h-6,1,gelo,1);circulo(x+9,y+9,2,gelo);
  if(w>60){texto('INEMA',x+w/2,y+h/2-5,11,gelo,2);texto('IP–08',x+w/2,y+h/2+9,7,gelo,1)}
}
function placa(){
  rect(12,12,376,582,[22,22,76,22],'#0742d3ee',branco,2.6);
  borda(18,18,364,570,[18,18,72,18],gelo,1.3);
  trilhas(25,29,350,546,104,'#98d9ffa9',64);
  for(let j=0;j<18;j++){
    let a=rnd()*305+31,b=rnd()*490+38;
    for(let i=0;i<4;i++){
      rect(a,b+i*6,16,4,1,azul,gelo,.8);rect(a+1,b+1+i*6,3,2,0,branco);rect(a+12,b+1+i*6,3,2,0,branco)
    }
  }
  for(let i=0;i<2;i++){
    rect(45,47+i*35,310,28,4,escuro,gelo);
    for(let j=0;j<32;j++)rect(52+j*9.2,51+i*35,5,20,1,'#7ec1ff77',branco,.9)
  }
  for(let [a,b] of [[36,36],[364,36],[35,566],[333,555]])parafuso(a,b,8);
  chip(74,159,112,105,18);chip(251,151,69,52);chip(251,243,69,51);
  for(let [x,y] of [[101,415],[276,426],[341,393]]){
    let rr=x===101?56:29;
    circulo(x,y,rr,'#123fca',branco,1.8);circulo(x,y,rr-6,null,gelo);
    if(x===101){
      for(let i=0;i<4;i++)desloca(x,y,i*TAU/4,()=>{
        rect(-13,-44,26,26,7,'#1f6add',gelo,1.4);trama(-11,-41,22,21,branco,4);
      })
    }else{circulo(x,y,18,null,gelo,1.6);circulo(x,y,10,ceu,gelo)}
  }
  chip(90,503,46,43,6);chip(189,495,62,43,7);
  for(let i=0;i<5;i++){circulo(58+56*i,326,13,azul,branco,1.3);circulo(58+56*i,326,10,null,gelo,1);linha([52+56*i,320,64+56*i,332])}
}

const contorno=ret(0,0,400,608,[32,32,84,32]);
const janela=ret(40,48,320,224,6);
const contornoPlaca=ret(12,12,376,582,[22,22,76,22]);
const formaDirecao=new Path2D('M88 358 H114 Q120 358 120 364 V396 H152 Q158 396 158 402 V428 Q158 434 152 434 H120 V466 Q120 472 114 472 H88 Q82 472 82 466 V434 H50 Q44 434 44 428 V402 Q44 396 50 396 H82 V364 Q82 358 88 358 Z');
const partes=[[101,415],[274,427],[342,393]];
const menu=[[153,522],[222,522]];
function carcaca(furos=false){
  const tampa=new Path2D(contorno);tampa.addPath(janela);
  if(furos){
    tampa.addPath(formaDirecao);
    for(let [x,y] of partes.slice(1))tampa.addPath(arco(x,y,26));
    for(let [x,y] of menu)tampa.addPath(ret(-21,-6,42,12,6),new DOMMatrix().translate(x,y).rotate(-21));
  }
  c.save();c.clip(tampa,'evenodd');
  rect(0,0,400,608,0,tinta(15,0,350,565,'#79bdff55','#276cea42','#0745cf70','#175ee952','#619dff45'));
  borda(3,3,394,602,[29,29,81,29],'#a4dfff38',8);
  borda(6,6,388,596,[26,26,78,26],gelo,1.1);borda(10,10,380,588,[23,23,74,23],'#b0dcff9c',1.1);
  // Juntas e planos de reflexão da tampa transparente.
  caminho(pol([0,104,118,0,163,0,0,145]),'#d6f6ff0d');
  caminho(pol([134,608,400,335,400,380,178,608]),'#d6f6ff09');
  for(let x of [55,345]){
    linha([x,1,x,21],branco,1.4);linha([x+4,1,x+4,21],gelo,.9);
  }
  linha([0,21,400,21],branco,1.3);linha([0,24,400,24],gelo,.85);
  for(let x=163;x<242;x+=9)rect(x,7,4,8,1,'#0540ad',gelo,.85);
  for(let i=0;i<2;i++)for(let j=0;j<3;j++)linha([6+i*380,330+j*4,14+i*380,330+j*4],gelo,.8);
  rect(20,31,360,283,[16,16,43,16],tinta(30,30,355,307,'#143bafa2','#07369bac','#002199a3'),branco,1.8);
  borda(24,35,352,275,[13,13,40,13],'#a2d6ffb5',.95);
  borda(34,42,332,236,10,'#a7dfff',1);
  borda(37,45,326,230,7,escuro,3.2);
  borda(39,47,322,226,6,branco,1.25);
  for(let i=0;i<3;i++){
    linha([53,289+i*3.4,126,289+i*3.4],i===0?branco:ceu,i===0?1.4:1);
    linha([275,289+i*3.4,344,289+i*3.4],i===0?branco:ceu,i===0?1.4:1);
  }
  texto('INEMA',200,294,17,branco,4,'Arial, sans-serif',900);
  for(let [a,b] of [[28,333],[372,333],[28,578],[320,586]])parafuso(a,b,4.6);
  for(let i=0;i<2;i++){
    for(let j=0;j<6;j++){
      let xx=45+j*7+i*277;
      circulo(xx,333,1.25,'#b7e7ff85');
    }
  }
  // Aros, alojamentos e serigrafia
  circulo(101,415,68,'#093aa56e',gelo,1.55);circulo(101,415,64,null,'#c7efffc2',.85);
  circulo(101,415,60,'#0e45cd36','#effaff75',.85);
  desloca(308,410,-.46365,()=>{
    rect(-75,-37,150,74,37,'#1035ab75',branco,1.5);
    borda(-71,-33,142,66,33,'#acdfff',1);
    texto('B',-38,50,17,branco,1,'Arial',800);texto('A',38,50,17,branco,1,'Arial',800)
  });
  for(let [i,[x,y]] of menu.entries()){
    desloca(x,y,-.36,()=>{
      rect(-28,-12,56,24,12,'#0639b880',gelo,1.45);borda(-25,-9,50,18,9,'#b2d9ff9c',1);
      texto(i?'PAUSA':'JOGO',0,22,9.5,branco,1.8)
    })
  }
  // Grelha do transdutor
  desloca(326,533,-.52,()=>{
    for(let j=-3;j<=3;j++){
      let h=53-Math.abs(j)*3;
      rect(j*12-3,-h/2,6,h,3,'#0634aecc',branco,1.15);
      linha([j*12+1.3,-h/2+4,j*12+1.3,h/2-3],ceu,.85);
    }
  });
  for(let j=0;j<5;j++)linha([174+j*10,593,179+j*10,593],gelo,1.4);
  c.restore();
  caminho(contorno,null,branco,2.2);
  if(furos)caminho(tampa,null,branco,1.5)
}
function traseira(){
  caminho(contorno,tinta(0,0,400,608,'#3c7ff7cc','#1343baaa','#5284f3b0'),branco,2.5);
  borda(7,7,386,594,[27,27,80,27],branco,1.6);borda(14,14,372,580,[23,23,74,23],gelo,1);
  rect(55,28,290,219,13,'#0e39aa92',gelo,2);borda(62,34,276,204,11,gelo);
  trama(73,42,255,183,'#92cdff88',9);
  for(let x of [44,356])for(let y of [51,288,527])parafuso(x,y,9);
  rect(52,350,227,215,14,'#0526a57f',branco,1.85);
  for(let i=0;i<2;i++){
    let x=65+i*104;
    rect(x,360,97,194,15,'#082890bd',gelo,1.4);
    for(let j=0;j<8;j++)linha([x+18,375+j*3,x+76,375+j*3],gelo);
    texto(i?'−':'+',x+48,424,37,gelo)
  }
  circulo(319,436,34,azul,branco,1.8);
  for(let i=0;i<7;i++)circulo(319,436,4+i*4,null,gelo);
  for(let i=0;i<14;i++)rect(69+19*i,266,11,18,3,'#72acff44',gelo);
}
const cart=ret(69,39,262,226,15);
function cartucho(){
  caminho(cart,tinta(65,35,333,253,'#5389efee','#1147cded','#0934c4ef'),branco,2.3);
  borda(75,46,250,211,12,gelo,1.35);
  for(let i=0;i<6;i++)linha([88,51+i*4,312,51+i*4],gelo);
  rect(96,82,208,123,9,'#082faf',branco,1.65);
  trama(105,91,190,104,'#b3eaff42',7);
  texto('INEMA',200,132,24,branco,3,'Arial',900);
  texto('P O C K E T',200,159,14,gelo);
  rect(97,217,206,47,5,'#112e9c',gelo,1.7);
  for(let j=0;j<20;j++)rect(103+9.9*j,225,6,34,2,'#7cb8ff',branco,1.1)
}
const lcd=ret(31,39,338,242,11);
function visor(){
  caminho(lcd,'#07319a',branco,1.6);borda(35,43,330,234,7,gelo,1.4);
  for(let j=0;j<15;j++)rect(142+j*8,282,6,33,1,'#5091f7',gelo,1);
  rect(136,310,130,13,2,azul,branco,1.5);
}
function direcional(){
  caminho(formaDirecao,tinta(70,360,130,472,'#2364db','#0c47c8','#0a32b7'),branco,2.25);
  c.save();c.clip(formaDirecao);c.translate(101,415);c.scale(.92,.92);c.translate(-101,-415);
  caminho(formaDirecao,null,'#c4edffcc',1.1);c.restore();
  circulo(101,415,15,'#0040b3b3',gelo,1.3);circulo(101,415,12,null,'#a8cfff9e',1);
  for(let i=0;i<4;i++)desloca(101,415,i*TAU/4,()=>{
    caminho(pol([-8,-33,0,-45,8,-33]),'#b0e0ff75',branco,1.15);linha([-8,-28,8,-28],gelo,.95)
  })
}
function botao(x,y){
  circulo(x,y,27,tinta(x-17,y-21,x+16,y+21,'#5382f9','#1c58d8','#0433b8'),branco,2.2);
  circulo(x,y-1,23,null,gelo,1.15);circulo(x,y-1,20,null,'#80baff',.75);
  const p=new Path2D();p.arc(x,y-1,25,3.52,4.9);caminho(p,null,branco,2);
}
function seletor(x,y){
  desloca(x,y,-.36,()=>{
    rect(-21,-6.5,42,13,6.5,tinta(0,-6,0,7,'#6ca3ff','#0a3abc'),branco,1.55);
    linha([-14,-3,14,-3],gelo,1)
  })
}
// As faces desenhadas apenas uma vez preservam toda a serigrafia durante a rotação.
function gravar(fn,lim=[0,0,400,608]){
  let [x,y,w,h]=lim,buf=document.createElement('canvas'),d=2.5;
  buf.width=(w+8)*d;buf.height=(h+8)*d;let ctx=buf.getContext('2d');
  usar(ctx);ctx.scale(d,d);ctx.translate(4-x,4-y);fn();
  return ()=>c.drawImage(buf,x-4,y-4,w+8,h+8)
}
export function faces(){
  const luz=gravar(()=>{
    c.save();c.clip(contorno);
    rect(0,0,400,608,0,tinta(0,0,400,590,'#6798ff66','#205bda40','#4386ff77','#1c60f530'));
    trilhas(12,32,376,558,122,'#bcdfff80',12);
    for(let i=0;i<35;i++){
      let x=rnd()*377+13,y=rnd()*254+314;
      for(let j=0;j<4;j++)rect(x,y+j*4,8,2,0,null,'#b6e7ff77',.6)
    }c.restore();
  });
  return {
    traseira:gravar(traseira),aberta:gravar(()=>carcaca(true)),
    placa:gravar(placa),
    cartucho:gravar(cartucho,[69,39,262,226]),visor:gravar(visor,[31,39,338,285]),
    direcional:gravar(direcional,[44,358,114,114]),
    acoes:partes.slice(1).map(([x,y])=>gravar(()=>botao(x,y),[x-28,y-28,56,56])),
    menus:menu.map(([x,y])=>gravar(()=>seletor(x,y),[x-25,y-16,50,32])),luz
  }
}
export {usar,contorno,contornoPlaca,janela,formaDirecao,cart,lcd,menu,partes,caminho,arco,linha,rect,ret,pol,texto,circulo,opacidade,desloca,tinta,branco,gelo,ceu,azul,escuro};

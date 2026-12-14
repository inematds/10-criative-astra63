// O visor é um framebuffer de 160 × 112 pixels. Tudo aqui vive nessa resolução.
export const tela = document.createElement('canvas');
tela.width=160; tela.height=112;
const g = tela.getContext('2d',{alpha:false});
g.imageSmoothingEnabled=false;
const r=Math.round, sin=Math.sin, PI=Math.PI;
export const teclas=new Set();
let semente=814;
export function sorte(seed){
  return ()=>((seed=Math.imul(1664525,seed)+1013904223>>>0)/4294967296);
}
const rnd=sorte(semente);
function box(x,y,w,h,c,ctx=g){ctx.fillStyle=c;ctx.fillRect(r(x),r(y),r(w),r(h))}
function disco(x,y,rx,ry,c){
  for(let i=-ry;i<=ry;i++){
    let l=r(Math.sqrt(1-i*i/(ry*ry))*rx);
    box(x-l,y+i,2*l+1,1,c);
  }
}
function estrela(x,y,c,brilho=1){
  box(x-1,y,3,1,c);box(x,y-brilho,1,1+2*brilho,c);box(x,y,1,1,'#fff');
}
const letras={
  '0':'75557','1':'26227','2':'71747','3':'71717','4':'55711','5':'74717','6':'74757','7':'71111','8':'75757','9':'75717',
  A:'25755',B:'65656',C:'34443',D:'65556',E:'74647',F:'74644',G:'34553',H:'55755',I:'72227',J:'11152',L:'44447',M:'57755',N:'57775',O:'25552',P:'65644',R:'65655',S:'34216',T:'72222',U:'55557',V:'55552',X:'55255',Z:'71247',' ':'00000'
};
function fonte(txt,x,y,c='#fff',a=1){
  for(let l of txt){
    const shape=letras[l]||letras[' '];
    for(let i=0;i<5;i++)for(let j=0;j<3;j++)if(+shape[i]&(4>>j))box(x+j*a,y+i*a,a,a,c);
    x+=a*4;
  }
}
const pal=['','#100e43','#f7ffff','#9ff2ff','#33aafa','#315ada','#ff557f','#ffe98a','#ff903e','#c33e89','#7e70fe','#673dbc','#67ffd4','#180f44','#ffbbc1','#41c5cc'];
const nave=[
'.......2.......','.......2.......','......323......','......323......','.....43234.....','.....24242.....','..2..25552..2..','..2.2351532.2..','.32.2411142.23.','.3222433342223.','322346626643223','334554222455433','455..43334..554','5....85.58....5'
];
const boneco=[
'....222222....','...23333332...','..2344411111..','..23111113311.','..23111113341.','..23111111111.','..2341111111..','...52233333...','..99666666....','.6932222223...','.69323325532..','.69322225532..','..55233333....','...4555554....','...32...32....','..222...222...'
];
const bichos=[
['.6.....6.','..6...6..','.ee666ee.','e6666666e','66d666d66','969666969','9.96669.9','..9...9..'],
['...777...','..77777..','.7887887.','787777787','886ddd688','.68ddd86.','66.888.66','9..6.6..9'],
['..a...a..','.ca...ac.','c3cccccc3','3cca3acc3','fc1ccc1cf','ffcccccff','.afaaafa.','a.a...a.a']
];
const heart=['.66.66.','6e66666','6666666','.66666.','..666..','...6...'];
const cristal=['..3..','.323.','32cfc','.cfc.','..f..'];
function sprite(pic,x,y,ctx=g){
  for(let i=0;i<pic.length;i++)for(let j=0;j<pic[i].length;j++){
    let cor=pal[parseInt(pic[i][j],16)];
    if(cor)box(x+j,y+i,1,1,cor,ctx);
  }
}
export function miniaturas(){
  document.querySelectorAll('.jogo canvas').forEach((c,i)=>{
    const a=c.getContext('2d');
    if(i){sprite(boneco,3,2,a);box(2,19,16,1,pal[5],a)}
    else{sprite(nave,3,2,a);box(9,15,3,3,'#ff724b',a);box(10,16,1,4,'#ffdf74',a)}
  });
}
function guardar(pintar){
  pintar();
  const bg=document.createElement('canvas'); bg.width=160;bg.height=112;
  bg.getContext('2d').drawImage(tela,0,0);return bg;
}
const ceu=guardar(()=>{
  const bg=g.createLinearGradient(0,0,0,112);
  ['#09092e','#1a1259','#33218b','#8144cd','#f475be'].forEach((c,i)=>bg.addColorStop(i/4,c));
  box(0,0,160,112,bg);
  for(let i=0;i<175;i++){
    const x=rnd()*160,y=80+rnd()*28-16*sin(x*.04+1);
    box(x,y,1+rnd()*18,1+rnd()*2,['#e553dc48','#ffadcd55','#472d8955'][i%3])
  }
  for(let i=0;i<150;i++)box(rnd()*159,rnd()*88,1,1,['#716ee5','#ffffff','#ffb6ec','#5d4fc2'][i%4]);
  for(let i=0;i<16;i++)estrela(rnd()*156,4+rnd()*75,i%2?'#9696ff':'#ffaef7',i%3===1?2:1);
  // Anéis atrás do planeta e, na segunda passagem, à frente dele.
  const anel=frente=>{
    for(let q=0;q<4;q++){
      for(let a=0;a<PI;a+=.007){
        const t=a+(frente?0:PI),x=Math.cos(t)*(34+q*2),y=sin(t)*(6+q*.8);
        box(42+x,41+y-x*.32,1,q===1?2:1,['#9752ed','#ff8fbf','#ffc994','#ce79ed'][q]);
      }
    }
  };
  anel(false);
  disco(42,41,22,22,'#ffdf9e');
  for(let j=-21;j<=21;j++){
    for(let i=-21;i<=21;i++){
      if(i*i+j*j>450)continue;
      const n=j+i*.26+sin(i*.12)*1.3+Math.cos(i*.11+j*.3)*1.5;
      const tone=n<-15?'#ffbf80':n<-8?'#ff927c':n<-6?'#ffad80':n<0?'#ff6b95':n<6?'#ec4699':n<10?'#f15aad':n<14?'#b538ac':'#7837c7';
      box(42+i,41+j,1,1,tone);
    }
  }
  for(let i=0;i<40;i++){const a=rnd()*6.28,d=rnd()*17;box(42+Math.cos(a)*d,41+sin(a)*d,1+rnd()*3,1,'#ffd49a5f')}
  anel(true);
  disco(131,25,6,6,'#7fd9ff');disco(129,26,6,5,'#736bfa');disco(128,27,5,4,'#5039be');
  for(let i=0;i<4;i++){
    let n=0;
    for(let x=0;x<160;x++){
      n=n*.92+(rnd()-.5)*4;
      const y=89+i*6+9*sin(x*.026-.5)+4*sin(x*.12+i)+n;
      box(x,y,1,35,['#9f41d7','#5d2aaa','#301977','#0c0d43'][i]);
      if(rnd()>.28)box(x,y,1,1,['#fd96ec','#cd67ee','#7335b9','#402199'][i]);
    }
  }
});
const lua=guardar(()=>{
  const bg=g.createLinearGradient(0,0,0,93);
  ['#10175d','#2751b3','#43c1d1','#ffc997','#ff8b8b'].forEach((c,i)=>bg.addColorStop(i/4,c));box(0,0,160,112,bg);
  for(let i=0;i<75;i++)box(rnd()*160,rnd()*49,1,1,'#99faff');
  estrela(45,24,'#86feff',2);
  disco(107,48,27,27,'#ffecae');disco(107,48,25,25,'#fff7c5');
  for(let i=0;i<8;i++)box(79,48+i*3,57,i<4?1:2,'#ffbc94');
  for(let i=0;i<40;i++)box(rnd()*160,39+rnd()*40,5+rnd()*26,1+rnd()*2,'#ffedf8b3');
});
let jogo=0,tempo=0,demo=true,pausado=false,fim=false,vida=3,pontos=0,x=80,y=89,v=0,protecao=0,recarga=0,passo=0,obstaculos=[],inimigos=[],balas=[],particulas=[],efeito=()=>{},ongame=()=>{};
export const estado=()=>({jogo,tempo,demo,pausado,fim,vida,pontos,x,y});
export function configurar(som,evento){efeito=som;ongame=evento;miniaturas();reiniciar(0)}
function inimigo(i,primeiro=false){
  return {x:64+(i%3)*34+rnd()*13,y:primeiro?17+Math.floor(i/3)*23+rnd()*6:-10-rnd()*38,tipo:i%3,vel:7+rnd()*8,onda:rnd()*6}
}
export function reiniciar(indice){
  jogo=indice;tempo=0;passo=0;pausado=fim=false;vida=3;pontos=0;protecao=recarga=0;
  x=jogo?30:80;y=jogo?90:89;v=0;demo=true;
  balas=[];particulas=[];obstaculos=[{x:121},{x:208},{x:297}];
  inimigos=Array.from({length:6},(_,i)=>inimigo(i,true));teclas.clear();ongame();
}
function saltar(){
  if(y>=89.98){v=-121;efeito('salto')}
}
export function pressionar(k){
  if(teclas.has(k))return;
  if(fim){reiniciar(jogo);demo=false;efeito('troca');return}
  if(k==='KeyP'){pausado=!pausado;efeito('pausa');ongame();return}
  if(pausado){pausado=false;ongame()}
  teclas.add(k);
  if(k!=='ArrowUp'&&k!=='ArrowDown'||!jogo)demo=false;
  if(jogo&&(k==='Space'||k==='ArrowUp'))saltar();
}
function poeira(x,y,cor,n){
  for(let j=0;j<n;j++)particulas.push({x,y,dx:(rnd()-.5)*56,dy:(rnd()-.5)*62,t:.18+rnd()*.33,cor:j%2?cor:'#fff492'});
}
function bater(){
  if(protecao>0)return;
  if(!demo)vida--;
  poeira(x,y-4,'#ff6c75',23);protecao=1.3;efeito('dano');
  if(vida<=0){fim=true;ongame()}
}
function limites(n,a,b){return Math.max(a,Math.min(b,n))}
function orbita(dt){
  g.drawImage(ceu,0,0);
  for(let i=0;i<22;i++)box((i*43)%160,(i*19+tempo*(5+i%10))%100,1,1+i%2,i%2?'#fff':'#a5c8ff');
  if(demo){x=80+sin(tempo*1.12)*28;y=88+3*sin(tempo*2)}
  else{
    x=limites(x+dt*76*(teclas.has('ArrowRight')-teclas.has('ArrowLeft')),9,151);
    y=limites(y+dt*68*(teclas.has('ArrowDown')-teclas.has('ArrowUp')),23,99);
  }
  recarga-=dt;
  if((demo||teclas.has('Space'))&&recarga<=0&&dt){
    balas.push({x,y:y-7});recarga=demo?.38:.16;efeito('tiro')
  }
  for(const b of balas){
    b.y-=dt*108;box(b.x-1,b.y,3,6,'#01daff');box(b.x,b.y,1,5,'#fff');
  }
  for(let i=0;i<inimigos.length;i++){
    const e=inimigos[i];e.y+=e.vel*dt;
    let a=limites(e.x+sin(tempo*1.72+e.onda)*14,6,154);
    if(e.y>114){inimigos[i]=inimigo(i);inimigos[i].x=12+rnd()*135;continue}
    const b=balas.find(b=>Math.abs(b.x-a)<6&&Math.abs(b.y-e.y)<6);
    if(b&&dt){
      poeira(a,e.y,'#ff6098',14);efeito('ponto');pontos+=100;b.y=-20;
      inimigos[i]=inimigo(i);inimigos[i].x=12+rnd()*133;continue;
    }
    if(Math.abs(x-a)<10&&Math.abs(y-e.y)<8&&dt)bater();
    if(e.y>7){sprite(bichos[e.tipo],a-4,e.y-4);if(sin(tempo*15+i)>0)box(a,e.y+4,1,2,'#efbafc')}
  }
  balas=balas.filter(b=>b.y>-5);
  if(protecao<=0||Math.floor(tempo*15)%2===0){
    box(x-2,y+6,5,4+sin(tempo*58)*2,'#ff4d52');box(x-1,y+6,3,6+sin(tempo*52)*2,'#ffbd36');box(x,y+6,1,4,'#faffda');
    sprite(nave,x-7,y-7)
  }
}
function salto(dt){
  g.drawImage(lua,0,0);
  if(!demo)x=limites(x+dt*66*(teclas.has('ArrowRight')-teclas.has('ArrowLeft')),9,128);
  const vel=47+Math.min(26,tempo*1.3);passo+=vel*dt;
  for(let i=0;i<3;i++){
    for(let j=0;j<160;j++){
      const n=j+passo*(i+1)*.11;
      const h=r(67+i*10+(10-i*3)*sin(n*.058+i*3)+6*sin(n*.129)+3*sin(n*.22));
      box(j,h,1,60,['#9762b7','#593c9e','#2b2071'][i]);
      box(j,h,1,2,['#ffb5be','#dd74c8','#7249ae'][i]);
    }
  }
  box(0,90,160,22,'#161345');box(0,90,160,2,'#70fff5');box(0,92,160,2,'#338ad2');
  for(let i=0;i<22;i++){
    const ix=(i*9-r(passo)%9)-8;
    box(ix,95,5,1,'#3f3e99');box(ix+3,99,2,3,'#36357f');box(ix-2,107,6,2,'#2f2267');
  }
  for(const o of obstaculos){
    o.x-=dt*vel;
    if(o.x<-20){o.x+=273;o.pego=false;o.foi=false}
    if(o.x>180)continue;
    if(demo&&o.x-x<vel*.41&&o.x>x&&dt)saltar();
    const altura=61+sin(tempo*5)*2;
    if(!o.pego){
      if(Math.abs(o.x-x)<8&&Math.abs(y-9-altura)<9&&dt){
        pontos+=50;o.pego=true;poeira(o.x,altura,'#66ffff',14);efeito('ponto')
      }else{sprite(cristal,o.x-2,altura-2);if(sin(tempo*6)>0)estrela(o.x+4,altura-5,'#aefafe')}
    }
    for(let j=0;j<13;j++){
      const w=r(j*.41);
      box(o.x-w,77+j,w*2+1,1,'#ff5786');box(o.x-w,77+j,1,1,'#ffdb7d');box(o.x+1,77+j,w,1,'#ad266d');
    }
    if(Math.abs(o.x-x)<8&&y>80&&dt)bater();
    if(!o.foi&&o.x<x-9){o.foi=true;pontos+=10}
  }
  v+=259*dt;y=Math.min(90,y+dt*v);if(y>=90)v=0;
  if(protecao<=0||Math.floor(tempo*15)%2===0){
    if(y<89){box(x-6,y-4,2,6,'#ff8637');box(x-6,y-3,2,3,'#fffa79')}
    sprite(boneco,x-7,y-16-Math.floor(tempo*12)%2);
    if(y>=90){box(x-5,y-1,11,1,'#161345');box(x-4+Math.floor(tempo*12)%2*5,y-2,4,2,'white')}
  }
}
export function jogar(dt){
  if(fim||pausado)dt=0;
  tempo+=dt;protecao-=dt;
  if(jogo)salto(dt);else orbita(dt);
  for(const p of particulas){p.t-=dt;p.x+=dt*p.dx;p.y+=dt*p.dy;box(p.x,p.y,p.t>.26?2:1,1,p.cor)}
  particulas=particulas.filter(p=>p.t>0);
  let pts=String(pontos).padStart(6,'0');
  fonte(pts,6,6,'#17083a');fonte(pts,6,5);
  for(let i=0;i<vida;i++)sprite(heart,148-i*10,5);
  if(pausado||fim){
    box(0,0,160,112,'#05072c99');box(27,37,106,38,'#bfffff');box(28,38,104,36,'#121450');
    let texto=fim?'FIM DE JOGO':'PAUSA';
    fonte(texto,81-texto.length*4,45,'#fff',2);fonte('ESPA',66,63,'#50ffff');fonte('CO',82,63,'#50ffff');box(82,68,1,1,'#50ffff');
  }
}

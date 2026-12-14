import {Object3D,Vector3} from './three/three.core.js';
import {tela,teclas,sorte,estado} from './jogos.js';
import {usar,faces,contorno,contornoPlaca,janela,formaDirecao,cart,lcd,menu,partes,caminho,arco,linha,rect,ret,pol,texto,circulo,opacidade,desloca,tinta,branco,gelo,ceu,azul,escuro} from './pecas.js';
const el=document.querySelector('#console'),fundo=document.querySelector('#fundo');
const c=el.getContext('2d'),b=fundo.getContext('2d',{alpha:false});
const f=faces(),pi=Math.PI;
let W,H,U,D,esc,ax,ay,tx,ty,rot,alto,cel,p,op,pers,topos=[];
const cenas=Array.from({length:7},()=>new Object3D());
const centros=[[200,304],[160,450],[200,153],[200,304],[200,160],[200,304],[200,430]];
const nomes=['Carcaça traseira','Pilhas','Cartucho','Placa principal','Tela LCD','Carcaça frontal','Controles'];
const zd=[-76,-52,-50,-29,-14,0,17];
const entradas=[[-750,0],[-476,154],[-422,-155],[-139,0],[140,-63],[423,0],[727,53]];
const mix=(a,b,t)=>a+(b-a)*t;
const sat=n=>Math.max(0,Math.min(1,n));
export function suave(a,b,n){n=sat((n-a)/(b-a));return n*n*(3-2*n)}
function base(ctx=c){ctx.setTransform(D,0,0,D,0,0);usar(ctx)}
export function redimensionar(){
  W=innerWidth;H=innerHeight;D=Math.min(2,devicePixelRatio);U=Math.min(W*.01,H*.0185);
  alto=W/H<=1.30;cel=W/H<=.8;
  for(const a of [el,fundo]){a.width=Math.round(W*D);a.height=Math.round(H*D)}
  grade();localizar();
}
export function localizar(){
  topos=[...document.querySelectorAll('.teclas')].map(el=>el.getBoundingClientRect());
}
function grade(){
  base(b);
  const grad=b.createRadialGradient(W*.49,H*.45,U*3,W*.5,H*.45,Math.hypot(W,H)*.57);
  grad.addColorStop(0,'#1354eb');grad.addColorStop(.57,'#0b43df');grad.addColorStop(1,'#0529b7');
  b.fillStyle=grad;b.fillRect(0,0,W,H);
  let dim=U*2.22;
  for(let i=-Math.ceil(W/dim*.5);i<=W/dim*.5;i++)linha([Math.round(W/2+i*dim)+.5,0,Math.round(W/2+i*dim)+.5,H],i%5?'#c1e7ff0b':'#c1e7ff16',.8);
  for(let i=-Math.ceil(H/dim*.5);i<=H/dim*.5;i++)linha([0,Math.round(H/2+i*dim)+.5,W,Math.round(H/2+i*dim)+.5],i%5?'#c1e7ff0b':'#c1e7ff16',.8);
  // Grão fixo, sem cintilação entre quadros.
  let ran=sorte(942),pad=document.createElement('canvas');pad.width=pad.height=180;
  let ctx=pad.getContext('2d'),im=ctx.createImageData(180,180);
  for(let i=0;i<im.data.length;i+=4){
    im.data[i]=im.data[i+1]=im.data[i+2]=ran()>.5?255:0;im.data[i+3]=ran()*8;
  }
  ctx.putImageData(im,0,0);b.fillStyle=b.createPattern(pad,'repeat');b.fillRect(0,0,W,H)
}
function marcas(mx,my,t){
  // Grupos de trilhas que chegam às margens da prancha.
  function tr(x,y,a,inverte,n,linhas,k=1){
    c.save();c.translate(x,y);c.rotate(a);c.scale(U/10*k,U/10*inverte*k);
    for(let j=0;j<n;j++){
      let list=linhas(j);
      linha(list,'#bfebff',.7);
      let end=list.slice(-2);
      circulo(...end,2.5,j%3===1?'#9bd6ff':null,'#b6e5ff',.85)
    }
    c.restore()
  }
  opacidade(.24,()=>{
    c.save();c.translate(-mx*U*.78,-my*U*.75);
    tr(-14,H*.19,0,1,5,j=>[-20,6*j,36-j*5,6*j,84-j*5,48+6*j,84-j*5,77+6*j]);
    tr(W*.176,-16,pi/2,-1,4,j=>[-20,6*j,59-j*6,6*j,93-j*6,34+6*j,93-j*6,54+6*j]);
    tr(W*.82,-16,pi/2,1,6,j=>[-20,5*j,55-j*5,5*j,131-j*5,76+5*j,131-j*5,116+5*j]);
    tr(W+18,H*.18,pi,-1,5,j=>[-20,6*j,62-j*6,6*j,114-j*6,52+6*j,114-j*6,84+6*j,145-j*6,115+6*j]);
    tr(W+18,H*.55,pi,-1,6,j=>[-20,6*j,52-j*6,6*j,106-j*6,54+6*j,106-j*6,86+6*j,152-j*6,132+6*j,182-j*6,132+6*j]);
    tr(-18,H*.815,0,-1,5,j=>[-20,6*j,42-j*6,6*j,81-j*6,39+6*j,81-j*6,74+6*j,95-j*6,88+6*j]);
    tr(W*.27,H+10,-pi/2,1,5,j=>[-30,6*j,48-j*5,6*j,97-j*5,49+6*j,118-j*5,49+6*j]);
    tr(W*.74,H+15,-pi/2,-1,4,j=>[-30,6*j,70-j*5,6*j,106-j*5,36+6*j,106-j*5,85+6*j]);
    c.restore()
  });
  const alvo=(x,y,s)=>{
    linha([x-s,y,x+s,y],'#d7f5ff9d',1);linha([x,y-s,x,y+s],'#d7f5ff9d',1);
  };
  for(const [a,b] of [[.055,.185],[.355,.178],[.34,.78],[.075,.865],[.91,.168],[.922,.465],[.89,.819],[.635,.103],[.29,.55],[.71,.90]]){
    alvo(W*a+mx*U*.9,H*b+my*U*.7,.43*U)
  }
  let bord=alto?W*.026:1.55*U;
  for(let x of [bord,W-bord])for(let y of [bord,H-bord]){
    rect(x-2,y-2,4,4,0,branco)
  }
  for(let i=-9;i<=9;i++){
    let a=(i%5===0?.62:.32)*U;
    for(let j of [-1,1]){
      let x=j===-1?bord:W-bord,y=j===-1?bord:H-bord;
      linha([W*.5+i*U*.76,y,W*.5+i*U*.76,y-j*a],'#e4faff93',.85);
      linha([x,H*.5+i*U*.76,x-j*a,H*.5+i*U*.76],'#e4faff93',.85);
    }
  }
}
function calcular(mx,my,t){
  let e=suave(.25,1,p),u=suave(0,.57,p),m=suave(0,.58,p);
  let ini=cel?Math.min(W*.78/400,H*(W/H>.70?.552:.59)/608):alto?Math.min(W*.455/400,H*.69/608):Math.min(H*.795/608,W*.318/400);
  let fim=Math.min(W*.857/1740,H*.60/608);
  esc=mix(ini,fim,suave(.12,.88,p));
  ax=mix(cel?W*.5:alto?W*.695:W*.515,W*.5,m)+mx*U*.42;
  ay=mix(cel?H*.508:H*.49,H*.50,m)+my*U*.42;
  rot=.929*u+mx*.033;let rx=-.215*u-my*.025;
  const giro=new Object3D();giro.rotation.set(rx,rot,0);giro.updateMatrix();
  let zota=new Vector3(0,0,1).applyMatrix4(giro.matrix);
  tx=zota.x;ty=zota.y;
  let distancia= mix(1,1.03,Math.sin(e*pi));
  for(let i=0;i<cenas.length;i++){
    const o=cenas[i],z=zd[i],centro=centros[i];
    // A posição inicial de cada pivô é uma coordenada 3D no console montado.
    let ancoragem=new Vector3(centro[0]-200,centro[1]-304,z).applyMatrix4(giro.matrix);
    let xy=entradas[i],desv=e;
    let x=mix(ancoragem.x,xy[0]*distancia,desv),y=mix(ancoragem.y,xy[1],desv);
    let pivo=new Vector3(-centro[0],-centro[1],0).applyMatrix4(giro.matrix);
    o.rotation.copy(giro.rotation);
    o.position.set(ax+esc*(x+pivo.x),ay+esc*(y+pivo.y),z+xy[0]*desv);
    o.scale.setScalar(esc);o.updateMatrixWorld()
  }
}
function proj(i,x,y,z=0){
  let v=new Vector3(x,y,z).applyMatrix4(cenas[i].matrixWorld);return [v.x,v.y]
}
function plano(i,z=0){
  let a=cenas[i].matrixWorld.elements;
  c.setTransform(D*a[0],D*a[1],D*a[4],D*a[5],D*(a[12]+a[8]*z),D*(a[13]+a[9]*z));
}
function solido(i,path,h,n,cor,top=0){
  // Seções paralelas da extrusão. A união é limitada pelas arestas frontal e traseira.
  plano(i,top-h);caminho(path,cor,'#ddf4ff',1.45);
  let qtd=Math.ceil(h*Math.hypot(tx,ty)/1.9);
  if(qtd>0){
    for(let j=1;j<=qtd;j++){
      plano(i,top-h+h*j/qtd);
      caminho(path,null,cor,2.75)
    }
    for(let j=0;j<n;j++){
      plano(i,top-h*(j+1)/(n+1));caminho(path,null,'#9edcff88',.95)
    }
  }
  plano(i,top);
}
function arestas(i,coordenadas,h,cor=gelo){
  base();
  for(let [x,y] of coordenadas)linha([...proj(i,x,y,-h),...proj(i,x,y)],cor,esc*1.1);
  plano(i)
}
function caixa(i,h,cor){
  solido(i,contorno,h,2,cor);arestas(i,[[1,32],[1,576],[32,608],[32,0],[368,0],[316,608]],h);
}
function ligacoes(){
  base();opacidade(suave(.14,.68,p)*.78,()=>{
    for(const [x,y] of [[35,52],[35,548],[357,60],[352,511],[192,303]]){
      c.setLineDash([U*.28,U*.31]);linha([...proj(0,x,y),...proj(5,x,y)],'#d7f2ff',U*.055);c.setLineDash([]);
      for(let i of [0,3,5])circulo(...proj(i,x,y),2.3*esc,branco);
    }
    for(let [x,y] of [...partes,...menu])linha([...proj(3,x,y),...proj(6,x,y)],'#ccebff',.65*esc);
    for(let i of [1,2,4]){
      let [x,y]=centros[i];
      linha([...proj(i===4?3:0,x,y),...proj(i,x,y)],'#d0eaff',.95*esc)
    }
  });
}
function telaJogo(){
  plano(4);c.save();c.clip(janela);c.imageSmoothingEnabled=false;
  c.drawImage(tela,40,48,320,224);
  for(let y=49;y<272;y+=2)rect(40,y,320,.44,0,'#14093340');
  c.restore();caminho(janela,null,'#ecfbff',1.2)
}
function pilhas(){
  // Projeção ortográfica de cilindros de raios iguais. As tampas são elipses.
  base();
  const a=cenas[1].matrixWorld.elements,altura=a[5]/esc;
  const foreshorten=Math.max(.014,Math.sqrt(Math.max(0,1-altura*altura)));
  for(let i=0;i<2;i++){
    const [x,y]=proj(1,103+114*i,450,-5);
    c.save();c.translate(x,y);c.scale(esc,esc);
    const h=99*altura,ry=29*foreshorten;
    const tampa=(y,r,cor,w=1.5)=>caminho(arco(0,y,r,r*foreshorten),cor,branco,w);
    const faixa=(y,cor,w)=>{
      let q=new Path2D();q.ellipse(0,y,29,ry,0,0,pi);caminho(q,null,cor,w)
    }
    const material=tinta(-29,0,29,0,'#0e39ab','#2870fb','#80bdff','#458cf6','#2864ed','#1954ca','#082da8','#072597');
    if(i){
      rect(-11,h,22,8,1,'#63a4ff',branco,1.4);tampa(h+8,11,'#427be7');
    }
    tampa(h,29,'#1444ce');rect(-29,-h,58,h*2,0,material);
    rect(-29,i?h-44:-h,58,44,0,'#87ccff55');
    for(let j of [-29,29])linha([j,-h,j,h],branco,1.65);
    faixa(h,branco,1.6);faixa(h-4,gelo,1);
    faixa(-h+4,gelo,1);faixa(i?h-44:-h+44,branco,1.4);
    faixa(i?h-48:-h+48,gelo,1);
    tampa(-h,29,'#548ff7');
    if(!i){
      rect(-11,-h-8,22,8,1,'#8db7ff',gelo,1.1);tampa(-h-8,11,'#99c8ff');
    }else tampa(-h,20,'#296de6',.9);
    texto('+',0,(i?1:-1)*(h-22),23);texto('−',0,(i?-1:1)*(h-18),22);
    desloca(0,i?-12:12,i?pi/2:-pi/2,()=>texto('INEMA',0,0,16,branco,2.3));
    c.restore();
  }
}
function pecas(t){
  let aberto=suave(.14,.43,p);
  if(p>.005){
    opacidade(suave(0,.18,p),()=>{
      caixa(0,25,'#164ccc');f.traseira();
      pilhas();
      solido(2,cart,23,1,'#1345cc');arestas(2,[[69,54],[69,250],[84,39],[84,265]],23);f.cartucho();
      solido(3,contornoPlaca,8,0,'#0535b6');f.placa();
    })
  }
  plano(5);
  if(aberto<1)opacidade(1-aberto,()=>{
    caixa(5,18,'#1749c7');f.luz();
  });
  if(aberto>.001){
    opacidade(aberto,()=>{
      solido(4,lcd,14,1,'#133fca');arestas(4,[[31,50],[31,270],[42,39],[42,281]],14);f.visor();
    })
  }
  telaJogo();
  plano(5);
  if(aberto>0){
    // Borda da tampa vazada, sem preencher a abertura do LCD.
    opacidade(aberto,()=>{for(let j=3;j>=1;j--){
      plano(5,-j*4);
      for(let path of [contorno,janela,formaDirecao])caminho(path,null,'#caeaff88',1.4)
    }
    arestas(5,[[1,32],[1,576],[32,608],[32,0],[368,0],[316,608],[41,55],[41,265],[359,55],[359,265]],12);
    });
  }
  plano(5);f.aberta();
  plano(5);
  let brilho=.9+Math.sin(t*3)*.1;
  opacidade(brilho,()=>{circulo(29.5,79,4,'#2fcbef55');circulo(29.5,79,2.25,estado().pausado?'#ffe789':'#7fffec',branco,.5)});
  const k=teclas;
  solido(6,formaDirecao,14,1,'#052997',k.size?-2:0);f.direcional();
  for(let [i,key] of ['ArrowUp','ArrowRight','ArrowDown','ArrowLeft'].entries()){
    if(k.has(key))desloca(101,415,i*pi/2,()=>rect(-14,-52,28,37,4,'#bdfbff88'))
  }
  for(let i=0;i<2;i++){
    let [x,y]=partes[i+1],ativa=k.has(i?'Space':'KeyB');
    solido(6,arco(x,y,27),14,1,'#0b2d99',ativa?-5:0);
    f.acoes[i]();if(ativa)circulo(x,y,23,'#acfcffc0');
    [x,y]=menu[i];
    const forma=new Path2D();forma.addPath(ret(-21,-6,42,12,6),new DOMMatrix().translate(x,y).rotate(-21));
    solido(6,forma,10,1,'#042d9c');f.menus[i]();
    if(i&&estado().pausado)desloca(x,y,-.36,()=>rect(-19,-5,38,10,5,'#66eefa99'))
  }
}
function alvo(x,y,escala=1){
  circulo(x,y,4.4*escala,'#1862e3',branco,1.1*escala);circulo(x,y,1.55*escala,branco)
}
function anotacoes(){
  base();if(!alto&&op>0)opacidade(op,()=>{
    for(let [i,r] of topos.entries()){
      let [x,y]=i===0?proj(5,371,203):i===1?proj(6,359,402):proj(6,238,517);
      let fim=r.left-U*1.2,alt=r.top+U*.52,curva=Math.min((fim-x)*.70,Math.abs(y-alt));
      let h=fim-curva-U*1.22;
      linha([x,y,h,y,h+curva,alt,fim,alt],'#e2f3ffdc',Math.max(.8,.062*U));
      alvo(x,y,U*.082);circulo(fim,alt,U*.115,branco)
    }
  });
  if(p<.62)return;
  opacidade(suave(.62,.95,p),()=>{
    let topo=H*.151,baixo=H*.839;
    if(alto){topo=H*.225;baixo=H*.765}
    if(cel){topo=H*.307;baixo=H*.675}
    let tam=cel?W*.025:alto?W*.016:Math.min(W*.012,H*.024);
    const marcas=[[47,72],[129,514],[125,83],[158,490],[237,82],[260,533],[334,386]];
    for(let i=0;i<7;i++){
      let [x,y]=proj(i,...marcas[i]);
      let verso=i%2===1;
      let ix=W*.5+[-.37,-.262,-.205,-.071,.067,.21,.365][i]*Math.min(W,1.99*H);
      if(alto)ix=W*[.13,.22,.368,.48,.62,.745,.868][i];
      let n=String(i+1).padStart(2,'0');
      let textoY=(verso?baixo:topo)+(verso?1:-1)*tam*.3;
      const top=tam*.8,dist=tam*1.32;
      let linhaY=textoY+(verso?-1:1)*(cel&&!verso?dist*2:dist*1.52);
      let d=Math.min(Math.abs(x-ix),Math.abs(y-linhaY)*.49);
      linha([x,y,x,y+(linhaY-y)*.46,ix,y+(linhaY-y)*.46+(verso?d:-d),ix,linhaY],'#eeffffc9',Math.max(.75,U*.06));
      alvo(x,y,Math.max(.53,U*.069));circulo(ix,linhaY,1.6*esc+1,branco);
      texto(n,ix,textoY-top*.80,tam*.79,'#aad8ff',tam*.1);
      if(cel&&nomes[i].includes(' ')){
        let a=nomes[i].split(' ');texto(a[0],ix,textoY+tam*.5,tam,branco);texto(a[1],ix,textoY+tam*1.6,tam,branco)
      }else texto(nomes[i],ix,textoY+tam*.62,tam,branco)
    }
  })
}
export function pintar(progresso,mx,my,t){
  p=progresso;op=1-suave(.01,.29,p);
  base();c.clearRect(0,0,W,H);
  calcular(mx,my,t);marcas(mx,my,t);ligacoes();pecas(t);anotacoes();
}
export function toque(px,py){
  if(p>.05)return '';
  let pos=new Vector3(px,py,0),m=cenas[6].matrixWorld.elements;
  let x=(pos.x-m[12])/m[0],y=(pos.y-m[13]-m[1]*x)/m[5];
  const perto=(a,b,r)=>Math.hypot(x-a,y-b)<r;
  if(perto(101,415,69)){
    let dx=x-101,dy=y-415;
    return Math.abs(dx)>Math.abs(dy)?(dx>0?'ArrowRight':'ArrowLeft'):(dy>0?'ArrowDown':'ArrowUp')
  }
  if(perto(274,427,35))return 'KeyB';
  if(perto(342,393,35))return 'Space';
  if(perto(222,522,29))return 'KeyP';
  if(perto(153,522,29))return 'trocar';
  return '';
}

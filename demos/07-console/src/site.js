import {teclas,configurar,jogar,estado,reiniciar,pressionar} from './jogos.js';
import {efeito,musica,alternar} from './som.mjs';
import {redimensionar,localizar,suave,pintar,toque} from './cena.js';
const $=s=>document.querySelector(s),$$=s=>Array.from(document.querySelectorAll(s));
const root=document.documentElement;
const reduzido=matchMedia('(prefers-reduced-motion: reduce)').matches;
let ant=performance.now(),tempo=0,x=0,y=0,mx=0,my=0,p=0,vista=-1;
let cel=matchMedia('(max-aspect-ratio:4/5)');
function titulo(){
  const tipos={
    I:'111111/111111/001100/001100/001100/001100/111111/111111',
    N:'110011/111011/111011/111111/110111/110111/110011/110011',
    E:'111111/111111/110000/111110/111110/110000/111111/111111',
    M:'11000011/11100111/11111111/11011011/11011011/11000011/11000011/11000011',
    A:'011110/111111/110011/110011/111111/111111/110011/110011',
    P:'111110/111111/110011/110011/111111/111110/110000/110000',
    O:'011110/111111/110011/110011/110011/110011/111111/011110',
    C:'011111/111111/110000/110000/110000/110000/111111/011111',
    K:'110011/110011/110110/111100/111100/110110/110011/110011',
    T:'111111/111111/001100/001100/001100/001100/001100/001100'
  };
  let d='';
  for(let [i,palavra] of ['INEMA','POCKET'].entries()){
    let x=cel.matches?i*400:0,y=cel.matches?0:i*92;
    for(let ch of palavra){
      tipos[ch].split('/').forEach((linha,j)=>{
        for(let l=0;l<linha.length;l++)if(linha[l]==='1')d+='M'+(x+10*l)+' '+(y+10*j)+'h10v10h-10Z'
      });x+=ch==='M'?90:70
    }
  }
  const svg=$('#titulo');svg.setAttribute('viewBox',cel.matches?'0 0 814 92':'0 0 414 184');
  svg.innerHTML='<defs><path id="tipo" d="'+d+'"/></defs><g shape-rendering="crispEdges"><use href="#tipo" transform="translate(4 7)" fill="#0c30ad" stroke="#98c9ff" stroke-width="1.6"/><use href="#tipo" transform="translate(2 4)" fill="#81afff"/><use href="#tipo" fill="#f6fbff"/></g>'
}
function mudar(){
  const {jogo,pausado,fim}=estado();
  $$('.jogo').forEach((el,i)=>el.setAttribute('aria-pressed',String(i===jogo)));
  $('#acao .legenda').textContent=fim?'Reiniciar':jogo?'Pular':'Atirar';
  $('#pausa .legenda').textContent=pausado?'Continuar':'Pausar';
  for(const k of $$('#mover kbd'))k.style.display=jogo&&['ArrowUp','ArrowDown'].includes(k.dataset.key)?'none':'';
  localizar();
}
function selecionar(i){
  reiniciar(i);efeito('troca');
}
function medir(){titulo();redimensionar()}
function rolar(aberto){
  scrollTo({top:aberto?document.documentElement.scrollHeight-innerHeight:0,behavior:reduzido?'instant':'smooth'})
}
function teclado(k,valor){
  if(valor){
    if(k==='trocar')return selecionar(1-estado().jogo);
    if(k==='KeyB'){pressionar('KeyB');pressionar('Space')}
    else pressionar(k)
  }else{
    teclas.delete(k);if(k==='KeyB')teclas.delete('Space')
  }
  for(let el of $$('kbd'))el.classList.toggle('ativo',teclas.has(el.dataset.key)||el.dataset.key===k&&valor);
}
const comandos=['KeyP','Space','ArrowUp','ArrowDown','ArrowRight','ArrowLeft'];
addEventListener('keydown',e=>{
  if(e.ctrlKey||e.metaKey||e.altKey)return;
  if(e.code==='Digit1'||e.code==='Digit2'){selecionar(+e.key-1);return}
  if(!comandos.includes(e.code))return;
  if(e.code==='Space'&&e.target.matches('button:focus-visible'))return;
  e.preventDefault();if(!e.repeat)teclado(e.code,true);
});
addEventListener('keyup',e=>{if(comandos.includes(e.code))teclado(e.code,false)});
addEventListener('blur',()=>{teclas.clear();for(let el of $$('kbd'))el.classList.remove('ativo')});
const ponteiros=new Map;
function apertar(e,key){
  if(!key)return;
  e.preventDefault();e.target.setPointerCapture(e.pointerId);ponteiros.set(e.pointerId,key);teclado(key,true)
}
for(let el of $$('kbd')){
  const k=el.dataset.key;
  if(k.startsWith('Arrow')){
    el.setAttribute('aria-label',{ArrowLeft:'Esquerda',ArrowRight:'Direita',ArrowDown:'Baixo',ArrowUp:'Cima'}[k]);
    el.innerHTML='<svg viewBox="0 0 20 20" style="transform:rotate('+['ArrowRight','ArrowDown','ArrowLeft','ArrowUp'].indexOf(k)*90+'deg)"><path d="M2 10h15m-6-6 6 6-6 6"/></svg>'
  }
  el.addEventListener('pointerdown',e=>apertar(e,k))
}
$('#console').addEventListener('pointerdown',e=>apertar(e,toque(e.clientX,e.clientY)));
for(let type of ['pointerup','pointercancel'])addEventListener(type,e=>{
  const key=ponteiros.get(e.pointerId);if(key)teclado(key,false);ponteiros.delete(e.pointerId)
});
addEventListener('pointermove',e=>{
  if(e.pointerType==='touch'||reduzido)return;
  mx=(e.clientX/innerWidth-.5)*2;my=(e.clientY/innerHeight-.5)*2;
  if(e.target===$('#console'))e.target.style.cursor=toque(e.clientX,e.clientY)?'pointer':'default'
});
document.addEventListener('pointerleave',()=>{mx=0;my=0});
function botao(el,fn){el.addEventListener('click',e=>{fn();if(e.detail)el.blur()})}
$$('.jogo').forEach((el,i)=>botao(el,()=>selecionar(i)));
botao($('#tela'),async()=>{
  if(document.fullscreenElement)await document.exitFullscreen();
  else await document.documentElement.requestFullscreen();
});
document.addEventListener('fullscreenchange',()=>{
  let rot=document.fullscreenElement?'Sair da tela cheia':'Tela cheia';$('#tela').title=rot;$('#tela').setAttribute('aria-label',rot)
});
if(!document.fullscreenEnabled)$('#tela').style.display='none';
botao($('#som'),()=>{
  let on=alternar(),el=$('#som');el.setAttribute('aria-pressed',on);el.title=on?'Desativar som':'Ativar som';el.setAttribute('aria-label',el.title);
});
botao($('#abrir'),()=>rolar(true));botao($('#voltar'),()=>rolar(false));
botao($('#rolar'),()=>rolar(p<.5));
$('#trilho').onclick=e=>rolar(e.offsetX>e.target.clientWidth*.5);
function quadro(now){
  let dt=Math.max(0,Math.min((now-ant)/1000,.055));ant=now;tempo+=dt;
  const alvo=scrollY/(document.documentElement.scrollHeight-innerHeight);
  p+=(alvo-p)*(reduzido?1:1-Math.exp(-dt*11.8));if(Math.abs(p-alvo)<.0001)p=alvo;
  x+=(mx-x)*(1-Math.exp(-dt*5));y+=(my-y)*(1-Math.exp(-dt*5));
  if(vista!==p){
    root.style.setProperty('--p',p);root.style.setProperty('--op',1-suave(.01,.29,p));
    root.toggleAttribute('data-afastado',p>.22);$('#inicio').inert=p>.22;
    let fim=p>.5;
    if(vista===-1||(vista>.5)!==fim){
      $('#numero').textContent=fim?'02':'01';
      $('#vista').textContent=fim?'Vista explodida':'Vista frontal';
      $('#rolar span').textContent=fim?'Role para montar':'Role para desmontar';
      $('#rolar').setAttribute('aria-label',fim?'Montar o console':'Desmontar o console');
      $('#rolar').classList.toggle('sobe',fim)
    }vista=p
  }
  jogar(dt);musica(estado().jogo,estado().pausado);pintar(p,x,y,tempo);requestAnimationFrame(quadro)
}
configurar(efeito,mudar);medir();
addEventListener('resize',medir);requestAnimationFrame(quadro)

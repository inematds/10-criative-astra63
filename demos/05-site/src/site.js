const $=s=>document.querySelector(s),dialog=$('dialog'), content=$('#content')
const origin=$('#from'),dest=$('#to'),links=$('#links'),menu=$('#options')
let service='express',angle=0,order
const modes={express:'Entrega expressa',scheduled:'Entrega agendada'}
const places=['Rua das Laranjas, 82','Avenida do Parque, 310','Praça do Sol, 45']
const escapeText=t=>t.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;')
function show(title,body){
 content.innerHTML='<div class="eyebrow">Vai Já</div><h2 id="heading">'+title+'</h2>'+body
 if(!dialog.open)dialog.showModal()
 dialog.scrollTop=0
 const focus=content.querySelector('input,select,summary,button')
 if(focus)focus.focus({preventScroll:true})
}
function dropdown(open){menu.hidden=!open;$('#services').setAttribute('aria-expanded',open)}
function mobile(open){links.classList.toggle('open',open);$('#burger').setAttribute('aria-expanded',open)}
function closeMenus(){dropdown(false);mobile(false)}
const demo={code:'VJ2048',from:places[0],to:places[1],status:'A caminho do destino',type:'Entrega expressa'}
const row=(action,text)=>'<button class="row" data-do="'+action+'">'+text+'</button>'
function tracking(o){
 show('Pedido '+o.code,'<strong>'+o.status+'</strong><p>'+o.type+'</p><p>Coleta<br><b>'+escapeText(o.from)+'</b></p><p>Entrega<br><b>'+escapeText(o.to)+'</b></p><small>Simulação neste navegador.</small>'+row('track','Consultar outro pedido'))
}
function profile(){
 const name=localStorage.vaiNome
 if(!name){
 show('Entrar','<p>Crie um perfil local para ver suas entregas neste dispositivo.</p><form id="profile"><input placeholder="Seu nome" aria-label="Seu nome" maxlength="40" required><button class="cta">Continuar</button></form>')
 $('#profile').onsubmit=e=>{e.preventDefault();let value=e.target.elements[0].value.trim();if(!value)return;localStorage.vaiNome=value;update();profile()}
 }else{
 const orders=JSON.parse(localStorage.vaiPedidos||'[]')
 show('Olá, '+escapeText(name)+'!',(orders.length?'<p>Pedidos neste dispositivo</p>'+orders.map(o=>row('order'+o.code,o.code+' · '+escapeText(o.to))).join(''):'<p>Ainda não há pedidos neste dispositivo.</p>')+'<button class="text" data-do="logout">Sair</button>')
 }
}
function update(){$('.pill span').textContent=localStorage.vaiNome?'Perfil':'Entrar'}
update()
function quote(){
 const a=origin.value.trim(),b=dest.value.trim()
 for(const [field,value] of [[origin,a],[dest,b]]){
 if(value.length<4||field===dest&&a.toLowerCase()===b.toLowerCase()){
 field.setCustomValidity(value.length<4?'Informe a rua e o número.':'Escolha um destino diferente da coleta.');field.reportValidity();return
 }}
 const scheduled=service==='scheduled'
 const value=(scheduled?10:14)+((a+b).length*7%11)+.9
 order={type:modes[service],from:a,to:b,status:scheduled?'Coleta agendada':'Aguardando coleta'}
 show('Sua entrega','<strong>R$ '+value.toFixed(2).replace('.',',')+'</strong><p>'+order.type+(scheduled?'':' · 35 a 50 min')+'</p><p><b>De</b> '+escapeText(a)+'<br><b>Para</b> '+escapeText(b)+'</p>'+(scheduled?'<select aria-label="Período de coleta"><option>Amanhã, das 8h às 12h</option><option>Amanhã, das 14h às 18h</option></select>':'')+'<small>Valor simulado. Nenhuma cobrança será feita.</small><button class="cta" data-do="confirm">Simular pedido</button><button class="text" data-do="close">Editar endereços</button>')
}
$('#route').onsubmit=e=>{e.preventDefault();quote()}
origin.oninput=dest.oninput=()=>{dest.setCustomValidity('');origin.setCustomValidity('')}
function act(action){
 switch(action){
 case 'how':show('Como funciona','<ol><li>Informe os endereços de coleta e de entrega.</li><li>Calcule o valor e confira o prazo.</li><li>Simule o pedido e use o código para acompanhar a entrega.</li></ol><button class="cta" data-do="start">Começar</button>');break
 case 'start':dialog.close();origin.focus();break
 case 'express':case 'scheduled':service=action;$('#category').textContent=service==='express'?'Entregas expressas':'Entregas agendadas';origin.focus();break
 case 'help':show('Como podemos ajudar?','<details open><summary>O que posso enviar?</summary><p>Documentos e pacotes de até 10 kg, fechados e identificados.</p></details><details><summary>Como agendar uma coleta?</summary><p>No menu Serviços, escolha Entrega agendada. Informe os endereços e selecione o período após o cálculo.</p></details><details><summary>Como rastrear?</summary><p>Use o código exibido após a simulação ou experimente VJ2048.</p></details>'+row('track','Rastrear pedido →'));break
 case 'address':show('Ponto de coleta','<p>Escolha um endereço de exemplo ou digite o seu no formulário.</p>'+places.map((a,i)=>row('pick'+i,a)).join('')+row('start','Digitar endereço'));break
 case 'track':show('Rastrear pedido','<form id="tracking"><input maxlength="12" placeholder="Código do pedido" aria-label="Código do pedido" required><output></output><button class="cta">Rastrear</button></form><button class="text" data-do="sample">Usar exemplo VJ2048</button>')
 $('#tracking').onsubmit=e=>{e.preventDefault();const code=e.target.elements[0].value.trim().toUpperCase();let found=[demo,...JSON.parse(localStorage.vaiPedidos||'[]')].find(o=>o.code===code);if(found)tracking(found);else $('output').textContent='Pedido não encontrado. Confira o código.'};break
 case 'sample':tracking(demo);break
 case 'login':profile();break
 case 'logout':delete localStorage.vaiNome;update();dialog.close();break
 case 'close':dialog.close();break
 case 'confirm':{
 const orders=JSON.parse(localStorage.vaiPedidos||'[]')
 order.code='VJ'+(3010+orders.length)
 if($('select'))order.type+=' · '+$('select').value
 localStorage.vaiPedidos=JSON.stringify([order,...orders]);tracking(order);break}
 default:if(action.startsWith('pick')){origin.value=places[+action.slice(4)];origin.oninput();dialog.close();dest.focus()}
 if(action.startsWith('order'))tracking(JSON.parse(localStorage.vaiPedidos).find(o=>o.code===action.slice(5)))
 }
}
document.addEventListener('click',e=>{
 const btn=e.target.closest('button')
 if(btn===$('#burger')){mobile(!links.classList.contains('open'));return}
 if(btn===$('#services')){dropdown(menu.hidden);return}
 closeMenus()
 if(e.target===dialog){const r=dialog.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)dialog.close()}
 if(!btn)return
 if(btn.dataset.do)act(btn.dataset.do)
 if(btn.closest('.controls')){
 const dots=[...$('#dots').children]
 angle=btn.dataset.step?(angle+3+Number(btn.dataset.step))%3:dots.indexOf(btn)
 dots.forEach((d,i)=>d.setAttribute('aria-current',i===angle))
 $("#scene").dataset.angle=String(angle);window.dispatchEvent(new CustomEvent('vista',{detail:angle}))
 }
})
document.addEventListener('keydown',e=>{if(e.key==='Escape')closeMenus()})

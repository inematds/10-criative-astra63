import {moveWorld} from './voo.js'
import {T,scene,root,batch,V,loader,clock,clamp,lerp,pi,sin,cos,blocks,doors,things,H,ground,block} from './base.js'
import {draw,camera,film,environment} from './luz.js'
import './casa.js'
import {surfaces} from './garagem.js'
import {finishLeaves,areia,praia} from './costa.js'
import {fan} from './dentro.js'
import {lia,animate} from './lia.js'
import {audio} from './som.js'
finishLeaves();batch(root)
// O volume do piso impede a câmera de passar sob o deque ao girar na escada.
block(0,-.875,11.3,15.35,-.36,H+.015,0,true,false)
block(0,16,21,11.2,-.36,ground+.06,0,true,false)
for(let i=0;i<10;i++){
 const z=10.4-(i+.5)*.36,y=ground+.18*(i+1)
 block(0,z,2.35,.38,-.36,y,0,true,false)
 for(let side of [-1,1])block(side*1.15,z,.15,.36,y-.16,y+1.07,0,true,false)
}
const pos=lia.position,vel=V(),key={},canvas=document.querySelector('#tela'),ctx=canvas.getContext('2d')
const ease=(a,b,v)=>{let t=clamp((v-a)/(b-a));return t*t*(3-2*t)}
const radius=.292
let yaw=-.10,pitch=.045,wantYaw=yaw,wantPitch=pitch,zoom=0,go=0,reach=9,radio=false,note='',notice=0,near=null,moved=false,viewHelp=false,back=6,manual=false,time=0
let reachSide=1
let walk=[0,0],action=null,help=0,pointer=null,oldX=0,oldY=0,finger=null,stickX=0,stickY=0
const touch=navigator.maxTouchPoints>0
function floor(x,z,foot=false){
 if(z<=6.8)return H
 if(z<10.4&&Math.abs(x)<1.26)return ground+.18*(foot?Math.ceil((10.4-z)/.36):clamp((10.4-z)/.36+.45,0,10))
 return areia(x,z)
}
const turn=(a,b)=>Math.atan2(sin(b-a),cos(b-a))
function reset(){
 pos.set(-.49,ground,16.85);vel.set(0,0,0);lia.rotation.y=-.077
 yaw=wantYaw=-.062;pitch=wantPitch=.028;go=0;zoom=0;back=6.3;manual=false;moved=false
 for(let d of doors){d.k=d.target=0;d.sign=1;hinge(d)}
}
function hinge(d){
 let a=d.angle+d.sign*(pi/2)*ease(0,1,d.k),b=d.collider
 d.g.rotation.y=b.rot=a;b.x=d.g.position.x+cos(a)*d.width/2;b.z=d.g.position.z-sin(a)*d.width/2
}
function pushBox(x,z,b,r=radius){
 let c=cos(b.rot),s=sin(b.rot),dx=x-b.x,dz=z-b.z,u=c*dx-s*dz,v=s*dx+c*dz
 let X=u-clamp(u,-b.w,b.w),Z=v-clamp(v,-b.d,b.d),dist=Math.hypot(X,Z)
 if(dist>=r)return null
 if(dist<.00001){
 if(b.w-Math.abs(u)<b.d-Math.abs(v)){X=(Math.sign(u)||1)*(b.w+r-Math.abs(u));Z=0}
 else{X=0;Z=(Math.sign(v)||1)*(b.d+r-Math.abs(v))}
 }else {X*=r/dist-1;Z*=r/dist-1}
 return [X*c+Z*s,-X*s+Z*c]
}
function bound(x,z){
 if(pos.z>10.4&&Math.abs(x)>1.15-radius)z=Math.max(z,10.41)
 if(z<10.41&&z>6.8&&pos.z<=10.41)x=clamp(x,-.78,.78)
 if(pos.z<=6.8&&Math.abs(x)>.79)z=Math.min(z,6.8)
 let y=floor(x,z)
 for(let iter=0;iter<3;iter++){
 let hit=false
 for(let b of blocks){
 if(!b.solid||b.bottom>y+1.78||b.top<y+.01)continue
 let adjust=pushBox(x,z,b)
 if(adjust){x+=adjust[0];z+=adjust[1];hit=true}
 }
 if(!hit)break
 }
 if(z>10.41&&praia(x,z)>.922)return [pos.x,pos.z]
 return [x,z]
}
function getNear(){
 let best=1.52,obj=null
 for(let d of doors){
 let dist=Math.hypot(pos.x-d.midX,pos.z-d.midZ)
 if(dist<best){obj=d;best=dist}
 }
 for(let t of things){let dist=Math.hypot(pos.x-t.x,pos.z-t.z)
 if(dist<Math.min(1.32,best)&&pos.x<1.59){best=dist;obj=t}}
 return obj
}
function act(){
 const d=getNear()
 if(!d)return
 if(d.radio){radio=!radio;audio.radio(radio);note=radio?'Rádio ligado':'Rádio desligado';notice=1.6;return}
 if(d.k===0){d.sign=(pos.x-d.midX)*sin(d.angle)+(pos.z-d.midZ)*cos(d.angle)>=0?1:-1}
 reachSide=d.sign;d.target=d.target?0:1;reach=0;audio.door(d.target)
}
function tickDoor(d,dt){
 if(d.k===d.target)return
 let prev=d.k;d.k=clamp(d.k+dt*(d.target?1:-1)/.88);hinge(d)
 if(pushBox(pos.x,pos.z,d.collider,radius-.002)){d.k=prev;hinge(d);d.target=1-d.target}
}
// Raio contra caixas orientadas dilatadas para proteger o plano próximo da câmera.
function hit(a,v,b,pad=.139){
 let dx=a.x-b.x,dz=a.z-b.z,c=cos(b.rot),s=sin(b.rot)
 let lo=0,hi=1
 let A=[dx*c-dz*s,a.y,dx*s+dz*c],D=[v.x*c-v.z*s,v.y,v.x*s+v.z*c],min=[-b.w-pad,b.bottom-pad,-b.d-pad],max=[b.w+pad,b.top+pad,b.d+pad]
 for(let i=0;i<3;i++){
 if(Math.abs(D[i])<1e-8){if(A[i]<min[i]||A[i]>max[i])return 1}
 else{let l=(min[i]-A[i])/D[i],h=(max[i]-A[i])/D[i]
 lo=Math.max(lo,Math.min(l,h));hi=Math.min(hi,Math.max(l,h));if(lo>=hi)return 1}
 }
 return lo
}
let pivot=V(),boom=V(),first=true,limit=6
function cameraRig(dt){
 let inHome=1-ease(4,8,pos.z),outside=ease(10,16.85,pos.z),onSteps=ease(6.4,7.8,pos.z)*(1-ease(10.25,12,pos.z))
 const high=1.331+.18*outside+.107*inHome+.04*onSteps
 const smooth=1-Math.exp(-dt*12)
 pivot.x=lerp(pivot.x,pos.x,first?1:smooth)
 pivot.z=lerp(pivot.z,pos.z,first?1:smooth)
 pivot.y=lerp(pivot.y,pos.y+high,first?1:1-Math.exp(-dt*14))
 const dist=clamp(3.68-1.17*inHome+1.6*outside+zoom,1.68,6.22)
 const sh=.345+.182*inHome-.209*outside
 const slope=pitch+.055*inHome-.147*onSteps
 boom.set(sin(yaw)*cos(slope)*dist+cos(yaw)*sh,sin(slope)*dist,cos(yaw)*cos(slope)*dist-sin(yaw)*sh)
 let t=1
 for(let b of blocks)if(b.cam)t=Math.min(t,hit(pivot,boom,b))
 limit=t*boom.length()
 let ideal=Math.min(boom.length(),limit)
 if(pos.z<3&&pos.z>0&&Math.abs(pos.x)<.95)ideal=Math.min(ideal,1.89+.75*ease(.17,1.02,Math.abs(pos.z-1.46))+.54*ease(.24,.89,Math.abs(pos.x)))
 back=Math.min(ideal,lerp(back,ideal,first?1:1-Math.exp(-dt*5.7)))
 camera.position.copy(pivot).addScaledVector(boom,back/boom.length())
 let cp=camera.position
 if(cp.y<.34)cp.y=.34
 camera.rotation.order='YXZ';camera.rotation.set(-slope+.061*outside+.01,yaw,0)
 camera.fov=53+inHome*9+4*(1-ease(.55,1.9,back))+(camera.aspect<1?14:0)
 camera.updateProjectionMatrix()
 lia.visible=back>.642;first=false
}
let speed=0,cap=0,doorDist=20,stepCount=0
function step(dt){
 clock.value+=dt;time+=dt;reach+=dt;notice-=dt
 if(key.ArrowLeft)wantYaw+=1.69*dt
 if(key.ArrowRight)wantYaw-=1.69*dt
 if(key.ArrowUp)wantPitch-=.77*dt
 if(key.ArrowDown)wantPitch+=.77*dt
 wantPitch=clamp(wantPitch,-.45,.72)
 yaw=lerp(yaw,wantYaw,1-Math.exp(-dt*10.5))
 pitch=lerp(pitch,wantPitch,1-Math.exp(-dt*10.5))
 for(let d of doors)tickDoor(d,dt)
 let ax=(key.KeyD?1:0)-(key.KeyA?1:0)+stickX,az=(key.KeyS?1:0)-(key.KeyW?1:0)+stickY
 let n=Math.max(1,Math.hypot(ax,az))
 doorDist=Math.min(...doors.map(d=>Math.hypot(d.midX-pos.x,d.midZ-pos.z)))
 let stairs=pos.z>6.68&&pos.z<10.55&&Math.abs(pos.x)<1.3
 let max=stairs?.964:pos.z>10.55?1.768:1.493
 if((key.ShiftLeft||key.ShiftRight)&&!stairs)max*=1.29
 cap=max*lerp(.44,1,ease(.51,2.05,doorDist))
 if(reach<.3)cap*=.32
 let f=1-Math.exp(-(ax||az?10.7:15.3)*dt)
 vel.x=lerp(vel.x,cap*(cos(yaw)*ax+sin(yaw)*az)/n,f)
 vel.z=lerp(vel.z,cap*(cos(yaw)*az-sin(yaw)*ax)/n,f)
 let [x,z]=bound(pos.x+vel.x*dt,pos.z+vel.z*dt)
 let d=Math.hypot(x-pos.x,z-pos.z)
 speed=d/dt
 if(d>.0001){moved=true;go+=d;lia.rotation.y+=turn(lia.rotation.y,Math.atan2(-vel.x,-vel.z))*(1-Math.exp(-dt*12))}
 pos.set(x,floor(x,z),z)
 if(!manual&&!key.ArrowDown&&!key.ArrowUp)wantPitch=.028+.129*(1-ease(10.5,16.85,z))
 let looking=clamp(turn(lia.rotation.y,yaw)*.53,-.585,.585)
 let wave=Math.sin(pi*clamp(reach/.713))
 audio.zone(pos.z)
 if(animate(dt,speed,d,floor,wave*reachSide,looking)){stepCount++;audio.foot(z<10.45,clock.value)}
 fan.rotation.y=clock.value*1.95
 moveWorld(pos)
 cameraRig(dt)
 near=getNear()
}
function press(e){
 key[e.code]=true
 if(e.repeat)return
 audio.start()
 if(e.code==='KeyE'||e.code==='Space')act()
 if(e.code==='KeyR')reset()
 if(e.code==='KeyH')viewHelp=!viewHelp
 if(e.code==='KeyM')audio.mute()
 if(e.code==='ArrowUp'||e.code==='ArrowDown')manual=true
}
addEventListener('keydown',press)
addEventListener('keyup',e=>key[e.code]=false)
addEventListener('blur',()=>{for(let k in key)key[k]=false})
addEventListener('wheel',e=>zoom=clamp(zoom+e.deltaY*.0014,-1.18,1.3))
addEventListener('pointerdown',e=>{
 audio.start()
 if(touch&&near&&e.clientY>innerHeight*.72&&e.clientX>innerWidth*.28)act()
 else if(touch&&e.clientX<innerWidth*.42){finger=e.pointerId;walk=[e.clientX,e.clientY]}

 else {pointer=e.pointerId;oldX=e.clientX;oldY=e.clientY}
})
addEventListener('pointermove',e=>{
 if(e.pointerId===finger){stickX=clamp((e.clientX-walk[0])/61,-1,1);stickY=clamp((e.clientY-walk[1])/61,-1,1)}
 if(e.pointerId===pointer||document.pointerLockElement){
 let dx=touch?e.clientX-oldX:e.movementX,dy=touch?e.clientY-oldY:e.movementY;oldX=e.clientX;oldY=e.clientY;wantYaw-=dx*.004;wantPitch+=dy*.0032;if(dy)manual=true}
})
for(let ev of ['pointerup','pointercancel'])addEventListener(ev,e=>{if(e.pointerId===pointer)pointer=null;if(e.pointerId===finger){finger=null;stickX=stickY=0}})
addEventListener('dblclick',()=>{if(!touch)document.querySelector('#mar').requestPointerLock()})
function hud(){
 const c=ctx,ww=canvas.width,hh=canvas.height,k=touch?Math.min(ww/554,hh/534):Math.min(ww/920,hh/765),w=ww/k,h=hh/k
 c.setTransform(k,0,0,k,0,0);c.clearRect(0,0,w,h)
 c.fillStyle='#fffae8';c.textAlign='left'
 function prompt(txt,x,y){
 c.font='500 16px system-ui';let len=c.measureText(txt).width+42
 c.fillStyle='rgba(17,33,32,.83)';c.beginPath();c.roundRect(x-len/2,y-21,len,42,20);c.fill();c.textAlign='center';c.fillStyle='#fff8e6';c.fillText(txt,x,y+6)
 }
 if(near&&notice<=0&&reach>.99&&(!near.target||speed<.08)){
 let a=near.radio?(radio?'Desligar rádio':'Ligar rádio'):((near.target?'Fechar ':'Abrir ')+near.label)
 prompt((touch?'Toque aqui para ': 'E    ')+(touch?a.toLowerCase():a),w/2,h-69)
 }else if(notice>0)prompt(note,w/2,h-69)
 if((!film&&!moved)||viewHelp){
 c.textAlign='left';c.shadowColor='#0009';c.shadowBlur=14
 c.font='italic 48px Georgia';c.fillText('Casa Guará',48,h-98)
 c.font='600 13px system-ui';c.fillText('P O N T A   D O   M U R U C I     •     B R A S I L',50,h-67)
 c.shadowBlur=0
 prompt(touch?'Arraste à esquerda para andar e à direita para olhar':'W A S D   Andar      •      Arraste para olhar      •      E   Interagir      •      H   Ajuda      •      M   Som',w/2,50)
 }
}
function render(){draw();hud()}
function advance(dt){let count=Math.ceil(dt*120);for(let i=0;i<count;i++)step(dt/count)}
function info(){
 return {x:pos.x,y:pos.y,z:pos.z,yaw,pitch,speed,cap,near:near?.label,dist:doorDist,doors:doors.map(d=>d.k),camera:camera.position.toArray(),back,limit,inside:blocks.filter(b=>b.cam&&camera.position.y>b.bottom-.04&&camera.position.y<b.top+.04&&pushBox(camera.position.x,camera.position.z,b,.054)).length,collision:blocks.filter(b=>b.solid&&b.bottom<pos.y+1.76&&b.top>pos.y+.01&&pushBox(pos.x,pos.z,b,radius-.001)).length,stepCount}
}
let prev=0
function loop(ms){advance(prev?clamp((ms-prev)*.001,.001,.068):1/60);prev=ms;render();requestAnimationFrame(loop)}
loader.onLoad=()=>{
 reset();step(.001);environment(surfaces);render();document.querySelector('#carga').style.display='none'
 if(!film)requestAnimationFrame(loop)
 else{
 window.ver=(...args)=>{camera.position.set(...args.slice(0,3));camera.lookAt(...args.slice(3));draw()}
 window.turnTo=(a,p)=>{wantYaw=a;wantPitch=p;manual=true}
 window.play=(dt=1/30,drawIt=true)=>{advance(dt);if(drawIt)render();return info()}
 window.stats=info;window.sounds=audio
 const frame=document.createElement('canvas');frame.width=innerWidth;frame.height=innerHeight
 const gfx=frame.getContext('2d',{alpha:false})
 window.snap=()=>{
 gfx.drawImage(document.querySelector('#mar'),0,0);gfx.drawImage(canvas,0,0)
 return frame.toDataURL('image/jpeg',.973).split(',')[1]
 }
 }
 window.pronto=true
}

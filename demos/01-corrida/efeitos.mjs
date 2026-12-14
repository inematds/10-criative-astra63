import * as T from './assets/three.module.min.js';
import {V,L,TAU,clamp,mix,at,basis,delta,randomizer} from './pista.mjs';
import {objetos,barreiras,posBarreira} from './corrida.mjs';
import {Batch,flat,paint,solid,luminous} from './geometria.mjs';
export function icone(c,type,x,y,size,color){
 c.save();c.translate(x,y);c.scale(size/100,size/100);c.fillStyle=color;c.strokeStyle=color;c.lineWidth=8;c.lineJoin='round';
 c.beginPath();
 if(type=='pulso'){
  c.moveTo(4,-47);for(let p of [[35,-47],[10,-9],[38,-9],[-15,49],[-5,10],[-36,10]])c.lineTo(...p);c.closePath();c.fill()
 }else if(type=='escudo'){
  c.moveTo(0,-43);c.lineTo(37,-28);c.quadraticCurveTo(40,25,0,44);c.quadraticCurveTo(-40,25,-37,-28);c.closePath();c.stroke();
  c.beginPath();c.moveTo(0,-30);c.lineTo(25,-19);c.quadraticCurveTo(26,15,0,30);c.fill();
 }else{
  c.lineWidth=6;
  for(let i=-1;i<=1;i++){c.beginPath();c.moveTo(-27,18+i*25);c.lineTo(0,-3+i*25);c.lineTo(27,18+i*25);c.stroke()}
 }
 c.restore()
}
const hex=()=>Array.from({length:6},(_,i)=>[Math.cos((i+.5)*TAU/6),Math.sin((i+.5)*TAU/6)]);
const halo=paint(128,128,c=>{
 let g=c.createRadialGradient(64,64,0,64,64,64);
 for(let [p,v] of [[0,1],[.17,.72],[.41,.31],[.7,.095],[1,0]])g.addColorStop(p,'rgba(255,255,255,'+v+')');
 c.fillStyle=g;c.fillRect(0,0,128,128)
});
function luz(color,size,opacity=1){
 const o=new T.Sprite(new T.SpriteMaterial({map:halo,color,transparent:true,opacity,blending:T.AdditiveBlending,depthWrite:false}));o.scale.set(size,size,1);
 return o;
}
export function efeitos(scene,player){
 const modelos={};
 for(const type of ['pulso','escudo']){
  const cor=type=='pulso'?'#ffbd0e':'#11edff';
  const tex=paint(256,256,c=>{
   c.fillStyle='#0b2536';c.strokeStyle=cor;
   c.beginPath();hex().forEach(([x,y])=>c.lineTo(128+x*113,128+y*113));c.closePath();c.fill();
   c.lineWidth=17;c.stroke();
   c.lineWidth=3;c.strokeStyle='white';c.stroke();
   icone(c,type,128,128,151,'#ffffff')
  });
  let obj=new T.Group();
  let token=new T.Sprite(new T.SpriteMaterial({map:tex,transparent:true,depthWrite:false}));
  token.renderOrder=4;obj.add(token);token.scale.set(2.36,2.36,1);
  let glow=luz(cor,5.5,.9);obj.add(glow);
  const aro=new T.Mesh(new T.RingGeometry(.84,.92,32),new T.MeshBasicMaterial({color:cor,side:T.DoubleSide,transparent:true,opacity:.81}));
  aro.rotation.x=-Math.PI/2;
  let root=new T.Group();root.add(obj,aro);
  modelos[type]=root
 }
 const itens=objetos.map(({s,x,type})=>{
  let obj=modelos[type].clone();obj.applyMatrix4(basis(s,x,.08));scene.add(obj);
  return obj
 });
 const placa=new Batch();
 placa.box(0x151d28,0,.66,0,4.35,1.23,1.04);
 placa.box(0x171d26,0,1.25,0,4.28,.17,1.08);placa.box(0xf2341f,0,.13,0,4.54,.24,1.37);
 for(let j=0;j<7;j++){
  let x=j*.59-1.84;
  placa.quad(0xffd025,[x-.33,1.345,.52],[x-.012,1.345,.52],[x+.42,1.345,-.52],[x+.086,1.345,-.52],luminous);
  placa.quad(0xffcd20,[x-.33,.27,.529],[x-.012,.27,.529],[x+.42,1.158,.529],[x+.086,1.158,.529],luminous);
 }
 for(let k of [-1,1]){
  placa.box(0x2e3542,k*1.8,.724,0,.45,1.5,1.51);
  placa.box(0xff4022,k*1.8,.75,.76,.382,.9,.114,luminous);
  placa.oval(0xffca58,k*1.8,1.49,0,.18,.22,.18,luminous);
 }
 const prop=placa.flush(new T.Group());
 const obst=barreiras.map(o=>{
  const root=new T.Group();root.applyMatrix4(basis(o.s,0,.053));root.add(prop.clone());
  for(let k of [-1,1]){
   const a=luz(0xff4412,2.7);a.position.set(k*1.8,1.54,.1);root.children[0].add(a);
   placa.box(0x494954,0,.006,k*.41,18,.014,.21);placa.box(0xffbb16,0,.015,k*.54,17,.01,.056);
  }
  placa.shadow=false;placa.flush(root);scene.add(root);return root.children[0]
 });
 // Brilho do escape, trilhas e faíscas de derrapagem
 const cauda=new T.Group();
 for(let j=0;j<13;j++){
  const a=luz(j<3?0x46ecff:0x019dff,.66+.025*j,.95*Math.pow(1-j/13,1.4));
  a.position.z=.14*j;cauda.add(a)
 }
 for(let j=0;j<2;j++){
  let length=j===0?1.58:.96;
  let mesh=new T.Mesh(new T.ConeGeometry(j===0?.128:.092,length,14,1,true),new T.MeshBasicMaterial({color:j===0?0x20cfff:0xedffff,transparent:true,opacity:.68,blending:T.AdditiveBlending,depthWrite:false,side:T.DoubleSide}));
  mesh.rotation.x=Math.PI*.5;mesh.position.z=length*.5;cauda.add(mesh)
 }
 cauda.position.set(0,.65,2.31);player.userData.body.add(cauda);
 const farol=luz(0xff2515,.68,.9);farol.position.set(0,.363,2.415);player.userData.body.add(farol);
 const shield=new T.Mesh(new T.SphereGeometry(1,48,24),new T.ShaderMaterial({
  transparent:true,blending:T.AdditiveBlending,depthWrite:false,
  vertexShader:`varying vec3 n;varying vec3 p;
  void main(){n=normalize(normalMatrix*normal);vec4 v=modelViewMatrix*vec4(position,1.);p=-v.xyz;gl_Position=projectionMatrix*v;}`,
  fragmentShader:`varying vec3 n;varying vec3 p;void main(){
  float a=1.-abs(dot(normalize(n),normalize(p)));
  gl_FragColor=vec4(.08,.88,1.,.054+pow(a,2.3)*.96);}`
 }));
 shield.scale.set(1.89,1.22,3.19);shield.position.y=.65;player.userData.body.add(shield);
 const tracks=[],random=randomizer(671);
 for(let i=0;i<138;i++){
  let a=new T.Mesh(new T.PlaneGeometry(1,1),new T.MeshBasicMaterial({color:0x0d1115,transparent:true,depthWrite:false}));
  scene.add(a);a.visible=false;tracks.push(a)
 }
 const dots=Array.from({length:104},(_,i)=>{
  const a=luz(i%3==1?0xffb531:0x42cbff,.25);scene.add(a);a.visible=false;return a
 });
 const smoke=Array.from({length:54},()=>{
  let puff=new T.Sprite(new T.SpriteMaterial({color:0xe7eeff,map:halo,transparent:true,opacity:.42,depthWrite:false}));
  puff.visible=false;scene.add(puff);return puff
 });
 let count=0,part=0,cloud=0,last=[],lastTime=-1;
 return (g,time,up)=>{
  let {p}=g;
  if(g.tempo<lastTime){for(let a of [...tracks,...dots,...smoke])a.visible=false;last=[]}
  let moved=g.tempo!==lastTime;
  lastTime=g.tempo;
  for(let i=0;i<objetos.length;i++){
   let el=itens[i],d=delta(objetos[i].s,p.s);
   el.visible=g.tempo>=g.caught[i]&&d<155&&d<=(L-4)&&(d>-.75||up>.35&&d>-33);
   if(!el.visible)continue;
   let [a,r]=el.children;el.scale.setScalar(clamp((g.tempo-g.caught[i])*5.4,.01,1));a.position.y=1.5+.13*Math.sin(time*3.9+i);
   a.scale.setScalar((1+.077*Math.sin(time*5+i))*(1+up*.52));
   r.scale.setScalar(1+.22*Math.sin(time*4+i))
  }
  for(let i=0;i<obst.length;i++){
   let o=barreiras[i],e=obst[i];e.position.x=posBarreira(o,g.tempo);
   let d=delta(o.s,p.s);
   e.visible=d>-6||up>.3;
   for(let j of e.children)if(j.isSprite)j.material.opacity=.67+.33*Math.sin(time*21);
  }
  shield.visible=p.shield>0;
  cauda.visible=p.flame>.05;cauda.scale.setScalar(p.flame*(.95+.08*Math.sin(time*51)));
  farol.material.opacity=.74+.18*Math.cos(time*16);
  const trace=Math.abs(p.slip)>.054||p.flame>.25;
  if(trace&&moved){
   let M=player.userData.body;player.updateMatrixWorld();
   for(let j=0;j<2;j++){
    let side=j*2-1,point=new V(.97*side,.072,1.72).applyMatrix4(M.matrixWorld);
    if(last[j]&&last[j].distanceTo(point)<5){
     let a=tracks[count++%tracks.length],v=point.clone().sub(last[j]),len=v.length();
     let normal=new V(0,1,0).applyQuaternion(player.quaternion),r=v.clone().cross(normal).normalize();
     a.position.copy(point).lerp(last[j],.5);
     a.quaternion.setFromRotationMatrix(new T.Matrix4().makeBasis(r,v.normalize(),normal));
     a.scale.set(p.flame>.25?.081:.324,len+.054,1);a.material.color.setHex(p.flame>.25?0x14cffe:0x06070a);
     a.userData={time:g.tempo,hot:p.flame>.25};a.visible=true
    }
    if(Math.abs(p.slip)>.06){
     let puff=smoke[cloud++%smoke.length];puff.visible=true;
     puff.userData={at:point.clone(),t:g.tempo,k:side,rate:random()*.4+.5};
    }
    last[j]=point;
    for(let k=0;k<3;k++){
     let a=dots[part++%dots.length];a.visible=true;
     let hot=p.flame>.25;
     a.material.color.set(hot?0x42dfff:0xffab25);
     a.userData={start:point.clone(),vec:new V((random()-.5)*8,random()*5+.92,random()*14+1).applyQuaternion(player.quaternion),time:g.tempo,ttl:.17+random()*.32,hot};
    }
   }
  }else if(!trace)last=[];
  for(let a of tracks)if(a.visible){
   const life=1-(g.tempo-a.userData.time)/(a.userData.hot?.28:1.22);
   a.visible=life>0;a.material.opacity=(a.userData.hot?.78:.39)*life
  }
  for(let puff of smoke)if(puff.visible){
   let {at,t,k,rate}=puff.userData,age=g.tempo-t;
   puff.visible=age<rate;
   puff.position.copy(at);puff.position.y+=.17+age*1.95;
   puff.position.x+=age*k*1.8;
   puff.material.opacity=.32*Math.max(0,1-age/rate);
   puff.scale.setScalar(.78+age*6.12)
  }
  for(let a of dots)if(a.visible){
   let {time:t,start,vec,ttl,hot}=a.userData,age=g.tempo-t,f=age/ttl;
   a.position.copy(start).addScaledVector(vec,age);a.position.y-=5*age*age;
   a.visible=f<1;a.material.opacity=1-f;a.scale.setScalar((hot?.34:.235)*(1+up*.95))
  }
 }
}

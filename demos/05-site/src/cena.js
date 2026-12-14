import * as T from '../vendor/three.module.js'
import {RoundedBoxGeometry} from '../vendor/RoundedBoxGeometry.js'
import {mergeGeometries} from '../vendor/BufferGeometryUtils.js'
const canvas=document.querySelector('#scene')
async function iniciar(){
const context=canvas.getContext('webgl2',{alpha:true,antialias:true,powerPreference:'high-performance'})
if(!context)return
const renderer=new T.WebGLRenderer({canvas,context,alpha:true,antialias:true})
canvas.addEventListener('webglcontextlost',()=>canvas.classList.remove('ready'))
canvas.addEventListener('webglcontextrestored',()=>canvas.classList.add('ready'))
renderer.shadowMap.enabled=true
renderer.shadowMap.type=T.PCFShadowMap
const scene=new T.Scene(), camera=new T.OrthographicCamera(-5,5,4,-4,.1,100)
const PI=Math.PI, O=0xff5e06, E=0xde4008, W=0xfff9f4, K=0x231f20, G=0x716c6a, S=0xbdbabc, I=0xffb10a
const group=(p=scene,x=0,y=0,z=0)=>{let g=new T.Group();g.position.set(x,y,z);p.add(g);return g}
const staticPart=group(), materials=new Map()
function mat(c,m=0,r=.62){
 if(c.isMaterial)return c
 const key=c+'-'+m+'-'+r
 if(!materials.has(key))materials.set(key,new T.MeshStandardMaterial({color:c,metalness:m,roughness:r}))
 return materials.get(key)
}
function mesh(p,geo,c,x,y,z){
 let obj=new T.Mesh(geo,mat(c));obj.position.set(x,y,z);p.add(obj);obj.castShadow=obj.receiveShadow=true;return obj
}
function box(p,c,x,y,z,w,h,d,r=0){
 return mesh(p,r?new RoundedBoxGeometry(w,h,d,1,r):new T.BoxGeometry(w,h,d),c,x,y,z)
}
function cyl(p,c,x,y,z,r,h,axis='y',rt=r,n=24){
 let o=mesh(p,new T.CylinderGeometry(rt,r,h,n),c,x,y,z)
 if(axis==='x')o.rotation.z=-PI/2
 if(axis==='z')o.rotation.x=PI/2
 return o
}
function pipe(p,c,a,b,r){
 const A=new T.Vector3(...a),B=new T.Vector3(...b),C=A.clone().lerp(B,.5)
 const o=cyl(p,c,...C,r,A.distanceTo(B),'y',r,12)
 o.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),B.sub(A).normalize());return o
}
function texture(w,h,fn){
 const c=document.createElement('canvas');c.width=w;c.height=h;fn(c.getContext('2d'),w,h)
 const map=new T.CanvasTexture(c);map.colorSpace=T.SRGBColorSpace;map.anisotropy=4;return map
}
function plane(p,m,x,y,z,w,h,rx=0,ry=0){
 const o=mesh(p,new T.PlaneGeometry(w,h),m,x,y,z)
 o.rotation.set(rx,ry,0);o.castShadow=o.receiveShadow=false;return o
}
const vignette=texture(128,128,(g)=>{let f=g.createRadialGradient(64,64,0,64,64,64);[1,.81,.43,.14,0].forEach((v,i)=>f.addColorStop(i/4,'rgba(38,15,4,'+v+')'));g.fillStyle=f;g.fillRect(0,0,128,128)})
function shade(p,x,y,z,w,d,opacity=.66,rx=-PI/2,ry=0){
 return plane(p,new T.MeshBasicMaterial({map:vignette,transparent:true,opacity,depthWrite:false}),x,y,z,w,d,rx,ry)
}
const logoImg=new Image();logoImg.src='marca.svg';await logoImg.decode()
const logoMap=texture(1024,200,g=>g.drawImage(logoImg,0,0,1024,200))
const logo=new T.MeshBasicMaterial({map:logoMap,transparent:true,alphaTest:.1,side:T.DoubleSide})
const metal=mat(0xb2a9a5,.59,.28), steel=mat(0xe4e0de,.74,.32),black=mat(K,.35,.34)
const warm=new T.MeshBasicMaterial({color:0xfff9cf})
const env=texture(1024,512,(g,w,h)=>{
 const f=g.createLinearGradient(0,0,0,h)
 ;['#ffffff','#fff9f7','#b7bfd2','#5d5049','#e7c6b3'].forEach((c,i)=>f.addColorStop(i*.25,c));g.fillStyle=f;g.fillRect(0,0,w,h)
 for(let x of [30,250,490,645,900]){g.fillStyle='#fff';g.fillRect(x,100,85,143);g.fillStyle='#372923';g.fillRect(x+90,159,34,133)}
})
env.mapping=T.EquirectangularReflectionMapping
scene.environment=env;scene.environmentIntensity=.76
scene.add(new T.HemisphereLight(0xfff8fb,0xffc9ac,.63))
const sun=new T.DirectionalLight(0xffeee1,1.69);sun.position.set(-2,12,10);sun.target.position.set(3,0,2);scene.add(sun,sun.target)
sun.castShadow=true;sun.shadow.mapSize.set(1024,1024)
Object.assign(sun.shadow.camera,{left:-7,right:7,top:7,bottom:-7,near:.5,far:28});sun.shadow.normalBias=.012;sun.shadow.bias=-.00022;sun.shadow.radius=3.5
const fill=new T.DirectionalLight(0xc8dcff,.74);fill.position.set(6,5,-4);scene.add(fill)
const b=staticPart
// Chão recortado, em coordenadas do plano XZ.
function coords(s,t){let z=(t-579-(s-752)*.124)/34.7;return [(s-752+42*z)/100,-z]}
const floorShape=new T.Shape()
floorShape.moveTo(...coords(575,767))
floorShape.lineTo(-.36,-.63)
floorShape.lineTo(-.36,4.61)
floorShape.lineTo(1,4.65)
floorShape.lineTo(...coords(1568,511))
floorShape.quadraticCurveTo(...coords(1687,526),...coords(1635,580))
floorShape.lineTo(...coords(1430,795))
floorShape.quadraticCurveTo(...coords(1400,819),...coords(1342,819))
floorShape.lineTo(...coords(651,819))
floorShape.quadraticCurveTo(...coords(522,819),...coords(575,767))
let seed=472
function rand(){seed=(seed*16807)%2147483647;return seed/2147483647}
const cement=texture(512,512,(g,w,h)=>{for(let i=0;i<512*512;i++){let v=194+rand()*40;g.fillStyle='rgb('+v+','+(v-9)+','+(v-14)+')';g.fillRect(i%512,i>>9,1,1)}})
cement.wrapS=cement.wrapT=T.RepeatWrapping;cement.repeat.set(.29,.29)
const slab=mesh(b,new T.ExtrudeGeometry(floorShape,{depth:.13,bevelSize:.035,bevelThickness:.033,bevelSegments:4}),new T.MeshStandardMaterial({map:cement}),0,-.17,0);slab.rotation.x=-PI/2
shade(b,3.18,.003,.06,7.6,2.4,.72);shade(b,6.62,.004,-2,1.65,4.6,.51)
for(let x of [3.57,5.16])for(let z of [1.25,2.4,3.55,4.7,5.85])if(x*12.4+z*29<221)box(b,0xfffaf4,x,.005,z,.125,.009,.69)
for(let x of [1.16,3.71,6.32])box(b,0xb4a6a0,x,0,2.63,.009,.005,x<2?8:5.26)
for(let s of [3,5])box(b,0xc1b3ae,3.9,.001,s,6.4,.005,.009)
// Galpão, frisos e beirais
const wall=mat(0xf2e8e4),side=mat(0xe3d9d8)
box(b,side,6.49,1.38,-2.17,.17,2.76,4.34)
box(b,wall,.09,1.31,-2.15,.18,2.62,4.3)
box(b,0x231612,3.26,1.31,-4.22,6.43,2.62,.16)
box(b,0x77645b,3.17,.001,-2.09,6.24,.01,4.15)
box(b,wall,.88,1.56,-.095,1.67,3.12,.19)
box(b,wall,6.04,1.56,-.095,.88,3.12,.19)
box(b,wall,3.65,2.77,-.095,3.93,.7,.19)
const roofY=x=>x<.77?3.09:x<2.7?3.09+.277*(x-.77):3.625-.135*(x-2.7)
const peak=new T.Shape();peak.moveTo(.65,3.07);peak.lineTo(2.7,3.618);peak.lineTo(6.57,3.07);peak.closePath()
mesh(b,new T.ExtrudeGeometry(peak,{depth:.1,bevelEnabled:false}),wall,0,0,-.1)
for(let j=1;j<65;j++){let x=j*.101,y=x>1.7&&x<5.6?2.42:.19;box(b,0xd6cac6,x,(roofY(x)+y)/2,0,.013,roofY(x)-y,.011)}
const wedge=new T.Shape();wedge.moveTo(0,2.68);wedge.lineTo(0,3.09);wedge.lineTo(4.34,2.73);wedge.closePath();mesh(b,new T.ExtrudeGeometry(wedge,{depth:.17,bevelEnabled:false}),side,6.405,0,0).rotation.y=PI/2
for(let j=1;j<43;j++)box(b,0xc5bcbb,6.58,1.65-j*.004,-j*.1,.018,2.9-j*.008,.014)
for(let x of [0,6.51]){
 box(b,O,x,1.57,-.025,.145,3.14,.175,.012)
 box(b,0xcabcb6,x?6.03:.88,.106,.008,x?.84:1.62,.21,.03)
}
box(b,0xbcb1af,6.6,.1,-2.2,.05,.2,4.22)
for(let x of [1.707,5.605])box(b,O,x,1.22,.02,.087,2.44,.087)
box(b,K,3.66,2.13,-.08,3.84,.63,.07)
for(let i=0;i<7;i++)box(b,i===0?E:O,3.66,2.387-i*.089,-.016,3.82,.091,.08,.017)
plane(b,logo,3.34,2.895,.024,2.67,.508)
shade(b,3.34,2.86,.023,3.14,.75,.085,0)
for(let [a,c] of [[-.11,.78],[.78,2.7],[2.7,6.65]]){
 let slope=Math.atan2(roofY(c)-roofY(a),c-a),p=group(b,(a+c)/2,(roofY(a)+roofY(c))/2,-2.14)
 p.rotation.z=slope;p.rotation.x=-.084;p.position.y-=.18;let l=(c-a)/Math.cos(slope)+.019
 box(p,0xc9c6ca,0,0,0,l,.12,4.58)
 for(let j=.08;j<l;j+=.19)box(p,0xe3dfe2,j-l/2,.071,0,.04,.057,4.5,.012)
 box(p,O,0,.022,2.29,l,.175,.155,.015)
 box(p,S,0,.065,-2.26,l,.112,.077)
}
for(let x of [-.077,6.64])box(b,O,x,2.963,-2.13,.18,.17,4.57,.01).rotation.x=-.084
function ac(x,y,z,w,d,h){
 const a=group(b,x,y,z)
 shade(a,0,.014,0,w*1.9,d*1.85)
 box(a,metal,0,h/2,0,w-.07,h,d-.07)
 box(a,0xd2cacc,0,h/2+.057,0,w,h,d,.024)
 box(a,K,.08,h/2+.06,d/2,w*.62,h*.79,.011)
 for(let i=-4;i<=4;i++)box(a,steel,.08,h/2+.065+i*h*.081,d/2+.02,w*.61,.013,.021)
 for(let s of [-1,1])for(let t of [-1,1])cyl(a,black,s*w*.436,h/2+.057+t*h*.34,d/2,.015,.02,'z')
 cyl(a,K,0,h+.063,0,w*.36,.016)
 for(let j=1;j<6;j++){let tor=mesh(a,new T.TorusGeometry(w*.07*j,.008,5,32),steel,0,h+.08,0);tor.rotation.x=PI/2}
 for(let i=0;i<3;i++)box(a,steel,0,h+.085,0,.015,.009,w*.72).rotation.y=i*PI/3
}
ac(1.52,3.28,-1.27,.85,1,.51);ac(2.21,3.28,-2.48,.72,.67,.49)
for(let x of [4.67,5.48]){
 const a=group(b,x,roofY(x)-.177,-3.1)
 shade(a,0,.05,0,1.2,1.2)
 cyl(a,steel,0,.14,0,.26,.235);cyl(a,metal,0,.04,0,.318,.035);cyl(a,G,0,.23,0,.29,.032)
 const ball=mesh(a,new T.SphereGeometry(.294,36,16),metal,0,.35,0);ball.scale.y=.74
 for(let i=0;i<20;i++){
 let fin=group(a);fin.rotation.y=i*PI/10
 const arc=mesh(fin,new T.TorusGeometry(.299,.022,6,14,1.99),steel,0,.35,0);arc.scale.y=.74;arc.rotation.z=-.41
 }}
// Faixa de janelas
box(b,W,6.608,1.77,-2.18,.072,.756,3.51)
box(b,black,6.65,1.77,-2.18,.029,.689,3.46)
for(let i=0;i<6;i++){
 let z=-3.615+i*.57
 box(b,mat(i%2?0x645654:0x443838,.48,.21),6.669,1.77,z,.018,.614,.521)
 box(b,0xa4774f,6.682,1.635,z,.012,.312,.413)
 box(b,0xc5a081,6.694,1.68,z,.012,.22,.05)
}
for(let x of [.4,.48,.56]){
 pipe(b,metal,[x,0,.083],[x,2.91,.083],.025)
 pipe(b,metal,[x,2.91,.083],[x+.06,2.98,.083],.026)
 pipe(b,metal,[x+.06,2.98,.083],[x+.18,2.98,.083],.026)
 for(let y of [.21,1.81,2.78])box(b,G,x,y,.09,.085,.03,.07)
}
box(b,metal,.51,1.22,.15,.462,.626,.2,.022);box(b,0xc0b6ae,.51,1.22,.263,.417,.58,.031,.01)
const sign=texture(128,128,g=>{g.fillStyle='#ffcb02';g.beginPath();g.moveTo(64,0);g.lineTo(0,118);g.lineTo(128,118);g.fill();g.fillStyle='#110d08';g.beginPath();for(let [x,y] of [[65,32],[43,77],[65,73],[58,104],[85,59],[64,64],[81,32]])g.lineTo(x,y);g.fill()})
plane(b,new T.MeshBasicMaterial({map:sign,transparent:true}),.52,1.24,.281,.23,.25)
const glow=texture(128,128,g=>{let f=g.createRadialGradient(64,64,0,64,64,64);f.addColorStop(0,'#fffcd7');f.addColorStop(.32,'#ff99335c');f.addColorStop(1,'#ff990000');g.fillStyle=f;g.fillRect(0,0,128,128)})
const halo=new T.MeshBasicMaterial({map:glow,transparent:true,blending:T.AdditiveBlending,depthWrite:false})
for(let i=0;i<2;i++){
 let a=group(b,i?6.66:1.16,2.43,i?-3.55:.062);a.rotation.y=i?PI/2:0
 box(a,black,0,0,.055,.387,.105,.146,.015)
 box(a,warm,0,-.046,.092,.351,.056,.09,.009)
 plane(a,halo,0,-.14,.089,.84,.74)
}
box(b,metal,6.19,2.55,.12,.1,.24,.16)
const cameraBox=group(b,6.16,2.716,.21);cameraBox.rotation.y=-.64;cameraBox.rotation.x=.31
box(cameraBox,W,0,0,0,.171,.151,.35,.015);cyl(cameraBox,K,0,0,.18,.065,.045,'z')
// Encomendas com fita, etiqueta e código de barras
const labelMap=texture(256,208,g=>{
 g.fillStyle='white';g.fillRect(0,0,256,208);g.fillStyle='#271f1b'
 g.font='bold 29px Arial';g.fillText('VAI JÁ',12,36)
 for(let j=0;j<4;j++)g.fillRect(11,54+j*14,70+rand()*132,6)
 for(let x=13;x<240;x+=rand()*5+3)g.fillRect(x,122,rand()*4+1,72)
})
const tag=new T.MeshStandardMaterial({map:labelMap})
const kraft=texture(256,256,g=>{for(let i=0;i<65536;i++){let v=rand()*20;g.fillStyle='rgb('+(203+v)+','+(138+v)+','+(84+v)+')';g.fillRect(i%256,i>>8,1,1)}})
const paper=new T.MeshStandardMaterial({map:kraft})
function parcel(p,x,y,z,w,h,d,small=false){
 const a=group(p,x,y,z)
 box(a,paper,0,h/2,0,w,h,d,.012)
 box(a,small?0xae582e:0xf1641a,0,h*.52,0,w*.139,h*.975,d+.008,.005)
 box(a,0x9c4515,0,h+.009,0,.008,.004,d)
 box(a,0xbd723a,0,h*.077,d/2,.01,h*.15,.004)
 if(!small){
 plane(a,tag,w*.22,h*.4,d/2+.003,w*.279,h*.312)
 plane(a,tag,w/2+.004,h*.53,.02,d*.51,h*.5,0,PI/2)
 shade(a,0,.002,0,w*1.5,d*1.68)
 }
 return a
}
for(let x of [1.02,2.4,5.86]){
 let rack=group(b,x,0,x>5?-1.85:-3.32)
 for(let z of [-.51,.51])for(let side of [-.637,.637])box(rack,black,side,1.12,z,.04,2.24,.055)
 for(let i=0;i<3;i++){
 let y=.19+i*.745
 box(rack,G,0,y,0,1.3,.052,1.1)
 box(rack,E,0,y,.539,1.3,.054,.046)
 for(let s of [-.29,.29])parcel(rack,s,y+.026,.09,.498,.36+rand()*.2,.664,true)
 }}
// Profundidade do interior

for(let obj of b.children.filter(o=>o.isGroup&&o.position.z < -1 && o.position.y===0&&o.children.length>8))obj.traverse(o=>{if(o.isMesh){o.material=o.material.clone();o.material.color.multiplyScalar(.175)}})
const beltX=2.21
const belt=group(b,beltX,0,0)
shade(belt,0,.007,3.49,2.24,10.5,.59)
for(let s of [-1,1]){
 const x=s*.59
 box(belt,O,x,.646,2.62,.102,.337,9.21,.01)
 box(belt,E,x,.533,2.62,.115,.038,9.21)
 box(belt,black,x*.894,.686,2.62,.035,.122,9)
 for(let z=-1;z<7.15;z+=1.58){
 const f=group(belt,x,0,z)
 box(f,O,0,.277,0,.127,.515,.155,.013)
 box(f,black,0,.03,0,.24,.06,.322,.012)
 box(f,E,.05*s,.65,0,.038,.252,.258,.01)
 shade(f,0,.011,0,.59,.63)
 for(let side of [-1,1]){
 cyl(f,metal,side*.081,.069,.116,.023,.036,'y',.023,6)
 for(let y of [.578,.718])cyl(f,steel,.077*s,y,side*.077,.025,.044,'x',.025,8)
 }
 }}
for(let i=0;i<49;i++)cyl(belt,steel,0,.714,7.08-i*.188,.091,1.093,'x',.091,18)
cyl(belt,metal,0,.68,7.089,.128,1.145,"x")
box(belt,G,0,.61,2.62,1.1,.049,8.98)
const parcels=[]
for(let i=0;i<5;i++){
 let w=[.883,.671,.74,.666,.808][i],h=[.68,.52,.604,.5,.604][i]
 parcels.push(parcel(scene,beltX,.811,0,w,h,w*1.13))
}
function cone(x,z){
 const a=group(b,x,0,z)
 shade(a,0,.008,0,.884,.839)
 box(a,E,0,.033,0,.459,.064,.459,.043)
 box(a,O,0,.068,0,.422,.023,.422,.02)
 cyl(a,O,0,.09,0,.179,.037)
 for(let i=0;i<5;i++)cyl(a,i%2?W:0xf43b05,0,.16+.118*i,0,.169-.025*i,.12,'y',.144-.025*i)
 cyl(a,E,0,.698,0,.032,.009)
}
cone(4.026,4.984);cone(7.35,-.863)
for(let [x,z] of [[-.026,.298],[6.954,.067],[6.855,-3.782]]){
 const a=group(b,x,0,z);shade(a,0,.012,0,.649,.697)
 for(let i=0;i<5;i++)cyl(a,i%2?black:I,0,i*.15+.075,0,.097,.15)
 cyl(a,I,0,.756,0,.091,.025,'y',.081)
}
// Carroceria por seções transversais, com para-brisa e capô inclinados.
const van=group(),tires=[]
const paneMap=texture(768,448,(g,w,h)=>{
 const f=g.createLinearGradient(0,h,w,0)
 f.addColorStop(0,'#383339');f.addColorStop(.48,'#202127');f.addColorStop(1,'#607387')
 g.fillStyle=f;g.fillRect(0,0,w,h)
 function poly(points,c){g.fillStyle=c;g.beginPath();points.forEach(([x,y])=>g.lineTo(x,y));g.fill()}
 for(let x of [105,445]){g.fillStyle='#13121377';g.beginPath();g.roundRect(x,127,140,280,44);g.fill()}
 poly([[0,395],[270,352],[490,357],[748,373],[768,448],[0,448]],'#171516')
 g.strokeStyle='#100f0e';g.lineWidth=14;g.beginPath();g.arc(545,362,88,3,6.3);g.stroke()
 for(let [x,y] of [[57,108],[183,26],[585,57],[675,124]])poly([[x,0],[x+y,0],[x+y-134,448],[x-134,448]],'#d2e6ff19')
 poly([[0,0],[768,0],[768,42],[0,25]],'#02010744')
 g.fillStyle='#08090c';g.fillRect(352,21,10,57);g.fillRect(310,64,100,32)
})
const pane=new T.MeshBasicMaterial({map:paneMap})
const paint=mat(0xf5eeec,.19,.31),glass=mat(0x2c3039,.68,.1)
function shell(p,stations,c){
 const v=[],idx=[]
 for(let [z,bottom,top,width,curve] of stations){
 const rings=[[-width+.05,bottom],[-width,bottom+.064],[-width,top-curve],[-width+curve*.22,top-curve*.4],[-width+curve*.55,top-curve*.11],[-width+curve,top],[width-curve,top],[width-curve*.55,top-curve*.11],[width-curve*.22,top-curve*.4],[width,top-curve],[width,bottom+.064],[width-.05,bottom]]
 for(let [x,y] of rings)v.push(x,y,z)
 }
 const n=12,l=(stations.length-1)*n
 for(let i=0;i<l;i++){let j=i%n===n-1?i-n+1:i+1;idx.push(i,i+n,j,j,i+n,j+n)}
 for(let i=1;i<n-1;i++)idx.push(0,i,i+1,l,l+i+1,l+i)
 const geo=new T.BufferGeometry();geo.setAttribute('position',new T.Float32BufferAttribute(v,3));geo.setIndex(idx);geo.computeVertexNormals()
 return mesh(p,geo,c,0,0,0)
}
shell(van,[[-1.858,.31,1.609,.63,.175],[-1.795,.255,1.718,.708,.191],[-1.67,.253,1.757,.724,.201],[.399,.253,1.757,.724,.186],[.642,.253,1.737,.718,.174],[.806,.253,1.668,.71,.141],[1.392,.264,1.026,.713,.096],[1.73,.275,.94,.697,.088],[1.844,.353,.86,.637,.039]],paint)
for(let x of [-.45,-.23,0,.23,.45])box(van,W,x,1.759,-.597,.049,.018,1.97,.009)
shade(van,0,.012,0,2.46,5.64,.7);shade(van,0,.013,0,1.93,4.7,.98)
box(van,black,0,.387,1.703,1.401,.287,.384,.083)
box(van,black,0,.382,-1.761,1.4,.267,.246,.041)
for(let s of [-1,1]){box(van,0x141518,s*.548,.391,1.887,.148,.093,.029,.014);box(van,metal,s*.548,.382,1.905,.082,.053,.017,.007)}
box(van,K,0,.658,1.846,.854,.252,.033,.018)
for(let i=0;i<3;i++)box(van,metal,0,.572+i*.082,1.87,.816,.019,.019,.006)
box(van,black,0,.344,1.89,.824,.129,.045,.022)
cyl(van,G,0,.657,1.886,.084,.028,'z')
cyl(van,K,0,.657,1.904,.053,.017,'z')
const wind=group(van,0,1.304,1.148);wind.rotation.x=-.74
box(wind,K,0,0,0,1.291,.759,.031,.032)
box(wind,glass,0,0,.016,1.223,.7,.027,.02)
plane(wind,pane,0,0,.031,1.203,.679)
for(let s of [-1,1])pipe(wind,K,[s*.192,-.321,.04],[s*.192+.29,-.28,.04],.012)
pipe(van,K,[.12,1.763,.442],[.12,1.947,.062],.009)
function panel(p,c,s,points,offset=.729){
 const shape=new T.Shape();points.forEach(([z,y],i)=>shape[i?'lineTo':'moveTo'](z,y));shape.closePath()
 const face=mesh(p,new T.ShapeGeometry(shape),c,s*offset,0,0);face.rotation.y=-PI/2;face.material.side=T.DoubleSide;return face
}
for(let s of [-1,1]){
 const x=s*.729
 box(van,K,s*.519,.715,1.835,.296,.197,.089,.043)
 box(van,0xffb452,s*.519,.72,1.879,.263,.161,.03,.014)
 box(van,warm,s*.519,.72,1.898,.218,.119,.019,.009)
 plane(van,halo,s*.519,.72,1.919,.857,.71)
 box(van,0xd32c10,s*.67,.636,-1.803,.067,.474,.103,.03)
 panel(van,black,s,[[.447,.973],[.457,1.511],[.51,1.555],[.748,1.548],[1.259,.97]])
 panel(van,glass,s,[[.487,1.016],[.494,1.503],[.713,1.506],[1.17,1.014]],.733)
 box(van,black,s*.811,.966,1.096,.228,.065,.093,.023)
 box(van,black,s*.892,1.06,1.084,.135,.242,.154,.04)
 box(van,black,x,.858,.539,.025,.048,.177,.012)
 box(van,black,x,.858,.2,.025,.043,.146,.012)
 box(van,S,x,.883,.379,.009,1.1,.01)
 box(van,S,x,.888,-1.653,.01,1.16,.01)
 box(van,S,x,1.474,-.666,.01,.01,1.966)
 box(van,S,x,.831,-.73,.009,.012,1.858)
 plane(van,logo,s*.734,1.184,-.646,1.491,.305,0,s*PI/2)
 panel(van,O,s,[[-1.794,.783],[-.76,.783],[-.554,.748],[-.147,.555],[.786,.555],[.747,.338],[-.238,.338],[-.602,.484],[-.78,.55],[-1.794,.55]],.735)
 for(let z of [-1.163,1.225]){
 const hub=group(van,s*.654,.315,z)
 cyl(hub,black,0,.036,0,.363,.173,'x',.363,36)
 shade(van,x,.019,z,.601,1.05,.97)
 const t=group(hub);tires.push(t)
 cyl(t,0x151415,0,0,0,.315,.229,'x',.315,42)
 cyl(t,0x343030,s*.111,0,0,.276,.011,'x')
 cyl(t,steel,s*.125,0,0,.206,.019,'x')
 cyl(t,G,s*.138,0,0,.166,.017,'x')
 cyl(t,metal,s*.15,0,0,.093,.034,'x')
 for(let i=0;i<8;i++)cyl(t,K,s*.15,.133*Math.cos(i*PI/4),.133*Math.sin(i*PI/4),.028,.009,'x',.028,9)
 }
}
// Consolida peças rígidas para reduzir as chamadas de desenho.
function batch(root,skip=[]){
 root.updateWorldMatrix(true,true)
 const inv=root.matrixWorld.clone().invert(),bins=new Map()
 root.traverse(o=>{
 if(!o.isMesh||o.material.transparent||skip.some(s=>o.parent===s))return
 let bin=bins.get(o.material)||[];bin.push(o);bins.set(o.material,bin)
 })
 for(let [m,list] of bins){
 if(list.length<2)continue
 let geos=list.map(o=>{
 let geom=o.geometry.index?o.geometry.toNonIndexed():o.geometry.clone()
 if(!geom.attributes.uv)geom.setAttribute('uv',new T.BufferAttribute(new Float32Array(geom.attributes.position.count*2),2))
 geom.applyMatrix4(new T.Matrix4().multiplyMatrices(inv,o.matrixWorld));o.removeFromParent();return geom})
 mesh(root,mergeGeometries(geos),m,0,0,0)
 }}
batch(b);batch(van,tires);for(let t of tires)batch(t)
const clamp=t=>Math.max(0,Math.min(1,t)), ease=t=>.5-.5*Math.cos(PI*clamp(t))
// Atenuação contínua de luz na passagem pela porta.
scene.traverse(o=>{
 if(!o.isMesh||!o.material.isMeshStandardMaterial)return
 o.material.onBeforeCompile=shader=>{
 shader.vertexShader='varying vec3 posCena;\n'+shader.vertexShader.replace('#include <project_vertex>', '#include <project_vertex>\nposCena = (modelMatrix * vec4(transformed,1.)).xyz;')
 shader.fragmentShader='varying vec3 posCena;\n'+shader.fragmentShader.replace('#include <opaque_fragment>',`
 float inside = smoothstep(-0.08, 0.37, -posCena.z) * (1.0-smoothstep(2.24,2.5,posCena.y)) * smoothstep(0.2,0.4,posCena.x)*(1.0-smoothstep(6.15,6.4,posCena.x));
 outgoingLight *= mix(vec3(1.),vec3(.16,.124,.1),inside);
 #include <opaque_fragment>`)
 }
})
let view=0,changed=-1,prev,cam=[3.54,1.382,0,.398,.299,1]
const views=[cam,[3.7,1.34,.89,.598,.34,.866],[3.51,1.43,.54,.192,.247,.97]]
window.addEventListener('vista',e=>{view=e.detail;prev=cam;changed=performance.now()})
function resize(){
 const r=canvas.getBoundingClientRect(),d=Math.min(2,window.devicePixelRatio||1)
 renderer.setSize(Math.round(r.width*d),Math.round(r.height*d),false)
}
window.addEventListener('resize',resize);resize()
const reduced=matchMedia('(prefers-reduced-motion: reduce)')
const start=performance.now()
function draw(now){
 const time=reduced.matches?0:(now-start)/1000
 if(changed>=0)cam=prev.map((v,i)=>v+(views[view][i]-v)*(reduced.matches?1:ease((now-changed)/950)))
 let [cx,cy,cz,az,el,zoom]=cam,h=795/217/zoom,w=h*1132/795
 Object.assign(camera,{left:-w,right:w,top:h,bottom:-h})
 camera.position.set(cx+30*Math.sin(az),cy+30*Math.tan(el),cz+30*Math.cos(az));camera.lookAt(cx,cy,cz);camera.updateProjectionMatrix()
 parcels.forEach((a,i)=>{
 const z=((8.21-1.874*i+.661*time)%9.37)-1.73
 a.position.z=z;a.scale.setScalar(1-ease((z-6.7)/.49))
 a.visible=z<7.18
 })
 const phase=(time+5.25)%12
 let travel=phase<5?5.03*ease(phase/5):5.03*(1-ease((phase-7)/4.6))
 const s=travel-2.68+Math.max(0,1-travel/2)*.55,theta=Math.min(.865,Math.max(0,s/1.8)),tail=Math.max(0,s-1.8*.865)
 van.rotation.y=theta
 van.position.set(4.37+1.8*(1-Math.cos(theta))+tail*Math.sin(theta),.004,-.02+Math.min(0,s)+1.8*Math.sin(theta)+tail*Math.cos(theta))
 van.visible=true
 for(let t of tires)t.rotation.x=travel/.315
 renderer.render(scene,camera)
}
let last=0
function loop(now){
 if(!reduced.matches||!last||last<=changed){draw(now);last=now}
 requestAnimationFrame(loop)
}
window.addEventListener('resize',()=>{last=0})
reduced.addEventListener('change',()=>{last=0})
loop(start);canvas.classList.add("ready");window.pronto=true
}
await iniciar()

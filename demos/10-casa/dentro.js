import {T,scene,root,group,mesh,box,ball,cyl,rod,ring,tube,lathe,geo,paper,plane,block,decor,batch,H,ground,material as mat,wood,dark,pale,teal,gold,metal,brass,chrom,lit,rand,pick,pi,sin,cos,glow,linen,things,tx,clock,clamp} from './base.js'
import {bush,pot} from './costa.js'
const home=group(root,0,H,0), cream=linen(0xfff4d6),rust=linen(0xca572b),ocean=linen(0x107c82),lemon=linen(0xe8b038),moss=linen(0x92a676),navy=linen(0x185059),cane=mat(0xffdfab,'madeira'),jade=mat(0x93b79e,'cal'),chalk=mat(0xf9eddf,'',.23),bottle=mat(0x126661,'',.24,.1)
function pillow(p,m,x,y,z,w,h,d,r=.055){
 let g=new T.BoxGeometry(w,h,d,10,10,10),a=g.attributes.position
 let clampR=(v,s)=>clamp(v,-s*.5+r,s*.5-r)
 for(let i=0;i<a.count;i++){
 let X=a.getX(i),Y=a.getY(i),Z=a.getZ(i),u=clampR(X,w),v=clampR(Y,h),k=clampR(Z,d),n=Math.hypot(X-u,Y-v,Z-k)
 a.setXYZ(i,u+(X-u)*r/n,v+(Y-v)*r/n,k+(Z-k)*r/n)
 }
 g.computeVertexNormals()
 return mesh(p,g,m,x,y,z)
}
function frame(p,x,y,z,w,h,rot,i){
 const panel=group(p,x,y,z,rot)
 box(panel,dark,0,0,0,w+.115,h+.115,.066)
 box(panel,cream,0,0,.039,w+.054,h+.054,.023)
 let painting=paper(768,896,(ctx,W,D)=>{
 const disk=(x,y,r,c)=>{ctx.fillStyle=c;ctx.beginPath();ctx.arc(x,y,r,0,pi*2);ctx.fill()}
 ctx.fillStyle=['#f4c473','#509697','#ecc69e'][i%3];ctx.fillRect(0,0,W,D)
 disk(490,290,165,['#d95827','#ffdfa3','#ffc136'][i%3])
 for(let j=0;j<5;j++){
 ctx.beginPath();ctx.moveTo(0,D)
 for(let t=0;t<=W;t++)ctx.lineTo(t,382+81*j+81*sin(.006*t+i+j*2)+20*sin(.015*t+j*.45))
 ctx.lineTo(W,D);ctx.fillStyle=['#885036','#217670','#3fa3a3','#17535a','#ef994a'][j];ctx.fill()
 }
 for(let x of [97,249]){
 ctx.strokeStyle='#202f30';ctx.lineWidth=16;ctx.beginPath();ctx.moveTo(x,850);ctx.quadraticCurveTo(x-60,520,x+21,238+x*.45);ctx.stroke()
 for(let j=0;j<11;j++){
 ctx.save();ctx.translate(x+22,238+x*.45);ctx.rotate(j*.56);ctx.fillStyle='#1d3a32';ctx.beginPath();ctx.moveTo(0,0);ctx.quadraticCurveTo(129,-69,202,66);ctx.quadraticCurveTo(140,18,0,8);ctx.fill();ctx.restore()
 }}
 for(let j=0;j<1200;j++){ctx.fillStyle='rgba(255,240,195,.17)';ctx.fillRect(rand()*W,rand()*D,rand(1,8),rand(1,8))}
 })
 plane(panel,painting,0,0,.053,w-.05,h-.05)
}
const palette=[0xb7462a,0x13706e,0xe9b560,0x975233,0xf4ddaa,0x354955,0x83aca1]
function books(p,x,y,z,n,standing=true){
 for(let i=0;i<n;i++){
 let w=rand(.04,.078),h=rand(.21,.33),m=pick(palette)
 if(standing){
 box(p,m,x,y+h*.5,z,w-.003,h,.183)
 box(p,brass,x,y+h*.71,z+.093,w*.93,.012,.003)
 x+=w
 }else{
 let o=group(p,x,y,z,rand(-.24,.24))
 box(o,pale,0,w*.5,0,h,w-.01,.181)
 for(let t of [.003,w-.003])box(o,m,0,t,0,h+.01,.006,.194)
 box(o,m,0,w*.5,.094,h+.012,w,.006);y+=w}
 }}
function vase(p,x,y,z,s,m=chalk){let q=group(p,x,y,z);q.scale.setScalar(s)
 lathe(q,m,0,0,0,[[0,0],[.088,0],[.124,.067],[.123,.18],[.058,.246],[.06,.325],[.067,.341],[.047,.341],[.044,.213]])
 for(let h of [.095,.117])ring(q,brass,0,h,0,.124,.004,pi/2)
}
function chair(p,x,y,z,r,m=ocean){
 let a=group(p,x,y,z,r)
 for(let i of [-1,1]){
 for(let j of [-1,1])rod(a,wood,[i*.244,0,j*.239],[i*.191,.453,j*.186],.028,.041)
 rod(a,wood,[i*.197,.413,-.21],[i*.197,.964,-.33],.033)
 }
 for(let k=-2;k<=2;k++)rod(a,cane,[k*.068,.44,-.206],[k*.068,.94,-.326],.013)
 for(let y of [.917,.757])box(a,wood,0,y,-.305,.466,.086,.052)
 box(a,cane,0,.419,0,.49,.064,.472)
 pillow(a,m,0,.489,.016,.488,.09,.469,.042)
 decor(x,z,.53,.601,1,r)
}
function rug(x,z,w,d){
 const m=mat(0xffffff,'tapete')
 plane(home,m,x,.016,z,w,d,-pi/2)
 for(let s of [-1,1])for(let a=0;a<w;a+=.04)box(home,cream,x-w/2+a,.012,z+s*(d*.5+.047),.017,.01,.096)
}
function pendant(x,z,y,s){
 const a=group(home,x,y,z)
 rod(a,metal,[0,.08,0],[0,3.37-y,0],.012)
 a.scale.setScalar(s)
 ball(a,lit(0xffedbb,3),0,.004,0,.12,.122,.12)
 for(let i=0;i<20;i++){
 let t=i/19
 ring(a,cane,0,.294-.395*t,0,.056+.366*Math.sin(t*1.87)**.59,.008,pi/2)
 }
 for(let j=0;j<18;j++){let u=cos(j*pi/9),v=sin(j*pi/9)
 tube(a,wood,[[.06*u,.292,.06*v],[.265*u,.208,.265*v],[.42*u,-.015,.42*v],[.39*u,-.113,.39*v]],.009,7,4)}
 glow(scene,x,H+y-.147,z,0xffbc69,4.9,3.74)
}
function table(x,z,w,d,h){
 for(let i of [-1,1])for(let j of [-1,1])box(home,dark,x+i*(w/2-.09),h*.5,z+j*(d/2-.09),.074,h,.074)
 box(home,wood,x,h-.05,z,w,.1,d)
 decor(x,z,w,d,h)
}
function cup(x,y,z,c){
 cyl(home,c,x,y+.067,z,.078,.06,.134);cyl(home,0x281707,x,y+.135,z,.07,.07,.002)
 ring(home,c,x+.078,y+.074,z,.041,.012)
}
function lamp(x,y,z){
 cyl(home,brass,x,y+.026,z,.16,.176,.052);cyl(home,brass,x,y+.25,z,.025,.025,.46)
 cyl(home,lit(0xffcd84,.65),x,y+.519,z,.14,.25,.284);ring(home,cane,x,y+.38,z,.25,.014,pi/2)
 glow(scene,x,y+H+.35,z,0xffbb63,2.85,1.86)
}
// Sala
rug(-2.81,1.32,3.54,3.12)
const sofa=group(home,-4.671,0,1.36,pi/2)
decor(-4.671,1.36,1.036,2.87,1.074)
for(let x of [-1.18,1.18])for(let z of [-.32,.32])cyl(sofa,dark,x,.126,z,.067,.045,.252)
pillow(sofa,navy,0,.287,0,2.81,.268,.958,.092)
pillow(sofa,ocean,0,.701,-.364,2.782,.891,.266,.123).rotation.x=-.11
for(let t of [-1,0,1]){
 pillow(sofa,ocean,t*.805,.486,.083,.82,.228,.842,.091)
 pillow(sofa,ocean,t*.805,.81,-.184,.821,.618,.243,.116).rotation.x=-.18
}
for(let s of [-1,1]){
 pillow(sofa,ocean,s*1.305,.548,.032,.248,.562,.984,.117)
 let pad=pillow(sofa,s===-1?lemon:rust,s*.935,.854,.087,.52,.532,.22,.103);pad.rotation.set(-.341,-.27*s,-.19*s)
}
pillow(sofa,cream,-.286,.794,.074,.592,.396,.205,.092).rotation.x=-.34
table(-3.03,1.367,.904,1.648,.424);books(home,-3,.425,1.774,3,false);cup(-2.83,.424,.946,chalk)
vase(home,-3.139,.424,1.136,.915,bottle);bush(-3.139,H+.72,1.136,.393,12,true)
table(-4.724,3.253,.623,.676,.632);lamp(-4.724,.632,3.253)
pot(-4.866,H,-.432,1.16);decor(-4.866,-.432,.706,.706,1.27)
pendant(-2.996,1.445,2.374,1.21)
frame(home,-5.32,1.764,-.484,.874,1.208,pi/2,0)
frame(home,-1.703,1.79,3.848,.882,1.166,pi,1)
// Estante de leitura e rádio
function shelf(x,z,r){
 let p=group(home,x,0,z,r)
 box(p,dark,0,1.08,-.183,1.677,2.16,.052)
 for(let i of [-1,1])box(p,wood,i*.814,1.08,0,.058,2.16,.414)
 for(let j=0;j<=5;j++){
 let y=.12+.404*j
 box(p,wood,0,y,0,1.644,.048,.419)
 if(j===5)break
 books(p,-.719,y+.024,0,j%2?12:7)
 if(j%2===0){vase(p,.512,y+.025,.048,.868,pick([chalk,bottle]));books(p,.157,y+.025,.039,3,false)}
 }
 decor(x,z,1.7,.44,2.16,r)
}
shelf(1.323,2.462,-pi/2)
frame(home,1.583,1.852,-2.843,.89,1.19,-pi/2,2)
table(1.267,-2.876,.61,1.746,.781)
let radio=group(home,1.253,.79,-2.457,-pi/2)
pillow(radio,wood,0,.184,0,.62,.372,.21,.05)
box(radio,metal,-.115,.195,.11,.314,.272,.012)
for(let j=-5;j<=5;j++)box(radio,cane,-.117,.195+j*.021,.124,.29,.012,.011)
box(radio,lit(0xffdc92,.46),.149,.25,.116,.176,.064,.01)
for(let x of [.107,.196])cyl(radio,brass,x,.122,.142,.034,.034,.038).rotation.x=pi*.5
rod(radio,chrom,[-.213,.341,.004],[.11,.83,.004],.006)
things.push({x:1.18,z:-2.457,radio:true})
books(home,1.274,.783,-3.064,4,false);vase(home,1.251,.783,-3.499,1.34,bottle)
// Cozinha
let kit=group(home,-3.16,0,-4.458)
decor(-3.16,-4.458,4.22,.811,.961)
for(let i=-2;i<=2;i++){
 let x=i*.828
 box(kit,jade,x,.468,0,.825,.89,.734)
 for(let k of [-1,1]){
 box(kit,teal,x+k*.2,.456,.381,.375,.731,.034)
 box(kit,jade,x+k*.2,.458,.407,.318,.648,.036)
 ball(kit,brass,x+k*.091,.695,.45,.025)
 }}
box(kit,cream,0,.929,.009,4.27,.081,.849)
let tile=tx('azulejo');tile.repeat.set(4,5)
for(let t of [-1,1])plane(kit,mat(0xffffff,'azulejo'),t*1.566,1.531,-.412,1.03,1.176)
box(kit,metal,.047,.974,0,.793,.018,.508)
box(kit,chrom,.047,.985,0,.713,.008,.458)
tube(kit,chrom,[[.085,.96,-.265],[.085,1.32,-.265],[.085,1.312,-.028],[.085,1.221,-.028]],.021)
for(let x of [-1.772,-1.37])for(let z of [-.193,.193]){ring(kit,metal,x,.987,z,.14,.02,pi/2);cyl(kit,metal,x,.98,z,.092,.1,.022)}
cyl(kit,0xb13421,-1.37,1.091,.19,.143,.14,.19);cyl(kit,chrom,-1.37,1.19,.19,.07,.159,.04);ball(kit,metal,-1.37,1.226,.19,.031)
for(let s of [-1,1]){
 box(kit,wood,s*1.558,1.829,-.2,1.02,.06,.404)
 for(let i=0;i<4;i++)vase(kit,s*1.558+(i-1.5)*.228,1.86,-.178,rand(.66,.97),[bottle,chalk,teal,gold][i])
}
vase(kit,1.876,.971,0,1.55,bottle);books(kit,1.467,.971,.042,2,false)
pot(-1.374,H+.972,-4.297,.486)
let fridge=group(home,-4.841,0,-3.46,pi/2)
pillow(fridge,pale,0,.983,0,.907,1.926,.762,.103)
for(let [y,h] of [[.667,1.276],[1.631,.611]]){pillow(fridge,jade,0,y,.399,.894,h,.136,.056);box(fridge,chrom,.336,y+.081,.49,.038,.247,.053)}
decor(-4.841,-3.46,.938,.928,1.966)
cyl(home,cane,-2.773,.763,-2.063,.851,.851,.083,64)
cyl(home,wood,-2.773,.374,-2.063,.074,.151,.727)
cyl(home,wood,-2.773,.06,-2.063,.374,.432,.112)
decor(-2.773,-2.063,1.59,1.589,.809)
for(let j=0;j<4;j++){
 const a=j*pi/2+.08
 chair(home,-2.773+cos(a)*1.029,0,-2.063+sin(a)*1.029,-pi/2-a,j%2?rust:cream)
 cyl(home,chalk,-2.773+cos(a)*.61,.822,-2.063+sin(a)*.61,.162,.108,.031,32)
}
lathe(home,teal,-2.773,.81,-2.063,[[0,0],[.161,0],[.269,.143],[.244,.143],[.14,.02],[0,.02]])
for(let u=0;u<12;u++)ball(home,pick([0xf89e24,0xffc914,0x86a721,0xe24520]),-2.773+.156*cos(u*2.4),.975+(u%2)*.057,-2.063+.156*sin(u*2.4),.07,.077,.07)
pendant(-2.773,-2.063,2.12,1)
// Dormitório
rug(3.676,.254,2.676,2.874)
box(home,wood,3.681,.324,1.96,2.065,.358,2.52)
decor(3.681,1.96,2.065,2.52,.798)
for(let x of [2.796,4.544])for(let z of [1,3])box(home,dark,x,.142,z,.108,.28,.108)
box(home,wood,3.681,.787,3.277,2.211,1.321,.111)
for(let j=-9;j<=9;j++)box(home,cane,3.681+.108*j,1.015,3.211,.079,.753,.048)
pillow(home,cream,3.681,.579,1.96,2.071,.321,2.568,.118)
pillow(home,ocean,3.681,.756,1.523,2.124,.162,1.741,.076)
for(let s of [-1,1])pillow(home,cream,3.681+.493*s,.889,2.782,.946,.297,.54,.134).rotation.x=.157
for(let j=0;j<7;j++)box(home,j%2?lemon:rust,3.681,.848,.833+.065*j,2.09,.04,.066)
for(let x of [2.224,5.039]){
 table(x,2.812,.58,.57,.658);lamp(x,.658,2.812)}
table(3.791,-4.324,2.271,.838,.828);chair(home,3.788,0,-3.473,pi)
books(home,3.046,.83,-4.427,3,false);cup(3.51,.835,-4.226,bottle);vase(home,4.583,.83,-4.377,1.19,chalk)
bush(4.583,H+1.195,-4.377,.51,18,true)
frame(home,5.334,1.869,-.483,1.046,1.351,-pi/2,1)
shelf(2.107,-2.934,pi/2);pendant(3.64,.34,2.44,.93)
pot(4.91,H,-1.609,1.126);decor(4.91,-1.609,.76,.76,1.2)
// Varandas
chair(home,3.261,0,5.189,-.54,lemon);chair(home,4.735,0,5.627,-1.52,rust)
table(3.802,5.91,.585,.598,.61);cup(3.74,.611,5.933,chalk)
table(-3.61,4.728,2.176,.681,.764);pot(-2.776,H+.764,4.731,.514,true)
for(let x of [-4.329,-4.03,-3.757])vase(home,x,.768,4.791,rand(.78,1.366),pick([bottle,chalk]))
for(let z of [-6.917]){
 chair(home,-2.779,0,z+.27,2.4,cream);chair(home,-4.255,0,z-.189,2.61,ocean)
 table(-3.52,z-.422,.554,.53,.529);cup(-3.489,.529,z-.434,chalk);books(home,-3.636,.529,z-.578,1,false)
}
let pos=[],id=[],uv=[],colors=[]
let ed=t=>[2.963+2.87*(t-.5),.545+2.684*(t-.5)**2,-6.36-.985*(t-.5)]
for(let j=0;j<=32;j++){
 let t=j/32,[x,y,z]=ed(t)
 for(let i=0;i<=24;i++){
 let q=i/24-.5,a=j*25+i
 pos.push(x+.338*q,y+q*q*1.13+.015*cos(i),z+.98*q);uv.push(q,t)
 let c=new T.Color([0xb13624,0xffb73d,0xe04e26,0xffdfa1,0x047a7a,0xffdfa1][i%6])
 colors.push(c.r,c.g,c.b)
 if(i*j)id.push(a-26,a-1,a,a-26,a,a-25)
 }
}
let hammock=mesh(home,geo(pos,id,uv,colors),mat(0xffffff,'linho',.85,0,{side:T.DoubleSide,vertexColors:true}))
for(let t of [0,1]){
 let [x,y,z]=ed(t),pt=t?[5.4,1.897,-7.383]:[.937,1.9,-5.161]
 for(let i=-6;i<=6;i++){let q=i/12
 rod(home,cream,[x+.338*q,y+q*q*1.13,z+.98*q],pt,.008)}
 ring(home,metal,...pt,.068,.018)
}
for(let j=0;j<31;j++){
 let [x,y,z]=ed((j+.5)/31)
 tube(home,cream,[[x-.21,y+.272,z-.437],[x-.144,y+.163,z-.55],[x-.109,y+.282,z-.478]],.008,5,4)
}
decor(3.013,-6.331,3.156,1.224,1.431,.342)
// Ventilador de pás de madeira
export const fan=group(scene,-.45,H+2.771,-.432)
cyl(home,metal,-.45,3.061,-.432,.041,.041,.69)
cyl(fan,brass,0,0,0,.148,.14,.134)
for(let i=0;i<4;i++){let p=group(fan,0,0,0,pi*i/2);pillow(p,wood,.542,0,0,.928,.048,.182,.021).rotation.x=.21}
batch(fan)

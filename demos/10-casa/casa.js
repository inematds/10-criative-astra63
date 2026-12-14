import {T,scene,root,group,mesh,box,ball,cyl,rod,ring,tube,lathe,geo,paper,plane,block,doors,batch,H,ground,material as mat,wood,dark,pale,teal,gold,metal,brass,chrom,lit,rand,pick,pi,sin,cos,glow} from './base.js'
const room=group(root,0,H,0)
const beam=mat(0xbf9269,'madeira'),deep=mat(0x246564,'tinta'),jade=mat(0x80ad99,'cal'),ivory=mat(0xfff7e5,'cal'),wall=mat(0xeee7d7,'linho'),chocolate=mat(0x684332,'madeira')
const floors=[0xebcbb6,0xf5d8bd,0xf0ceb0,0xedc6a3,0xffe0c8].map(c=>mat(c,'madeira',.52))
const siding=[0xffffff,0xefefea,0xe9ffff,0xeef9eb,0xf5fff4].map(c=>mat(c,'tinta'))
function floor(z1,z2,width){
 let n=Math.ceil((z2-z1)/.177),dz=(z2-z1)/n
 for(let i=0;i<n;i++){let z=z1+(i+.5)*dz,x=-width/2
 while(x<width/2-.001){let w=Math.min(width/2-x,rand(2.1,4.5));box(room,pick(floors),x+w/2,-.07,z,w-.004,.14,dz-.004);x+=w}}
 for(let x=-width/2+.08;x<width/2;x+=.88)box(room,beam,x,-.22,(z1+z2)/2,.16,.22,z2-z1)
 for(let z of [z1,z2])box(room,wood,0,-.17,z,width+.06,.34,.14)
}
floor(-8.55,6.8,11.2)
for(let x of [-5.38,-2.52,0,2.52,5.38])for(let z of [-8.32,-5,-1,3.96,6.64]){
 cyl(room,beam,x,-1.95,z,.175,.21,3.38);cyl(room,dark,x,-2.43,z,.214,.227,.81)
 for(let i of [-1,1]){if(Math.abs(x+i)<5.4) rod(room,dark,[x,-1.28,z],[x+i,-.22,z],.086)}
 if(z>3)block(x,z,.41,.41,-.5,H-.33)
}
for(let z of [-8.32,-5,-1,3.96,6.64])box(room,dark,0,-.33,z,11.35,.24,.27)
// Parede local com a face externa voltada para +Z.
function facade(x,z,w,angle,holes,inside=false){
 let p=group(room,x,0,z,angle),c=cos(angle),s=sin(angle)
 const col=(cx,W,y,ht,cam=true,solid=true)=>block(x+cx*c,z-cx*s,W,.22,H+y,H+y+ht,angle,cam,solid)
 function boards(a,b,y1,y2){
 if(b-a<.01||y2-y1<.01)return
 const n=Math.ceil((b-a)/.213),dw=(b-a)/n
 for(let i=0;i<n;i++){
 let xx=a+(i+.5)*dw
 box(p,inside?wall:pick(siding),xx,(y1+y2)/2,.045,dw-.003,y2-y1,.11,.77)
 box(p,inside?jade:wall,xx,(y1+y2)/2,-.05,dw-.002,y2-y1,.08)
 box(p,inside?jade:teal,xx-dw/2+.006,(y1+y2)/2,.105,.024,y2-y1,.021)
 }
 if(y1===0){box(p,inside?teal:wood,(a+b)/2,.101,-.104,b-a,.2,.08);box(p,inside?teal:deep,(a+b)/2,.088,.127,b-a,.16,.066)}
 col((a+b)/2,b-a,y1,y2-y1)
 }
 let start=-w/2
 for(let [u,size,type] of holes){
 let L=u-size/2,R=u+size/2,iswin=type==='janela',b=iswin?.87:0,h=iswin?2.54:2.55
 boards(start,L,0,3.38); boards(L,R,h,3.38);start=R
 if(iswin){
 boards(L,R,0,b);col(u,size,b,h-b)
 for(let sign of [-1,1]){
 let sh=group(p,u+sign*size*.5,(h+b)/2,.215,sign*(Math.PI-.18))
 if(!inside){
 let mid=-sign*size*.204
 box(sh,deep,mid,0,0,size*.41,h-b-.12,.05)
 for(let j=-8;j<=8;j++)box(sh,j%3===0?teal:jade,mid,j*.081,-.034,size*.41-.1,.067,.041).rotation.x=.36
 for(let k of [-1,1]){box(sh,teal,mid+k*size*.19,0,-.025,.077,h-b,.1);box(sh,teal,mid,k*.74,-.04,size*.41,.108,.1)}
 }
 }
 box(p,pale,u,b,.015,size+.32,.115,.49)
 for(let side of [-1,1])box(p,ivory,u+side*size*.31,2.32,0,.038,.44,.063)
 box(p,pale,u,2.1,0,size,.056,.076)
 }else if(type!=='vão'){
 let g=group(scene,x+L*c+.05*s,H,z-L*s+.05*c,angle)
 let wd=size-.014
 for(let i=0;i<10;i++)box(g,gold,(i+.5)*wd/10,1.265,0,wd/10-.004,2.53,.081,.88)
 for(let t of [-1,1]){
 for(let a of [.078,wd-.078])box(g,gold,a,1.264,t*.057,.155,2.53,.05)
 for(let y of [.105,1.12,2.436])box(g,gold,wd/2,y,t*.06,wd-.09,.17,.052)
 for(let j=0;j<12;j++)box(g,gold,wd/2,1.26+j*.092,t*.059,wd-.32,.084,.044).rotation.x=-t*.4
 for(let a of [.19,wd-.19])box(g,beam,a,.616,t*.052,.02,.835,.024)
 for(let y of [.24,.99])box(g,beam,wd*.5,y,t*.052,wd-.38,.025,.028)
 box(g,metal,wd-.11,1.09,t*.096,.114,.31,.023)
 rod(g,brass,[wd-.11,1.14,t*.1],[wd-.11,1.14,t*.18],.031)
 rod(g,brass,[wd-.11,1.14,t*.18],[wd-.33,1.14,t*.18],.033)
 for(let y of [.27,1.2,2.25])cyl(g,metal,.024,y,.084*t,.022,.022,.16)
 }
 batch(g)
 const collider=block(0,0,wd,.174,H,H+2.53)
 doors.push({g,angle,width:wd,collider,k:0,target:0,label:type,midX:x+u*c,midZ:z-u*s})
 }
 for(let a of [L,R])box(p,pale,a,(h+b)/2,0,.115,h-b+.14,.34)
 box(p,pale,u,h,.01,size+.26,.15,.38);box(p,inside?teal:ivory,u,h+.105,.01,size+.37,.065,.45)
 }
 boards(start,w/2,0,3.38);box(p,inside?teal:pale,0,3.23,0,w+.06,.22,.31)
}
facade(0,4,10.9,0,[[-3.38,1.94,'janela'],[0,1.72,'porta da sala'],[3.38,1.94,'janela']])
facade(0,-5,10.9,pi,[[-3.62,1.62,'janela'],[0,1.72,'porta do mar'],[3.22,2.04,'janela']])
for(let sign of [-1,1])facade(sign*5.45,-.5,9,sign*pi/2,[[-2.42,1.64,'janela'],[2.18,1.68,'janela']])
facade(1.72,-.5,9,-pi/2,[[-.53,1.68,'porta do quarto']],true)
for(let x of [-5.46,5.46])for(let z of [-5,4])box(room,pale,x,1.66,z,.24,3.38,.24)
// Telhado principal, em duas águas, com telhas de canal, tábuas e cachorros aparentes.
let clay=[0xffffff,0xffe0cc,0xdfc0a8,0xfff0e5,0xf0eff0].map(c=>mat(c,'barro'))
function roof(x,y,z,w,d,slope,rot){
 const p=group(room,x,y,z,rot)
 p.rotation.order='YXZ';p.rotation.x=slope
 box(p,beam,0,-.03,0,w,.11,d)
 for(let i=0;i<=w/.6;i++)box(p,wood,-w/2+i*.6,-.14,0,.094,.21,d+.15)
 for(let f of [-1,1])box(p,pale,0,-.095,f*d/2,w+.12,.245,.135)
 for(let s of [-1,1])box(p,pale,s*w/2,-.1,0,.12,.3,d+.21)
 let N=Math.ceil(w/.206),M=Math.ceil(d/.428)
 for(let i=0;i<N;i++){
 let xx=-w/2+(i+.5)*w/N
 for(let j=0;j<M;j++){
 let zz=(j+.5)*d/M-d/2
 let m=pick(clay)
 box(p,m,xx,.045,zz,w/N+.008,.044,d/M+.017).rotation.x=-.055
 cyl(p,m,xx-w/N*.5,.085,zz,.066,.075,d/M+.025,9).rotation.x=pi/2-.053
 }
 }
}
for(let side of [-1,1]){
 roof(side*3,4.435,-.5,10.5,6.64,.44,side*pi/2)
 let p=group(room,0,0,side>0?4:-5,side>0?0:pi)
 for(let j=-27;j<=27;j++){let h=2.46-Math.abs(j)*.088;box(p,pick(siding),j*.196,3.31+h/2,0,.194,h,.18)}
 box(p,pale,0,3.49,.07,11.07,.14,.18)
 for(let k of [-1,1])box(p,pale,k*2.89,4.53,.73,6.5,.19,.14).rotation.z=-k*.44
 cyl(p,deep,0,4.4,.13,.625,.625,.08,36).rotation.x=pi/2;ring(p,pale,0,4.4,.21,.62,.072)
 for(let i=-4;i<=4;i++)box(p,jade,0,4.4+i*.11,.2,2*Math.sqrt(.57**2-(i*.11)**2),.055,.11).rotation.x=.26
}
rod(room,pick(clay),[0,5.907,-5.84],[0,5.907,4.82],.143,.143,16)
box(room,wall,0,3.473,-.5,10.92,.1,9.2)
block(0,-.5,11.4,9.4,H+3.24,H+6,0,true,false)
for(let z=-5;z<=4;z+=1.48)box(room,wood,0,3.245,z,10.9,.28,.156)
roof(0,3.18,5.58,12,3.78,.235,0);roof(0,3.18,-6.58,12,3.78,.235,pi)
for(let z of [5.62,-6.62])block(0,z,12,3.78,H+2.55,H+3.8,0,true,false)
function rail(ax,az,bx,bz){
 let l=Math.hypot(bx-ax,bz-az),x=(ax+bx)/2,z=(az+bz)/2,rot=-Math.atan2(bz-az,bx-ax)
 let p=group(room,x,0,z,rot)
 for(let y of [.165,.95])box(p,pale,0,y,0,l,.09,.1)
 box(p,wood,0,1.035,0,l+.04,.087,.175)
 for(let j=1;j<l/.215;j++){let u=(j/Math.ceil(l/.215)-.5)*l;box(p,pale,u,.57,0,.059,.83,.06);box(p,pale,u,.748,0,.085,.066,.085)}
 block(x,z,l,.12,H,H+1.07,rot)
}
for(let z of [6.64,-8.32]){
 for(let x of [-5.4,-3.24,-1.18,1.18,3.24,5.4]){
 let full=z>0||Math.abs(x)>3
 box(room,pale,x,full?1.37:.548,z,.163,full?2.74:1.096,.163)
 for(let y of [.125,1.073,...(full?[2.118,2.51]:[])])box(room,teal,x,y,z,.205,.105,.205)
 if(full){
 for(let side of [-1,1])if(Math.abs(x+side)<5.5)rod(room,pale,[x,2.09,z],[x+.55*side,2.63,z],.075,.075,8)
 block(x,z,.19,.19,H,H+2.8)
 }
 }
 for(let sign of [1,-1]){
 rail(1.18*sign,z,5.4*sign,z);rail(5.4*sign,z,5.4*sign,z>0?4:-5)
 }
 if(z<0)rail(-1.18,z,1.18,z)
 box(room,pale,0,2.635,z>0?z:-7.96,11.62,.18,.215)
}
// Escada principal
for(let i=0;i<10;i++){
 let z=10.4-(i+.5)*.36,y=(i+1)*.18-1.80
 box(room,pick(floors),0,y-.052,z,2.34,.104,.387)
 box(room,teal,0,y-.117,z+.145,2.25,.174,.048)
 for(let sign of [-1,1]){let x=sign*1.13
 box(room,pale,x,y+.475,z,.09,1.04,.09)
 for(let k=0;k<2;k++)cyl(room,metal,sign*(1-.08*k),y+.001,z,.011,.011,.002,8)}
}
for(let sign of [-1,1]){
 const x=sign*1.15
 for(let [y,m,w] of [[-.2,beam,.165],[1.0,wood,.115],[.884,pale,.12]])box(room,m,x,y-.8,8.6,w,w===.165?.26:.111,4.24).rotation.x=Math.atan(.5)
 for(let z of [10.35,8.6]){let y=(10.4-z)*.5-1.66;box(room,pale,x,y+.508,z,.16,1.15,.16);ball(room,gold,x,y+1.138,z,.101,.104,.101)}
 block(x,8.6,.154,3.73,ground,H+1.08,0,false)
}
const plaque=paper(1024,225,(q,w,h)=>{
 q.fillStyle='#173e3c';q.fillRect(0,0,w,h);q.strokeStyle='#f7c676';q.lineWidth=6;q.strokeRect(10,10,w-20,h-20)
 q.fillStyle='#ffdf99';q.font='bold 132px Georgia';q.textAlign='center';q.fillText('Casa Guará',558,156)
 q.fillStyle='#ed6738';q.beginPath();q.ellipse(135,128,61,30,-.22,0,pi*2);q.fill();q.strokeStyle='#ed6738';q.lineWidth=15;q.beginPath();q.moveTo(161,121);q.bezierCurveTo(211,69,132,53,134,65);q.stroke();q.beginPath();q.moveTo(138,57);q.quadraticCurveTo(70,55,71,117);q.lineTo(84,94);q.fill();q.strokeStyle='#ffbe7f';q.lineWidth=5;q.beginPath();q.moveTo(134,149);q.lineTo(134,184);q.lineTo(151,184);q.stroke()
})
box(room,wood,0,2.902,4.146,1.84,.44,.071)
plane(room,plaque,0,2.902,4.185,1.79,.403)
for(let x of [-1.37,1.37]){
 box(room,metal,x,2.0,4.18,.116,.26,.16)
 cyl(room,lit(0xffc571,2.6),x,2.025,4.37,.092,.069,.244)
 for(let y of [1.88,2.155])cyl(room,metal,x,y,4.37,.049,.145,.09)
 for(let t=0;t<4;t++)rod(room,metal,[x+.074*cos(t*pi/2),1.89,4.37+.074*sin(t*pi/2)],[x+.1*cos(t*pi/2),2.15,4.37+.1*sin(t*pi/2)],.009)
 glow(scene,x,H+2.03,4.49,0xffbc62,2.6,1.7)
}

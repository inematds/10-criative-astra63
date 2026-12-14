import {T,scene,V,group,mesh,ball,rod,tube,batch,pi,sin,cos,clock,rand,H,blocks,clamp} from './base.js'
// Sombras de contato sob os móveis e nos pés.
let cv=document.createElement('canvas');cv.width=cv.height=128
let c=cv.getContext('2d'),g=c.createRadialGradient(64,64,2,64,64,64)
g.addColorStop(0,'#201209');g.addColorStop(.52,'#24130799');g.addColorStop(1,'#331c0700')
c.fillStyle=g;c.fillRect(0,0,128,128)
const shadeMap=new T.CanvasTexture(cv),tile=new T.PlaneGeometry()
function shade(x,y,z,w,d,rot,opacity){
 let o=new T.Mesh(tile,new T.MeshBasicMaterial({map:shadeMap,depthWrite:false,transparent:true,opacity}))
 o.position.set(x,y,z);o.rotation.order='YXZ';o.rotation.set(-pi/2,rot,0);o.scale.set(w,d,1);scene.add(o);return o
}
for(let b of blocks)if(b.solid&&b.bottom===H&&b.top<H+2.3&&Math.min(b.w,b.d)>.12){
 shade(b.x,H+.021,b.z,b.w*3.48,b.d*3.48,b.rot,.51)}
shade(-4.17,.699,13.18,3.31,5.76,.71,.63)
shade(3.24,.704,12.76,1.49,2.993,-.96,.56)
let feet=shade(0,0,0,.901,.974,0,.51)
const flock=[]
for(let i=0;i<9;i++){
 const p=group(scene),red=0xda3721
 ball(p,red,0,0,0,.201,.089,.085)
 tube(p,red,[[.074,.005,0],[.202,.083,0],[.285,.115,0]],.042)
 ball(p,red,.289,.12,0,.071,.061,.061)
 tube(p,0x331806,[[.33,.12,0],[.433,.092,0],[.505,.014,0]],.014)
 for(let j of [-1,1])rod(p,0x883522,[-.115,0,j*.017],[-.396,-.071,j*.022],.011,.008)
 batch(p)
 let wings=[]
 for(let s of [-1,1]){
 let q=group(p)
 ball(q,red,0,.016,s*.231,.143,.041,.283).rotation.x=-s*.21
 let r=group(q,-.021,.062,s*.43)
 for(let j=0;j<8;j++){let a=ball(r,j>4?0x361a14:red,-.118+j*.023,0,s*.112,.039,.019,.132+j*.014);a.rotation.y=s*(j-7)*.106}
 wings.push({q,r,s})
 }
 flock.push({p,wings,delta:rand(0,5.5),row:i%2===0?-1:1})
}
let start=-100
export function moveWorld(pos){
 let t=clock.value
 feet.position.set(pos.x,pos.y+.023,pos.z);feet.visible=pos.z<6.8||pos.z>10.4
 if(pos.z< -5.71&&t-start>32)start=t
 for(let [i,{p,wings,delta,row}] of flock.entries()){
 let a=t-start,u=i*.883
 p.visible=a>0&&a<18
 if(!p.visible)continue
 p.position.set((a-5.33)*4.4-6.6-u,4.414+sin(.96*t+delta)*.261+i*.189+.47*sin(.49*a),-21.1+u*row*.903-sin(.26*t+i*.3)*.94)
 let beat=t*8.85+delta
 for(let {q,r,s} of wings){q.rotation.x=s*(.62*sin(beat)+.094);r.rotation.x=s*(.53*sin(beat-.886)+.105)}
 }
}

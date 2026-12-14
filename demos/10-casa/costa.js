import {T,scene,root,group,mesh,box,ball,cyl,rod,ring,tube,lathe,geo,paper,plane,block,batch,H,ground,material as mat,wood,dark,pale,teal,gold,metal,brass,chrom,lit,rand,pick,pi,sin,cos,glow,V,C,clock,clamp,tx} from './base.js'
export function praia(x,z){return Math.hypot((x-.2)/10,(z-16)/10.8)+.035*sin(.95*z+.3*x)+.04*sin(x*1.4)}
export function areia(x,z){let h=praia(x,z);return ground-Math.max(0,h-.79)*3.1+(.064*sin(x*3+cos(z))+.034*sin(x*2+z*2.9))*clamp((Math.abs(x)-1.25)*.8)}
const sand=new T.PlaneGeometry(25,26,135,140);sand.rotateX(-pi/2);sand.translate(.2,0,16)
let pos=sand.attributes.position,cols=[]
for(let i=0;i<pos.count;i++){
 let x=pos.getX(i),z=pos.getZ(i),h=areia(x,z)
 pos.setY(i,h);sand.attributes.uv.setXY(i,x/4,z/4)
 let f=clamp((h+.02)*2.3,.44,1)
 cols.push(f,f*(.96+.04*f),f*.965)
}
sand.setAttribute('color',new T.Float32BufferAttribute(cols,3));sand.computeVertexNormals()
mesh(root,sand,mat(0xffffff,'areia',.93,0,{vertexColors:true}))
// Perfis distantes na linha do mar
for(let [az,d,w,h] of [[.56,112,35,10],[1.14,98,39,14],[2.76,105,54,17],[4.22,125,58,12],[5.52,100,36,9],[-.39,155,32,7]]){
 let p=[],ix=[],col=[]
 for(let i=0;i<100;i++)for(let j=0;j<9;j++){
 let u=i/99,t=j/8,a=(u-.5)*w,ht=(.82+.1*sin(u*42)+.13*sin(u*28)+.03*cos(u*103))*sin(pi*u)*h
 let z=d-t*ht*1.47+rand(-.85,.85),y=ht*(1-t**1.7)+rand(-.47,.47)-.48
 p.push(z*sin(az)+a*cos(az),y,-z*cos(az)+a*sin(az))
 let k=i*9+j;if(i*j)ix.push(k-10,k-1,k,k-10,k,k-9)
 let cc=C(pick([0x465c50,0x506148,0x52685b,0x435f54])).multiplyScalar(.7+t*.3);col.push(cc.r,cc.g,cc.b)
 }
 mesh(root,geo(p,ix,[],col),new T.MeshLambertMaterial({vertexColors:true,side:T.DoubleSide}),0,0,0,false)
}
const leafPos=[],leafInd=[],leafCol=[]
function blade(a,b,c,w,tone,light=.7){
 let v=V(...b).sub(V(...a)),r=V(-v.z,0,v.x).normalize().multiplyScalar(w),id=leafPos.length/3
 for(let [i,P] of [a,b,c].entries()){
 let color=C(tone).multiplyScalar(i===0?light:i===1?1:1.48)
 for(let side of [-1,0,1]){
 let q=V(...P).addScaledVector(r,side*(i===0?.26:i===2?.044:1))
 q.y+=side===0?w*.33:0;leafPos.push(q.x,q.y,q.z);leafCol.push(color.r,color.g,color.b)
 }
 }
 for(let j=0;j<2;j++)for(let i=0;i<2;i++){let k=id+j*3+i;leafInd.push(k,k+3,k+1,k+1,k+3,k+4)}
}
const bark=mat(0xb0a79f,'madeira'),rib=mat(0x705342,'madeira')
function palm(x,z,h,dx,dz,s){
 let base=areia(x,z)-.27
 const trunk=t=>[x+dx*(1-(1-t)**2)+.126*sin(t*4),base+t*h,z+t*dz+.134*sin(t*6)]
 let n=Math.floor(h/.135)
 for(let i=0;i<n;i++){let t=i/n,r=s*(.145+.127*Math.exp(-t*14)+.053*t*t)
 rod(root,i%4?bark:wood,trunk(t),trunk((i+1)/n),r*1.02,r*.986,12)
 rod(root,rib,trunk(t),trunk(t+.17/n),r*1.033,r*1.016,12)}
 let end=V(...trunk(1))
 block(x+dx*.2,z+dz*.1,.51,.5,base,base+h)
 for(let i=0;i<15;i++){let a=i*2.399,r=rand(.18,.39)*s
 ball(root,i%2?0x848328:0x9d842d,end.x+r*cos(a),end.y+rand(-.44,-.05),end.z+r*sin(a),.115*s,.16*s,.113*s)}
 for(let i=0;i<21;i++){
 let a=i*2.4+rand(-.16,.16),l=s*rand(2.55,3.74)*(i<4?.72:1),up=(1-i/19)*1.45+.25,drop=rand(.57,1.08)
 let f=V(cos(a),0,sin(a)),lat=V(-sin(a),0,cos(a))
 function spine(t){let q=end.clone().addScaledVector(f,l*t*(i<4?.61:1));q.y+=l*(up*t*.81-drop*t*t);return q}
 let tone=pick(i>17?[0x73752c,0x728434,0x988a38]:[0x496f22,0x749128,0x527d28,0x3a772b,0x70922b,0x345e26])
 for(let j=0;j<8;j++)rod(root,0x888337,spine(j/8).toArray(),spine((j+1)/8).toArray(),.037*(1-j/9)*s,.034*(1-j/9)*s,5)
 for(let k=0;k<35;k++)for(let side of [-1,1]){
 let t=.056+.914*(k+rand())/35,P=spine(t),len=(.25+.74*sin(t*pi)**.76)*s*rand(.77,1.14)
 let b=P.clone().addScaledVector(lat,side*len*.38).addScaledVector(f,len*.102)
 let c=P.clone().addScaledVector(lat,side*len*.69).addScaledVector(f,len*rand(.18,.55))
 b.y+=len*rand(-.14,.06);c.y-=len*rand(.31,.68)
 blade(P.toArray(),b.toArray(),c.toArray(),rand(.048,.087)*s,tone,.57)
 }
 }
}
for(let data of [[-6.4,10,8.3,-1.3,-1.3,1.27],[-6.84,11.05,6.32,1.55,-.75,.89],[6.76,10.5,9,1.78,-1.87,1.41],[6.3,9.4,7.2,-1.42,.3,1.07],[7.2,16.9,7.7,-.35,-2,1.05],[-8.3,17.7,8.5,-1.35,-.6,1.18],[-5,21.8,6.5,-1.6,-.2,1.23],[4.53,21.24,8.7,1.5,-.8,1.29]])palm(...data)
let greens=[0x627923,0x245936,0x4e7d36,0x749842,0x4a7634,0x839c37]
export function bush(x,y,z,h,n=19,flowers=false){
 let a=rand(0,6)
 for(let i=0;i<n;i++){
 a+=2.4;let l=rand(.45,1)*h,f=rand(.19,.93),r=l*f
 blade([x,y,z],[x+r*.406*cos(a),y+l*(1-.3*f),z+r*.406*sin(a)],[x+r*cos(a),y+l*(1.33-f*1.36),z+r*sin(a)],l*rand(.077,.18),pick(greens),.44)
 }
 if(flowers)for(let j=0;j<7;j++){let p=V(x+rand(-.4,.4)*h,y+rand(.6,1.23)*h,z+rand(-.4,.4)*h)
 rod(root,0x4d7728,[x,y,z],p.toArray(),.009)
 for(let k=0;k<5;k++)ball(root,k%2?0xfe5321:0xcf2713,p.x+.04*cos(1.256*k),p.y+rand(-.014,.014),p.z+.04*sin(1.256*k),.048,.03,.05)
 ball(root,0xffc418,p.x,p.y+.032,p.z,.022)}
}
export function pot(x,y,z,s,flowers=false){
 let p=group(root,x,y,z);p.scale.setScalar(s)
 let m=mat(pick([0xec9e70,0xffffff,0xffdcc0]),'barro')
 lathe(p,m,0,0,0,[[0,0],[.2,0],[.32,.41],[.345,.416],[.345,.50],[.28,.5],[.278,.41]])
 cyl(p,dark,0,.446,0,.282,.26,.04)
 ring(p,pale,0,.32,0,.295,.014,pi/2)
 bush(x,y+.46*s,z,.8*s,21,flowers)
}
for(let i=0;i<420;i++){
 let x=rand(-10,10),z=rand(4.5,26),t=praia(x,z)
 if(t>.98||t<.676||Math.abs(x)<1.66&&z<11)continue
 let y=areia(x,z)
 if(i%4===0){let r=rand(.14,.56);ball(root,mat(pick([0x918374,0xb9b2aa,0xafa19a]),'areia'),x,y-.078,z,r,r*.61,r*.87);if(r>.36)block(x,z,r*1.6,r*1.6,-1,y+r*.53)}
 else bush(x,y-.04,z,rand(.16,.82),13,i%15===0)
}
for(let side of [-1,1])for(let i=0;i<13;i++){let z=rand(7.2,10.54),x=side*rand(1.58,2.6);bush(x,areia(x,z)-.12,z,rand(.48,1.34),18,i%3===0)}
for(let i=0;i<250;i++){
 let x=rand(-8.8,8.8),z=rand(7,24),y=areia(x,z)
 if(y<0)continue
 let s=rand(.009,.057);ball(root,pick([0xab8966,0xffe4c8,0xb6a385]),x,y,z,s,s*.4,s*.76)
}
for(let i=0;i<140;i++){
 let x=rand(-9,9),z=rand(9,25)
 if(Math.abs(x)<2||praia(x,z)>.96)continue
 bush(x,areia(x,z)-.017,z,rand(.06,.23),8)
}
for(let side of [-1,1]){
 pot(side*1.68,H,5.92,.98,true);block(side*1.68,5.92,.53,.53,H,H+1)
 pot(side*4.95,H,-7.63,1.38);block(side*4.95,-7.63,.84,.84,H,H+1.52)
}
export function finishLeaves(){
 let m=new T.MeshStandardMaterial({vertexColors:true,side:T.DoubleSide,roughness:.87})
 let o=mesh(scene,geo(leafPos,leafInd,[],leafCol),m)
 const wave=shader=>{shader.uniforms.t=clock;shader.vertexShader='uniform float t;\n'+shader.vertexShader.replace('#include <begin_vertex>',`#include <begin_vertex>
 float sway=smoothstep(0.,8.,position.y);
 transformed.x+=sway*(.12*sin(t*1.31+position.x*.56+position.z*.42)+.05*sin(t*2.68+position.z*1.9));
 transformed.y+=sway*.089*sin(position.z*1.74+position.x*1.3+t*1.83);`)}
 m.onBeforeCompile=wave;o.customDepthMaterial=new T.MeshDepthMaterial({depthPacking:T.RGBADepthPacking,side:T.DoubleSide});o.customDepthMaterial.onBeforeCompile=wave
}

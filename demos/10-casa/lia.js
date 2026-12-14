import {T,scene,group,mesh,box,ball,cyl,rod,ring,tube,geo,paper,plane,batch,H,ground,material as mat,wood,dark,pale,teal,gold,metal,brass,chrom,lit,rand,pick,pi,sin,cos,linen,clock,V,clamp,lerp} from './base.js'
const skin=mat(0xa55935,'',.62),rosy=mat(0x893824,'',.59),lock=mat(0x21181a,'',.92),hair=mat(0x251a1a,'',.87),sandals=mat(0x71361e),rope=linen(0xf3d6a2),shirt=linen(0xffaf17),seam=linen(0xffdf89),denim=linen(0x6091a0),hem=linen(0x92bbbc),jeans=linen(0x47778b),jewel=mat(0x069898,'',.28)
export const lia=group(scene)
const body=group(lia),hip=group(body),spine=group(body),face=group(spine),bun=group(face)
function profile(p,m,rows,round=1,n=28){
 let a=[],ix=[],uv=[]
 let f=x=>Math.sign(x)*Math.abs(x)**round
 rows.forEach(([y,w,d,z=0,x=0],i)=>{
 for(let k=0;k<=n;k++){let u=k*2*pi/n
 a.push(x+f(sin(u))*w,y,z+f(cos(u))*d);uv.push(k/n,y*2.8)
 let j=i*(n+1)+k
 if(i*k)ix.push(j-n-2,j-n-1,j,j-n-2,j,j-1)
 }})
 return mesh(p,geo(a,ix,uv),m)
}
// Ombros, tronco, costas e decote
profile(spine,skin,[[.043,.148,.103],[.11,.142,.1],[.191,.124,.084],[.267,.139,.093],[.349,.156,.103,-.008],[.404,.17,.099,-.008],[.456,.166,.09],[.469,.14,.083],[.492,.081,.068],[.506,.06,.051],[.585,.054,.054,-.012],[.603,.055,.05,-.011]])
profile(spine,shirt,[[.128,.146,.106],[.135,.148,.109],[.169,.143,.102],[.211,.139,.1],[.254,.149,.107],[.304,.159,.114,-.006],[.356,.17,.13,-.023],[.382,.165,.127,-.024],[.405,.161,.108,-.022],[.407,.161,.109,-.013]],.882)
profile(spine,seam,[[.126,.147,.107],[.134,.15,.11]],.882)
for(let s of [-1,1]){
 let a=[],idx=[],uv=[]
 for(let [j,[y,z,x,width]] of [[.387,.086,.089,.113],[.428,.084,.111,.088],[.465,.069,.121,.078],[.48,.039,.121,.071],[.484,-.008,.125,.076],[.476,-.062,.12,.077],[.441,-.093,.111,.084],[.397,-.123,.081,.121],[.366,-.146,.06,.099]].entries()){
 for(let k=0;k<=6;k++){let q=k/6-.5
 a.push(s*(x+q*width),y+.006*cos(q*pi),z-.009*(q+.5));uv.push(k/6,j/8)
 if(k*j){let i=j*7+k;idx.push(i-8,i-7,i,i-8,i,i-1)}
 }}
 mesh(spine,geo(a,idx,uv),mat(0xffaf17,'linho',.85,0,{side:T.DoubleSide}))
 tube(spine,seam,[[s*.023,.402,.089],[s*.068,.451,.087],[s*.082,.481,.05],[s*.082,.489,-.019],[s*.067,.449,-.091],[s*.016,.403,-.137]],.0057)
 tube(spine,brass,[[0,.453,.098],[s*.064,.496,.04],[s*.067,.499,-.036],[0,.397,-.146]],.0034)
}
tube(spine,seam,[[-.06,.425,.092],[0,.408,.091],[.06,.425,.092]],.006)
const stamp=paper(512,512,(c,w,h)=>{
 c.strokeStyle=c.fillStyle='#fff2ca';c.lineWidth=13;c.beginPath();c.arc(256,275,99,0,pi,true);c.fill()
 for(let j=0;j<11;j++){let a=j*pi/10;c.beginPath();c.moveTo(256+124*cos(a),275-124*sin(a));c.lineTo(256+182*cos(a),275-182*sin(a));c.stroke()}
 for(let j=0;j<3;j++){c.beginPath();for(let i=49;i<=463;i++)c.lineTo(i,316+j*39+11*sin(i*.05+j));c.stroke()}
})
let logo=plane(spine,stamp,0,.29,.114,.178,.178)
let L=new T.PlaneGeometry(.18,.18,24,12),A=L.attributes.position
for(let i=0;i<A.count;i++)A.setZ(i,-1.72*A.getX(i)**2-.71*A.getY(i)**2)
L.computeVertexNormals();logo.geometry=L;logo.castShadow=false
// Cós e bolsos costurados
profile(hip,denim,[[-.066,.153,.106,.011],[-.031,.188,.128,.015],[.025,.19,.135,.015],[.079,.179,.126,.011],[.128,.152,.105],[.146,.148,.103]],.85)
profile(hip,jeans,[[.109,.165,.118,.004],[.141,.152,.108]],.85)
for(let s of [-1,1]){
 box(hip,denim,s*.084,.127,.098,.016,.046,.014).rotation.y=s*.4
 let q=group(hip,s*.085,0,.133,s*.384)
 let pocket=mesh(q,geo([-.055,.084,.006,-.055,.004,.011,0,-.022,.016,.055,.005,.01,.055,.084,.005],[0,1,2,0,2,3,0,3,4],[0,1,0,.2,.5,0,1,.2,1,1]),jeans)
 tube(q,hem,[[-.052,.08,.01],[-.05,.006,.014],[0,-.021,.018],[.05,.007,.014],[.052,.08,.009]],.0023)
 rod(q,hem,[-.052,.068,.011],[.052,.068,.011],.0021)
}
face.position.set(0,.556,-.015)
profile(face,skin,[[-.027,.021,.033,-.052],[-.016,.047,.055,-.036],[.01,.066,.07,-.022],[.052,.084,.093,-.01],[.102,.085,.098],[.139,.078,.088],[.177,.065,.075],[.198,.015,.026]])
ball(face,skin,0,.043,-.102,.014,.016,.019)
ball(face,rosy,0,.011,-.093,.026,.006,.005)
for(let s of [-1,1]){
 ball(face,skin,s*.084,.062,0,.014,.026,.016)
 ball(face,brass,s*.091,.041,.004,.008)
 ring(face,brass,s*.096,.004,.003,.036,.0048,0,s*.725)
 ball(face,0xfff3dc,s*.034,.068,-.095,.016,.007,.005);ball(face,lock,s*.034,.068,-.1,.007,.007,.005)
 tube(face,lock,[[s*.016,.081,-.099],[s*.036,.083,-.097],[s*.058,.08,-.084]],.0039)
}
ball(face,hair,0,.129,.025,.099,.112,.115)
ball(face,hair,0,.075,.056,.088,.079,.082)
for(let j=0;j<45;j++){
 let a=j*2.4;ball(face,pick([lock,hair]),.081*cos(a),rand(.076,.174),.03+.086*sin(a),.018,.041,.019)
}
let wrap=ring(face,shirt,0,.15,.022,.102,.02,pi*.5-.415);wrap.scale.set(.99,1.137,1.14)
ring(face,seam,0,.154,.021,.111,.007,pi*.5-.415).scale.y=1.119
bun.position.set(.002,.232,.097)
ball(bun,lock,0,0,0,.121,.11,.117)
for(let i=0;i<150;i++){
 let t=i*2.39996,v=(i/149-.5)*2,r=Math.sqrt(1-v*v),s=rand(.021,.042)
 ball(bun,pick([hair,lock,0x2c1e1a]),.101*r*cos(t),.092*v,.105*r*sin(t),s,s*rand(.82,1.21),s)
}
ball(face,shirt,.08,.173,.107,.038,.025,.026)
for(let i of [-1,1])ball(face,shirt,.093,.177+i*.03,.131,.023,.032,.048).rotation.x=i*.878
batch(bun)
let limbs=[]
for(let s of [-1,1]){
 let thigh=group(body),calf=group(thigh,0,-.424,0),foot=group(calf,0,-.414,0)
 profile(thigh,skin,[[-.464,.031,.035],[-.445,.05,.05],[-.402,.058,.059],[-.374,.06,.064],[-.294,.072,.077,-.002],[-.221,.082,.091],[-.127,.09,.104,.006],[-.065,.09,.112,.006],[.012,.077,.087]])
 profile(thigh,denim,[[-.169,.097,.121,.009],[-.142,.098,.119,.007],[-.079,.099,.121,.01],[-.038,.101,.13,.014],[.027,.091,.124,.012],[.054,.068,.101]],.864)
 profile(thigh,hem,[[-.17,.103,.124,.01],[-.14,.103,.125,.01]],.87)
 profile(calf,skin,[[-.427,.023,.026],[-.401,.034,.04],[-.35,.031,.041,.002],[-.274,.039,.048,.008],[-.171,.058,.069,.016],[-.105,.056,.066,.013],[-.062,.05,.055,.005],[0,.055,.055],[.034,.041,.044]])
 ball(calf,skin,0,0,-.011,.053,.056,.053)
 ball(foot,skin,0,-.023,-.027,.044,.048,.095)
 ball(foot,skin,0,-.044,-.105,.051,.025,.081)
 ball(foot,sandals,0,-.067,-.061,.058,.014,.138)
 tube(foot,sandals,[[-.05,-.061,-.105],[0,-.009,-.086],[.05,-.061,-.105]],.012)
 ring(foot,sandals,0,-.006,0,.042,.009,pi/2)
 rod(foot,sandals,[0,0,-.04],[0,-.019,-.122],.008)
 let arm=group(spine,s*.174,.412,.001),fore=group(arm,0,-.282,0),hand=group(fore,0,-.243,0)
 profile(arm,skin,[[-.313,.024,.028],[-.276,.038,.04],[-.221,.04,.043],[-.118,.05,.054],[-.051,.054,.055],[.003,.051,.054],[.04,.036,.038,0,-s*.015],[.054,.012,.019,0,-s*.021]])
 ball(fore,skin,0,-.005,0,.038,.039,.04)
 profile(fore,skin,[[-.265,.021,.024],[-.226,.024,.029],[-.164,.028,.034],[-.082,.04,.044],[-.033,.039,.043],[0,.036,.036]])
 for(let i=0;i<(s>0?5:2);i++)ring(fore,i%2?jewel:brass,0,-.213+i*.009,0,.032+i*.001,.005,pi/2)
 ball(hand,skin,0,-.036,0,.027,.061,.038)
 for(let i=-1;i<=2;i++)ball(hand,skin,-s*.009,-.094,i*.014,.011,.04-i*i*.002,.011).rotation.z=-s*.265
 ball(hand,skin,-s*.006,-.042,-.037,.014,.039,.014).rotation.x=.465
 limbs.push({s,thigh,calf,foot,arm,fore,hand})
}
let phase=0,blend=0,stride=.6,lastContact=-1
const lenA=.424,lenB=.414
export function animate(dt,v,dist,floor,reach,look){
 const t=clock.value
 blend=lerp(blend,clamp(v/.77),1-Math.exp(-dt*13))
 const z=lia.position.z,dir=cos(lia.rotation.y)>0?1:-1
 const stair=z>6.53&&z<10.78&&Math.abs(lia.position.x)<1.17
 const onSteps=stair?clamp((10.78-z)/.32)*clamp((z-6.53)/.28)*clamp((Math.abs(cos(lia.rotation.y))-.66)/.28):0
 // Uma passada leva a um apoio no centro da tábua de 36 cm. O outro pé vence dois espelhos.
 const progress=(dir>0?10.46-z:z-6.74)/.36
 const tread=Math.floor(progress),f=progress-tread
 const top=k=>ground+.18*clamp(dir>0?k+1:10-k,0,10)
 stride=lerp(stride,stair?.36:clamp(.36+v*.182,.4,.817),1-Math.exp(-dt*8))
 let prev=phase
 phase+=dist/(stride*2)
 let align=progress*.5-phase
 const ph=phase+onSteps*(align-Math.round(align))
 let a=2*pi*ph,rock=sin(a)*blend,twist=cos(a)*blend
 let h=.907-.035*blend-.025*cos(a*2)*blend-.082*blend*onSteps+.003*sin(t*2.2)
 body.position.set(.026*rock,h,0)
 hip.rotation.set(0,-.108*twist,-.052*rock)
 spine.rotation.set(-.051*blend-.065*onSteps*blend+.009*sin(t*2.1),.123*twist-reach*.2,.038*rock)
 face.rotation.set(.044*blend+.021*sin(t*1.82),look-.11*twist+.044*sin(t*1.385),-.021*rock)
 bun.rotation.x=.09*sin(a*2+.3)*blend+.032*cos(2*t)
 for(let {s,thigh,calf,foot,arm,fore,hand} of limbs){
 let u=(phase+(s>0?.5:0))%1,contact=.515,ratio=(u-contact)/(1-contact)
 let vz=(u<contact?2*u-contact:contact*cos(pi*ratio))*stride*blend
 let lift=u<contact?0:Math.pow(Math.max(0,sin(pi*ratio)),1.45)*(.145+.046*cos(pi*ratio)+(stair?.10:0))*blend
 let x=s*.094,dx=cos(lia.rotation.y)*x+sin(lia.rotation.y)*vz,dz=-sin(lia.rotation.y)*x+cos(lia.rotation.y)*vz
 let terrain=floor(lia.position.x+dx,lia.position.z+dz,true)-lia.position.y
 if(onSteps>.001){
 const hold=((tread%2+2)%2)===(s>0?1:0)
 const q=f*f*(3-2*f)
 let move=hold?(.36*f-.18):(.18+.36*f-.72*q)
 let groundY=hold?top(tread):lerp(top(tread-1),top(tread+1),q)
 let arc=hold?0:.211*sin(pi*f)**1.28
 vz=lerp(vz,move*blend,onSteps)
 terrain=lerp(terrain,groundY-lia.position.y,onSteps*blend)
 lift=lerp(lift,arc*blend,onSteps)
 }
 let dy=h-.078-lift-clamp(terrain,-.24,.24),L=clamp(Math.hypot(dy,vz),.16,lenA+lenB-.0001)
 let knee=pi-Math.acos(clamp((lenA**2+lenB**2-L*L)/(2*lenA*lenB),-1,1))
 let upper=Math.atan2(-vz,dy)+Math.acos(clamp((lenA**2+L*L-lenB**2)/(2*lenA*L),-1,1))
 thigh.position.set(s*.096,0,0);thigh.rotation.set(upper,0,-.031*s);calf.rotation.x=-knee;foot.rotation.x=knee-upper-(lift*.92)+.04*twist*s
 let armReach=s*reach>0?Math.abs(reach):0
 arm.rotation.set(s*.413*twist-.093+.022*cos(t*2.1)+armReach*1.05,-s*armReach*.407,s*(.13+.044*blend+.02*cos(a+.36)))
 fore.rotation.x=.28+.075*blend-.147*twist*s+armReach*.26
 hand.rotation.set(.036,-s*.18,-s*.07)
 }
 const tapped=tread!==lastContact&&dist>.00001
 lastContact=tread
 return onSteps>.5?tapped:Math.floor(phase*2)>Math.floor(prev*2)
}

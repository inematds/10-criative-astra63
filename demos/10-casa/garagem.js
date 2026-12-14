import {T,root,group,mesh,box,ball,cyl,rod,ring,tube,lathe,geo,paper,plane,block,ground,material as mat,wood,dark,pale,teal,gold,metal,brass,chrom,rubber,lit,rand,pick,pi,sin,cos,V} from './base.js'
const paint=mat(0xc14122,'',.33,.29),cream=mat(0xf7e7ba,'',.31,.12),leather=mat(0x7e4023,'',.8),glass=mat(0x254549,'',.12,.44),light=mat(0xffebbb,'',.19,.18,{emissive:0xffc77e,emissiveIntensity:.12})
let car=group(root,-4.17,ground-.005,13.18,.71)
block(-4.17,13.18,1.95,4.55,ground-.16,ground+1.67,.71)
function shell(p,m,rows){
 let pts=[],ix=[],uv=[],n=48
 let pow=x=>Math.sign(x)*Math.abs(x)**.39
 rows.forEach(([y,w,l,z=0],j)=>{for(let k=0;k<n;k++){
 let a=k*2*pi/n;pts.push(w*pow(sin(a)),y,z+l*pow(cos(a)));uv.push(k/n,j/rows.length)
 let i=j*n+k,b=j*n+(k+1)%n
 if(j)ix.push(i-n,b-n,b,i-n,b,i)
 }})
 return mesh(p,geo(pts,ix,uv),m)
}
shell(car,paint,[[.25,.73,1.93],[.31,.85,2.03],[.5,.908,2.12],[.85,.934,2.125],[.965,.9,2.079],[1.03,.823,1.97],[1.049,0,0]])
shell(car,glass,[[1.01,.837,1.397,-.27],[1.16,.814,1.32,-.275],[1.462,.718,1.079,-.269],[1.523,.684,.945,-.255]])
shell(car,cream,[[1.465,.738,1.091,-.27],[1.497,.767,1.14,-.265],[1.54,.72,1.099,-.265],[1.589,.591,.956,-.262],[1.64,0,0,-.26]])
shell(car,chrom,[[1.01,.852,1.408,-.27],[1.041,.852,1.408,-.27]])
box(car,rubber,0,.27,0,1.44,.18,3.8)
for(let s of [-1,1]){
 for(let z of [-1.367,1.36]){
 let w=group(car,s*.906,.365,z)
 ring(w,rubber,0,0,0,.284,.094,0,pi/2,40)
 cyl(w,rubber,0,0,0,.266,.266,.17,36).rotation.z=pi/2
 ring(w,cream,s*.089,0,0,.248,.034,0,pi/2)
 ball(w,chrom,s*.099,0,0,.066,.185,.185);ring(w,metal,s*.12,0,0,.185,.012,0,pi/2)
 ball(w,paint,s*.161,0,0,.014,.07,.07)
 let path=Array.from({length:15},(_,i)=>[s*.925,.356+.434*sin(i*pi/14),z+.465*cos(i*pi/14)])
 tube(car,paint,path,.041);tube(car,chrom,path.map(([x,y,z])=>[x+s*.036,y,z]),.016)
 }
 for(let z of [-.42,-1.35,.80])rod(car,cream,[s*.808,1.02,z],[s*.714,1.497,z*.804-.038],z===-.42?.044:.061)
 rod(car,chrom,[s*.939,.855,-1.77],[s*.939,.855,1.767],.018)
 for(let z of [-.5,.22])box(car,chrom,s*.953,.932,z,.04,.04,.178)
 for(let z of [-.66,.66])box(car,metal,s*.924,.607,z,.01,.464,.009)
 rod(car,chrom,[s*.833,1,.54],[s*1.063,1.182,.679],.022)
 ball(car,chrom,s*1.064,1.182,.682,.12,.075,.042)
 ball(car,paint,s*.672,.82,1.72,.211,.203,.433)
 for(let [r,z,m] of [[.168,2.155,chrom],[.141,2.188,metal],[.124,2.20,light]])ball(car,m,s*.663,.816,z,r,r,.055)
 ball(car,0xff9725,s*.734,.57,2.094,.078,.042,.037)
 box(car,0x9d140d,s*.684,.774,-2.051,.226,.145,.1)
 let a=s*2.135
 tube(car,chrom,[[-.916,.445,.871*a],[-.832,.445,a],[-.564,.445,a*1.029],[.564,.445,a*1.029],[.832,.445,a],[.916,.445,.871*a]],.068,32)
}
box(car,metal,0,.739,2.122,.864,.306,.034)
for(let i=-3;i<=3;i++)box(car,chrom,0,.741+i*.043,2.147,.89-.01*Math.abs(i),.017,.024)
box(car,chrom,0,1.056,1.49,.028,.015,.864)
box(car,cream,0,.445,2.254,.426,.128,.017)
for(let x of [-.584,.584])box(car,chrom,x,1.681,-.27,.043,.064,1.6)
for(let z of [-.94,.39]){box(car,chrom,0,1.672,z,1.41,.052,.054)
 for(let x of [-.681,.681])rod(car,chrom,[x,1.5,z],[x,1.7,z],.018)}
for(let z=-.94;z<.45;z+=.17)box(car,wood,0,1.705,z,1.16,.032,.131)
// Motocicleta de estrada
let bike=group(root,3.24,ground,12.76,-.96);block(3.24,12.76,.95,2.35,ground-.2,ground+1.37,-.96)
bike.rotation.z=.106
const blue=mat(0x126063,'',.31,.44)
for(let s of [-1,1]){
 let w=group(bike,0,.336,.774*s)
 ring(w,rubber,0,0,0,.274,.068,0,pi/2)
 ring(w,chrom,0,0,0,.223,.021,0,pi/2)
 cyl(w,metal,0,0,0,.076,.076,.232).rotation.z=pi/2
 for(let j=0;j<24;j++)rod(w,chrom,[j%2?.04:-.04,0,0],[0,.219*cos(j*pi/12),.219*sin(j*pi/12)],.0047)
 for(let x of [-.043,.043])tube(w,blue,Array.from({length:11},(_,j)=>[x,.36*cos(j*.23-1.15),.36*sin(j*.23-1.15)]),.046)
 for(let [a,b,m,r] of [
 [[s*.105,.343,.77],[s*.105,1.154,.431],chrom,.029],[[s*.109,.33,.77],[s*.109,.643,.635],metal,.042],
 [[s*.105,.344,-.776],[s*.105,.303,.05],metal,.036],[[s*.13,.34,-.77],[s*.13,.784,-.457],chrom,.03],
 [[s*.097,.327,.04],[s*.076,.844,.369],metal,.024],[[s*.105,.32,-.1],[s*.113,.76,-.546],metal,.031],
 [[s*.147,.224,-.094],[s*.147,.314,-1.009],chrom,.057],[[s*.323,1.214,.389],[s*.39,1.423,.405],metal,.013]])rod(bike,m,a,b,r)
 ball(bike,chrom,s*.396,1.433,.414,.071,.056,.035)
 tube(bike,chrom,[[s*.14,.46,.17],[s*.172,.28,.148],[s*.147,.224,-.12]],.032)
 rod(bike,rubber,[s*.24,1.218,.374],[s*.42,1.218,.31],.027)
 ball(bike,0xff9723,s*.19,.905,.605,.046,.042,.046)
}
box(bike,metal,0,.422,-.023,.348,.33,.461)
for(let j=0;j<7;j++)box(bike,chrom,0,.51+.027*j,.01,.366,.013,.226)
ball(bike,blue,0,.854,.146,.221,.175,.32)
ball(bike,leather,0,.789,-.471,.191,.09,.422)
box(bike,leather,0,.775,-.486,.354,.078,.683)
ball(bike,metal,0,1.015,.598,.156,.153,.157);ball(bike,light,0,1.016,.699,.13,.13,.067);ring(bike,chrom,0,1.016,.705,.125,.014)
tube(bike,chrom,[[-.32,1.22,.378],[-.08,1.105,.394],[.08,1.105,.394],[.32,1.22,.378]],.022)
rod(bike,metal,[0,.359,-.227],[-.297,0,-.31],.019)
box(bike,0xb1230d,0,.764,-.94,.17,.079,.075)
export const surfaces=[glass,paint,chrom,cream,blue,light]

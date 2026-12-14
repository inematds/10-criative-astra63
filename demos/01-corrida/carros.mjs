import * as T from './assets/three.module.min.js';
import {V,TAU,clamp,randomizer,at,basis} from './pista.mjs';
import {Batch,solid,luminous,diffuse,flat,paint,transform,label} from './geometria.mjs';
export const equipes=[
 ['AURIVA',0xffbe04,0x111821,0x19e4e6],['VÉLORA',0x00e9e4,0x042147,0xff6634],
 ['RUBRA',0xf82b25,0x200f26,0xffe7cc],['ÓRIVA',0xeaf2f7,0x073590,0xfd3020],
 ['ÍON',0x8b48ed,0x1c112c,0xff51c1],['SOLARO',0xf35b1a,0x19242d,0xffffff],
 ['LÚMEN',0x89e723,0x002f2e,0x13ef92],['OCÉLIA',0x1776ef,0x0e1541,0x9ad3ff]
];
const lacquer=new T.MeshPhongMaterial({vertexColors:true,specular:0x666666,shininess:56,side:T.DoubleSide});
lacquer.onBeforeCompile=s=>{
 s.fragmentShader=s.fragmentShader.replace('#include <opaque_fragment>',`
 float f=1.-max(0.,dot(normalize(vViewPosition),normal));
 vec3 refl=inverseTransformDirection(reflect(-normalize(vViewPosition),normal),viewMatrix);
 float line=smoothstep(.03,.08,refl.y)-smoothstep(.12,.38,refl.y);
 outgoingLight+=vec3(.72,.84,.97)*(.18*pow(f,2.)+.09*line+.063*smoothstep(.25,1.,refl.y));
 #include <opaque_fragment>`)
};
const tireMat=new T.MeshPhongMaterial({vertexColors:true,specular:0x272727,shininess:16,side:T.DoubleSide});
const glass=new T.MeshPhongMaterial({vertexColors:true,specular:0xfcffff,shininess:27,side:T.DoubleSide});
const black=0x11141a,graphite=0x202530,chrome=0x798391,light=0xffffff;
function loft(b,c,lines,mat=lacquer){
 // Seções transversais da carenagem [comprimento, meia largura, base, topo, centro]
 const g=new T.BufferGeometry(),p=[],idx=[],n=16;
 for(let i=0;i<lines.length;i++){
  let [z,w,h,H,x=0]=lines[i];
  for(let j=0;j<n;j++){
   const a=j*TAU/n,curved=x=>Math.sign(x)*Math.pow(Math.abs(x),.62);
   p.push(x+curved(Math.cos(a))*w,(H+h)*.5+curved(Math.sin(a))*(H-h)*.5,z);
   if(i>0){let k=i*n+j,l=i*n+(j+1)%n;idx.push(k-n,l-n,l,k-n,l,k)}
  }
 }
 for(let j=1;j<n-1;j++){
  let end=(lines.length-1)*n;idx.push(0,j+1,j,end,end+j,end+j+1)
 }
 g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setIndex(idx);g.computeVertexNormals();b.add(g,c,mat)
}
const blob=flat({map:paint(256,512,(ctx,w,h)=>{
 let g=ctx.createRadialGradient(w/2,h/2,15,w/2,h/2,127);
 g.addColorStop(0,'rgba(4,6,10,0.9)');g.addColorStop(.7,'rgba(4,6,10,.65)');g.addColorStop(1,'rgba(4,6,10,0)');
 ctx.scale(1,2);ctx.translate(0,-128);ctx.fillStyle=g;ctx.fillRect(0,0,w,h)
}),transparent:true,depthWrite:false});
const tireCache=new Map();
function wheels(front,k,hq){
 const key=String(front)+k+hq;
 if(tireCache.has(key))return tireCache.get(key).clone();
 const b=new Batch(),r=front?.428:.47,w=front?.184:.237,N=hq?64:24;
 const profile=[[.54,-.93],[.69,-.99],[.89,-1],[.943,-.976],[.98,-.913],[.998,-.80],[1,-.54],[1.001,0],[1,.54],[.998,.8],[.98,.913],[.943,.976],[.89,1],[.69,.99],[.54,.93]];
 let geo=new T.LatheGeometry(profile.map(([y,x])=>new T.Vector2(r*y,w*x)),N);geo.rotateZ(Math.PI/2);
 b.add(geo,0x28282e,tireMat);
 if(hq)for(let q of [-.65,-.36,.02,.37,.65]){
  b.add(new T.TorusGeometry(r*.997,.00245,5,64),q==.02?0x38383c:0x1c1c22,tireMat,transform(w*q,0,0,0,Math.PI/2,0))
 }
 b.tube(black,[-w,0,0],[w,0,0],r*.62,r*.62,N);
 for(let side of [-1,1]){
  function ring(rad,width,c,x){
   b.add(new T.TorusGeometry(r*rad,width,6,N),c,tireMat,transform(w*x*side,0,0,0,Math.PI/2,0))
  }
  ring(.798,.014,0xffbc21,1.002);ring(.685,.005,0x74727a,1.003);
  ring(.604,.015,chrome,1.012);
  if(hq){
   for(let j=0;j<10;j++){
    const a=j*TAU/10;
    b.box(0x32343b,w*side*1.012,Math.cos(a)*.164,Math.sin(a)*.164,.03,.214,.045,glass,a,0,0);
   }
   b.tube(0x888e95,[side*w,0,0],[side*(w+.037),0,0],.088,.072,16);
   b.tube(0xcd4512,[side*w,0,0],[side*(w+.048),0,0],.045,.045,8);
  }
 }
 const group=b.flush(new T.Group());tireCache.set(key,group);return group
}
export function carro(id){
 const [nome,c,d,accent]=equipes[id], j=id==0;
 const b=new Batch(),a=new T.Group();
 const decal=label(nome,'#'+c.toString(16).padStart(6,'0'),[0,1,3,6].includes(id)?'#101520':'#fffaf1',5.98);
 const numero=label(j?'27':String(31+id*6),'#141b25','#feffff',1.28);
 b.box(black,0,.178,-.1,1.66,.102,3.75);b.box(graphite,0,.237,.19,1.85,.079,2.51);
 loft(b,c,[[-2.77,.094,.26,.39],[-2.58,.153,.3,.47],[-1.63,.268,.41,.629],[-.91,.332,.29,.78],[-.4,.418,.273,.792],[.58,.37,.239,.79],[1.82,.18,.28,.59]]);
 loft(b,d,[[-2.768,.057,.375,.397],[-1.48,.09,.58,.675],[-.92,.14,.7,.80],[-.73,.187,.73,.81]]);
 b.oval(black,0,.767,-.26,.348,.091,.575);
 // Capacete, viseira, arco de proteção e tomada de ar
 b.tube(0xff5222,[0,.73,-.116],[0,.916,-.116],.187,.207,16,lacquer);
 b.oval(0xf8f9f0,0,.941,-.112,.203,.195,.214,lacquer,20);
 b.oval(0x073b51,0,.964,-.179,.208,.099,.2,glass,16);
 b.tube(accent,[0,1.086,-.113],[0,1.117,-.113],.143,.09,16,lacquer);
 b.tube(d,[0,.76,-.76],[0,1.085,-.657],.038,.031);
 for(let k of [-1,1]){
  let ps=[[0,1.085,-.657],[k*.232,1.07,-.559],[k*.318,1.018,-.366],[k*.326,.98,-.11],[k*.33,.785,.15]];
  for(let i=1;i<ps.length;i++)b.tube(d,ps[i-1],ps[i],.039,.039,10,lacquer);
 }
 loft(b,c,[[.17,.21,.51,1.22],[.32,.243,.45,1.33],[.61,.194,.37,1.25],[1.3,.149,.36,.946],[1.98,.094,.33,.714]]);
 loft(b,d,[[.169,.126,1.021,1.20],[.268,.133,1.019,1.301],[.48,.095,1.17,1.322],[1.1,.052,.918,1.076],[1.95,.051,.62,.749]]);
 b.quad(c,[0,.76,1.83],[0,.93,1.83],[0,1.29,.48],[0,1.15,.48]);
 b.quad(light,[-.146,.843,-.88],[.146,.843,-.88],[.146,.743,-1.23],[-.146,.743,-1.23],numero);
 for(let k of [-1,1]){
  // Pontões laterais, dutos e painéis de arrefecimento
  loft(b,c,[[-.764,.21,.39,.657,k*.559],[-.51,.269,.294,.727,k*.579],[.245,.259,.286,.711,k*.558],[1.05,.205,.28,.541,k*.423],[1.62,.12,.27,.406,k*.283]]);
  b.box(black,k*.567,.522,-.769,.366,.192,.025);
  b.box(d,k*.85,.295,-.113,.07,.128,1.71,lacquer);
  b.box(accent,k*.89,.29,-.113,.018,.062,1.72,luminous);
  for(let i=0;i<8;i++)b.box(d,k*(.598-.017*i),.713-i*.011,-.062+i*.061,.25,.014,.031,solid,.11,0,-.083*k);
  b.tube(d,[k*.339,.74,-.675],[k*.65,.839,-.718],.02);
  b.box(c,k*.686,.864,-.72,.212,.11,.129,lacquer);b.box(chrome,k*.686,.864,-.651,.194,.082,.023,glass);
  for(let front of [true,false]){
   const z=front?-1.68:1.64;
   for(let h of [.32,.571])for(let o of [-1,1]){
    b.tube(0x161a20,[k*.164,h+(h<.5?-.09:.121),z+o*.464],[k*.928,h,z],.038,.03,8,glass)
   }
   b.tube(0x4e5862,[k*.156,.712,z-.21],[k*.82,.281,z],.03);
   b.tube(0x1d2026,[k*.15,.436,z],[k*1.048,.436,z],.054);
   let tire=wheels(front,k,j);tire.position.set(k*.975,front?.425:.464,z);a.add(tire);
  }
  // Asa dianteira e aletas
  b.box(d,k*.62,.184,-2.542,1.153,.062,.559,solid,.114);
  b.box(c,k*.623,.261,-2.484,1.098,.067,.292,lacquer,.26);
  b.box(accent,k*.638,.339,-2.407,1.068,.043,.165,lacquer,.37);
  b.box(d,k*1.157,.28,-2.517,.06,.362,.665);
  b.box(c,k*1.158,.47,-2.511,.077,.053,.663,lacquer);
  b.box(black,k*.22,.684,2.006,.044,.793,.168,glass,.22);
  b.box(black,k*.232,.797,1.939,.079,.137,.46);
  // Laterais da asa traseira
  b.box(d,k*.874,.951,2.044,.055,.686,.728,lacquer);
  b.box(c,k*.879,1.269,2.044,.073,.09,.747,lacquer);
  b.box(accent,k*.881,1.165,2.052,.077,.034,.725,luminous);
  b.box(0x212527,k*.802,.736,2.092,.117,.059,.42);
 }
 b.box(d,0,1.017,2,1.74,.108,.548,lacquer,-.163);
 b.box(c,0,1.134,2.124,1.739,.106,.362,lacquer,-.441);
 b.box(0xffd448,0,1.272,2.319,1.72,.029,.051,solid);
 b.quad(light,[-.855,.984,2.329],[.855,.984,2.329],[.855,1.288,2.42],[-.855,1.288,2.42],decal);
 b.box(black,0,.34,1.947,1.37,.318,.51);
 for(let i=-4;i<=4;i++)b.box(0x161920,i*.153,.221,2.161,.029,.222,.44,solid,-.09);
 b.box(0x454956,0,.444,2.225,1.432,.041,.209);
 b.tube(0x736759,[0,.645,1.93],[0,.652,2.3],.127,.108,16,glass);
 b.tube(0x0d0d12,[0,.653,2.3],[0,.653,2.305],.089,.089,16);
 b.box(0x050507,0,.358,2.35,.244,.283,.06);
 for(let x=-1;x<=1;x++)for(let i=0;i<4;i++)b.box(0xff2010,.061*x,.275+.053*i,2.387,.046,.039,.013,luminous);
 b.flush(a);
 const shadow=new T.Mesh(new T.PlaneGeometry(3.74,6.45),blob);shadow.rotation.x=-Math.PI/2;shadow.position.y=.054;a.add(shadow);
 const root=new T.Group();root.add(a);
 root.userData.body=a;
 return root;
}
export function place(obj,p){
 let m=basis(p.s,p.x,.006);obj.position.setFromMatrixPosition(m);obj.quaternion.setFromRotationMatrix(m);
 obj.userData.body.rotation.y=-(p.yaw||0)-(p.slip||0);
 obj.userData.body.rotation.z=clamp(-(p.slip||0)*.085,-.034,.034)
}

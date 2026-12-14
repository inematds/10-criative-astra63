import * as T from './assets/three.module.min.js';
import {V,TAU} from './pista.mjs';
export const manager=new T.LoadingManager();
const loader=new T.TextureLoader(manager);
export function texture(name,repeat=1){
 let tex=loader.load('./assets/'+name+'.jpg');
 tex.colorSpace=T.SRGBColorSpace;tex.wrapS=tex.wrapT=T.RepeatWrapping;tex.anisotropy=8;tex.repeat.set(repeat,repeat);
 return tex
}
export function paint(w,h,fn){
 const canvas=document.createElement('canvas');canvas.width=w;canvas.height=h;
 fn(canvas.getContext('2d'),w,h);
 const tex=new T.CanvasTexture(canvas);tex.colorSpace=T.SRGBColorSpace;tex.anisotropy=8;
 return tex;
}
export const diffuse=(options={})=>new T.MeshLambertMaterial({vertexColors:true,side:T.DoubleSide,...options});
export const flat=(options={})=>new T.MeshBasicMaterial({vertexColors:true,side:T.DoubleSide,...options});
export const solid=diffuse(),luminous=flat();
const white=new T.Color('white'), boxGeo=new T.BoxGeometry(), shapes=new Map(),Y=new V(0,1,0);
function cached(key,make){if(!shapes.has(key))shapes.set(key,make());return shapes.get(key)}
function segment(a,b,ra,rb,n){
 const dv=b.clone().sub(a),mid=a.clone().lerp(b,.5);
 let ratio=rb/ra;
 const g=cached('c'+n+'_'+ratio,()=>new T.CylinderGeometry(ratio,1,1,n));
 return [g,new T.Matrix4().compose(mid,new T.Quaternion().setFromUnitVectors(Y,dv.clone().normalize()),new V(ra,dv.length(),ra))];
}
export function transform(x,y,z,rx=0,ry=0,rz=0){
 return new T.Matrix4().makeRotationFromEuler(new T.Euler(rx,ry,rz,'YXZ')).setPosition(x,y,z);
}
export class Batch {
 constructor(cell=0){this.cell=cell;this.base=new T.Matrix4();this.groups=new Map();this.shadow=true}
 set(matrix){this.base=matrix||new T.Matrix4();return this}
 group(mat,xyz){
  const key=mat.id+':'+this.shadow+':'+(this.cell?Math.round(xyz.x/this.cell)+'_'+Math.round(xyz.z/this.cell):'local');
  let g=this.groups.get(key);if(!g)this.groups.set(key,g={p:[],n:[],c:[],uv:[],idx:[],mat,shadow:this.shadow});
  return g;
 }
 add(geo,c,mat=solid,matrix=new T.Matrix4()){
  const M=this.base.clone().multiply(matrix),nm=new T.Matrix3().getNormalMatrix(M);
  let v=new V().setFromMatrixPosition(M), g=this.group(mat,v);
  const i0=g.p.length/3,{position:p,normal:n,uv,color}=geo.attributes,idx=geo.index;
  const rgb=c?.isColor?c:new T.Color(c??0xffffff);
  for(let i=0;i<p.count;i++){
   v.fromBufferAttribute(p,i).applyMatrix4(M);g.p.push(v.x,v.y,v.z);
   v.fromBufferAttribute(n,i).applyNormalMatrix(nm);g.n.push(v.x,v.y,v.z);
   g.uv.push(uv?uv.getX(i):0,uv?uv.getY(i):0);
   if(color)g.c.push(rgb.r*color.getX(i),rgb.g*color.getY(i),rgb.b*color.getZ(i));else g.c.push(rgb.r,rgb.g,rgb.b);
  }
  if(idx)for(let i=0;i<idx.count;i++)g.idx.push(i0+idx.getX(i));else for(let i=0;i<p.count;i++)g.idx.push(i0+i);
 }
 box(c,x,y,z,w,h,d,mat,rx=0,ry=0,rz=0){this.add(boxGeo,c,mat,transform(x,y,z,rx,ry,rz).scale(new V(w,h,d)))}
 tube(c,a,b,ra,rb=ra,n=8,mat){let [geo,m]=segment(new V(...a),new V(...b),ra,rb,n);this.add(geo,c,mat,m)}
 oval(c,x,y,z,a,b,d,mat,n=12){
  this.add(cached('s'+n,()=>new T.SphereGeometry(1,n,Math.max(5,n/2))),c,mat,new T.Matrix4().makeScale(a,b,d).setPosition(x,y,z))
 }
 quad(c,a,b,e,d,mat=solid,u=0,v=0,s=1,t=1){
  let p=[a,b,e,d].map(a=>(a.isVector3?a.clone():new V(...a)).applyMatrix4(this.base));
  let g=this.group(mat,p[0]),i=g.p.length/3;
  let n=new T.Triangle(p[0],p[1],p[2]).getNormal(new V());
  const rgb=c?.isColor?c:new T.Color(c);
  for(let k=0;k<4;k++){const a=p[k];g.p.push(a.x,a.y,a.z);g.n.push(n.x,n.y,n.z);g.c.push(rgb.r,rgb.g,rgb.b)}
  g.uv.push(u,v,s,v,s,t,u,t);g.idx.push(i,i+1,i+2,i,i+2,i+3);
 }
 flush(parent){
  for(let group of this.groups.values()){
   let geom=new T.BufferGeometry();
   for(let [k,key,n] of [['position','p',3],['color','c',3],['normal','n',3],['uv','uv',2]])
    geom.setAttribute(k,new T.Float32BufferAttribute(group[key],n));
   geom.setIndex(group.idx);
   const obj=new T.Mesh(geom,group.mat);obj.castShadow=group.shadow;obj.receiveShadow=true;
   geom.computeBoundingSphere();parent.add(obj);
  }
  this.groups.clear();
  return parent;
 }
}
export function label(text,bg,fg,ratio=5,decorate=false){
 const tex=paint(1024,Math.round(1024/ratio),(ctx,w,h)=>{
  ctx.fillStyle=bg;ctx.fillRect(0,0,w,h);
  if(decorate){
   ctx.fillStyle=fg;
   for(let side of [-1,1])for(let i=0;i<3;i++){
    ctx.save();ctx.translate(side==-1?w*.04+i*38:w*.96-i*38,0);ctx.transform(side,0,0,1,0,0);
    ctx.beginPath();ctx.moveTo(0,h*.2);ctx.lineTo(21,h*.2);ctx.lineTo(54,h*.5);ctx.lineTo(21,h*.8);ctx.lineTo(0,h*.8);ctx.lineTo(30,h*.5);ctx.fill();ctx.restore()
   }
  }
  ctx.fillStyle=fg;ctx.textBaseline='middle';ctx.textAlign='center';
  ctx.font='italic 1000 '+Math.round(h*.79)+'px Arial, sans-serif';
  ctx.fillText(text,w/2,h*.54,w*(decorate?.66:.9));
 });
 return diffuse({map:tex});
}

import * as T from './lib/three.module.js';
export {T}
export const pi=Math.PI, sin=Math.sin, cos=Math.cos, clamp=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)), lerp=(a,b,t)=>a+(b-a)*t, V=(...a)=>new T.Vector3(...a), C=c=>new T.Color(c);
let seed=217441;
export const rand=(a=0,b=1)=>lerp(a,b,((seed=Math.imul(seed,1664525)+1013904223)>>>0)/4294967296), pick=a=>a[Math.floor(rand()*a.length)]
export const scene=new T.Scene(), root=new T.Group(), clock={value:0},ground=.66,H=2.46,sol=V(-.49,.142,-.852).normalize();
scene.add(root)
const txs={},mats=new Map();export const loader=new T.LoadingManager(),tl=new T.TextureLoader(loader);
export function tx(k){if(txs[k])return txs[k];const m=tl.load('arte/'+k+'.jpg');m.wrapS=m.wrapT=T.RepeatWrapping;m.anisotropy=8;if(!k.endsWith('N')&&k!=='nuvens')m.colorSpace=T.SRGBColorSpace;return txs[k]=m}
export function material(c,tex='',rough=.83,metal=0,extra={}){
 if(c?.isMaterial)return c
 let k=[c,tex,rough,metal,JSON.stringify(extra)].join('|')
 if(mats.has(k))return mats.get(k)
 let d={color:c,roughness:rough,metalness:metal,...extra}
 if(tex){d.map=tx(tex);if(!['azulejo','tapete'].includes(tex)){d.normalMap=tx(tex+'N');d.normalScale=new T.Vector2(.62,.62)}}
 const m=new T.MeshStandardMaterial(d);mats.set(k,m);return m
}
export const wood=material(0xe1c3a1,'madeira'),dark=material(0x85644e,'madeira'),pale=material(0xfff6df,'cal'),teal=material(0xffffff,'tinta'),gold=material(0xfff6df,'mel'),metal=material(0x343635,'',.38,.54),brass=material(0xe4ab57,'',.32,.55),chrom=material(0xcdd1c9,'',.24,.76),rubber=material(0x221f21),linen=(c)=>material(c,'linho'),lit=(c,i=1)=>material(c,'',.6,0,{emissive:c,emissiveIntensity:i});
export function group(p=root,x=0,y=0,z=0,rot=0){let o=new T.Group();p.add(o);o.position.set(x,y,z);o.rotation.y=rot;return o}
export function mesh(p,geo,mat,x=0,y=0,z=0,shadow=true){let o=new T.Mesh(geo,material(mat));o.position.set(x,y,z);p.add(o);o.castShadow=shadow;o.receiveShadow=true;return o}
const cube=new T.BoxGeometry(),ballGeo=new T.SphereGeometry(1,16,12),cylCache={}
export function box(p,m,x,y,z,w,h,d,scale=1){
 m=material(m);let g=cube
 if(m.map){g=new T.BoxGeometry(w,h,d)
 const uv=g.attributes.uv;
 for(let i=0;i<24;i++){let u=i<8?d:w,v=i>=8&&i<16?d:h;let a=uv.getX(i),b=uv.getY(i);if(u<v){[a,b]=[b,a];[u,v]=[v,u]}
 let j=Math.floor(i/4);if(i%4===0){g.r=rand();g.s=rand()}
 let custom=m.map.isCanvasTexture||m.map===txs.tapete
 uv.setXY(i,custom?uv.getX(i):a*u/(3*scale)+g.r,custom?uv.getY(i):b*v/(1.5*scale)+g.s)}
 }
 let o=mesh(p,g,m,x,y,z);if(g===cube)o.scale.set(w,h,d);return o
}
export function ball(p,m,x,y,z,a,b=a,c=a){let o=mesh(p,ballGeo,m,x,y,z);o.scale.set(a,b,c);return o}
export function cyl(p,m,x,y,z,rt,rb,h,n=18){
 let key=rt+'/'+rb+'/'+n
 let geo=cylCache[key]??=new T.CylinderGeometry(rt,rb,1,n)
 let o=mesh(p,geo,m,x,y,z);o.scale.y=h;return o
}
export function rod(p,m,a,b,r,rt=r,n=10){let v=V(...b).sub(V(...a)),o=cyl(p,m,...v.clone().multiplyScalar(.5).add(V(...a)).toArray(),rt,r,v.length(),n)
 o.quaternion.setFromUnitVectors(V(0,1,0),v.normalize());return o}
export function ring(p,m,x,y,z,r,t,rx=0,ry=0,n=32){let o=mesh(p,new T.TorusGeometry(r,t,8,n),m,x,y,z);o.rotation.set(rx,ry,0);return o}
export function tube(p,m,points,r,n=18,rad=7){return mesh(p,new T.TubeGeometry(new T.CatmullRomCurve3(points.map(q=>V(...q))),n,r,rad),m)}
export function lathe(p,m,x,y,z,pts,n=24){return mesh(p,new T.LatheGeometry(pts.map(([a,b])=>new T.Vector2(a,b)),n),m,x,y,z)}
export function geo(pos,idx,uv=[],colors=[]){let g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(pos,3));g.setIndex(idx)
 if(uv.length)g.setAttribute('uv',new T.Float32BufferAttribute(uv,2))
 if(colors.length)g.setAttribute('color',new T.Float32BufferAttribute(colors,3))
 g.computeVertexNormals();return g}
export function paper(w,h,fn){let a=document.createElement('canvas');a.width=w;a.height=h;let ctx=a.getContext('2d');fn(ctx,w,h);let m=new T.CanvasTexture(a);m.colorSpace=T.SRGBColorSpace;m.anisotropy=8;let mat=new T.MeshStandardMaterial({map:m,roughness:.88,alphaTest:.35,side:T.DoubleSide});return mat}
export function plane(p,m,x,y,z,w,h,rx=0,ry=0){let o=mesh(p,new T.PlaneGeometry(w,h),m,x,y,z);o.rotation.set(rx,ry,0);return o}
// Agrupa a geometria imóvel por material, conservando coordenadas de textura e cores.
export function batch(p){
 p.updateWorldMatrix(true,true);let inv=p.matrixWorld.clone().invert(),sets=new Map()
 p.traverse(o=>{if(!o.isMesh)return;let a=sets.get(o.material)||[];a.push(o);sets.set(o.material,a)})
 const meshes=[]
 for(let [m,arr] of sets){
 let nv=0,ni=0
 for(const o of arr){let g=o.geometry;nv+=g.attributes.position.count;ni+=g.index?.count??g.attributes.position.count}
 const pos=new Float32Array(nv*3),nor=new Float32Array(nv*3),uv=new Float32Array(nv*2),inds=new Uint32Array(ni),cols=m.vertexColors?new Float32Array(nv*3):null
 let v=0,i=0;const pt=V(),nm=new T.Matrix3(),mx=new T.Matrix4()
 for(const o of arr){let g=o.geometry,att=g.attributes;mx.multiplyMatrices(inv,o.matrixWorld);nm.getNormalMatrix(mx)
 for(let j=0;j<att.position.count;j++){pt.fromBufferAttribute(att.position,j).applyMatrix4(mx).toArray(pos,3*(v+j));pt.fromBufferAttribute(att.normal,j).applyNormalMatrix(nm).toArray(nor,3*(v+j))}
 if(att.uv)uv.set(att.uv.array,v*2);if(cols&&att.color)cols.set(att.color.array,v*3)
 for(let j=0;j<(g.index?.count??att.position.count);j++)inds[i++]=v+(g.index?g.index.array[j]:j);v+=att.position.count
 }
 let g=new T.BufferGeometry()
 for(let [k,a,size] of [['position',pos,3],['normal',nor,3],['uv',uv,2],['color',cols,3]])if(a)g.setAttribute(k,new T.BufferAttribute(a,size))
 g.setIndex(new T.BufferAttribute(inds,1));meshes.push([g,m,arr[0].castShadow])
 }
 p.clear();for(let [g,m,sh] of meshes)mesh(p,g,m,0,0,0,sh)
}
export let blocks=[],doors=[],things=[];
export function block(x,z,w,d,bottom=-1,top=8,rot=0,cam=true,solid=true){let b={x,z,w:w/2,d:d/2,bottom,top,rot,cam,solid};blocks.push(b);return b}
export const decor=(x,z,w,d,h,rot=0)=>block(x,z,w,d,H,H+h,rot,h>=1)
export function glow(p,x,y,z,c,power,d){let l=new T.PointLight(c,power,d,1.65);l.position.set(x,y,z);p.add(l);return l}

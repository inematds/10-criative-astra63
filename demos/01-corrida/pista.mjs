import * as T from './assets/three.module.min.js';
export const V=T.Vector3, TAU=2*Math.PI, clamp=T.MathUtils.clamp, mix=T.MathUtils.lerp;
export const mod=(x,n)=>(x%n+n)%n, smooth=(a,b,x)=>T.MathUtils.smoothstep(x,a,b);
const nos=[
[0,10,134], [0,10,35], [14,8,-51], [60,6,-125], [62,6,-188],
[14,8,-241], [-68,13,-254], [-143,18,-237], [-221,21,-255], [-289,20,-223],
[-306,17,-145], [-260,13,-72], [-199,11,-10], [-206,10,56], [-258,9,125],
[-251,12,194], [-193,16,247], [-108,15,261], [-32,12,226]
];
export const pontos=nos.map(a=>new V(...a));
const rota=new T.CatmullRomCurve3(pontos,true,'catmullrom',0.53);
rota.arcLengthDivisions=6000;
export const L=rota.getLength(), W=9.4;
function create(s){
 let t=mod(s,L)/L, p=rota.getPointAt(t), f=rota.getTangentAt(t),r=new V(-f.z,0,f.x).normalize(),u=r.clone().cross(f);
 const a=rota.getTangentAt(mod(s-6,L)/L), b=rota.getTangentAt(mod(s+6,L)/L), k=b.sub(a).dot(r)/12;
 return {p,f,r,u,k};
}
const N=Math.round(L*2), lut=Array.from({length:N},(_,i)=>create(i*L/N));
export function track(s){
 const t=mod(s,L)*N/L, i=Math.floor(t), a=lut[i%N],b=lut[(i+1)%N], d=t-i;
 return {p:a.p.clone().lerp(b.p,d),f:a.f.clone().lerp(b.f,d).normalize(),r:a.r.clone().lerp(b.r,d).normalize(),u:a.u.clone().lerp(b.u,d).normalize(),k:mix(a.k,b.k,d)};
}
export function at(s,x=0,y=0){const a=track(s);return a.p.addScaledVector(a.r,x).addScaledVector(a.u,y)}
export function basis(s,x=0,y=0){
 const a=track(s);
 return new T.Matrix4().makeBasis(a.r,a.u,a.f.negate()).setPosition(a.p.addScaledVector(a.r,x).addScaledVector(a.u,y));
}
export function delta(s,t){return mod(s-t+L/2,L)-L/2}
export function randomizer(seed=42){return ()=>((seed=(Math.imul(1664525,seed)+1013904223)>>>0)/4294967296)}

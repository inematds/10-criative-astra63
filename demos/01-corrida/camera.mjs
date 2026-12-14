import * as T from './assets/three.module.min.js';
import {V,L,TAU,clamp,mix,smooth,track,at,mod} from './pista.mjs';
export function aerial(s){s=mod(s,L);return smooth(546,662,s)*(1-smooth(922,1036,s))}
export function cameraRace(camera,p,time,aspect){
 let up=aerial(p.s);
 const fov=(57+4.5*(p.v/70)+p.flame*6)*Math.PI/180, base=track(p.s);
 let center=base.p.clone().addScaledVector(base.r,p.x);
 const camDir=base.f.clone().applyAxisAngle(base.u,-p.yaw*.43);
 let behind=center.clone().addScaledVector(camDir,-7.26-p.flame*.35).addScaledVector(base.u,2.67+.15*p.flame);
 let tgt=center.clone().addScaledVector(camDir,8.8).addScaledVector(base.u,.34);
 tgt.lerp(at(p.s+10,p.x,.36),.37);
 let look=tgt.sub(behind).normalize();
 let dir=track(p.s+5).f;dir.y=0;dir.normalize();
 let right=base.r;
 let sky=new V(0,1,0);
 const normal=new V().copy(sky).lerp(dir,up).normalize();
 // Eixo ótico e centro de interesse giram juntos. A transformação não altera o carro.
 let focus=behind.clone().addScaledVector(look,7.4).lerp(center.clone().addScaledVector(dir,11.7),up);
 let axis=look.clone().lerp(new V(0,-1,0),up).normalize();
 let distance=mix(7.4,32.6/Math.tan(fov*.5),up);
 camera.position.copy(focus).addScaledVector(axis,-distance);
 camera.up.copy(normal);
 camera.lookAt(focus);
 camera.rotateZ((1-up)*(-p.yaw*.041-p.slip*.038+Math.sin(36*time)*p.shake*.014));
 // Interpolação homogênea das projeções em torno do plano de foco.
 const near=.15,far=1700,q=1-smooth(.31,1,up),h=Math.tan(fov*.5)*distance;
 const zA=-(q*(far+near)+2*distance*(1-q))/(far-near);
 const zB=zA*near-q*near-(1-q)*distance;
 camera.projectionMatrix.set(distance/(h*aspect),0,0,0,0,distance/h,0,0,0,0,zA,zB,0,0,-q,(1-q)*distance);
 camera.projectionMatrixInverse.copy(camera.projectionMatrix).invert();
 camera.updateMatrixWorld();
 return up
}

import * as T from './assets/three.module.min.js';
import {V,TAU,L,W,clamp,mix,smooth,at,basis,track,randomizer} from './pista.mjs';
import {texture,diffuse,flat,solid,luminous,Batch,transform,paint,label} from './geometria.mjs';
const rand=randomizer(11417),pick=a=>a[Math.floor(rand()*a.length)],R=(a,b)=>a+rand()*(b-a);
const naval=0x10283e,teal=0x00cdce,gold=0xffc218,red=0xe33231, white=0xfff9ef;
const ocean=new T.ShaderMaterial({
 uniforms:{time:{value:0}},
 vertexShader:`varying vec3 pos; void main(){vec4 p=modelMatrix*vec4(position,1.);pos=p.xyz;gl_Position=projectionMatrix*viewMatrix*p;}`,
 fragmentShader:`varying vec3 pos;uniform float time;
 float hash(vec2 p){vec3 a=fract(p.xyx*vec3(.1031,.1030,.0973));a+=dot(a,a.yzx+33.33);return fract((a.x+a.y)*a.z);}
 float noise(vec2 p){vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f);return mix(mix(hash(i),hash(i+vec2(1,0)),f.x),mix(hash(i+vec2(0,1)),hash(i+1.),f.x),f.y);}
 void main(){
 vec2 p=pos.xz;vec3 ray=normalize(pos-cameraPosition);
 float t=time*.37;float n=noise(p*.029)+noise(p*.087)*.35;
 float w=noise(p*vec2(.58,1.7)+t)+noise(p*vec2(1.3,3.4)-t)*.38;
 float h=noise(p*vec2(.14,.62)-t*.7);
 vec3 col=mix(vec3(.015,.275,.44),vec3(.015,.79,.764),smoothstep(.1,1.24,n+.18*w));
 col=mix(col,vec3(.2,.57,.768),pow(1.-abs(ray.y),4.));
 col+=.09*(w+h-.95);
 float f=pow(max(0.,dot(normalize(ray.xz),normalize(vec2(.8,-.6)))),8.);
 col+=vec3(1.,.94,.76)*(smoothstep(1.06,1.34,w+h*.12)*(.24+.72*f));
 col=mix(col,vec3(.8,.89,.93),smoothstep(150.,920.,length(pos-cameraPosition)));
 gl_FragColor=vec4(col,1.);}`
});
export function environment(scene){
 const skyTex=texture('ceu');skyTex.wrapT=T.ClampToEdgeWrapping;
 const sky=new T.Mesh(new T.SphereGeometry(1450,48,32),new T.ShaderMaterial({
  uniforms:{map:{value:skyTex}},side:T.BackSide,depthWrite:false,
  vertexShader:`varying vec3 dir;void main(){dir=position;gl_Position=projectionMatrix*viewMatrix*vec4(position+cameraPosition,1.);}`,
  fragmentShader:`uniform sampler2D map;varying vec3 dir;
  void main(){vec3 d=normalize(dir);vec2 q=vec2(atan(-d.x,-d.z)/6.283185+.5,asin(d.y)/1.5707963);
  gl_FragColor=texture2D(map,vec2(q.x,clamp(q.y,.001,.999)));
  #include <colorspace_fragment>
  }`
 }));sky.frustumCulled=false;sky.renderOrder=-100;scene.add(sky);
 const sea=new T.Mesh(new T.PlaneGeometry(2400,2400),ocean);sea.rotation.x=-Math.PI/2;scene.add(sea);
 scene.fog=new T.FogExp2(0xb2d5ed,.0036);
 const hemi=new T.HemisphereLight(0xe1eeff,0xc6bec2,1.62);scene.add(hemi);
 const sun=new T.DirectionalLight(0xffefd6,2.78);scene.add(sun,sun.target);
 sun.castShadow=true;const sh=sun.shadow;
 sh.mapSize.set(2048,2048);sh.bias=-.00019;sh.normalBias=.026;sh.radius=1.75;
 Object.assign(sh.camera,{near:1,far:275,left:-57,right:57,bottom:-57,top:57});sh.camera.updateProjectionMatrix();
 const stone=diffuse({map:texture('pedra')}),grass=diffuse({map:texture('grama')}),sand=diffuse({map:texture('areia')});
 const signs=[
 label('A U R I V A','#ffc517','#131d2b',5,true),label('MARÉ ALTA','#073955','#44f1f3',5,true),
 label('I N E M A','#102032','#ffffff',5,true),label('COSTA ÂMBAR','#de3823','#fff9e5',5),
 ];
 const b=new Batch(86);
 function ground(){
  // Terreiro central e as duas cadeias de montanhas, em camadas de profundidade.
  b.shadow=false;
  function ridge(cx,cz,rx,rz,hh,base,col,seed,n=60,ring=16){
   let pts=[],cols=[],uv=[],index=[];
   for(let j=0;j<=ring;j++)for(let i=0;i<=n;i++){
    let a=TAU*i/n,t=j/ring;
    let g=(q,z)=>Math.sin(q*a+seed+z*t);
    let r=(1-t**1.55)*(1+.13*g(4,3)+.07*g(9,2)+.046*g(21,7)+.04*g(32,4))*(1+R(-.028,.028));
    let x=cx+rx*r*Math.cos(a)+rx*.13*t, z=cz+rz*r*Math.sin(a);
    let y=base+hh*(t+(.11*g(5,3)+.046*g(10,2)+.046*g(18,3)+R(-.026,.026))*(1-t**4));
    if(i==n)[x,y,z]=pts.slice(pts.length-3*n,pts.length-3*n+3);
    pts.push(x,y,z);
    let c=new T.Color(pick(col)).multiplyScalar(.82+rand()*.28);
    cols.push(c.r,c.g,c.b);uv.push(i/4,t*4);
    if(i*j>0){let k=pts.length/3-1;index.push(k-n-2,k-1,k,k-n-2,k,k-n-1)}
   }
   const geo=new T.BufferGeometry();
   for(let [name,data,l] of [['position',pts,3],['uv',uv,2],['color',cols,3]])geo.setAttribute(name,new T.Float32BufferAttribute(data,l));
   geo.setIndex(index);geo.computeVertexNormals();let obj=new T.Mesh(geo,stone);obj.receiveShadow=true;scene.add(obj);
  }
  for(let i=0;i<46;i++){
   let a=i*TAU/46,r=R(510,740);
   let h=R(95,195)*(Math.cos(a)>.4?.44:1);
   ridge(-112+Math.cos(a)*r,Math.sin(a)*r,R(117,206),R(125,208),h,-32,[0x9cacc8,0xa8bed5,0x9aabc0],i);
  }
  for(let i=0;i<15;i++){
   let a=i*TAU/15,r=R(437,490);
   ridge(-120+Math.cos(a)*r,Math.sin(a)*r,85,98,R(33,91),-13,[0x789b81,0x809573,0x8ba279],i);
  }
  ridge(-105,-92,81,94,76,2,[0x506731,0x546d36,0x73884b],7);
  ridge(-108,72,70,107,49,3,[0x617d38,0x62833e,0x879654],12);
  b.box(0x607b3b,-105,1,0,139,4,370);
  b.flush(scene);
 }
 ground();
 function route(){
  const asphalt=diffuse({map:texture('pista')});
  const count=Math.ceil(L/18.5)*10,len=L/count;
  for(let i=0;i<count;i++){
   let s=i*len,e=s+len,bridge=s>604&&s<948, island=(s>156&&s<605)||(s>939&&s<1060);
   let a=track(s),d=track(e);
   function strip(x,y,x1,y1,c,mat=solid,u0=0,v0=0,u1=1,v1=1){
    const p=(m,k,h)=>m.p.clone().addScaledVector(m.r,k).addScaledVector(m.u,h);
    b.quad(c,p(a,x,y),p(a,x1,y1),p(d,x1,y1),p(d,x,y),mat,u0,v0,u1,v1)
   }
   b.shadow=false;
   strip(-W,0,W,0,0xffffff,asphalt,0,42*i/count,1,42*(i+1)/count);
   for(let k of [-1,1]){
    const edge=(x,y,x1,y1,...z)=>strip(x*k,y,x1*k,y1,...z);
    edge(W-.34,.012,W-.13,.012,white);
    edge(W,0,W+.15,.085,i%4<2?red:white);
    edge(W+.15,.085,W+1,.055,i%4<2?red:white);
    edge(W+1,.055,W+1.16,0,i%4<2?red:white);
    edge(W+1.16,0,12.3,0,bridge?0x1eaebc:0x337f79);
    edge(11.33,.01,11.45,.01,white);
    if(!bridge){
     let out=k==1&&(island||s>1420||s<156);
     let material=(s>995&&s<1340)?sand:grass;
     edge(12.3,0,16,-.15,0xffffff,material,0,s/5,.7,e/5);
     edge(16,-.15,out?19:33,out?-1.7:.1,0xffffff,material,0,s/7,2,e/7);
     edge(out?19:33,out?-1.7:.1,out?23:41,-26,0xffffff,stone,0,s/12,2,e/12);
    }
    edge(12.3,0,12.3,-2.4,naval);
    b.shadow=true;
    if(bridge||island&&k==1||s>1500||s<135){
     edge(12.05,0,12.05,.8,0xc6ccd0);
     edge(12.05,.8,12.4,.8,white);
     edge(12.05,.05,12.05,.28,i%8<4?teal:naval);
     edge(12.2,.99,12.2,1.12,naval);
     edge(12.2,1.12,12.36,1.12,0xcdd2d4);
    }else{
     for(let y of [.08,.43,.78]){
      edge(12.05,y,11.935,y+.15,0xb5bdc3);
      edge(11.935,y+.15,12.05,y+.29,0xe1e3e3);
     }
    }
    b.set(basis(s));
    if(i%2==0)b.box(0x495366,12.24*k,.55,0,.2,1.1,.17);
    if(bridge&&i%12==0){
     b.box(0xa2abae,10*k,-11,0,2.3,19,3);
     b.box(0x8592a1,12.5*k,-1,0,4.4,1.27,2.33);
     b.box(0x293853,13.2*k,.08,0,1.54,1.34,1.86);
     b.box(gold,13.2*k,.78,0,1.54,.19,1.84);
     b.box(0xfffad1,13.2*k,.89,0,1.25,.08,.22,luminous);
    }
    if(bridge&&i%2==0)b.box(0xe9edec,12.1*k,1.12,0,.27,.29,1.3);
    if(i%5==0&&(!bridge||i%10==0)){
     let mat=signs[(Math.floor(i/15)+(k>0?0:2))%4];
     b.set();
     for(let j=0;j<5;j++){
      const t0=s+(2.46-j*.984)*len*k,t1=t0-.984*len*k;
      b.quad(white,at(t0,11.78*k,.18),at(t1,11.78*k,.18),at(t1,11.78*k,1.59),at(t0,11.78*k,1.59),mat,j*.2,0,(j+1)*.2,1);
     }
     b.set(basis(s));
    }
    if((s<124||s>1499||s>1080&&s<1214)&&i%2==0){
     b.tube(naval,[k*12.36,0,0],[k*12.36,4.35,0],.068);
     b.tube(naval,[k*12.36,4.35,0],[k*11.67,5,0],.068);
     if((s+2*len<124||s>1499||s>1080&&s+2*len<1214))for(let y of [1.8,3.25,4.3]){
      const nz=at(s+2*len,k*12.36,y).applyMatrix4(basis(s).invert());
      b.tube(0x394b58,[k*12.36,y,0],nz.toArray(),.022,.022,4)
     }
    }
    b.set();
   }
  }
  b.flush(scene);
  b.shadow=false;
  for(let s=-69;s<64;s+=8){
   for(let k of [-1,1]){
    b.set(basis(s+k*1.75,k*3.6,.024));
    b.box(white,0,0,0,3.6,.006,.14);
    for(let j of [-1,1])b.box(white,1.75*j,0,.6,.11,.006,1.2);
   }
  }
  b.set(basis(0,0,.023));
  for(let i=0;i<32;i++)for(let j=0;j<3;j++)
   b.box((i+j)%2==0?white:0x14171d,(i-15.5)*.56,0,j*.56,.56,.008,.56);
  b.set();b.flush(scene);
 }
 route();
 function palm(s,x,h){
  b.set(basis(s,x,-.5));
  let dx=R(-1.1,1.1),z=R(-1,1);
  b.tube(0x795234,[0,0,0],[dx*.27,h*.53,z*.26],h*.039,h*.025);
  b.tube(0x997954,[dx*.27,h*.53,z*.26],[dx,h,z],h*.025,h*.014);
  for(let j=0;j<14;j++){
   let a=j*2.4, l=h*R(.28,.53), high=R(.2,.75),sag=R(.6,1.25),c=pick([0x76a132,0x477421,0x42641f,0x617c25]);
   function v(k,w){
    let r=k*l,y=h+l*(high*1.55*k-sag*k*k);
    return [dx+r*Math.cos(a)+w*l*Math.sin(a),y-Math.abs(w)*l*.62,z+r*Math.sin(a)-w*l*Math.cos(a)]
   }
   for(let k=0;k<6;k++)for(let dir of [-1,1]){
    let start=k/6,end=(k+1)/6,width=dir*.128;
    b.quad(c,v(start,0),v(end,0),v(end,Math.sin(end*3.14)*width*.86),v(start+.05,Math.sin((start+.05)*3.14)*width))
   }
  }
 }
 function pine(s,x,h){
  b.set(basis(s,x,-.35));
  b.tube(0x6e5131,[0,0,0],[0,h*.6,0],h*.031,h*.019,5);
  for(let j=0;j<43;j++){let a=j*2.4,u=j/43,l=h*(.245-.166*u);b.tube([0x1e5029,0x305c2c,0x487238][j%3],[0,h*(.4+.57*u),0],[Math.sin(a)*l,h*(.29+.64*u),Math.cos(a)*l],l*.44,.01,5)}
  for(let i=0;i<3;i++)b.tube([0x1d4427,0x2a5728,0x416626][i],[0,h*(.18+i*.2),0],[0,h*(.67+i*.19),0],h*(.22-i*.05),.02,8);
 }
 const glass=0x265473;
 function villa(s,x,l,w=R(7,12)){
  b.set(basis(s,x));
  let d=R(7,12),h=l*3.32,z=0,c=pick([0xffefdb,0xffebb9,0xe39c73,0xffdfbb,0xefc486,0xf3f5ed]);
  b.box(c,0,h/2-3,z,w,h+6,d);
  b.box(0xc0714d,0,h+.3,0,w+.5,.6,d+.5);b.box(0xf8e7d7,0,h+.65,0,w+.56,.15,d+.56);
  b.box(c,1,h+1,-1,w*.35,1.2,3);
  for(let j=0;j<l;j++){
   let y=j*3.32+1.64;
   for(let i=-1;i<=1;i++){
    b.box(glass,w*.3*i,y,0,1.63,1.94,d+.075);b.box(white,w*.3*i,y,0,.065,1.94,d+.09);
    b.box(glass,0,y,d*.294*i,w+.12,1.94,1.53);b.box(white,0,y,d*.294*i,w+.15,1.94,.07);
   }
   b.box(0xfff6ee,0,y-1.22,0,w+.56,.24,d+.5);
   let sign=-Math.sign(x);
   b.box(0xf9efe1,sign*(w/2+.61),y-1,0,1.27,.28,d*.9);
   b.box(0x7da2b2,sign*(w/2+1.2),y-.55,0,.08,.69,d*.9);
   b.box(white,sign*(w/2+1.2),y-.19,0,.1,.11,d*.91);
  }
 }
 function bay(x,z,r,angle){
  b.set(transform(x,0,z,0,angle).scale(new V(r,r,r)));
  for(let side of [-1,1]){
   let body=[[-6.45,.01],[-4.8,1.06],[-2.9,1.6],[.4,1.85],[4,1.72],[5.2,1.4]];
   for(let i=1;i<body.length;i++){
    let [za,a]=body[i-1],[zb,d]=body[i];a*=side;d*=side;
    b.quad(white,[0,1,za],[a,1,za],[d,1,zb],[0,1,zb]);
    b.quad(white,[a,1,za],[a*.78,-.3,za],[d*.78,-.3,zb],[d,1,zb]);
    b.quad(naval,[a*.98,.84,za],[a*.92,.48,za],[d*.92,.48,zb],[d*.98,.84,zb]);
   }
   b.quad(0xa2ecdf,[1.8*side,.04,3.2],[2.46*side,.04,5.6],[3.5*side,.04,9],[2.7*side,.04,6.1]);
   b.box(0xb1784b,side*1.55,1.04,1,.2,.12,5.8);
  }
  b.box(white,0,.5,5.2,2.78,1,.11);
  b.box(0xb1784b,0,1.01,4.2,2.32,.06,1.6);
  b.box(0xf3f5ef,0,1.09,-3.15,1.65,.26,1.16);
  b.box(0x364455,0,1.26,-3.15,1.32,.14,.94);
  b.box(white,0,1.25,1,2.76,.71,4.9);
  b.box(glass,0,1.66,1,2.72,.35,4.4);
  b.box(white,0,1.886,1,2.88,.18,2.49);
  b.box(0xf6c835,0,2.006,1,.57,.11,.99);
  b.tube(white,[0,1,-.8],[0,14,-.8],.09,.055);
  b.quad(white,[.14,2,-.63],[1.28,2,4.75],[.17,13.56,-.66],[.14,13.56,-.68]);
  b.quad(pick([white,white,teal,gold]),[.1,2,-.94],[1.08,2,-4.86],[.15,11,-.99],[.1,11,-.94]);

 }
 function landmark(s,x){
  b.set(basis(s,x));
  b.tube(0x9f9787,[0,-20,0],[0,2,0],14,9,12);
  for(let j=0;j<5;j++)b.tube(j%2==0?white:red,[0,2+j*4,0],[0,6+j*4,0],4-j*.36,3.64-j*.36,16);
  b.tube(naval,[0,22,0],[0,22.8,0],3.8,3.8,20);
  b.tube(0xffe7a1,[0,22.8,0],[0,26.8,0],2.3,2.3,16,luminous);
  for(let i=0;i<10;i++)b.tube(0x243439,[2.3*Math.sin(i*TAU/10),22.7,2.3*Math.cos(i*TAU/10)],[2.3*Math.sin(i*TAU/10),27,2.3*Math.cos(i*TAU/10)],.135);
  b.tube(red,[0,26.8,0],[0,29.4,0],3.3,.04,16);
 }
 function terrain(){
  b.shadow=true;
  for(let s=0;s<L;s+=R(7,14)){
   let bridge=s>580&&s<963;
   if(bridge)continue;
   if(s>123&&s<1470){
    if(s<558||s>1260)palm(s,-R(13.7,17),R(6,14));else pine(s,-R(14.7,16),R(8,16));
    if(s<584||s>1300)for(let j=0;j<3;j++){
     b.set(basis(s+j*2,-R(14,17)));b.oval(pick([0x497921,0x759b37,0x386023]),0,.44,0,1.3,R(1,2.4),1.6,solid,7);
    }
   }
   if(s>978&&s<1429){
    pine(s,R(14.7,15.8),R(7,16));pine(s-3,R(23,28),R(17,25));
   }else if(s>106&&s<584||s>1438)palm(s,R(14.4,16),R(6.5,13));
  }
  b.flush(scene);
  const rock=new T.DodecahedronGeometry(1,1);
  for(let s=972;s<1335;s+=5){
   for(let k of [-1,1]){
    b.set(basis(s,k*R(24,27),-5));
    let ht=R(10,19)*(k==1?1.55:.92);
    b.add(rock,pick([0xada595,0x898782,0x999286]),stone,transform(0,0,0,.1,0,R(-.1,.1)).scale(new V(R(7,9),ht,10)));
    for(let j=0;j<4;j++)b.add(rock,[0x4c6428,0x718936,0x779347,0x465e2e][j],grass,transform(R(-4,4),ht-4.1+.3*j,j-2).scale(new V(3.18,3,4)));
   }
  }
  for(let s=117;s<561;s+=14) villa(s,-R(26.5,30),Math.floor(R(2,6)));
  for(let s=1257;s<1482;s+=16) villa(s,-R(23,29),Math.floor(R(2,7)));
  for(let s=135;s<565;s+=18) villa(s,-R(43,50),Math.floor(R(4,9)));
  for(let s=1327;s<1462;s+=16) villa(s,R(29,35),Math.floor(R(2,6)));
  for(let s=0;s<600;s+=R(21,45)){
   let p=at(s,R(40,110));bay(p.x,p.z,R(.62,1.4),rand()*6);
  }
  for(let s=605;s<910;s+=R(32,49)){
   let p=at(s,R(30,38)*(rand()>.5?1:-1));bay(p.x,p.z,R(.57,1.38),rand()*6);
  }
  landmark(281,36);landmark(871,48);
  const decor=randomizer(12351);
  for(let base of [604,948]){
   for(let k of [-1,1])for(let j=0;j<65;j++){
    const sign=base===948?1:-1;
    let s=base+sign*(decor()*24-4),x=k*(19+decor()*24);
    let r=2+decor()*3.82;
    b.set(basis(s,x,-5+decor()*1.8));
    b.add(rock,0x948577,stone,transform(0,0,0,.3,decor()*6,.44).scale(new V(r,5+decor()*2.7,r)));
    if(j%2==0)b.add(rock,0x406429,grass,transform(.53,4,0,.4).scale(new V(r,3,r)));
   }
  }
  for(let s=968;s<1318;s+=3.5){
   for(let k of [-1,1]){
    b.set(basis(s,k*(18+decor()*4),-1));
    for(let j=0;j<4;j++){
     let hh=6+3*(j%2)+3*Math.cos(24*s+j);
     let a=s*13.812+j*8;
     b.add(rock,0xc1ab91,stone,transform(k*(3+1.4*Math.sin(a)),hh,Math.sin(a*.36)*4,.27,a,.62).scale(new V(4.2,5.5,4.34)));
     b.add(rock,j%2?0x476a2b:0x719945,solid,transform(k*(2.2+1.4*Math.sin(a)),hh+3,Math.sin(a*.36)*4,.32,a,.47).scale(new V(3.76,2.44,3.64)));
    }
    for(let i=0;i<4;i++){
     b.add(rock,i%2?0x436b1e:0x6f8228,solid,transform(decor()*2,1+decor()*2,decor()*3).scale(new V(2,decor()*3+1,2)));
    }
   }
  }
  b.set();b.flush(scene);
 }
 terrain();
 function paddock(){
  for(let s=-65;s<=104;s+=11){
   b.set(basis(s,-20));b.box(0xe7e4df,0,3.7,0,11,8,11.3);
   b.box(naval,5.55,2.1,0,.16,4.2,10.3);
   b.box(glass,5.6,5.9,0,.25,2.4,11.1);
   for(let i=-2;i<=2;i++)b.box(white,5.76,5.9,i*2.2,.19,2.64,.12);
   b.box(teal,6,4.42,0,1,.42,11.25);
   b.box(white,.85,8,0,13.56,.49,11.5);
   if(s%22!=1)continue;
   b.tube(naval,[5,8,0],[5,13,0],.051);
   b.box(pick([gold,red,white,teal]),5,12,1.5,.05,1.76,3);
  }
  for(let s=-52;s<=104;s+=12){
   b.set(basis(s,15));b.box(0x374553,5,1.26,0,11.5,2.53,12.1);
   for(let i=0;i<9;i++){
    b.box(0x497088,i*1.22,2.43+i*.64,0,1.24,.61,12);
    for(let j=0;j<16;j++){
     let x=i*1.22+R(-.21,.21),z=j*.75-5.6,y=i*.64+R(3.01,3.4);
     b.box(pick([white,naval,red,0xf66632,0x327ac9,teal,gold,0x121625]),x,y,z,.48,.77,.51);
     b.box(pick([0xc88963,0x543535,0xffc198,naval]),x,y+.55,z,.36,.41,.36);
    }
   }
   for(let j of [-5.9,5.9]){
    b.tube(white,[10,0,j],[10,13,j],.17);
    b.tube(white,[10,10,j],[-1.8,13.2,j],.16);
    b.tube(white,[10,13,j],[-1.8,13.2,j],.14);
   }
   b.box(white,5,13.18,0,14.1,.2,12.2);
   b.box(naval,-2,13.22,0,.14,.61,12.1);
  }
  b.set();b.flush(scene);
 }
 paddock();
 const gates=[label('COSTA ÂMBAR','#102239','#ffcb19',7,true),label('I N E M A','#ffc514','#142139',7,true)];
 for(let [s,index] of [[74,0],[500,1],[1337,0],[L-6,1]]){
  b.set(basis(s));b.shadow=true;
  for(let k of [-1,1]){
   b.box(naval,k*11,4.25,0,.85,8.5,1.4);b.box(gold,k*10.56,4.42,0,.05,5.2,.53);
   b.box(white,k*11,1,0,1.2,2,1.8);
   for(let i=0;i<3;i++)b.box(teal,k*11,3.35+i*.85,.72,.82,.35,.07,luminous);
  }
  b.box(naval,0,7.78,0,23,.57,1.25);b.box(naval,0,9.72,0,23,.32,1.28);
  b.box(gold,0,7.46,0,22,.085,1.26,luminous);
  b.quad(white,[-11.5,7.56,.68],[11.5,7.56,.68],[11.5,10.07,.68],[-11.5,10.07,.68],gates[index]);
  if(s>L-7)for(let i=-2;i<=2;i++){
   b.box(0x16161c,i*1.12,6.97,0,1,1,.65);
   b.oval(0x1aff98,i*1.12,6.94,.36,.3,.3,.07,luminous,8);
  }
 }
 // Arcos do aqueduto no vale
 for(let s of [1076,1093,1110]){
  b.set(basis(s));
  b.box(0xe8dbbd,0,14.56,0,47,4.02,3.9,stone);
  for(let k of [-1,1]){
   b.box(0xe7dab5,15*k,6,0,5,15,4,stone);
   for(let i=0;i<7;i++){
    const a=i*.17+.14;
    b.box(0xf2e0bd,k*13.4*Math.cos(a),4.7+10*Math.sin(a),0,3.2,2.85,3.9,stone,0,0,k*a);
   }
  }
  b.box(0xc19673,0,16.58,0,47,.45,4.4);
 }
 // Marcadores de curva e bandeiras
 const arrow=paint(128,128,(c,w,h)=>{c.fillStyle='#112131';c.fillRect(0,0,w,h);c.fillStyle='#ffcb16';c.beginPath();c.moveTo(15,7);for(let p of [[65,7],[116,64],[65,121],[15,121],[66,64]])c.lineTo(...p);c.fill()});
 const chevron=flat({map:arrow});
 for(let s of [247,360,553,704,967,1120,1282,1420]){
  let k=Math.sign(track(s+19).k);
  for(let i=0;i<5;i++){
   b.set(basis(s+i*8,-k*13.25,0));
   b.box(naval,0,1,0,.14,2,.13);
   b.quad(white,[-k*.92,1.67,-k*.7],[k*.92,1.67,k*.7],[k*.92,3.69,k*.7],[-k*.92,3.69,-k*.7],chevron);
  }
 }
 for(let s=8;s<L;s+=18.6){
  if(s>596&&s<941)continue;
  let k=s<123?-1:1;
  b.set(basis(s,k*13.39));
  b.tube(naval,[0,0,0],[0,6.6,0],.064);
  let c=pick([teal,naval,gold,red]);
  b.box(c,k*.52,4.38,0,1,4.4,.052,solid,0,.56*k);
  b.box(white,k*.52,3.17,0,1.02,.18,.064,solid,0,.56*k);
  b.box(white,k*.52,3.59,0,1.02,.18,.064,solid,0,.56*k);
 }
 b.flush(scene);
 // Balões com painéis de tecido alternados
 const balloons=[];
 for(const [x,y,z,c] of [[86,61,-184,red],[-332,68,100,teal],[11,86,-266,gold],[-38,58,341,red],[95,47,210,teal]]){
  b.set();
  let a=new T.Group();scene.add(a);a.position.set(x,y,z);balloons.push([a,y]);
  const shape=[[2,-6],[4,-2],[6.4,2],[7.1,5],[6.8,8],[5.35,10],[2.9,11.4],[0,11.85]];
  for(let j=0;j<20;j++)for(let i=1;i<shape.length;i++){
   let v=(k,l)=>[shape[l][0]*Math.cos(k*TAU/20),shape[l][1],shape[l][0]*Math.sin(k*TAU/20)];
   b.quad((j%2&&i>1)?white:c,v(j,i-1),v(j,i),v(j+1,i),v(j+1,i-1));
  }
  b.box(0x845636,0,-9.2,0,2,1.7,2);
  for(let k of [-1,1])b.tube(naval,[k,-9,0],[k*1.8,-6,0],.08);
  b.flush(a);
 }
 return (s,time)=>{
  ocean.uniforms.time.value=time;
  const p=at(s+24);
  sun.target.position.copy(p);sun.position.copy(p).add(new V(77,89,-49));
  for(let [b,y] of balloons)b.position.y=y+1.5*Math.sin(time*.33+y);
 };
}

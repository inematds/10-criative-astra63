import {T,scene,clock,sol,V,tx,clamp} from './base.js'
import {Reflector} from './lib/Reflector.js'
export const film=new URLSearchParams(location.search).has('gravar')
const renderer=new T.WebGLRenderer({canvas:document.querySelector('#mar'),powerPreference:'high-performance',antialias:false})
export const camera=new T.PerspectiveCamera(55,16/9,.036,560)
renderer.shadowMap.enabled=true;renderer.shadowMap.type=T.PCFShadowMap
const hemi=new T.HemisphereLight(0xdcefff,0xe5b5a5,1.18);scene.add(hemi)
const sun=new T.DirectionalLight(0xffc485,4.92)
sun.target.position.set(0,1,6);sun.position.copy(sol).multiplyScalar(44).add(sun.target.position)
sun.castShadow=true;Object.assign(sun.shadow.camera,{near:.5,far:85,left:-21,right:21,top:15,bottom:-15})
sun.shadow.mapSize.set(4096,4096);sun.shadow.bias=-.00012;sun.shadow.normalBias=.018;sun.shadow.radius=2.1
scene.add(sun,sun.target)
const fill=new T.DirectionalLight(0xffe8be,1.17);fill.position.set(-6,7,6);scene.add(fill)
scene.fog=new T.FogExp2(0xffdbac,.0067)
let common={sun:{value:sol},tempo:clock}
const sky=new T.Mesh(new T.SphereGeometry(430,48,24),new T.ShaderMaterial({
 uniforms:{...common,noiseMap:{value:tx('nuvens')}},
 vertexShader:`varying vec3 dir;
 void main(){vec4 w=modelMatrix*vec4(position,1.);dir=w.xyz-cameraPosition;gl_Position=projectionMatrix*viewMatrix*w;}`,
 fragmentShader:`varying vec3 dir;uniform sampler2D noiseMap;uniform vec3 sun;uniform float tempo;
 void main(){
 vec3 v=normalize(dir);
 float height=max(0.,v.y),d=length(v-sun),sunHaze=exp(-d*2.);
 vec3 low=mix(vec3(1.28,.84,.54),vec3(2.39,.83,.18),sunHaze);
 vec3 high=mix(vec3(.07,.36,.75),vec3(.031,.206,.455),smoothstep(0.,1.,height));
 vec3 col=mix(low,high,1.-exp(-height*8.4));
 vec3 nc=texture2D(noiseMap,vec2(atan(v.z,v.x)/6.283185+.5+tempo*.00025,max(.001,asin(height)/1.570796))).rgb;
 col+=.18*nc.b*smoothstep(.02,.3,height);
 vec3 cloud=mix(vec3(1.62,1.03,.72),vec3(.8,.63,.57),nc.g*.94)+sunHaze*vec3(2.1,1.22,.38);
 col=mix(col,cloud,nc.r*.8);
 col+=vec3(1.,.43,.09)*(.108/(d+.007)+.07*exp(-d*7.)+2.1*exp(-d*28.));
 col+=vec3(13.,11.,8.)*(1.-smoothstep(.026,.028,d));
 gl_FragColor=vec4(col,1.);
 }`,side:T.BackSide,depthWrite:false}))
scene.add(sky)
const water=new Reflector(new T.PlaneGeometry(840,840),{
 textureWidth:film?1280:768,textureHeight:film?720:432,multisample:0,clipBias:.0001,shader:{
 uniforms:{...common,color:{value:null},tDiffuse:{value:null},textureMatrix:{value:null},waves:{value:null}},
 vertexShader:`uniform mat4 textureMatrix;varying vec3 wp;varying vec4 uvR;
 void main(){wp=(modelMatrix*vec4(position,1.)).xyz;uvR=textureMatrix*vec4(position,1.);gl_Position=projectionMatrix*viewMatrix*vec4(wp,1.);}`,
 fragmentShader:`uniform sampler2D waves,tDiffuse; uniform vec3 sun;uniform float tempo;varying vec3 wp;varying vec4 uvR;
 void main(){
 vec3 v=cameraPosition-wp;float dist=length(v);v/=dist;float t=tempo;
 vec2 u=wp.xz;
 vec2 n1=texture2D(waves,u*.059+vec2(.014,.012)*t).xy*2.-1.;
 vec2 n2=texture2D(waves,u.yx*.128-vec2(.018,.012)*t).xy*2.-1.;
 vec2 n3=texture2D(waves,u*.43+vec2(-.017,.026)*t).xy*2.-1.;
 vec2 n=(n1+.55*n2+.26*n3);
 vec3 N=normalize(vec3(.33*n.x,1.,.33*n.y));
 vec3 r=reflect(-v,N);float a=clamp(dot(N,v),0.,1.);
 float f=.12+.82*pow(1.-a,4.6);
 vec2 uv=uvR.xy/uvR.w+n*.091*min(1.,12./dist);
 vec3 refl=texture2D(tDiffuse,clamp(uv,.002,.998)).rgb;
 float shore=length((u-vec2(.2,16.))/vec2(10.,10.8))+.035*sin(.95*u.y+.3*u.x)+.04*sin(u.x*1.4);
 vec3 sea=mix(vec3(.018,.35,.31),vec3(.006,.135,.145),smoothstep(1.,2.,shore))*(.86+n.y*.56);
 float foam=1.-smoothstep(.001,.058,abs(shore-1.-.028*sin(4.*u.x+2.*u.y+t*1.4)-.03*n.x));
 vec3 col=mix(sea,refl,f)+foam*.35;
 float spec=max(0.,dot(sun,r));
 col+=vec3(1.,.67,.24)*(pow(spec,490.)*8.+pow(spec,34.)*.46);
 col=mix(col,vec3(1.38,1.,.63),smoothstep(38.,240.,dist)*.85);
 gl_FragColor=vec4(col,1.);
 }`}})
water.material.uniforms.waves.value=tx('aguaN');water.material.uniforms.tempo=clock
water.rotation.x=-Math.PI/2;scene.add(water)
export {water}
const rt=new T.WebGLRenderTarget(2,2,{type:T.HalfFloatType,samples:film?4:2,depthTexture:new T.DepthTexture(2,2)})
const screen=new T.Scene(),cam=new T.OrthographicCamera(-1,1,1,-1,0,1)
const blurred=[0,1].map(()=>new T.WebGLRenderTarget(2,2,{type:T.HalfFloatType,depthBuffer:false}))
const blur=new T.Scene()
const low={pixels:{value:rt.texture},direction:{value:new T.Vector2()},extract:{value:1}}
blur.add(new T.Mesh(new T.PlaneGeometry(2,2),new T.ShaderMaterial({
 uniforms:low,
 vertexShader:`varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}`,
 fragmentShader:`varying vec2 v;uniform sampler2D pixels;uniform vec2 direction;uniform float extract;
 void main(){
 vec3 sum=vec3(0.);float total=0.;
 for(int i=-9;i<=9;i++){
 float x=float(i),w=exp(-x*x*.037);
 vec3 a=texture2D(pixels,v+x*direction).rgb;
 sum+=w*max(vec3(0.),min(a,vec3(6.))-extract);total+=w;}
 gl_FragColor=vec4(sum/total,1.);
 }` })))
const uniforms={bloom:{value:blurred[1].texture},src:{value:rt.texture},dep:{value:rt.depthTexture},res:{value:new T.Vector2()},focus:{value:1}}
screen.add(new T.Mesh(new T.PlaneGeometry(2,2),new T.ShaderMaterial({
 uniforms,
 vertexShader:`varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}`,
 fragmentShader:`varying vec2 v;uniform vec2 res;uniform sampler2D src,dep,bloom;uniform float focus;
 float depth(vec2 p){return .036/(1.-texture2D(dep,p).r*(1.-.036/560.));}
 float hash(vec2 p){return fract(52.982*fract(dot(p,vec2(.06711056,.00583715))));}
 vec3 curve(vec3 col){return (col*(2.11*col+.105))/(col*(2.14*col+.66)+.176);}
 void main(){
 float z=depth(v);vec3 col=texture2D(src,v).rgb;
 float noise=hash(gl_FragCoord.xy);
 if(z<30.){
 vec2 r=vec2(res.y/res.x,1.)*min(.18,.48/z);
 float occ=0.;
 float a=noise*6.28;
 vec2 q=vec2(cos(a),sin(a));
 for(int i=0;i<12;i++){
 float t=(float(i)+.4)/12.;
 vec2 delta=q*r*(.012+t*t);
 float d1=z-depth(v+delta),d2=z-depth(v-delta);
 float k=.006+.42*t*t;
 occ+=max(0.,d1/sqrt(k*k+d1*d1)+d2/sqrt(k*k+d2*d2)-.07)*(1.-smoothstep(.29,1.4,min(abs(d1),abs(d2))));
 q=mat2(-.737,.676,-.676,-.737)*q;
 }
 col*=exp(-occ*.083);
 }
 col+=texture2D(bloom,v).rgb*.167;
 vec2 u=v-.5;
 col*=focus*(1.055-.61*dot(u,u));
 col=curve(max(col-.008,vec3(0.))*.87);
 col=mix(vec3(dot(col,vec3(.25,.63,.12))),col,1.025);
 col=pow(max(col,vec3(0.)),vec3(.46))+.014*(noise-.5);
 gl_FragColor=vec4(col,1.);
 }` })))
export function resize(){
 let w=innerWidth,h=innerHeight,s=film?1:Math.min(devicePixelRatio,1800/w,1140/h)
 renderer.setSize(w*s,h*s,false);renderer.domElement.style.width='100%';renderer.domElement.style.height='100%'
 rt.setSize(Math.floor(w*s),Math.floor(h*s));uniforms.res.value.set(w*s,h*s)
 camera.aspect=w/h;camera.updateProjectionMatrix()
 for(let dest of blurred)dest.setSize(Math.floor(w*s/4),Math.floor(h*s/4))
 let c=document.querySelector('#tela');c.width=w*devicePixelRatio;c.height=h*devicePixelRatio
}
export function draw(){
 renderer.setRenderTarget(rt);renderer.render(scene,camera)
 for(let j=0;j<2;j++){
 low.pixels.value=j?blurred[0].texture:rt.texture
 low.direction.value.set(j?0:1/blurred[j].width,j?1/blurred[j].height:0)
 low.extract.value=j?0:.98
 renderer.setRenderTarget(blurred[j]);renderer.render(blur,cam)
 }
 renderer.setRenderTarget(null);renderer.render(screen,cam)
}
resize();addEventListener('resize',resize)
// Sonda de luz para os vidros e cromados, captada uma vez sem o próprio carro.
export function environment(surfaces) {
 const cube=new T.WebGLCubeRenderTarget(256,{type:T.HalfFloatType,generateMipmaps:true,minFilter:T.LinearMipmapLinearFilter})
 const eye=new T.CubeCamera(2.66,550,cube)
 eye.position.set(-4.17,1.92,13.18)
 water.visible=false
 eye.update(renderer,scene)
 water.visible=true
 for(let [i,m] of surfaces.entries()){m.envMap=cube.texture;m.envMapIntensity=[1.54,.45,.59,.31,.56,.97][i];m.needsUpdate=true}
}

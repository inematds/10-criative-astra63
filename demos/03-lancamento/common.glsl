uniform vec2 res;
uniform float t;
uniform sampler2D rnd;
const float PI=3.14159265358979;
const float TAU=6.283185307;
const float FL=1.19;
const vec2 dotpos=vec2(.53449,-.148148);
float sat(float x){return clamp(x,0.,1.);}
float s(float a,float b,float x){return smoothstep(0.,1.,(x-a)/(b-a));}
float e(float a,float b,float x){float u=sat((x-a)/(b-a));return u*u*u*(10.+u*(-15.+u*6.));}
float sq(float a){return a*a;}
mat2 rot(float a){float c=cos(a),l=sin(a);return mat2(c,l,-l,c);}
vec3 hash3(float x){
 vec3 p=fract(vec3(x)*vec3(.1031,.1030,.0973));
 p+=dot(p,p.yzx+33.33);
 return fract((p.xxy+p.yzz)*p.zyx);
}
float gauss(float x){return exp(-x*x);}
float tex(vec2 p){return textureLod(rnd,p/1024.,0.).r;}
float noise(vec2 p){
 vec2 f=fract(p); f=f*f*(3.-2.*f);return tex(floor(p)+f+.5);
}
float noise3(vec3 p){
 vec3 i=floor(p),f=fract(p); f=f*f*(3.-2.*f);
 vec2 xy=i.xy+vec2(37.,17.)*i.z+f.xy+.5;
 vec2 v=textureLod(rnd,xy/1024.,0.).rg;
 return mix(v.x,v.y,f.z);
}
const mat2 spin=mat2(.8,-.6,.6,.8);
float fbm(vec2 p){
 float a=.5,f=0.;
 for(int i=0;i<6;i++){f+=a*noise(p);p=spin*p*2.06+37.2;a*=.5;}
 return f;
}
float fb3(vec3 p){
 float a=.5,f=0.;
 for(int i=0;i<6;i++){f+=a*noise3(p);p=p.zxy*2.06+27.1;a*=.5;}
 return f;
}
vec3 tint(float r){return mix(mix(vec3(.19,.65,1.),vec3(.89,.97,1.),s(0.,.55,r)),vec3(1.,.42,.13),s(.55,1.,r));}
float pitch(){return .049-.053*s(5.8,8.5,t)+.082*s(8.2,10.45,t)+1.369*e(9.6,17.6,t)+.51*s(16.,23.,t);}
float bank(){return .028*sin(t*1.4)*s(4.,6.,t)-.12*s(7.,9.9,t)+.34*s(9.8,12.6,t)-.64*s(12.7,16.8,t)+.9*s(16.,23.7,t)-.87*s(23.,31.,t);}
float yaw(){return -.092*sin((t-5.35)*.89)*s(4.,6.,t)+.65*s(11.,17.,t)+.4*s(16.,23.,t);}
vec3 direction(vec2 uv){
 vec3 d=normalize(vec3(rot(bank())*uv,FL));
 d.zy=rot(pitch())*d.zy;
 d.zx=rot(yaw())*d.zx;return d;
}
vec3 sol(){return normalize(vec3(0.,.118,1.));}
vec2 sunpos(){
 vec3 u=sol();u.zx=rot(-yaw())*u.zx;u.zy=rot(-pitch())*u.zy;
 return rot(-bank())*u.xy*FL/max(.05,u.z);
}
vec2 center(){return mix(dotpos*(.955+.015*t),sunpos(),e(3.88,5.41,t));}
float radius(){return mix(.0165,.129,e(3.67,5.82,t));}
vec3 stars(vec3 d) {
 vec3 c=vec3(0.);
 for(int i=0;i<4;i++){
  float freq=80.+float(i)*74.;
  vec3 cell=d*freq;
  vec3 id=floor(cell);
  vec3 a=textureLod(rnd,(id.xy+id.z*vec2(19.,41.)+.5)/1024.,0.).rgb;
  vec3 f=fract(cell)-.14-.72*a;
  float r=length(f)*1080./freq;
  float z=fract(dot(a,vec3(182.,72.,19.)));
  c+=tint(fract(a.x*34.))*(.001+1.32*pow(z,48.))*(gauss(r*1.65)+.045*gauss(r*.33))*(.85+.15*cos(1.57*t+100.*a.y));
 }
 return c;
}

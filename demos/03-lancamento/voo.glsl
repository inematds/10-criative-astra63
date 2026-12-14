// A arraia tem nadadeiras que propagam uma onda, cauda e filamentos.
struct Ray {vec2 p;float size;float tilt;float roll;float turn;float age;float seed;};
Ray path(float id,float tm){
 Ray a;
 float f=tm-9.;
 float mainWing=s(9.,14.2,tm);
 float leave=s(14.1,19.9,tm);
 vec3 rnd=hash3(id*7.31+15.);
 a.seed=id;
 if(id==0.){
  a.p=vec2(-.23+.33*s(9.,13.,tm)-.28*s(13.,17.,tm)+.44*s(16.,19.,tm),-.94+.97*s(8.,12.05,tm)+.055*sin(f*1.25)+.57*s(15.2,20.2,tm));
  a.size=.38+.109*s(9.,12.8,tm)-.41*s(13.8,18.5,tm);
  a.tilt=.8-.64*s(9.,13.,tm)+.28*sin(f*1.67)+.86*leave;
  a.roll=-.38+.71*s(10.,14.,tm)-1.02*leave;
  a.turn=-.29+.73*s(11.5,14.9,tm)-.7*leave;
  a.age=s(15.15,17.65,tm);
 }else{
  float signx=mod(id,2.)*2.-1.;
  float start=6.3+rnd.x*2.2+1.75*step(5.,id);
  if(id==2.) {rnd=vec3(.31,.77,.49);start=6.48;}
  if(id==4.) {rnd=vec3(.69,.39,.53);start=6.98;}
  if(id==5.) {rnd=vec3(.11,.41,.57);start=7.9;}
  if(id==7.) {rnd=vec3(.43,.61,.13);start=8.54;}
  float sp=tm-start;
  float q=s(0.,4.8+rnd.z*2.,sp);
  a.size=(.055+.102*rnd.y+.02*step(6.,id))*(.54+.57*s(0.,5.,sp));
  a.p.x=signx*(.43+rnd.z*.32+.162*cos(sp*.73+rnd.y*6.));
  a.p.y=-.48+(.69+.41*rnd.y)*q-.75*s(10.2,13.6,tm)+.085*sin(sp*1.4)+s(12.6,18.8,tm)*1.01;
  if(id==2.) a.p.x=-.389+.12*sin(.64*sp)-.085*s(12.,15.7,tm);
  if(id==4.) a.p.x=-.682+.097*cos(.63*sp)-.14*s(11.5,15.,tm);
  if(id==5.) a.p.x=.487-.086*sin(.77*sp)+.067*s(8.,11.3,tm)-.206*s(14.,16.4,tm);
  if(id==7.) a.p.x=.737-.052*cos(sp*.97);
  if(id==5.) {a.size*=.85;a.p.y-=.106*s(10.1,12.55,tm);}
  if(id==7.) a.p.y+=.044*s(11.6,13.45,tm);
  a.tilt=.62+.32*cos(.94*sp+id);
  a.turn=signx*(.48+.24*sin(1.36*sp));
  a.roll=signx*(.24+.64*cos(sp*.73));
  a.age=s(14.35+rnd.z,16.4+rnd.x,tm);
  a.size*=s(-.5,1.,sp);
  if(id==1.||id==3.||id==6.||id==8.||id==9.||id==10.) a.size=0.;
 }
 return a;
}
const int W=152;
const int H=84;
const int body=W*H*6;
const int parts=7;
const int strands=parts*128*6;
const int per=body+strands;
vec2 quadUV(int v,int w,int h){
 int vi=v%6,k=v/6;
 vec2 a=vec2(k%w,k/w);
 return (a+vec2(vi==1||vi==3||vi==4,vi==2||vi==4||vi==5))/vec2(w,h);
}
vec3 wing(float u,float v,float ti){
 float x=abs(u);
 float lead=.37-.62*pow(x,1.38)+.134*gauss((x-.117)/.035)-.048*gauss((x-.25)/.077);
 float back=-.43+.44*(1.-exp(-x*3.7))-.25*pow(x,3.);
 float y=mix(lead,mix(back,lead,pow(x,11.)),v);
 float phase=ti*3.04-3.21*x-v*1.35*(1.-pow(x,4.));
 float h=.43*sin(phase)*pow(x,1.45)+.094*pow(x,3.)*sin(phase*1.9)-.195*gauss(x/.177)*pow(max(0.,sin(v*PI)),.62);
 h-=.061*sin(v*PI)*(1.-x);
 h+=.028*sin(phase-4.*v)*v*(1.-x);
 return vec3(u*(1.-.061*sin(phase)*x*x),y,h);
}
vec3 tail(float v,float part,float ti) {
 float k=part-3.;
 float offset=sin(k*2.623)*.17;
 vec3 root=wing(offset,.989,ti);
 float l=v*(1.51-.284*abs(k));
 float bend=sin(l*5.24-ti*3.24+part*.231)-sin(-ti*3.24+part*.231);
 return root+vec3(.095*bend+offset*l*.18,-l,.125*sin(l*4.73-ti*2.73)*l+.14*k*l);
}
vec3 mantaWorld(vec3 p,Ray a){
 p.yz=rot(a.tilt)*p.yz;
 p.xz=rot(a.turn)*p.xz;
 p.xy=rot(a.roll)*p.xy;
 return vec3(a.p,FL)+a.size*p;
}
vec4 project(vec3 p){
 return vec4(p.xy*(2.*FL)*vec2(.5625,1.),.1,p.z);
}

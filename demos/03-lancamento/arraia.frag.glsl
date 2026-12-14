in vec3 local;
in vec3 surface;
in float alpha;
flat in float idx;
out vec4 frag;
void main(){
 vec3 c;
 float opa=1.;
 float v=local.y;
 float x=abs(local.x);
 float dis=0.;
 float heat=idx==0.?1.:.65+.35*sin(2.7*idx);
 if(local.z<.1){
  vec3 nor=normalize(cross(dFdx(surface),dFdy(surface)));
  float fres=1.-abs(dot(nor,normalize(surface)));
  float heave=.65+.29*cos(t*2.6-5.*x-3.2*v)+.1*sin(v*5.);
  vec2 p=vec2(x,(v-.44)*(1.-.84*x));
  float flow=fbm(p*7.+vec2(0.,-.4*t));
  float volt=fbm(p*32.-vec2(0.,1.45*t)+flow*3.);
  float ph=(x+.121*v*v*pow(1.-x,1.6)+.013*sin(v*7.+4.*x)+.014*flow);
  float rays=pow(.5+.5*cos(ph*212.),13.);
  float filigree=pow(.5+.5*cos(ph*636.+sin(v*10.)),7.);
  float cells=pow(noise(p*vec2(85.,36.)+vec2(0.,-.31*t)),7.);
  float blue=s(.14,.88,x+.39*v-.082*sin(24.*x)-.35*(flow-.48));
  vec3 base=mix(vec3(.011,.062,.104),vec3(.022,.369,.52),blue);
  vec3 warm=mix(vec3(1.,.22,.037),vec3(1.,.73,.34),volt);
  vec3 teal=vec3(.075,.95,1.41);
  vec3 spark=mix(warm,teal,blue);
  c=base*(.11+.83*heave)*(.32+volt*.8);
  c+=vec3(.068,.067,.147)*heave;
  c+=spark*((.24*rays+.09*filigree)*s(.05,.39,x)+.45*pow(volt,4.)+cells*1.95)*(.21+heave);
  c+=teal*(.41*fres+1.7*pow(fres,6.));
  // dorsale, taches et nervures
  float body=gauss(x/.116);
  c=mix(c,vec3(.007,.033,.066)*(.2+volt*1.72),body*.87);
  float stripe=abs(x-.173*pow(max(0.,1.-v),.59)-.012*sin(12.*v));
  c+=warm*(.73*gauss(stripe*117.)+.28*gauss(stripe*25.))*sat(1.31-v);
  float gill=gauss((x-.079+.05*v)*26.)*gauss((v-.37)*5.)*pow(.5+.5*sin(v*81.+x*12.),4.);
  c+=vec3(.49,.88,1.)*.64*gill;
  c+=vec3(2.,1.32,.45)*gauss((x-.156)*49.)*gauss((v-.105)*41.);
  float rim=gauss(v*17.)+.79*gauss((1.-v)*21.);
  c+=mix(warm,teal,s(.19,.95,x+.32*v))*rim*(1.16+.72*heave);
  c+=vec3(1.,.47,.102)*(gauss(v*5.3)+.52*gauss((1.-v)*7.))*(.44+volt*.46);
  c+=vec3(.32,.97,1.)*gauss((x-.969)*19.)*.82;
  c=pow(max(vec3(.0),c),vec3(1.29))*vec3(.80,.74,.76)*(.56+.44*heat);
  opa=.945+.05*body;
  dis=.48*x+.27*v+.24*flow;
 }else{
  float core=gauss((local.x-.5)*3.);
  c=mix(vec3(.046,.74,1.2),vec3(1.78,.56,.18),gauss((local.z-4.)*.78))*(.62+2.*core);
  opa=(.92-.79*v);
  dis=.3+.5*v;
 }
 c=mix(c,c.bgr,1.-heat);
 opa*=1.-s(.73,1.24,alpha*1.51+.55*dis);
 c*=1.+alpha*1.67;
 frag=vec4(c*opa,opa);
}

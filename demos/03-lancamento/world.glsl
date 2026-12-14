in vec2 st;
out vec4 frag;
uniform sampler2D intro;
vec3 cosmos(vec3 d) {
 vec3 p=d*3.55+vec3(20.3,7.2,40.8);
 float w=fb3(p);
 float h=fb3(p*2.+w*2.1);
 float a=fb3(p*4.+h*2.6);
 float lanes=abs(d.x*.57+d.y*.26+d.z*.74-.16+.31*(w-.5));
 float field=.13+.97*exp(-lanes*5.);
 float u=(.31*w+.42*h+.27*a);
 float dust=pow(1.73*u,5.)*field;
 vec3 c=mix(vec3(.014,.054,.16),vec3(.18,.048,.041),s(.43,.73,w));
 c=mix(c,vec3(.057,.26,.35),s(.57,.78,h));
 c*=dust*(1.-.94*s(.495,.72,a))*(.75+.42*noise3(p*66.));
 c+=vec3(.0015,.0035,.009)+stars(d)*(.65+1.2*field);
 return c;
}
vec3 sky(vec3 d, bool detail){
 float h=max(.0,d.y);
 float dst=length(d-sol());
 float solar=exp(-dst*3.);
 float cone=s(.14,.0,abs(dst-.106));
 vec3 zen=mix(vec3(.003,.045,.125),vec3(.001,.003,.016),s(.13,.62,h));
 vec3 c=zen+vec3(.023,.155,.255)*exp(-h*6.)+vec3(.37,.073,.045)*exp(-h*12.);
 c+=vec3(1.,.25,.075)*(solar*solar*.43+solar*.05);
 c+=vec3(1.,.22,.035)*exp(-max(dst-.096,0.)*23.)*.74;
 c+=vec3(1.,.39,.105)*exp(-h*45.)*(.21+solar*2.);
 if(detail){
  vec2 p=d.xz/(h+.077);
  p+=vec2(.01,-.026)*t;
  p*=vec2(1.28,1.);
  float w=fbm(p*.43);
  float n=fbm(p*1.32+w*2.33);
  float v=fbm(p*4.1+n*1.5);
  float f=.41*n+.37*w+.22*v;
  float dens=s(.43,.64,f);
  float rim=s(.57,.435,f);
  vec3 cl=mix(vec3(.022,.061,.121),vec3(.003,.009,.028),s(.04,.43,h));
  cl+=vec3(1.,.32,.14)*(solar*.28+.22)*exp(-h*6.);
  cl+=vec3(1.,.46,.155)*(rim*.49+v*.11)*(.24+1.68*solar)*exp(-h*3.2);
  c=mix(c,cl,dens*.93*s(.012,.08,h)*s(.76,.33,h));
  c+=vec3(.86,.5,.4)*pow(w,4.)*.45*(.1+solar);
  c+=stars(d)*s(.13,.48,h)*.52;
 }
 return c*vec3(.89,.72,.76);
}
float swell(vec2 p,bool full){
 float time=t*.91;
 float f=.115*sin(p.x*.85+p.y*1.48-time*1.57)+.069*sin(p.x*1.75-p.y*.63+time*1.73)+.051*sin(p.x*1.3+p.y*2.18+time*1.92);
 p*=vec2(.93,1.9);
 float amp=.105;
 for(int i=0;i<(full?7:3);i++){
  vec2 drift=vec2(time*.49,-time*.73);
  float a=noise(p+drift),b=noise(p*.73-drift);
  f+=amp*((a+b-1.)+.25*abs(a+b-1.));
  amp*=.45;p=spin*p*2.04+12.1;time*=1.37;
 }
 return f;
}
vec3 water(vec3 d){
 float ht=1.48+.33*cos(t*2.15)+.37*sin(t*1.3)+2.6*s(9.,12.,t);
 vec2 eye=vec2(sin(t),t*3.6+1.3*max(t-5.,0.));
 float y=-d.y;
 float dst=(ht-.32)/y;
 float stepMax=.035+.62*dst;
 for(int i=0;i<9;i++){
  float f=ht-dst*y-swell(eye+d.xz*dst,false);
  dst+=f/max(y,.145)*.72;
 }
 dst=clamp(dst,.1,10000.);
 vec2 p=eye+d.xz*dst;
 float eps=.0016+.00135*dst;
 vec2 delta=vec2(eps,0.);
 float h1=swell(p+delta,true)-swell(p-delta,true);
 float h2=swell(p+delta.yx,true)-swell(p-delta.yx,true);
 vec3 n=normalize(vec3(-h1,eps*2.,-h2));
 vec3 refl=reflect(d,n);refl.y=abs(refl.y);
 float fr=pow(1.-sat(dot(n,-d)),4.);
 float light=dot(refl,sol());
 float dref=length(refl-sol());
 float fres=.088+.89*fr;
 vec3 c=sky(refl,false)*fres;
 c+=vec3(.001,.047,.082)*(.27+.59*n.z+.32*sin(p.y*1.4));
 c+=vec3(.047,.24,.225)*pow(sat(n.z),3.);
 c+=vec3(1.,.51,.17)*fres*(s(.127,.092,dref)*4.+.54*exp(-dref*8.)+.42*s(.91,1.,light));
 c=mix(c,sky(d,false)*.4,s(72.,1000.,dst));
 c*=mix(vec3(.29,.49,.66),vec3(1.,.88,.57),exp(-dref*10.));
 return c;
}
vec3 ocean(vec2 uv,vec3 d){
 float h=d.y;
 vec3 c;
 float rr=length(uv-center())/radius();
 if(h<-.001&&t>4.26) c=water(d);
 else {
  c=sky(d,true);
  vec2 p=(uv-center())/radius();
  float grain=fbm(p*vec2(4.,16.)-t*.08);
  vec3 sun=mix(vec3(2.1,.28,.047),vec3(4.,2.6,1.22),s(-.98,.88,p.y+(grain-.5)*.55));
  c=mix(c,sun,s(1.01,.992,rr));
  c+=vec3(1.,.55,.21)*exp(-abs(rr-1.)*60.)*.34;
 }
 if(h>.32) c=mix(c,cosmos(d),s(.32,.745,h));
 return c;
}
vec3 typeIntro(vec2 uv){
 float zoom=.955+.015*t;
 float jump=e(3.74,5.84,t);
 float scale=zoom;
 vec2 q=uv/scale;
 vec2 tc=q*vec2(.5625,-1.)+.5;
 vec4 g=texture(intro,tc)*float(abs(q.x)<.888&&abs(q.y)<.5);
 float glyph=32.*g.g/max(g.a,.001);
 float pos=max(0.,t-.37)*8.47;
 float vis=s(glyph-1.,glyph-.54,pos);
 vec3 color=mix(vec3(1.19,1.1,.92),vec3(1.1,.77,.41),sat(g.r*4.));
 float display=1.-s(3.61,3.93,t-.22*(q.x+.5)-.061*noise(q*158.));
 vec3 c=color*vis*g.a*display;
 float x=length(uv-center());
 float a=s(.0169,.0155,x);
 c+=vec3(2.,.68,.09)*.088*exp(-x*30.)*s(3.14,3.26,t)*(1.-s(3.6,4.1,t));
 return c;
}
uniform float caret,cy;
vec3 first(vec2 uv,vec3 d,vec3 scene){
 float sw=e(4.72,5.91,t);
 vec3 c=vec3(.00095,.0029,.009)+vec3(.006,.019,.036)*gauss(length((uv+vec2(.43,-.29))*1.75));
 c+=stars(direction(uv*.81+vec2(t*.012,0.)))*.115;
 c+=vec3(.03,.02,.018)*gauss(length(uv-vec2(.56,-.15))*3.);
 float x=length(uv-center())/radius();
 float mask=s(1.04,.96,x);
 float rise=s(.3,1.7,x)*sw;
 c=mix(c,scene,sw);
 c=mix(c,vec3(3.,1.06,.17),mask*s(3.14,3.23,t)*(1.-sw));
 c+=typeIntro(uv);
 vec2 rel=abs(uv/(.955+.015*t)-vec2(caret,cy));
 float blink=(.45+.55*s(0.,.2,t))*s(3.51,3.27,t);
 c+=vec3(2.5,.83,.16)*blink*s(.005,.0038,rel.x)*s(.082,.08,rel.y);
 return c;
}
// ESPACO
void main(){
 vec2 uv=(gl_FragCoord.xy-.5*res)/res.y;
 vec3 d=direction(uv);
 vec3 c=vec3(0);
 if(t>3.47){
  if(t<17.75) c=ocean(uv,d);
  else c=cosmos(d);
 }
 if(t<5.83)c=first(uv,d,c);
 if(t>23.)c=spiralClouds(c,uv);
 if(t>15.84&&t<28.4)c=planet(c,uv);
 c*=1.-.81*s(29.3,32.07,t)*gauss(length(uv*vec2(1.,1.81)));
 frag=vec4(max(c,0.),1.);
}

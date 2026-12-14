vec3 giant(vec3 n,vec3 d,System a){
 vec3 q=vec3(dot(n,a.right),dot(n,a.n),dot(n,a.front));
 q.xz=rot(t*.147)*q.xz;
 vec3 map=q*vec3(2.5,5.9,2.5);
 float swirl=fb3(map*1.79);
 map+=vec3(.36*swirl,swirl*.37,.39*swirl);
 float v=fb3(map*4.78+swirl*2.4);
 float z=map.y+(v-.5)*.35;
 float fine=fb3(q*vec3(69.,151.,69.)+v*5.);
 float h=fbm(vec2(2.,z*2.8+.15*fine));
 float bands=.35*h+.27*swirl+.23*v+.15*fine;
 vec3 base=mix(vec3(.041,.071,.112),vec3(.089,.532,.67),s(.29,.54,bands));
 base=mix(base,vec3(.67,.835,.957),s(.47,.65,bands));
 float rust=sin(z*1.57+1.37)+.43*sin(6.3*z+1.)+.37*(h-.5);
 base=mix(base,mix(vec3(.21,.039,.023),vec3(1.4,.68,.259),s(.32,.69,bands)),s(.26,.92,rust));
 base*=.47+.67*fine+.6*h;
 float light=dot(n,a.light);
 float mu=sat(-dot(n,d));
 float dist=-dot(n,a.n)/dot(a.light,a.n);
 float shadow=dist>0.?rings(length(n+dist*a.light)):0.;
 vec3 litColor=mix(vec3(1.74,.62,.25),vec3(1.21,1.03,.93),s(.02,.58,light));
 vec3 day=litColor*(.87*sqrt(sat(light+.047))+.11*s(-.21,.3,light))*(1.-shadow*.87);
 vec3 ambient=vec3(.015,.039,.071)*(.45+.37*q.y)+vec3(.002,.001,.009);
 vec3 c=base*(day+ambient);
 float rim=pow(1.-mu,3.);
 vec3 air=mix(vec3(.051,.34,.79),vec3(1.45,.73,.2),s(.04,.72,light));
 c+=air*(.35*rim+2.05*pow(1.-mu,12.)+.083*(1.-mu))*(.23+.88*s(-.51,.6,light));
 return c;
}
vec3 stone(vec3 n,vec3 d,vec3 l){
 vec3 p=n;p.xy=rot(.13*t)*p.xy;
 float r=fb3(p*4.76),v=fb3(p*17.3+1.87*r);
 float lum=dot(n,l)+.14*(v-.53);
 vec3 b=mix(vec3(.092,.064,.051),vec3(.93,.864,.75),s(.29,.762,r*.5+v*.5));
 vec3 c=(vec3(.98,.65,.42)*s(-.12,.32,lum)*(.21+.85*sat(lum))+.013*vec3(.36,.71,1.))*b*v*1.9;
 return c+vec3(.148,.43,.56)*pow(1.-abs(dot(n,d)),7.)*(.14+sat(lum));
}
vec3 planet(vec3 color,vec2 uv){
 vec3 d=normalize(vec3(uv,FL));
 System a=systemAt(t);
 float hit=hitBall(d,a.center,1.);
 float hm=hitBall(d,a.moon,.126);
 float slant=dot(d,a.n);
 float hr=dot(a.center,a.n)/slant;
 vec3 c=color;
 float edge=length(a.center-dot(d,a.center)*d)-1.;
 vec3 tangent=normalize(d*dot(d,a.center)-a.center);
 float sunAmt=s(-.48,.95,dot(tangent,a.light));
 if(hit<1000.){
  vec3 n=normalize(hit*d-a.center);
  c=giant(n,d,a);
 }else if(edge<1.){
  vec3 halo=mix(vec3(.026,.195,.394),vec3(1.24,.513,.149),sunAmt);
  c+=halo*(.14+.82*sunAmt)*(exp(-edge*12.)*.35+1.43*exp(-edge*105.));
 }
 if(hm<min(hit,1000.))c=stone(normalize(hm*d-a.moon),d,a.light);
 if(hr>0.&&hr<min(hit,hm)){
  vec3 q=d*hr-a.center;
  float radius=length(q);
  float density=rings(radius);
  float l=sunlight(-q,a.light);
  vec3 ice=mix(vec3(.03,.177,.33),vec3(1.,.612,.27),s(1.28,1.96,radius+sin(radius*61.)*.11));
  vec3 ring=ice*(.56+.46*noise(vec2(radius*220.,2.)))*(.11+l*1.11);
  ring+=vec3(.17,.26,.41)*l*(1.-density);
  float coverage=sat(1.-exp(-density*(.82+.51/max(.081,abs(slant)))));
  c=mix(c,ring*vec3(.65,.73,.89),coverage*s(.0,.18,hr)*mix(.54,.98,s(17.4,21.5,t)));
 }
 // raio estelar por trás do limbo
 vec3 flare=normalize(a.center+normalize(a.light-dot(a.light,normalize(a.center))*normalize(a.center))*(1.08+.06*sin(t*1.38)));
 vec2 offset=uv-flare.xy/max(.02,flare.z)*FL;
 float power=s(18.9,21.74,t)*s(25.5,22.23,t);
 float radial=length(offset);
 c+=power*vec3(1.45,.489,.142)*(.0022/(.00017+radial*radial)+gauss(radial*6.)*.27+.27*gauss(offset.y*379.)*gauss(offset.x*2.83));
 return mix(color,c,a.fade);
}

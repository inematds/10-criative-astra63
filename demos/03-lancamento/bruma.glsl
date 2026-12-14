vec3 spiralClouds(vec3 old,vec2 uv){
 Spiral g=gal();
 vec2 q=rot(-g.bank)*(uv-g.origin)/g.size;
 vec2 mid=q/vec2(1.,g.height);
 float r=length(mid);
 float ds=length(q);
 float strength=g.intensity;
 vec3 c=old;
 if(r<1.72){
  vec3 sum=vec3(0.);
  float atten=1.;
  float jitter=tex(gl_FragCoord.xy)*.65;
  for(int j=0;j<8;j++){
   float h=(float(j)+jitter-3.82)*.012;
   vec2 p=rot(-g.angle)*((q+vec2(0.,h*sqrt(1.-sq(g.height))))/vec2(1.,g.height));
   float dist=length(p);
   vec2 u=rot(-twist(dist))*p;
   float f=fbm(u*7.4+vec2(h*7.1,15.7));
   float m=fbm(p*54.+f*2.+.96*h);
   float k=fbm(u*82.+m*2.9);
   float thick=gauss(h/(.018+.041*exp(-dist*8.)));
   float angle=atan(u.y,u.x)+1.52*(f-.46)+.34*(m-.45);
   float arms=.5+.5*cos(angle*2.);
   float cloud=pow(arms,6.)+.145*pow(.5+.5*cos(angle*4.-.74),4.)+.021;
   float bright=(.36*f+.41*m+.23*k);
   float haze=pow(bright*1.97,3.38)*thick*(.047+cloud)*exp(-dist*2.09);
   vec3 dust=mix(vec3(.051,.178,.43),vec3(.38,.76,1.2),s(.43,.65,m));
   dust=mix(dust,vec3(.99,.136,.161),s(.48,.74,f)*.89);
   dust=mix(dust,vec3(1.7,.64,.148),s(.356,.089,dist));
   float occlusion=s(.48,.71,.54*k+.46*f)*s(.21,.86,arms)*thick*.85;
   sum+=dust*haze*atten*.52;
   atten*=1.-occlusion;
  }
  vec3 nucleus=vec3(1.61,.59,.142)*(.27*gauss(r*6.6)+1.44*gauss(r*11.8))+vec3(1.,.715,.49)*5.61*gauss(r*27.);
  sum+=nucleus*(.4+.6*atten);
  c=c*(1.-strength*(1.-atten)*s(1.33,.77,r))+sum*strength*s(1.32,.79,r);
 }
 c+=vec3(1.,.43,.12)*(.09*gauss(ds*5.)+.032*gauss(ds*2.5))*strength;
 float f=s(29.2,30.82,t)*s(32.58,31.2,t);
 c+=vec3(1.6,.48,.072)*f*(.31*gauss(length(uv-g.origin)*11.)+.24*gauss(abs(uv.y-g.origin.y)*420.)*gauss(abs(uv.x)*2.4)+gauss(length(uv-g.origin)*117.)*3.4);
 return c;
}

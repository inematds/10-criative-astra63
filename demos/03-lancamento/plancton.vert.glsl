out vec3 glow;
void main(){
 int k=gl_VertexID;
 vec3 a=hash3(float(k)*3.74+172.);vec3 b=hash3(float(k)+61.56);
 float z=fract(a.x-.128*t)*31.;
 float tm=t-7.4-1.9*b.z;
 float lift=.15+5.1*s(-.53,3.1,tm)+9.*s(1.7,4.3,tm);
 vec3 p=vec3((a.y-.5)*26.+.31*sin(t*1.8+b.x*64.),-.01+lift*pow(a.z,2.8)+.17*cos(2.6*t+a.y*154.),z);
 p.y-=1.48+.33*cos(t*2.15)+.37*sin(t*1.3)+2.6*s(9.,12.,t);
 p.zx=rot(-yaw())*p.zx;p.zy=rot(-pitch())*p.zy;p.xy=rot(-bank())*p.xy;
 float strength=s(5.4,7.96,t)*s(12.62,10.73,t)*s(30.,17.,z)*s(.8,3.,z);
 float size=(2.1+pow(b.y,6.)*7.2)*res.y/1080.*5./max(.5,p.z);
 float sparkle=.08+.92*pow(.5+.5*cos(5.*t+51.*a.z),3.);
 gl_Position=vec4(p.xy*(2.*FL)*vec2(.5625,1.),0.,p.z);
 gl_PointSize=max(1.,size);
 glow=mix(vec3(.01,.64,1.),vec3(1.49,.55,.091),s(.37,.8,b.x))*sparkle*strength*min(1.,size)*1.28;
}

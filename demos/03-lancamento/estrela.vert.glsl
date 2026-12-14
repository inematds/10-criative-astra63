out vec3 glow;
void main(){
 int k=gl_VertexID;
 Spiral g=gal();
 vec3 a=textureLod(rnd,(vec2(k%1024,k/1024)+.5)/1024.,0.).rgb;
 vec3 b=textureLod(rnd,(vec2(k%1024,k/1024)+vec2(61.5,511.5))/1024.,0.).rgb;
 float r=pow(a.x+.0035*b.x,1.36)*1.14;
 float f=(b.x+b.y+a.y-1.5)*(.37+.45*r);
 float u=twist(r)+g.angle+PI*float(k%2)+f+float(k%7==0)*b.y*TAU;
 float h=sqrt(1.-sq(g.height));
 float disp=(a.z-.5)*(.045+.36*pow(b.x,14.));
 vec2 uv=rot(g.bank)*(vec2(r*cos(u),r*g.height*sin(u)+disp*h))*g.size+g.origin;
 if(t<27.7){System sys=systemAt(t);vec3 d=normalize(vec3(uv,FL));if(hitBall(d,sys.center,1.)<100.){gl_Position=vec4(3.,3.,0.,1.);gl_PointSize=1.;return;}}
 float hot=pow(b.z,16.);
 float bright=(.065+1.91*hot)*(.54+.46*sin(2.*t+f*9.))*s(1.18,.37,r)*s(0.,.11,r);
 float size=(.66+hot*2.6)*res.y/1080.;
 glow=mix(tint(a.y),vec3(1.,.56,.24),s(.44,.08,r))*bright*g.intensity*min(1.,sq(size))*min(1.,g.size*g.size*3.)*1.56;
 gl_Position=vec4(uv*vec2(1.125,2.),0.,1.);
 gl_PointSize=max(1.,size);
}

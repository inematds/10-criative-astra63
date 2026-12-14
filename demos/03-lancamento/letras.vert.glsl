uniform sampler2D intro;
out vec3 glow;
void main(){
 int k=gl_VertexID;
 vec2 px=vec2(k%1920,k/1920);
 vec2 tc=(px+.5)/vec2(1920.,1080.);
 vec4 g=textureLod(intro,tc,0.);
 if(g.a<.05){gl_Position=vec4(-2.,-2.,0.,1.);gl_PointSize=1.;return;}
 vec3 r=textureLod(rnd,(px+.5)/1024.,0.).rgb;
 vec2 q=(tc-.5)*vec2(16./9.,-1.);
 float x=t-.22*(q.x+.5)-.061*noise(q*158.);
 float a=s(3.61,3.93,x);
 float prog=e(3.68,4.99-.28*r.x,x);
 float spread=sin(PI*prog);
 float angle=spread*(.16+.47*r.y)-.58*prog;
 vec2 offset=q*(.955+.015*t)-center();
 vec2 pos=center()+(1.-prog)*(rot(angle)*offset)+spread*vec2(.22*(r.z-.5),.32*(r.y-.5)+.11*sin(q.x*10.+prog*5.));
 float l=.12+3.*pow(r.z,7.);
 gl_Position=vec4(pos*vec2(1.125,2.),0.,1.);
 float size=(1.19+.62*l)*res.y/1080.;
 gl_PointSize=max(1.,size);
 glow=mix(vec3(1.,.53,.14),vec3(.35,.79,1.),r.y*r.y)*a*g.a*l*sat(size*size)*s(1.,.62,prog)*1.53;
}

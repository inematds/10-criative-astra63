out vec3 glow;
void main(){
 int k=gl_VertexID;
 vec3 a=hash3(334.+float(k)*3.02),b=hash3(float(k)*4.53);
 float z=fract(a.z+.095*t);
 float dim=s(.01,.31,z)*s(1.,.77,z);
 vec2 x=(a.xy-.5)*vec2(2.6,1.6);
 x=rot(-bank()*.61)*x*(.14+z*1.5);
 float bright=pow(b.y,6.);
 float fl=.25+.75*sq(sin(b.x*9.+t*2.7));
 float rate=s(23.7,26.2,t)*s(31.47,29.,t);
 float size=(.95+3.3*bright+7.*pow(b.z,27.))*res.y/1080.*(.41+1.3*z);
 gl_Position=vec4(x*vec2(1.125,2.),0.,1.);
 gl_PointSize=max(1.,size);
 glow=tint(b.x)*(.09+bright*2.75)*dim*fl*rate;
}

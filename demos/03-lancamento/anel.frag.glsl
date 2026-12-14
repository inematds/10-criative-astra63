in vec3 light;
flat in vec2 rndV;
out vec4 frag;
void main(){
 vec2 f=gl_PointCoord*2.-1., p=rot(rndV.x)*f;
 float k=noise(p*3.9+rndV.x*.24);
 float r=length(p*vec2(1.38,1.))+.39*(k-.46);
 float l=.034+max(0.,dot(f,vec2(-.78,-.64))+.31*(k-.48));
 vec3 col=light*l*(.46+k);
 float a=s(.97,.77,r)*rndV.y;
 frag=vec4(col*a,a);
}

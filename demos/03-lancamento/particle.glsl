in vec3 glow;
out vec4 frag;
void main(){
 vec2 a=gl_PointCoord*2.-1.;
 float d=dot(a,a);
 frag=vec4(glow*max(0.,exp(-d*4.)-.018),0.);
}

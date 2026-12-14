out vec3 light;
flat out vec2 rndV;
void main(){
 int k=gl_VertexID;
 vec3 a=hash3(float(k)*1.768+671.);
 vec3 b=hash3(float(k)*2.702+3.);
 System g=systemAt(t);
 float r=1.27+1.09*a.x;
 float plane=(b.x-.5)*(.042+.154*pow(b.z,8.));
 float theta=TAU*a.y+(.12*t-2.4)/pow(r*.5,1.5);
 vec3 q=r*(g.right*cos(theta)+g.front*sin(theta))+plane*g.n;
 vec3 p=g.center+q;
 float diameter=(.0006+.002*b.y+.014*pow(a.z,28.))*(.3+.7*b.z);
 float brightness=(.15+.95*sunlight(-q,g.light))*(.51+.49*rings(r));
 float sz=res.y*FL*diameter/max(.015,p.z);
 vec3 d=normalize(p);
 float hide=min(hitBall(d,g.center,1.),hitBall(d,g.moon,.126));
 if(p.z<.036||hide<length(p)||sz<.38||rings(r)<.094||sz>180.){
  gl_Position=vec4(-2.,-2.,0.,1.);gl_PointSize=1.;return;
 }
 gl_Position=vec4(p.xy*(2.*FL)*vec2(.5625,1.),0.,p.z);
 gl_PointSize=max(1.,sz);
 light=mix(vec3(.38,.57,.82),vec3(1.5,.85,.4),a.z)*brightness;
 rndV=vec2(a.x*64.+t*b.x*1.7,g.fade*s(.03,.17,p.z)*s(180.,112.,sz)*sat(sz*sz));
}

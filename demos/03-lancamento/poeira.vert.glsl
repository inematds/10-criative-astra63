out vec3 glow;
void main(){
 int k=gl_VertexID;
 vec3 a=hash3(float(k)+31.1);
 vec3 b=hash3(float(k)*8.764+72.8);
 float id=k<22000?0.:1.+float(k%10);
 float life=fract(a.x+t*.54);
 float q=life*life;
 Ray fish=path(id,t-q*1.37);
 float ti=(t-q*.71)*.855+id*13.;
 vec3 local=wing(a.y*2.-1.,.99-b.y*fish.age,ti);
 if(b.x<.22) local=tail(a.y,floor(b.z*6.9),ti);
 float f=path(id,t).age;
 local+=vec3((b.x-.5)*.47,-.84-.24*a.z,(b.y-.5)*.5)*q;
 vec3 p=mantaWorld(local,fish);
 float scattered=(.07+.67*f)*life;
 p+=vec3(cos(b.x*PI*14.+q*2.),sin(a.z*TAU+q),b.z*2.-1.)*scattered*fish.size;
 p.xy+=vec2(-.22,.024)*life*f;
 gl_Position=project(p);
 float scale=fish.size*s(19.5,16.8,t);
 float size=.57+pow(b.y,6.)*4.4;
 gl_PointSize=max(1.,size*res.y/1080.*(1.16+scale*1.4));
 float brightness=s(0.,.3,life)*s(1.,.57,life)*(.17+pow(b.y,5.)*1.47);
 glow=mix(vec3(1.88,.55,.115),vec3(.08,1.,1.59),b.x)*brightness*scale*(.88+3.*f);
}

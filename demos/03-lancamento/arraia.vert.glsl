out vec3 local;
out vec3 surface;
out float alpha;
flat out float idx;
void main(){
 int k=gl_VertexID%per;
 float i=10.-float(gl_VertexID/per);
 idx=i;
 Ray a=path(i,t);float ti=t*.855+i*13.;
 vec3 point;
 if(k<body){
  vec2 uv=quadUV(k,W,H);
  float u=uv.x*2.-1.;
  local=vec3(u,uv.y,0.);
  point=wing(u,uv.y,ti);
 }else{
  int h=(k-body)/(128*6);
  vec2 uv=quadUV((k-body)%(128*6),1,128);
  point=tail(uv.y,float(h),ti);
  float width=(h==3?.012:.0038)*(1.-uv.y*.96);
  point.x+=width*(uv.x*2.-1.);
  local=vec3(uv,float(h)+1.);
 }
 surface=mantaWorld(point,a);
 gl_Position=project(surface);
 alpha=a.age;
}

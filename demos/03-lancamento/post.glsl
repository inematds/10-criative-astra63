in vec2 st;
out vec4 frag;
uniform sampler2D src,b0,b1,b2,b3,b4,b5,b6,title;
vec3 tone(vec3 a){
 a=max(a,0.);
 vec3 apple=(a*(2.51*a+.03))/(a*(2.43*a+.59)+.14);
 return pow(min(apple,vec3(1.)),vec3(1./2.2));
}
vec3 smoothGlow(sampler2D level,vec2 x){
 vec2 r=.48/vec2(textureSize(level,0));
 return .25*(texture(level,x+r).rgb+texture(level,x-r).rgb+texture(level,x+r*vec2(1.,-1.)).rgb+texture(level,x+r*vec2(-1.,1.)).rgb);
}
void main(){
 vec2 uv=(st-.5)*vec2(16./9.,1.);
 float chrom=.00105*dot(uv,uv);
 vec3 c=vec3(texture(src,st+uv*chrom).r,texture(src,st).g,texture(src,st-uv*chrom).b);
 vec3 bloom=.069*texture(b0,st).rgb+.058*texture(b1,st).rgb+.061*texture(b2,st).rgb+.082*smoothGlow(b3,st)+.108*smoothGlow(b4,st)+.146*smoothGlow(b5,st)+.23*smoothGlow(b6,st);
 c+=bloom*mix(.32,.71,s(3.5,6.,t));
 c*=1.-.51*dot(uv,uv);
 c=tone(c*.83);
 if(t>29.){
  float u=s(30.15,31.92,t-.39*uv.x);
  vec2 q=uv/(.97+.042*s(29.,36.,t));
  vec3 face=texture(title,.5+q*vec2(.5625,-1.)).rgb;
  float dot=s(.0085,.0074,length(q+vec2(0.,.09)));
  float light=gauss((q.x+.95-(t-30.2)*.53+q.y*.35)*4.);
  vec3 ink=mix(vec3(.86,.90,.96),vec3(1.,.91,.737),s(-.51,.32,q.x+q.y*1.3))+light*vec3(.24,.24,.23);
  c=mix(c,ink,u*face.r);
  c+=vec3(1.,.61,.29)*(dot+.3*gauss(length(q+vec2(0.,.09))*42.))*s(30.95,31.7,t);
  c=mix(c,vec3(1.,.90,.799),s(31.1,32.5,t)*face.g);
 }
 c+=(tex(gl_FragCoord.xy+floor(283.*vec2(t,t*2.1)))-.5)*.015;
 frag=vec4(c,1.);
}

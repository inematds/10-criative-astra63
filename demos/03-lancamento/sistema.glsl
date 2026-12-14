struct System {
 vec3 center;vec3 n;vec3 right;vec3 front;vec3 light;vec3 moon;
 float scale;float fade;
};
System systemAt(float u){
 System a;
 float rise=e(13.,21.5,u), pull=s(18.,26.8,u),exit=s(24.1,29.3,u);
 float x=-.34+.86*rise-.5*s(20.1,25.8,u)-1.76*exit;
 float y=1.86-1.75*rise-.134*pull-.72*exit;
 a.scale=1.61+.49*s(16.,20.8,u)+3.08*s(20.15,25.9,u)+5.46*exit;
 a.fade=s(15.84,18.53,u)*s(28.4,26.8,u);
 vec3 dir=normalize(vec3(x,y,FL));
 a.center=dir*a.scale;
 vec3 r=normalize(cross(vec3(0.,1.,0.),dir));
 vec3 up=cross(dir,r);
 float tilt=-.49+1.06*s(17.4,24.5,u)-.96*s(24.4,29.,u);
 float inclination=.37-.32*s(15.4,19.6,u)+.323*s(19.75,24.75,u);
 a.right=r*cos(tilt)+up*sin(tilt);
 a.n=(up*cos(tilt)-r*sin(tilt))*cos(inclination)-dir*sin(inclination);
 a.front=cross(a.right,a.n);
 float theta=.26-.57*s(18.,22.6,u)+.69*s(22.5,26.7,u);
 a.light=normalize(-.85*r+.33*up-dir*theta);
 float ma=-2.32+.318*(u-22.);
 a.moon=a.center+1.56*(cos(ma)*a.right+sin(ma)*a.front)+(.335+.14*sin(ma*3.))*a.n;
 return a;
}
float hitBall(vec3 rd,vec3 pos,float size){
 float b=dot(rd,pos);
 float k=size*size-dot(pos,pos)+b*b;
 return (k<0.||b<0.)?10000.:b-sqrt(max(0.,k));
}
float rings(float d){
 float bands=.31+.23*sin(d*141.)+.16*sin(d*63.)+.19*sin(d*376.);
 bands+=.24*noise(vec2(d*166.,0.))+.21*noise(vec2(d*981.,4.));
 bands*=.34+.57*s(1.18,1.59,d)+.54*s(1.61,1.87,d);
 bands*=1.-.92*s(1.776,1.794,d)*s(1.862,1.849,d);
 bands*=1.-.87*s(2.052,2.06,d)*s(2.184,2.146,d);
 return sat(bands)*s(1.14,1.33,d)*s(2.41,2.12,d);
}
float sunlight(vec3 p,vec3 dir){
 float d=length(p-dir*max(0.,dot(p,dir)));
 return s(.98,1.04,d);
}

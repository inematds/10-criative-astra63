struct Spiral {float size; vec2 origin; float bank;float angle;float height;float intensity;};
Spiral gal(){
 Spiral g;
 float enter=e(23.1,28.77,t);
 float end=e(29.3,31.84,t);
 g.size=(2.45-1.87*s(24.1,28.27,t)-.103*s(27.9,30.9,t))*pow(.013,end);
 g.origin=vec2(1.48,.55)*(1.-enter)+vec2(.0,-.09)*s(28.68,31.56,t);
 g.bank=-.41+.79*s(23.8,28.2,t)-.68*s(28.2,31.8,t);
 g.angle=-2.96+.325*(t-26.)+3.9*end;
 g.height=.205+.396*s(24.6,29.55,t)+.398*end;
 g.intensity=s(23.1,26.9,t)*s(31.84,31.02,t);
 return g;
}
float twist(float r){return -3.47*log(1.+r*4.5);}

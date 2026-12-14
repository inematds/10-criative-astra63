"""Amostragem da trajetória a 30 fps. O eixo -X é o sentido da janela."""
from math import sin,pi
F=36*1420/1672
N=420
# quadro, X, Y, altura, giro, inclinação, distância de foco, lente
pontos=[(120,-1,0,1.09,0,0,4.8,F),
        (174,-1.092,.638,1.058,14,-.84,3.68,F),
        (238,-1.135,2.04,1.01,33.8,-1.38,2.78,31.2),
        (285,-1.082,3.01,1.059,36.8,-.13,2.51,30.8),
        (349,-.85,4.084,1.237,22.6,.64,3.19,29.2),
        (420,-.50,4.796,1.341,10.64,.74,2.56,28.72)]
def pose(i):
 if i<=120:
  u=i/120
  return (-u+sin(2*pi*u)/(2*pi),0,1.09,0,0,4.8,F)
 def speed(j,k):
  if j==0 or j==len(pontos)-1:return 0
  a,b,c=pontos[j-1:j+2]
  f=(b[k]-a[k])/(b[0]-a[0]);g=(c[k]-b[k])/(c[0]-b[0])
  return 0 if f*g<=0 else 2*f*g/(f+g)
 j=next(j for j in range(len(pontos)-1) if i<=pontos[j+1][0])
 a=pontos[j];b=pontos[j+1];dt=b[0]-a[0];u=(i-a[0])/dt
 return tuple((1-3*u*u+2*u**3)*a[k]+(3*u*u-2*u**3)*b[k]+dt*u*(1-u)*((1-u)*speed(j,k)-u*speed(j+1,k)) for k in range(1,8))

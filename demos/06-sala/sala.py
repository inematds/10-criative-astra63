"""Sala de dezembro | construção original em metros. Executar no Blender 4.0."""
import bpy, math, os, sys, random, time
from math import pi,sin,cos,sqrt,exp,radians
from mathutils import Vector,Matrix,Euler
sys.path.insert(0,os.getcwd())
R=random.Random(26); rand=R.uniform
bpy.ops.wm.read_factory_settings(use_empty=True)
import dispositivo
s=bpy.context.scene
s.render.engine='CYCLES'
s.cycles.device='CPU' if os.getenv('CPU') else 'GPU'
s.render.fps=30
s.unit_settings.system='METRIC'
s.cycles.use_denoising=False
s.cycles.use_adaptive_sampling=False
s.cycles.max_bounces=6
s.cycles.diffuse_bounces=4
s.cycles.glossy_bounces=3
s.cycles.transparent_max_bounces=8
s.cycles.sample_clamp_indirect=4
s.cycles.caustics_reflective=False
s.cycles.caustics_refractive=False
s.cycles.blur_glossy=1.0
s.render.use_persistent_data=True
s.render.image_settings.file_format='PNG'
s.render.image_settings.color_mode='RGB'
s.render.image_settings.compression=15
s.view_settings.view_transform='AgX'
s.view_settings.look='AgX - Medium High Contrast'
s.view_settings.exposure=-.78
s.world=bpy.data.worlds.new('Exterior')
s.world.use_nodes=True
nodes=s.world.node_tree.nodes
nodes['Background'].inputs[0].default_value=(1.0,.945,.945,1)
nodes['Background'].inputs[1].default_value=1.08
def layer(name):
 global C
 C=bpy.data.collections.new(name); s.collection.children.link(C)
def rgb(h):
 if type(h)!=str:return h
 return tuple(((v/255+.055)/1.055)**2.4 if v>10 else v/3294.6 for v in bytes.fromhex(h))+(1,)
def mat(name,col,rough=.53,metal=0,sheen=0,emit=None):
 m=bpy.data.materials.new(name);m.use_nodes=True
 a=m.node_tree.nodes['Principled BSDF'];a.inputs['Base Color'].default_value=rgb(col)
 m.diffuse_color=rgb(col)
 a.inputs['Roughness'].default_value=rough
 a.inputs['Metallic'].default_value=metal
 a.inputs['Sheen Weight'].default_value=sheen
 if emit:
  a.inputs['Emission Color'].default_value=rgb(emit[0]);a.inputs['Emission Strength'].default_value=emit[1]
 return m
def shader(m):return m.node_tree.nodes['Principled BSDF']
def node(m,k,x,y=0):
 a=m.node_tree.nodes.new('ShaderNode'+k);a.location=(x,y);return a
def plug(m,n,o,n2,i):m.node_tree.links.new(n.outputs[o],n2.inputs[i])
def bump(m,a,st,dist):
 b=node(m,'Bump',-260,-220)
 b.inputs['Strength'].default_value=st;b.inputs['Distance'].default_value=dist
 plug(m,a,0,b,'Height');plug(m,b,0,shader(m),'Normal')
def image(m,file,scale,coord='Object',perm=None,phase=0,z=0):
 a=node(m,'TexCoord',-1180,z)
 v=node(m,'VectorMath',-800,z);v.operation='MULTIPLY_ADD'
 if perm:
  t=node(m,'SeparateXYZ',-1000,z);u=node(m,'CombineXYZ',-890,z)
  plug(m,a,coord,t,0)
  for j,k in enumerate(perm):plug(m,t,k,u,j)
  plug(m,u,0,v,0)
 else:plug(m,a,coord,v,0)
 v.inputs[1].default_value=scale;v.inputs[2].default_value=(phase,phase,phase)
 im=node(m,'TexImage',-590,z)
 im.image=bpy.data.images.load(os.path.abspath('materiais/'+file+'.png'),check_existing=True)
 if file not in ('gravura','kilim'):im.image.colorspace_settings.name='Non-Color'
 im.extension='MIRROR'
 if coord=='Object':im.projection='BOX';im.projection_blend=.26
 plug(m,v,0,im,0)
 return im
def dye(m,im,col1,col2,l=.155,h=.85):
 r=node(m,'ValToRGB',-305,145);els=r.color_ramp.elements
 for k,c,p in [(0,col1,l),(1,col2,h)]:els[k].color=rgb(c);els[k].position=p
 plug(m,im,0,r,0);plug(m,r,0,shader(m),'Base Color')
def surface(name,c1,c2,file,scale,rough,strength,dist,sheen=0,phase=0):
 m=mat(name,c2,rough,0,sheen)
 tex=image(m,file,scale,phase=phase)
 dye(m,tex,c1,c2)
 bump(m,tex,strength,dist)
 return m
def cloth(name,a,b,v=.72):
 return surface(name,a,b,'linho',(5.6,5.6,5.6),v,.54,.0013,.19)
def wood(name,a,b,direction=0,phase=.2,rough=.36):
 # Projeção em caixa. Mantém o veio longitudinal nas faces verticais.
 m=mat(name,b,rough)
 sc=[.95,.95,.95];sc[direction]=.39
 im=image(m,'nogueira',sc,phase=phase)
 if direction!=0:
  s0=node(m,'TexCoord',-1420,380);ch=node(m,'SeparateXYZ',-1230,380);sw=node(m,'CombineXYZ',-1040,380)
  plug(m,s0,'Object',ch,0)
  for i,k in enumerate([direction,0,2 if direction==1 else 1]):plug(m,ch,k,sw,i)
  vec=im.inputs[0].links[0].from_node;vec.inputs[1].default_value=(.39,1.18,1.18)
  plug(m,sw,0,vec,0)
  im.projection='FLAT'
 else:im.projection='FLAT'
 dye(m,im,a,b,.07,.94);bump(m,im,.26,.00058)
 return m
def mkmesh(name,v,faces,m,pos=(0,0,0),smooth=False):
 me=bpy.data.meshes.new(name);me.from_pydata(v,[],faces);me.update()
 ob=bpy.data.objects.new(name,me);C.objects.link(ob);ob.location=pos
 if m:me.materials.append(m)
 if smooth:me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
 return ob
def polish(ob,r,segments=4):
 if r>0:
  b=ob.modifiers.new('Borda','BEVEL');b.width=r;b.segments=segments;b.harden_normals=False
 return ob
def box(name,pos,d,m,r=0,rot=(0,0,0)):
 v=[(i*d[0]/2,j*d[1]/2,k*d[2]/2) for k in (-1,1) for j in (-1,1) for i in (-1,1)]
 ob=mkmesh(name,v,[(0,2,3,1),(4,5,7,6),(0,1,5,4),(1,3,7,5),(3,2,6,7),(2,0,4,6)],m,pos)
 ob.rotation_euler=rot;return polish(ob,r)
def spin(name,pos,profile,m,n=64,sy=1,smooth=True):
 pts=[(a*cos(2*pi*i/n),sy*a*sin(2*pi*i/n),z) for a,z in profile for i in range(n)]
 faces=[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(len(profile)-1) for i in range(n)]
 faces.extend([tuple(reversed(range(n))),tuple(range(len(pts)-n,len(pts)))])
 ob=mkmesh(name,pts,faces,m,pos,smooth)
 for p in ob.data.polygons[-2:]:p.use_smooth=False
 return ob
def cyl(name,pos,r,h,m,b=.002,n=48,sy=1):
 ob=spin(name,pos,[(r,-h/2),(r,h/2)],m,n,sy)
 return polish(ob,min(b,h*.48,r*.48))
def tube(name,pts,r,m,loop=False,bezier=False,rad=None,res=3):
 cu=bpy.data.curves.new(name,'CURVE'); cu.dimensions='3D';cu.resolution_u=8
 cu.bevel_depth=r;cu.bevel_resolution=res;cu.use_fill_caps=True
 sp=cu.splines.new('BEZIER' if bezier else 'POLY')
 co=sp.bezier_points if bezier else sp.points;co.add(len(pts)-1)
 for i,p in enumerate(pts):
  if bezier:co[i].co=p;co[i].handle_left_type=co[i].handle_right_type='AUTO'
  else:co[i].co=(*p,1)
  if rad:co[i].radius=rad[i]
 sp.use_cyclic_u=loop
 ob=bpy.data.objects.new(name,cu);C.objects.link(ob);cu.materials.append(m)
 return ob
def line(name,a,b,r,m,r2=None):
 return tube(name,[a,b],r,m,rad=[1,r2/r if r2 else 1])
def translucent(m,f,c,clear=False):
 a=node(m,'BsdfTransparent' if clear else 'BsdfTranslucent',0,-260)
 a.inputs['Color'].default_value=rgb(c)
 mix=node(m,'MixShader',340,-100);mix.inputs[0].default_value=f
 plug(m,shader(m),0,mix,1);plug(m,a,0,mix,2);plug(m,mix,0,m.node_tree.nodes['Material Output'],0)
def decor(name,img,perm):
 m=mat(name,'bca070',.79,0,.09)
 im=image(m,img,(1,1,1),'Generated',perm);plug(m,im,0,shader(m),'Base Color')
 linen=image(m,'linho',(4.2,4.2,4.2),z=-330);bump(m,linen,.48,.002)
 return m
def pottery(name,a,b,r):
 m=surface(name,a,b,'cal',(4,4,4),r,.35,.0012)
 noise=node(m,'TexNoise',-950,-340);noise.inputs['Scale'].default_value=165
 noise.inputs['Detail'].default_value=2
 plug(m,next(n for n in m.node_tree.nodes if n.type=='TEX_COORD'),'Object',noise,0)
 ra=node(m,'ValToRGB',-610,-320);ra.color_ramp.elements[0].position=.25;ra.color_ramp.elements[1].position=.33
 ra.color_ramp.elements[0].color=(.18,.11,.07,1);plug(m,noise,0,ra,0)
 mix=node(m,'MixRGB',-65,150);mix.blend_type='MULTIPLY';mix.inputs[0].default_value=.96
 plug(m,shader(m).inputs[0].links[0].from_node,0,mix,1);plug(m,ra,0,mix,2);plug(m,mix,0,shader(m),0)
 return m
black=mat('Ferro fosco','251c16',.37,.58)
brass=mat('Latão','aa7634',.29,.86)
wall=surface('Reboco mineral','cdb79f','e1cbb4','cal',(.37,.37,.37),.84,.22,.0022)
ceil=surface('Cal no teto','dbcab5','f0dfc8','cal',(.34,.34,.34),.82,.1,.001)
floor=[wood('Carvalho %d'%i,a,b,1,i*.133,.32) for i,(a,b) in enumerate([('8d5735','dcad7e'),('986342','ebbb82'),('945d38','e6b588'),('936440','ebbb8f'),('875938','d3a278'),('9b6a47','ebba89')])]
nut=wood('Nogueira mel','391e12','945631')
endwood=wood('Nogueira vertical','381e13','86502f',2)
stain=wood('Imbuia','2a1208','86512a',2,.1,.3)
chairwood=wood('Madeira curvada','4c2717','9b6941',2,.64,.29)
trim=wood('Frisos','512612','a95b2a',1,.44)
under=mat('Frestas','392019',.69)
layer('01 | Arquitetura')
L=-2.52; W=2.4; D=8.7; H=2.77
box('Parede do fundo',(0,D+.06,H/2),(6,.12,H),wall)
box('Parede direita',(W+.06,3.5,H/2),(.12,11,H),ceil)
box('Teto',(0,3.5,H+.06),(6,11,.12),ceil)
box('Fechamento atrás da câmera',(0,-1.8,H/2),(5,.14,H),wall)
box('Rodapé',(0,D-.011,.041),(5,.021,.082),wall,.003)
box('Rodapé lateral',(W-.01,4,.041),(.02,10,.082),wall,.002)
box('Contrapiso',(0,3,-.056),(6,12,.07),under)
for i in range(29):
 x=-2.6+.183*i;y=-3.6+rand(-1.6,.4)
 while y<D:
  size=rand(1.65,2.65)
  box('Régua de carvalho',(x,y+.5*size,-.011),(.1823,size-.00085,.022),R.choice(floor),.00072)
  y+=size
layer('02 | Esquadrias e voil')
for z in [.038,H-.093]:box('Travessa',(L,3.55,z),(.145,10.66,.12 if z<.2 else .2),trim,.007)
for y in [-1.68,1.55,3.32,4.73,6.65,8.68]:
 box('Montante',(L,y,H/2),(.14,.078,H),endwood,.004)
 for side in [-1,1]:box('Baguete',(L+.015,y+side*.047,H/2),(.047,.019,H-.04),stain,.003)
glass=mat('Cristal','fff5e6',.08,1)
translucent(glass,.946,'fffefc',True)
box('Vidro',(L-.027,3.5,H/2),(.003,10.45,H-.09),glass)
sheer=cloth('Voil','f3e5d0','fff6e7')
translucent(sheer,.60,'ffedda')
translucent(sheer,.19,'fffafa',True)
for j,(yc,w) in enumerate([(3.92,.81),(5.57,.76),(7.74,.86),(8.48,.52)]):
 nu=round(w*180);nv=24
 pts=[];fs=[]
 for i in range(nv+1):
  v=i/nv
  for q in range(nu+1):
   u=q/nu;ph=u*2*pi*round(w/.132)+.3*sin(u*24+v*3)+j
   x=L+.185+(.058+.009*sin(u*26))*cos(ph)+.008*sin(2*ph+v)+.012*sin(v*4+u*13)
   y=yc+(u-.5)*w*(1.18-.18*v)+.018*sin(ph)+.007*cos(v*5+u*16)
   z=.008+.012*(1+sin(ph+.6))+(H-.03)*v
   pts.append((x,y,z))
   if i*q>0:
    k=len(pts)-1;fs.append((k-nu-2,k-nu-1,k,k-1))
 mkmesh('Voil pregueado',pts,fs,sheer,smooth=True)
layer('03 | Gravura e tapeçaria')
art=decor('Pôr do sol','gravura',[1,2,0])
# Parede vista de lado. Espelhar horizontalmente a imagem na direção da profundidade.
vec=next(n for n in art.node_tree.nodes if n.type=='VECT_MATH')
vec.inputs[1].default_value=(-1,1,1);vec.inputs[2].default_value=(1,0,0)
box('Gravura',(2.368,5.134,1.565),(.035,2.036,1.13),art,.002)
for z in [1,2.13]:box('Moldura horizontal',(2.355,5.134,z),(.056,2.076,.022),trim,.003)
for y in [4.105,6.163]:box('Moldura vertical',(2.355,y,1.565),(.056,.022,1.123),endwood,.003)
rug=decor('Losangos de lã','kilim',[0,1,2])
box('Tapete',(-.173,4.323,.010),(2.548,3.78,.020),rug,.009)
thread=mat('Acabamento','c3a47f',.9,0,.3)
for x in [-1.447,1.101]:
 tube('Debrum',[(x+.0009*sin(k*2),2.436+k*.004,.015+.001*sin(k*2)) for k in range(944)],.004,thread,res=1)
layer('04 | Sofá de linho')
oat=cloth('Aveia','99816a','efdfcb')
seam=cloth('Vivo','a49076','ede0c4')
rust=cloth('Canela','742710','c05a2d')
olive=cloth('Musgo','393217','817135')
def puff(name,pos,d,m,r,fill,axis,rot=(0,0,0),kind=0):
 # Topologia de caixa subdividida com enchimento no centro das faces e vincos nas bordas.
 seed=R.random()*100
 dd=Vector(d)*.5
 def warp(p):
  q=Vector([max(r-dd[k],min(dd[k]-r,p[k])) for k in range(3)])
  delta=(p-q).normalized()
  a,b,c=[p[k]/dd[k] for k in range(3)]
  normal=Vector((max(0,1-b*b)*max(0,1-c*c)*a,max(0,1-a*a)*max(0,1-c*c)*b,max(0,1-a*a)*max(0,1-b*b)*c))
  pt=q+delta*r+normal*fill
  if kind==2:
   pt.x+=a*fill*.67*(1-b*b)*(1-c*c)
   pt.z+=.025*(b*b-.36)*c+.007*sin(b*2+seed)
   pt.y+=.024*(c*c-.36)*b
   pt.x+=.022*c*c
   pt.x+=a*.009*(sin(19*b+3*c+seed)+.48*sin(44*b-6*c+seed)+.5*sin(26*b+12*c))*(abs(c)**4)+a*.006*sin(c*23+b*4+seed)*b**6
   pt.x+=a*.005*sin(13*b+3*c+seed)*sin(c*8+4*b)
  elif kind==1:
   ax=c if axis==0 else a
   pt[axis]+=.003*sin(seed+29*b+2*ax)*ax**6+.0016*cos(b*61-ax*4)*ax**4
   if axis==0:pt.x+=.012*sin(3*c+1.3)*a+.004*sin(c*14+4*b+seed)*b**8
   else:pt.z+=.0025*cos(27*a+3*b+seed)*b**6
  return pt
 n=42 if kind!=2 else 52
 ix={};pts=[];fs=[]
 def vertex(key):
  key=tuple(key)
  if key not in ix:
   ix[key]=len(pts);pts.append(warp(Vector([dd[k]*sin((key[k]/n-.5)*pi) for k in range(3)])))
  return ix[key]
 for k in range(3):
  for val in (0,n):
   for i in range(n):
    for j in range(n):
     f=[]
     for u,v in ((i,j),(i+1,j),(i+1,j+1),(i,j+1)):
      key=[0,0,0];key[k]=val;key[(k+1)%3]=u;key[(k+2)%3]=v
      f.append(vertex(key))
     fs.append(f if val else f[::-1])
 ob=mkmesh(name,pts,fs,m,pos,True);ob.rotation_euler=rot
 # Filete acompanha exatamente a forma da capa.
 ax=axis if kind==2 else (1 if axis==1 else (0 if axis==0 else 2))
 A=(ax+1)%3;B=(ax+2)%3
 for side in ([0] if kind==2 else [-1,1]):
  path=[]
  for i in range(360):
   t=2*pi*i/360;u,v=cos(t),sin(t)
   p=Vector([0,0,0]);p[ax]=side*(dd[ax]-r*.30)
   p[A]=dd[A]*u/max(abs(u),abs(v));p[B]=dd[B]*v/max(abs(u),abs(v))
   path.append(warp(p))
  pipe=tube('Costura • '+name,path,.00225 if kind==2 else .00285,m if kind==2 else seam,True,res=2)
  pipe.parent=ob
 return ob
for x in [1.246,2.164]:
 for y in [3.0,5.39]:box('Pé',(x,y,.052),(.118,.116,.104),stain,.008)
puff('Base',(1.70,4.2,.185),(1.13,2.67,.193),oat,.065,.008,2)
puff('Encosto fixo',(2.192,4.2,.522),(.19,2.60,.603),oat,.065,.014,0)
for y in [2.986,5.414]:puff('Braço',(1.704,y,.376),(1.182,.248,.585),oat,.076,.019,1)
for j,y in enumerate([3.655,4.745]):
 puff('Assento',(1.62,y,.378),(1.045,1.088,.212),oat,.092,.028,2,kind=1)
 puff('Espaldar',(1.956,y,.667),(.247,1.088,.488),oat,.074,.033,0,(0,.284+rand(-.017,.017),0),1)
puff('Almofada de veludo • canela',(1.576,4.986,.692),(.149,.484,.46),rust,.065,.061,0,(-.089,.46,.79),2)
puff('Almofada de veludo • musgo',(1.632,3.46,.672),(.136,.478,.446),olive,.062,.056,0,(.145,.48,.28),2)
layer('05 | Mesa de centro')
cx,cy=-.069,3.621
cyl('Tambor',(cx,cy,.166),.365,.292,endwood,.008,128)
cyl('Encaixe',(cx,cy,.302),.422,.036,stain,.006,96)
top=wood('Tampo acetinado','402214','905333',0,.69,.34)
cyl('Nogueira maciça',(cx,cy,.332),.655,.062,top,.005,192)
pages=mat('Papel algodão','e9d2a6',.89)
for j,(a,b,d,e,z,h,angle,color) in enumerate([(.209,3.679,.364,.265,.363,.051,-.053,'605232'),(.206,3.688,.318,.234,.414,.042,.032,'e1c9a3')]):
 cover=cloth('Encadernação',color,color)
 def bookpart(name,x,y,zz,dx,dy,dz,m,r):
  box(name,(a+cos(angle)*x-sin(angle)*y,b+sin(angle)*x+cos(angle)*y,zz),(dx,dy,dz),m,r,(0,0,angle))
 for zz in [z+.002,z+h-.002]:bookpart('Capa',0,0,zz,d,e,.004,m:=cover,.0012)
 bookpart('Lombada',0,-e/2+.005,z+h/2,d,.011,h,cover,.004)
 bookpart('Miolo',0,.0005,z+h/2,d-.008,e-.011,h-.008,pages,.0016)
cream=pottery('Louça salpicada','c7a78a','fff0ce',.29)
spin('Tigela',(-.264,3.569,.363),[(.065,0),(.072,.002),(.072,.01),(.061,.013),(.09,.019),(.117,.033),(.14,.055),(.156,.08),(.166,.108),(.167,.126),(.165,.13),(.16,.131),(.157,.128),(.156,.111),(.147,.086),(.129,.061),(.103,.043),(.074,.032),(.043,.028),(.001,.027)],cream,112)
layer('06 | Jantar')
dy=7.30
for x in [-.666,.666]:
 box('Base da mesa',(x,dy,.344),(.115,1.016,.688),endwood,.015)
box('Travamento',(0,dy,.644),(1.33,.095,.10),nut,.007)
cyl('Saia',(0,dy,.68),.976,.076,stain,.008,160,.51)
cyl('Tampo elíptico',(-.012,dy,.728),1.083,.05,nut,.006,192,.511)
cane=surface('Palhinha','95642e','edc68c','linho',(2.7,2.7,2.7),.58,.82,.0027)
def chair(x,y,t):
 O=Vector((x,y,0));M=Matrix.Rotation(t,3,'Z')
 def p(a,b,c):return O+M@Vector((a,b,c))
 def rail(l,r=.014,rat=None):
  if l[-1][0]==0:
   if l[0][0]<0:return
   l=l+[(-a,b,c) for a,b,c in l[-2::-1]]
   if rat:rat=rat+rat[-2::-1]
  tube('Faia', [p(*q) for q in l],r,chairwood,False,True,rat)
 for j in (-1,1):
  rail([(j*.188,.181,.007),(j*.17,.163,.178),(j*.155,.142,.415)],.018,[.68,.91,1.0])
  rail([(j*.199,-.202,.006),(j*.161,-.174,.215),(j*.155,-.151,.431),(j*.184,-.173,.597),(j*.202,-.185,.735),(j*.18,-.211,.813),(j*.109,-.249,.846),(0,-.266,.857)],.016,[.71,.91,1.05,.99,1,.96,1.02,1.05])
  rail([(j*.064,-.194,.435),(j*.078,-.201,.56),(j*.115,-.214,.734),(j*.089,-.241,.794),(0,-.268,.825)],.0105)
 cyl('Aro de faia',p(0,0,.416),.215,.041,chairwood,.006,72)
 cyl('Assento de palha',p(0,0,.442),.203,.019,cane,.008,72)
 tube('Estribo',[p(.171*cos(a*pi/48),.166*sin(a*pi/48)-.01,.307) for a in range(96)],.011,chairwood,True)
 # Filetes radiais da borda da palhinha
 for j in range(84):
  a=j*pi/42
  line('Trança',p(.203*cos(a),.203*sin(a),.439),p(.198*cos(a+.006),.198*sin(a+.006),.449),.0017,cane)
for x in [-.32,.32]:
 chair(x,6.756,rand(-.054,.054));chair(x,7.872,pi+rand(-.09,.09))
chair(-1.006,7.308,-pi/2-.059);chair(.993,7.29,pi/2+.045)
dark=pottery('Grés brunido','241917','62442d',.43)
spin('Vaso',(0,dy,.753),[(.057,0),(.069,.004),(.066,.018),(.091,.035),(.112,.068),(.124,.116),(.121,.167),(.108,.199),(.081,.227),(.048,.243),(.043,.257),(.047,.282),(.054,.29),(.054,.294),(.04,.294),(.034,.275),(.034,.243)],dark,80)
layer('07 | Pendente')
opal=mat('Opalina','fff3d7',.27,0,0,('ff994d',1.91))
# A esfera luminosa tem difusão e reflexo real do caixilho.
cyl('Canopla',(0,dy,H-.016),.068,.032,black,.005)
cyl('Cabo têxtil',(0,dy,2.354),.005,.815,black,.0005,20)
cyl('Soquete',(0,dy,1.989),.053,.023,brass,.005)
spin('Globo de vidro',(0,dy,1.722),[(.28*cos(a*pi/128),.28*sin(a*pi/128)) for a in range(-53,59)],opal,124)
cyl('Aro inferior',(0,dy,1.451),.075,.005,brass,.0025)
layer('08 | Botânica')
bark=surface('Casca','352212','906746','cal',(5,5,2),.71,.52,.004)
pot=pottery('Barro cru','856140','d9bf9e',.79)
soil=mat('Terra','291d13',.94)
tx,ty=-1.876,7.74
spin('Cachepô',(tx,ty,0),[(.127,0),(.145,.011),(.19,.08),(.225,.155),(.247,.213),(.249,.265),(.243,.304),(.215,.441),(.207,.51),(.205,.518),(.187,.518),(.182,.507),(.167,.365)],pot,88)
cyl('Substrato',(tx,ty,.49),.18,.014,soil)
greens=[]
for i,c in enumerate(['223015','394515','535315','475920','2b380d','697021','44400d']):
 m=mat('Clorofila %d'%i,c,.43)
 translucent(m,.23,c)
 greens.append(m)
def batch():
 global vs,fs,inds
 vs=[];fs=[];inds=[]
def finish(name,mats=greens):
 ob=mkmesh(name,vs,fs,None,smooth=True)
 for m in mats:ob.data.materials.append(m)
 ob.data.polygons.foreach_set('material_index',inds)
 return ob
def leaf(start,end,width,idx,curl=.18,tilt=0):
 d=end-start;l=d.length
 b=d.cross(Vector((0,0,1))).normalized()
 b=Matrix.Rotation(tilt,3,d.normalized())@b
 for j in range(6):
  t=j/5; w=sin(pi*(t**1.16))**.79
  middle=start+d*t+Vector((0,0,l*curl*sin(pi*t)))
  for q in (-1,0,1):
   k=len(vs);vs.append(middle+b*(width*w*q)+Vector((0,0,abs(q)*width*.25*w)))
   if j and q!=-1:fs.append((k-4,k-3,k,k-1));inds.append(idx)
batch()
def twig(pts,r,mat=bark):
 tube('Ramo',pts,r,mat,bezier=True,rad=[1,.77,.53,.18] if len(pts)==4 else [1,.63,.21],res=2)
base=Vector((tx,ty,0))
twig([base+Vector(p) for p in [(0,0,.43),(.025,.01,.902),(.058,0,1.26),(-.036,0,1.91)]],.029)
for j in range(23):
 a=j*2.4;z=.974+j*.034;B=base+Vector((.04,.0,z))
 tip=base+Vector((cos(a)*rand(.39,.63)*(1-.57*(j/23)**3)+.052,sin(a)*rand(.36,.63),z+.405+rand(-.05,.097)))
 mid=B.lerp(tip,.53)+Vector((0,0,.069))
 twig([B,mid,tip],rand(.006,.012))
 for k in range(3):
  A=mid.lerp(tip,k/3)
  V=A+Vector((rand(-.135,.135),rand(-.135,.135),rand(.047,.159)))
  twig([A,A.lerp(V,.46)+Vector((0,0,.019)),V],.0034)
  for q in range(8):
   angle=q*2.4+a;t=rand(.103,.161)
   leaf(V,V+Vector((t*cos(angle),t*sin(angle),rand(-.112,.042))),rand(.035,.052),R.randrange(7),.274,rand(-.65,.65))
finish('Fícus')
batch()
for j,(X,Y,Z) in enumerate([(-.57,-.055,.263),(-.328,.045,.36),(-.156,-.1,.235),(.421,.024,.395),(.59,-.11,.302),(.305,.094,.179)]):
 B=Vector((rand(-.025,.023),dy,1.013));tip=B+Vector((X,Y,Z));mid=B.lerp(tip,.50)+Vector((0,rand(-.035,.035),.063))
 twig([B,mid,tip],.0053)
 for k in range(10):
  t=k/10
  A=mid.lerp(tip,t)
  b=A+Vector((rand(-.062,.062),rand(-.084,.084),rand(.046,.144)*(-1 if k%3==1 else 1)))*(1-.68*t)
  twig([A,A.lerp(b,.52)+Vector((0,0,.016)),b],.00175)
  for n in range(6):
   ang=2.4*n+k
   a=A.lerp(b,.28+n*.144)
   leaf(a,a+Vector((.035*cos(ang),.029*sin(ang),rand(-.039,.02))),rand(.011,.018),R.randrange(7),.171,rand(-1.1,1.1))
finish('Raminhos')
layer('09 | Jardim')
exgreens=[]
for i,c in enumerate(['79822a','a69430','525525','d4cb6a','67632a','b4af41','e5c987']):
 exgreens.append(mat('Jardim %d'%i,c,.63,0,0,(c,.16)))
batch()
for j in range(22):
 x=rand(-7.9,-4.5);y=rand(1,14)
 B=Vector((x,y,-2.8))
 tip=B+Vector((rand(-.68,.68),rand(-.75,.75),rand(4.8,7.3)))
 twig([B,B.lerp(tip,.55)+Vector((.04,.1,0)),tip],rand(.085,.21))
 for k in range(10):
  A=B.lerp(tip,rand(.30,1))
  T=A+Vector((rand(-1.18,1.18),rand(-1.55,1.55),rand(.25,1.15)))
  twig([A,A.lerp(T,.55)+Vector((0,0,-.18)),T],.031)
  for q in range(82):
   Q=T+Vector((R.gauss(0,.41),R.gauss(0,.47),R.gauss(0,.33)))
   a=rand(0,2*pi);u=rand(.06,.19);w=rand(.029,.08);z=rand(-.12,.09)
   n=len(vs);vs.extend([Q+Vector((u*cos(a)*cos(h)-w*sin(a)*sin(h),u*sin(a)*cos(h)+w*cos(a)*sin(h),z*cos(h)+.07*sin(h))) for h in [i*2*pi/8 for i in range(8)]])
   fs.append(tuple(range(n,n+8)));inds.append(R.randrange(7))
finish('Copas do jardim',exgreens)
for ob in C.objects: ob.visible_shadow=False
# Elementos de sombreamento na fachada, fora do campo.
for y,w in [(.27,.25),(1.32,.74),(2.34,.81),(3.165,.088),(5.53,.81),(6.26,.30),(7.57,.12)]:
 o=box('Brise externo',(-2.90,y,1.70),(.05,w,3.95),trim);o.visible_camera=False

layer('10 | Luz e câmera')
def light(name,k,pos,d,pow,col,size,sizey=None):
 data=bpy.data.lights.new(name,k);ob=bpy.data.objects.new(name,data);C.objects.link(ob)
 ob.location=pos;ob.rotation_euler=Vector(d).to_track_quat('-Z','Y').to_euler()
 data.energy=pow;data.color=col
 if k=='AREA':
  data.shape='RECTANGLE';data.size=size;data.size_y=sizey
 elif k=='SUN':data.angle=size
 elif k=='POINT':data.shadow_soft_size=size
 return ob
sun=light('Sol baixo','SUN',(-6,0,3),(1,(.55),-.423),12.2,(1,.78,.524),.022)
light('Luz difusa da janela','AREA',(-2.66,3.70,1.72),(1,0,-.11),310,(.82,.89,1),9.6,2.52)
light('Luz rebatida','AREA',(-.2,-1.24,2.01),(0,1,-.25),91,(1,.935,.865),3.6,1.4)
light('Leitura','AREA',(0,dy,1.438),(0,0,-1),7.2,(1,.58,.27),.186,.186)
cam=bpy.data.objects.new('Câmera | 30,6 mm',bpy.data.cameras.new('Objetiva'));C.objects.link(cam);s.camera=cam
cam.data.lens=36*1420/1672
cam.data.shift_y=(382-470.5)/1672
cam.data.dof.use_dof=True
cam.data.dof.aperture_fstop=4.0
cam.data.dof.focus_distance=4.8
cam.rotation_mode='XYZ'
def shot(x,y,z,pan,tilt,focus,lens=36*1420/1672):
 cam.location=(x,y,z)
 cam.rotation_euler=(pi/2+radians(tilt),0,-radians(pan))
 cam.data.dof.focus_distance=focus;cam.data.lens=lens
shot(0,0,1.09,0,0,4.8)
def render(name,width,samples):
 s.render.resolution_percentage=100
 s.render.resolution_x=width;s.render.resolution_y=round(width*9/16)
 s.cycles.samples=samples
 s.render.filepath=os.path.abspath(name+('.exr' if os.getenv('EXR') else '.png'))
 bpy.ops.render.render(write_still=True)
if __name__=='__main__':
 render('trabalho/prova',int(os.getenv('LARG','960')),int(os.getenv('AMOSTRAS','16')))

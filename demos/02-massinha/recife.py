"""O recife de Pingo. Ateliê de modelagem e ciclos de animação no Blender 4."""
import bpy, math, random, os, sys, time
from mathutils import Vector, Euler
from math import sin,cos,pi,sqrt,exp
from random import uniform as U, choice as pick
args=sys.argv[sys.argv.index('--')+1:]
TAU=2*pi
sc=bpy.context.scene
def begin(width,w,h,spp,pitch=.08):
 global root,mats,cam,cm,detail
 bpy.ops.wm.read_factory_settings(use_empty=True)
 global sc
 sc=bpy.context.scene
 random.seed(109)
 detail=1
 mats={}
 sc.render.engine='CYCLES'
 c=sc.cycles;c.samples=spp;c.use_denoising=False;c.max_bounces=1;c.diffuse_bounces=1;c.glossy_bounces=0;c.sample_clamp_indirect=2;c.use_adaptive_sampling=True;c.adaptive_threshold=.055
 sc.render.film_transparent=True;sc.render.resolution_x=w;sc.render.resolution_y=h;sc.render.resolution_percentage=100
 sc.render.use_persistent_data=True;sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGBA';sc.render.image_settings.compression=12
 sc.render.fps=12
 sc.view_settings.view_transform='Standard';sc.view_settings.exposure=-.62
 sc.world=bpy.data.worlds.new('Luz da água')
 sc.world.use_nodes=True
 sc.world.node_tree.nodes['Background'].inputs[0].default_value=(.32,.56,.76,1)
 sc.world.node_tree.nodes['Background'].inputs[1].default_value=.68
 cm=bpy.data.cameras.new('Lente');cm.type='ORTHO';cm.ortho_scale=width
 cam=bpy.data.objects.new('Câmera',cm);sc.collection.objects.link(cam)
 cam.location=(0,-24*cos(pitch),24*sin(pitch));cam.rotation_euler=(pi/2-pitch,0,0);sc.camera=cam
 root=empty('Mundo')
 light((-4,-4,7),(1,.86,.66),980,4.3)
 light((4,-4,2),(.55,.86,1),290,5)
 light((1,3,4),(.42,.95,1),1120,3)
def light(pos,rgb,power,size,target=(0,0,0)):
 d=bpy.data.lights.new('Caixa de luz',type='AREA');d.energy=power;d.shape='DISK';d.size=size;d.color=rgb
 o=bpy.data.objects.new('Luz',d);sc.collection.objects.link(o);o.location=pos
 o.rotation_euler=(Vector(target)-Vector(pos)).to_track_quat('-Z','Y').to_euler()
 return o
def color(h):
 return tuple((int(h[i:i+2],16)/255)**2.2 for i in [0,2,4])+(1,)
def mat(h):
 if h in mats:return mats[h]
 glass=h.startswith('#');glow=h.startswith('*')
 m=bpy.data.materials.new(h);mats[h]=m
 m.use_nodes=True;tree=m.node_tree;n=tree.nodes;l=tree.links.new
 shader=n.get("Principled BSDF")
 rgb=color(h.lstrip('#*'));m.diffuse_color=rgb
 shader.inputs['Base Color'].default_value=rgb
 shader.inputs['Roughness'].default_value=.26 if glass else .6
 shader.inputs['Specular IOR Level'].default_value=.35 if glass else .18
 if glow:
  shader.inputs['Emission Color'].default_value=rgb;shader.inputs['Emission Strength'].default_value=1.05
 if not glass:
  tc=n.new('ShaderNodeTexCoord');i=n.new('ShaderNodeTexImage');i.image=clay();i.projection='BOX';i.projection_blend=.3
  mul=n.new('ShaderNodeVectorMath');mul.operation='SCALE';mul.inputs['Scale'].default_value=1.02
  l(tc.outputs['Object'],mul.inputs[0]);l(mul.outputs[0],i.inputs['Vector'])
  bump=n.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.65;bump.inputs['Distance'].default_value=.028
  l(i.outputs[0],bump.inputs['Height']);l(bump.outputs[0],shader.inputs['Normal'])
 return m
def clay():
 img=bpy.data.images.get('massa.png') or bpy.data.images.load(os.path.abspath('arte/massa.png'));img.colorspace_settings.name='Non-Color';return img
def empty(name,loc=(0,0,0),pa=None,ro=(0,0,0),s=1):
 o=bpy.data.objects.new(name,None);sc.collection.objects.link(o);o.parent=pa;o.location=loc;o.rotation_euler=ro;o.scale=(s,s,s) if isinstance(s,(int,float)) else s;return o
def mesh(name,verts,faces,h,p,loc=(0,0,0),r=(0,0,0)):
 me=bpy.data.meshes.new(name);me.from_pydata(verts,[],faces)
 me.polygons.foreach_set('use_smooth',[True]*len(faces))
 me.materials.append(mat(h))
 o=bpy.data.objects.new(name,me);sc.collection.objects.link(o);o.parent=p;o.location=loc;o.rotation_euler=r
 return o
def ball(p,loc,s,h,ro=(0,0,0),d=.016,n=28,name='Bolinha',shape=None):
 if type(s) in (int,float):s=(s,)*3
 V=[];F=[];m=n//2;phi=U(-4,4)
 for j in range(m+1):
  b=pi*(j/m-.5);z=sin(b)
  for i in range(n):
   a=i*TAU/n;x,y=cos(b)*cos(a),cos(b)*sin(a)
   q=1+d*(.53*sin(5*x+phi+3*z)*sin(5*y-4*z)+.35*cos(8*z+2*y-phi)*cos(3*x+3*y)+.21*sin(13*x-phi)*cos(12*y+7*z))
   if shape:x,y,z1=shape(x,y,z)
   else:z1=z
   V.append((q*x*s[0],q*y*s[1],q*z1*s[2]))
   k=j*n+i;t=j*n+(i+1)%n
   if j<m:F.append((k,t,t+n,k+n))
 return mesh(name,V,F,h,p,loc,ro)
def tube(p,points,r,h,steps=4,n=12,name='Rolo',squash=1):
 if type(r) in (int,float):r=[r]*len(points)
 P=[Vector((*a,b)) for a,b in zip(points,r)]
 L=[]
 for j in range(len(P)-1):
  a,b,c,d=P[max(j-1,0)],P[j],P[j+1],P[min(j+2,len(P)-1)]
  for i in range(steps):
   t=i/steps;L.append(.5*(2*b+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t*t*t))
 L.append(P[-1]);F=[];V=[];u=Vector((0,1,0))
 for j,x in enumerate(L):
  axis=(L[min(j+1,len(L)-1)]-L[max(0,j-1)]).xyz.normalized()
  v=axis.cross(u)
  if v.length<.001:v=axis.cross(Vector((1,0,0)))
  v.normalize();u=v.cross(axis).normalized()
  for i in range(n):
   a=i*TAU/n
   V.append(x.xyz+(u*cos(a)*squash+v*sin(a))*max(.0001,x.w)*(1+.014*cos(a*3+j*.7)))
   k=j*n+i;b=j*n+(i+1)%n
   if j<len(L)-1:F.append((k,b,b+n,k+n))
 F.append(tuple(reversed(range(n))));F.append(tuple(range(len(V)-n,len(V))))
 return mesh(name,V,F,h,p)
def render(key,save=False):
 if save:
  sc.frame_start=0;sc.frame_end=23
  bpy.ops.file.pack_all()
  bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('cenas/'+key+'.blend'),compress=True)
 sc.render.filepath=os.path.abspath('arte/'+key+'.png')
 t=time.monotonic();bpy.ops.render.render(write_still=True);print(key,round(time.monotonic()-t,2),'segundos',flush=True)
def eye(p,loc,size=1,a=0,look=(0,0),eyec='21838B'):
 e=empty('Olho',loc,p,(0,0,a),size)
 ball(e,(0,0,0),(.315,.23,.344),'FFF6DA',d=.01,n=40)
 i,j=look
 ball(e,(i,-.195,j),(.218,.094,.235),'#'+eyec,n=36)
 ball(e,(i+.005,-.226,j+.006),(.181,.084,.199),'#17112C',n=36)
 ball(e,(i-.055,-.303,j+.098),(.064,.024,.066),'*FFFFFF',n=18)
 ball(e,(i+.086,-.302,j-.055),(.026,.014,.026),'*CCEFFF',n=16)
 return e
def fish():
 p=empty('Pingo',(.20,0,0),root,(0,0,-.63))
 ball(p,(0,0,0),(1.1,.71,.826),'FF9D15',n=72,name='Corpo',shape=lambda x,y,z:(x,y*(1+.21*x),z*(1+.21*x)))
 ball(p,(.237,0,-.302),(.854,.66,.572),'FFDC79',n=54,name='Barriga')
 tail=empty('Cauda',(-.82,0,0),p)
 for sign in [-1,1]:
  tube(tail,[(0,0,0),(-.3,0,.07*sign),(-.57,0,.21*sign),(-.85,0,.39*sign),(-.964,0,.52*sign)],[.114,.174,.257,.169,.01],'ED4721',steps=7,n=24,squash=.51)
  tube(tail,[(-.29,-.088,.062*sign),(-.535,-.13,.183*sign),(-.8,-.093,.36*sign)],[.005,.033,.004],'FFAF23',n=12)
 ball(tail,(-.10,0,0),(.22,.285,.306),'12768B')
 for i in range(3):
  ball(p,(.023-i*.223,0,.768-i*.068),(.141,.142,.322-i*.048),['EC391E','FA5624','FF7419'][i],(0,-.6-i*.16,0),n=32)
 eyes=[];brows=[]
 for side in [-1,1]:
  for i in range(2):
   X=-.46+i*.29
   tube(p,[(X-.16,side*.158,.53+i*.097),(X-.02,side*.385,.422+i*.12),(X+.02,side*(.55+i*.105),.02+i*.102),(X-.06,side*.432,-.358)],[.015,.083,.094,.026],['137D88','FFCE4A'][i],steps=6,n=20)
  eyes.append(eye(p,(.738,.383*side,.206),1,-side*.0+pi/2+side*.563,(.003,.01)))
  brows.append(ball(p,(.675,.378*side,.558),(.075,.173,.055),'84272A',(.15*side,0,side*.49),n=24))
  ball(p,(.523,side*.67,-.098),(.156,.06,.102),'F66442',(0,.06,-side*.348),n=28)
  for x,z in [(.358,.305),(.269,.211),(.311,.399),(.173,.34)]:
   ball(p,(x,side*(.695-.55*z*z),z),.040 if z<.35 else .029,'FFED94',n=14)
 lids=[]
 for side in [-1,1]:
  crease=[]
  for y,z in [(.577,.152),(.517,.199),(.413,.226),(.311,.191),(.22,.146)]:
   xn=.8
   for _ in range(8):xn=sqrt(1-(y/.71/(1+.21*xn))**2-(z/.826/(1+.21*xn))**2)
   crease.append((1.1*xn+.008,side*y,z))
  lids.append(tube(p,crease,[.014,.037,.044,.036,.014],'561B31',steps=5))
 fin=empty('Nadadeira' ,(-.035,-.674,-.144),p)
 for i in [-1,0,1]:
  ball(fin,(-.295,0,i*.099),(.37,.116,.138),'F34423' if i else 'FF6620',(0,i*.29-.269,0),n=32)
  if i!=0:tube(fin,[(-.1,-.094,i*.027),(-.32,-.115,i*.076-.015),(-.5,-.071,i*.126-.053)],[.006,.021,.003],'FFBE31')
 mouth=empty('Boca', (1.09,0,-.116),p,(0,0,pi/2))
 ball(mouth,(0,.019,0),(.194,.056,.122),'AF341C',d=.01)
 ball(mouth,(0,0,0),(.154,.057,.094),'54142B')
 ball(mouth,(0,-.046,-.042),(.091,.022,.034),'FF7F72')
 smile=tube(p,[(1.009,-.243,-.092),(1.04,-.164,-.149),(1.064,-.02,-.194),(1.058,.131,-.154),(1.034,.191,-.101)],[.013,.031,.036,.03,.006],'712132',steps=6)
 def pose(idx):
  j=idx%24;t=j*TAU/24
  tail.rotation_euler.z=.58*sin(t*2)-.14
  tail.rotation_euler.y=.19*sin(t*2+.4)
  fin.rotation_euler.y=-.1+.36*cos(t*2)
  fin.rotation_euler.z=.37+.47*sin(t*2)
  p.rotation_euler.z=-.837+.097*cos(t) if idx<48 else (-1.42+.09*sin(t) if idx<72 else -.74-.82*min(1,(idx-72)/11))
  p.rotation_euler.y=.06*sin(t*2)
  for k,e in enumerate(eyes):
   e.scale=(0,0,0) if j==17 else (1,1,{16:.73,18:.71}.get(j,1))
   lids[k].hide_render=j!=17
   lids[k].keyframe_insert('hide_render',frame=idx)
   e.location.x=.738-(.113 if j==17 and k else 0)
  for k,b in enumerate(brows):
   b.location.z=.572+.046*sin(t*2+k)-(.09 if j==17 else 0)+(.077 if idx>=24 else 0)
  sy=[.37,.91,1.38,.94,.42,0,0,.51,1.21,.74,.35,1.22,.88,.39,.32,.79,1.43,1.53,1.16,.56,.24,0,0,0][j] if 24<=idx<72 else 0
  mouth.scale=(.83,1,sy) if sy else (0,)*3
  smile.location.x=.013;smile.hide_render=sy!=0
  for o in [p,tail,fin,mouth]+eyes+brows:
   for a in ['rotation_euler','location','scale']:o.keyframe_insert(a,frame=idx)
  smile.keyframe_insert('hide_render',frame=idx)
 return pose
def take(name,pose,count):
 for j in range(count):pose(j)
 for o in bpy.data.objects:
  if o.animation_data and o.animation_data.action:
   for f in o.animation_data.action.fcurves:
    for k in f.keyframe_points:k.interpolation='CONSTANT'
 sc.frame_end=count-1
 if 'salvar' in args:
  sc.frame_start=0;sc.frame_set(0);bpy.ops.file.pack_all();bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('cenas/'+name+'.blend'),compress=True)
 for j in range(start,min(end,count)):
  key=name+'%02d'%j
  if os.path.isfile('arte/'+key+'.png') and 'refazer' not in args:continue
  sc.frame_set(j);render(key)
start=int(args[1]) if len(args)>1 else 0;end=int(args[2]) if len(args)>2 else 999
if args[0]=='peixe':
 begin(3.52,914,680,15)
 take('peixe',fish(),84)
def polyp():
 p=empty('Coluna', (0,0,-1.42),root,(-.04,-.11,0))
 tube(p,[(0,.4,-.75),(0,.34,-.04),(0,.24,.52),(0,.21,1), (0,.08,1.48)],[.67,.68,.575,.62,.82],'F15C67',steps=7,n=48)
 for j in range(18):
  a=TAU*j/18
  tube(p,[(cos(a)*r,cy+sin(a)*r,z) for r,cy,z in [(.66,.37,-.59),(.631,.31,.27),(.564,.227,.62),(.613,.166,1.04),(.681,.075,1.23)]],[.066,.071,.06,.055,.016],pick(['F66E71','F86B76','ED5869']),n=12)
 disc=empty('Disco oral',(0,0,1.59),p,(1.04,0,0))
 ball(disc,(0,0,-.08),(.864,.8,.466),'FE7478',n=52)
 ball(disc,(0,0,.16),(.696,.69,.288),'FFABA0',n=52)
 feet=[]
 for j in range(12):
  a=j*TAU/12+.1;A=empty('Tentáculo %02d'%j,(.62*cos(a),.6*sin(a),.056),disc,(0,0,a))
  arm=empty('Ponta móvel',(0,0,0),A,s=U(.89,1.1))
  k=U(.89,1.11)
  tube(arm,[(-.097,0,-.18),(.02,0,.02),(.19,-.01,.24),(.43,.036,.32),(.626,.123,.42*k),(.69,.126,.57*k),(.66,.091,.63*k)],[.12,.171,.154,.115,.104,.086,.01],'FB5163' if j%2 else 'FF7663',steps=5,n=18)
  ball(arm,(.675,.113,.563*k),(.126,.12,.145),'FFCD4C',n=20)
  ball(arm,(.49,.042,.421*k),.042,'FFCF92',n=16)
  feet.append(arm)
 for i in range(12):
  a=i*TAU/12
  ball(disc,(.51*cos(a),.525*sin(a),.338),(.089,.04,.033),'FFDE96',(0,0,a),n=16)
 eyes=[]
 for i in [-1,1]:
  e=eye(disc,(i*.265,.174,.409),.56,0,(0,.012),'62316B')
  e.rotation_euler.x=-1.36
  eyes.append(e)
  ball(disc,(i*.386,-.054,.404),(.087,.042,.04),'EF565F')
 mouth=empty('Boca no centro',(0,-.091,.439),disc)
 ball(mouth,(0,0,.016),(.19,.163,.085),'D73252')
 ball(mouth,(0,0,.066),(.155,.13,.054),'551030')
 ball(mouth,(0,-.069,.108),(.087,.041,.015),'FF8168')
 def pose(idx):
  t=TAU*idx/24
  s=min(1,max(0,(idx-23)/9)) if idx>23 else 1
  close=exp(-((idx-43)/3.3)**2)
  gulp=exp(-((idx-47)/2)**2)
  p.scale.z=.37+.63*s+.034*sin(t)-.104*gulp
  p.rotation_euler.y=-.07+.055*cos(t)
  disc.rotation_euler.x=1.115+.071*sin(t)+.09*close
  disc.rotation_euler.z=.094*cos(t)
  for i,o in enumerate(feet):
   o.rotation_euler.y=-.105+.195*cos(t+i*.82)-.92*(1-s)-close*(.836+.17*sin(i))
   o.rotation_euler.x=.171*sin(t+i*.71)
   o.scale.z=.88+.136*cos(t+i*.78)+.45*close
  mouth.scale.y=.33+.17*sin(2*t)+.95*close+.38*exp(-((idx-40)/4)**2)
  mouth.scale.x=.85+.16*cos(t*2)+.37*close
  for e in eyes:e.scale.z=.56*{13:.5,14:.11,15:.61,45:.15,46:.12,47:.42}.get(idx,1)
  for o in [p,disc,mouth]+feet+eyes:
   for a in ['rotation_euler','scale']:o.keyframe_insert(a,frame=idx)
 return pose
if args[0]=='polipo':
 begin(3.92,936,1000,13)
 take('polipo',polyp(),52)
# Modelos da encosta, esponjas, leques e montes do recife
def rock(p,pos,s,col):
 return ball(p,pos,s,col,(U(-.15,.15),U(-.25,.25),U(-.28,.28)),d=.115,n=32,name='Rocha')
def branch(p,pos,size,col='F54A43',tip='FFA04A',a=0,level=3):
 b=empty('Coral ramificado',pos,p,(U(-.1,.1),a,U(-.24,.24)),size)
 def sprout(X,d,v,r,l):
  ze=Vector((0,0,1))
  mid=X+v*d*.48
  end=mid+((v+ze*.54).normalized()+Vector((U(-.1,.1),U(-.15,.15),0)))*d*.55
  tube(b,[X,X+(mid-X)*.6,mid,end],[r*1.13,r*.95,r*.95,r*.83],col,n=12,steps=3)
  ball(b,end,r*.83,col if l else tip,n=12)
  if l:
   for side in [-1,1]:
    v2=(v*.43+Vector((U(.49,1.26)*side,U(-.56,.56),U(.27,.72)))).normalized()
    sprout(end if side>0 else mid,d*U(.68,.89),v2,r*U(.65,.81),l-1)
   if l>=2:sprout(end,d*.81,Vector((U(-.22,.22),U(-.14,.14),1)),r*.67,l-1)
  else:
   ball(b,end+Vector((0,0,r*.5)),r*.55,tip,n=14)
 sprout(Vector((0,0,0)),1,Vector((U(-.26,.25),0,1)),.18,level)
 return b
def reeds(p,pos,size,tones=('0D8374','38C593','0EAD99'),many=7):
 b=empty('Algas marinhas',pos,p,s=size)
 for j in range(many):
  a=2*(j/(many-1)-.5)
  k=U(1.28,2.35)*(1-.36*abs(a));s=U(.57,1.23)*a
  X=U(-.18,.18);Y=U(-.25,.25)
  pts=[(X+s*(z+ .122*sin(z*5))+.11*sin(8*z),Y+.11*sin(z*4.5),k*z) for z in (0,.24,.48,.73,.93,1)]
  tube(b,pts,[.051,.129,.166,.139,.078,.003],pick(tones),squash=.43,n=12)
  tube(b,[(x,y-.06,z) for x,y,z in pts[:-1]],[.015,.029,.022,.018,.005],tones[1],n=8)
def sponges(p,pos,size,col='9C45C5',rim='ED90EF',n=5):
 b=empty('Esponjas',pos,p,s=size)
 for j in range(n):
  ang=j*2.4
  x,y=.43*cos(ang),.32*sin(ang)
  a=empty('Tubo',(x,y,0),b,(U(.1,.39),x*.67,0))
  z=U(.86,1.6)+y*.6;r=U(.21,.31)
  tube(a,[(0,0,0),(.02,0,.3*z),(.036,.02,.61*z),(0,0,z)],[r*.83,r,r*.78,r*1.06],col,n=24)
  ball(a,(0,0,z),(r*1.12,r*1.12,.103),rim,n=24)
  ball(a,(0,-.007,z+.068),(.819*r,.81*r,.047),'472252',n=24)
  for l in range(6):
   ang1=U(-2.8,-.31)
   ball(a,(r*cos(ang1)*.88,r*sin(ang1)*.88,z*U(.17,.88)),U(.027,.062),rim,n=10)
def star(p,pos,size,angle=0):
 a=empty('Estrela do mar',pos,p,(1.31,angle,0),size)
 ball(a,(0,0,0),(.47,.47,.24),'FD6535')
 for j in range(5):
  arm=empty('Braço',(0,0,0),a,(0,0,j*TAU/5))
  tube(arm,[(.12,0,0),(.43,0,0),(.764,.05,-.034),(.95,.01,-.063)],[.25,.22,.128,.018],'FD6535',squash=1.18)
  for k in range(3):
   ball(arm,(.24+.211*k,0,.246-.059*k),.056-.007*k,'FFCE53',n=12)
def mound(p,pos,size,colors=('FF8566','FB4F4E','FFB97B')):
 b=empty('Colônia',pos,p,(0,U(-.4,.4),0),size)
 ball(b,(0,0,0),(1,.82,.651),colors[1],d=.06)
 for j in range(44):
  a=j*2.3999;t=(j+.5)/46;k=sqrt(1-t*t)
  pt=Vector((cos(a)*k,.81*sin(a)*k,t*.64))
  if pt.y>.24:continue
  m=empty('Cálice',pt,b,pt.to_track_quat('Z','Y').to_euler(),U(.72,1.18))
  ball(m,(0,0,0),(.161,.155,.173),colors[0],n=16)
  ball(m,(0,0,.136),(.113,.113,.062),colors[2],n=14)
  ball(m,(0,0,.183),(.056,.056,.022),colors[1],n=10)
def arch():
 p=root
 # Um arco irregular, com a água livre sob ele
 tube(p,[(-3.97,.2,-5),(-3.28,0,-2.32),(-2.126,0,-.54),(-.218,.08,.168),(1.468,.1,.036),(3.04,0,-1.06),(3.63,0,-3.65),(4.1,.2,-5)],[1.3,1.24,.91,.76,.913,1.14,1.3,1.46],'315873',steps=5,n=36)
 for i in range(44):
  a=U(-.13,pi+.2);k=U(.85,1.1)
  x=3.58*cos(a)*k;z=-3.79+sin(a)*4.17
  r=U(.33,.83)
  rock(p,(x,-.54,z),(r*1.43,r*.981,r),pick(['326389','38789B','227E92','285375','327692']))
 for a in [(-3.49,-.4,-1.78,1.04),(-1.39,-.6,.256,.898),(2.955,-.46,-1.019,1.22),(3.622,-.52,-2.229,1.17)]:
  mound(p,a[:3],a[3])
 branch(p,(-2.21,.2,-.34),1.34,'F0484C','FF8753',-.23)
 branch(p,(1.789,.23,-.509),1.149,'FC8416','FFE756',.4)
 branch(p,(3.76,0,-1.6),1.13,'DE396F','FF976B',.51)
 sponges(p,(-.563,-.01,.692),.726)
 sponges(p,(-3.62,-1,-3.43),1.254,'EA6820','FFDC3F')
 sponges(p,(2.761,-1,-3.817),.758)
 reeds(p,(.541,-.42,.643),.773)
 reeds(p,(-2.418,-.911,-.59),.654)
 reeds(p,(3.9,-1.08,-4.091),1.348)
 star(p,(2.114,-1.478,-.49),.551,.21)
 star(p,(-2.843,-1.54,-2.706),.432,.419)
 mound(p,(1.332,-.85,.251),.723,('7FE6D6','18A7A6','E0FDE7'))
 mound(p,(-.32,-.943,-.038),.65,('C568C7','90479A','FF98D3'))
def bed(front=False):
 p=root
 if not front:
  rock(p,(0,1,-5.6),(12,6.47,1.65),'C39E81')
 for sign in (-1,1):
  for j in range(9):
   x=sign*U(5.56,8.84);y=U(-.2,1.4);z=U(-4.8,-3.85) if front else U(-4,-1.73)
   rock(p,(x,y,z),(U(.66,2),1.09,U(.78,1.443)),pick(['2B6280','244B71','4487A0','293F67']))
  if not front:
   for j in range(4):
    x=(7.28-j*.62)*sign;z=-2.44-.49*j
    branch(p,(x,.793,z),U(.87,1.77),*pick([('FA3F45','FF7459'),('FF6A21','FFD34D'),('9D4CCC','F4B1FA')]),a=U(-.41,.34))
   sponges(p,(sign*5.479,-1,-3.47),1.54)
   reeds(p,(sign*6.36,-.76,-3.4),1.82)
   mound(p,(sign*4.144,-.8,-3.934),1.334,('E85474','A32C63','FFB360'))
  else:
   reeds(p,(sign*7.64,.76,-4.33),1.489,('063A55','168F92','046870'))
   sponges(p,(sign*6.669,-.269,-4.65),.884,'6E459F','C873D2')
   branch(p,(sign*8,-.1,-4.77),.854,'E84253','FF8966',a=-sign*.57,level=2)
   mound(p,(sign*5.515,-1.19,-4.587),1.16)
  reeds(p,(sign*4.987,-.97,-4.93),.645)
 for j in range(48):
  r=U(.105,.46);x=U(-8.5,8.5);z=U(-4.91,-4.316) if front else U(-4.37,-4.017)
  rock(p,(x,-1.52+U(-.6,.6),z),(1.4*r,r,r*.849),pick(['25577A','31618C','834E93','227F89'] if front else ['E9945B','D1B99F','5C7B99']))
 if front:
  reeds(p,(-3.498,-1.8,-4.761),.42)
  star(p,(-5.543,-2,-3.731),.555,.33)
if args[0] in ['arco','frente','jardim']:
 begin(16,2304,1296,13,.157)
 for o in bpy.data.objects:
  if o.type=='LIGHT':o.location*=2.23;o.data.energy*=5.1;o.data.size*=2
 if args[0]=='arco':
  arch()
  rock(root,(-3.721,-1.41,-3.925),(1.628,1.299,.864),'154863')
  rock(root,(3.37,-1.345,-4.01),(1.158,1.31,.739),'236182')
  mound(root,(-3.51,-1.78,-3.596),.61,('FFCB54','F47552','FFF3C2'))
 else:
  bed(args[0]=='frente')
  for k in [-1,1]:
   if args[0]=='jardim':
    rock(root,(k*5.688,-1.49,-3.994),(1.038,1.038,1.057),'266E83')
    mound(root,(k*5.496,-1.919,-3.564),.596,('FFCB54','F47552','FFF3C2'))
   else:
    reeds(root,(k*7.908,-2.5,-4.58),1.278,('063A55','168F92','046870'))
    sponges(root,(k*6.981,-1.616,-4.536),.756,'863C8F','CB74C7')
    rock(root,(k*6.488,-2.02,-4.64),(1.533,1.049,.763),'1E3B5E')
 render(args[0],True)
# Uma pulga-d'água estilizada, alga simbionte e o esqueleto calcário.
if args[0]=='plancton':
 begin(4.41,508,448,18)
 b=empty('Copépode',(.173,0,-.046),root,(0,.24,0))
 for j in range(5):
  ball(b,(-.2-j*.194,.03,-.067*j),(.319-.036*j,.28-j*.033,.37-j*.051),'24DFBC' if j%2==0 else '0CB5AD')
  if j<3:
   tube(b,[(-.034-j*.22,-.124,-.17),(-.156-j*.22,-.188,-.437),(-.363-j*.22,-.239,-.626)],[.062,.044,.005],'FFBD3B')
 ball(b,(.24,0,.09),(.523,.439,.5),'52EBC6',n=40)
 eye(b,(.433,-.308,.144),.821,.28,(.062,0))
 for v in [-1,1]:
  tube(b,[(-.98,0,-.249),(-1.214,0,-.249+v*.116),(-1.423,0,-.249+v*.296)],[.093,.133,.018],'F4BC26')
  tube(b,[(.437,v*.145,.415),(.583,v*.15,.929),(.959,v*.23,1.182+v*.271),(1.32,v*.259,1.038+v*.255)],[.063,.04,.03,.016],'B3FFD8',n=10)
  ball(b,(1.32,v*.259,1.038+v*.255),.087,'*F4FC82')
 swimmer=list(b.children)
 def pose(idx):
  t=idx*TAU/12
  for obj in swimmer:
   if obj.name.startswith('Rolo') and obj.data.materials[0].name=='FFBD3B':obj.rotation_euler.y=.37*sin(t+swimmer.index(obj))
   if obj.location.x<-.792 or (obj.name.startswith('Rolo') and obj.data.materials[0].name=='F4BC26'):obj.rotation_euler.y=.23*sin(t)
   if obj.name.startswith('Rolo') and obj.data.materials[0].name=='B3FFD8' or obj.location.x>1:
    obj.rotation_euler.y=.1*cos(t)
    if obj.location.x>1:
     if idx==0:obj['orig']=list(obj.location)
     obj.location=Euler((0,.1*cos(t),0)).to_matrix()@Vector(obj['orig'])
   obj.keyframe_insert('location',frame=idx)
   obj.keyframe_insert('rotation_euler',frame=idx)
 take('pulo',pose,12)
if args[0]=='alga':
 begin(3.05,576,576,22)
 b=empty('Microalga',(0,0,0),root)
 ball(b,(0,0,0),(1.109,.91,1.106),'7DA723',n=48,d=.042)
 ball(b,(0,-.118,.02),(1.05,.897,1.035),'C3DD34',n=48,d=.029)
 for j in range(12):
  a=TAU*j/12
  ball(b,(.802*cos(a),-.655,.798*sin(a)),(.245,.118,.144),pick(['5B912C','8FBB15','81A71C']),(0,-a-.595,0),n=24)
  ball(b,(.873*cos(a+.18),-.65,.85*sin(a+.18)),.054,'FCF975',n=14)
 for v in [-1,1]:
  eye(b,(v*.319,-.917,.062),.742,v*.31,(0,.01),'305227')
  ball(b,(v*.451,-.925,-.207),(.119,.036,.075),'FF921D',(0,0,v*.41))
 tube(b,[(-.194,-.969,-.197),(-.099,-.985,-.271),(0,-.974,-.284),(.106,-.98,-.26),(.182,-.975,-.198)],[.008,.035,.04,.031,.006],'581D25')
 ball(b,(-.119,-.851,.518),(.103,.052,.069),'F0FF6D',(.57,.24,0))
 def pose(idx):
  t=idx*TAU/24
  b.rotation_euler.z=.27*sin(t);b.rotation_euler.x=.176*cos(t)
  b.scale.z=1+.05*sin(t*2)
  b.keyframe_insert('rotation_euler',frame=idx);b.keyframe_insert('scale',frame=idx)
  for o in b.children:
   if o.name.startswith('Olho'):
    o.scale.z={7:.421,8:.061,9:.31}.get(idx,.742)
    o.keyframe_insert('scale',frame=idx)
 take('luz',pose,24)
if args[0]=='acucar':
 begin(2.69,240,240,16)
 bpy.ops.mesh.primitive_cylinder_add(vertices=6,radius=1,depth=.494,rotation=(1.23,.43,.22))
 o=bpy.context.object
 o.data.materials.append(mat('*FFB116'))
 m=o.modifiers.new('Borda macia','BEVEL');m.width=.194;m.segments=5
 for x,z in [(-.327,.388),(-.129,.514)]:
  ball(root,(x,-.185,z),.089,'*FFF3BB')
 render('acucar',True)
if args[0]=='tecido':
 begin(16,2160,1215,12)
 for o in bpy.data.objects:
  if o.type=='LIGHT':o.location*=2.32;o.data.energy*=5.21;o.data.size*=2
 for j in range(6):
  for k in range(9):
   x=-9+2.32*k+(j%2)*1.16;z=-5+2.02*j
   e=empty('Célula do pólipo',(x,U(-.1,.1),z),root,(U(-.33,.33),U(-.16,.16),U(-.18,.18)),U(.94,1.1))
   ball(e,(0,0,0),(1.327,.674,1.296),'FB787D',d=.07,n=28)
   ball(e,(0,-.361,0),(1.114,.451,1.077),pick(['CE4363','E64F63','9F305E','D34460']),n=28,d=.046)
   for q in range(4):
    a=U(0,6.28);ball(e,(.689*cos(a),-.762,.706*sin(a)),(.128,.081,.066),'FF8C6A',(0,-a-.718,0),n=14)
 render('tecido',True)
if args[0]=='calice':
 begin(3.27,726,788,18,.404)
 b=empty('Coralito',(0,0,-.35),root)
 tube(b,[(0,0,-1.73),(0,0,-.4),(0,0,.341),(0,0,.862)],[.718,.865,.931,1.08],'E6C497',n=64)
 ball(b,(0,0,.891),(1.065,1.067,.148),'A57955',n=48)
 for j in range(30):
  a=TAU*j/30;g=empty('Septo',(0,0,0),b,(0,0,a))
  z=U(1.04,1.14)
  tube(g,[(.71,0,-1.634),(.862,0,-.471),(.977,0,.47),(1.056,0,.902),(.99,0,z),(.775,0,z),(.48,0,.971),(.239 if j%2 else .456,0,.954)],[.136,.125,.133,.132,.111,.113,.059,.009],pick(['FFF1C0','FFF4D8','FFE9D6']),squash=.612,n=14)
 render('calice',True)
if args[0]=='siri':
 begin(4.7,700,508,16)
 b=empty('Siri',(0,0,-.083),root)
 for v in (-1,1):
  for i in range(3):
   x=v*(.84-i*.185)
   tube(b,[(x,.01,-.046),(x+v*.719,-.024*i,.024-i*.235),(x+v*.821,-.144*i,-.397-i*.276),(x+v*.746,-.193*i,-.612-i*.188)],[.17,.138,.108,.014],'E84620',steps=5,n=16)
  tube(b,[(.808*v,-.085,.116),(1.239*v,-.065,.393),(1.54*v,-.014,.657)],[.186,.125,.18],'FF802D')
  ball(b,(v*1.521,-.031,.814),(.425,.272,.361),'F83F19')
  for w in [-1,1]:
   ball(b,(v*1.561+.23*w,0,1.11),(.17,.211,.311),'FA5024' if w>0 else 'FA6322',(0,w*.36,0))
 ball(b,(0,0,0),(1.14,.626,.662),'FF5C26',n=56)
 for v in [-1,1]:
  ball(b,(v*.451,-.11,.505),(.196,.186,.382),'FD6929')
  eye(b,(v*.427,-.22,.771),1,0,(.031,.024),'164859')
  for i in range(3):
   ball(b,(v*(.471+.125*i),-.571+i*.041,-.085+.06*sin(i*4)),.054,'FFB338',n=14)
 tube(b,[(-.27,-.602,.011),(0,-.616,-.155),(.263,-.615,.015)],[.023,.056,.021],'6E122B',steps=7)
 for v in [-1,1]:
  pivot=empty('Garra',(v*.855,0,.142),b)
  for obj in list(b.children):
   if obj.location.x*v>1.32 or (obj.type=='MESH' and obj.data.materials[0].name=='FF802D' and obj.data.vertices[0].co.x*v>.28):
    obj.parent=pivot;obj.location-=pivot.location
 def pose(idx):
  t=TAU*idx/16
  for obj in b.children:
   if obj.name.startswith('Garra'):
    obj.rotation_euler.y=.317*sin(t+obj.location.x*.41)
   if obj.type=='MESH' and obj.data.materials[0].name=='E84620':
    obj.rotation_euler.y=.103*sin(2*t+list(b.children).index(obj)*1.54)
   obj.keyframe_insert('rotation_euler',frame=idx)
 take('garra',pose,16)
if args[0]=='colonia':
 begin(6,1260,578,18,.108)
 ball(root,(0,0,-1.25),(2.91,1.645,1.83),'CE445F',n=76,d=.055)
 for i in range(7):
  x=(i-3)*.764
  z=.192-.153*x*x+U(-.082,.103)
  mound(root,(x,-.53,z),U(.442,.64),pick([('F38675','D34158','FFCC89'),('E9565B','C7305F','FFA477')]))
 for i in range(34):
  x=U(-2.516,2.516);z=U(-1.284,-.2)-.192*x*x
  if z> -1.45:
   mound(root,(x,-1.429+.134*x*x,z),U(.288,.463),('F38675','D34158','FFCC89'))
 render('colonia',True)
if args[0]=='pergunta':
 begin(2.66,320,386,24)
 tube(root,[(-.529,0,.626),(-.466,0,.826),(-.153,0,1.008),(.267,0,.947),(.491,0,.674),(.429,0,.336),(.048,0,.054),(-.014,0,-.262)],[.166,.172,.195,.201,.196,.185,.162,.156],'FFCF2E',steps=6,n=20)
 for x,z in [(-.529,.626),(-.014,-.262)]:ball(root,(x,0,z),.163,'FFCF2E')
 ball(root,(-.062,0,-.809),(.213,.168,.209),'FFBB14',n=28)
 render('pergunta',True)

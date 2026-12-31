import bpy,math,sys,time,glob,numpy as np
from mathutils import Vector,Matrix,Euler
W,H,SPP=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]);QS=[int(x) for x in sys.argv[4].split(',')];SAIDA=(sys.argv[5] if len(sys.argv)>5 else __import__('os').getcwd()+'/q')
FPS=24;rng=np.random.default_rng(11);G=4.8
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;bpy.context.preferences.edit.keyframe_new_interpolation_type='LINEAR'
def ss(a,b,x):t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
_T={}
def ru(x,y,s):
    if s not in _T:_T[s]=np.random.default_rng(s).uniform(-1,1,(512,512))
    g=_T[s];xi=np.floor(x).astype(int);yi=np.floor(y).astype(int);fx=x-xi;fy=y-yi;fx=fx*fx*fx*(fx*(fx*6-15)+10);fy=fy*fy*fy*(fy*(fy*6-15)+10)
    q=lambda a,b:g[a%512,b%512];return (q(xi,yi)*(1-fx)+q(xi+1,yi)*fx)*(1-fy)+(q(xi,yi+1)*(1-fx)+q(xi+1,yi+1)*fx)*fy
def fbm(x,y,s,o=4):return sum(ru(x*2.03**i+5.1*i,y*2.03**i+3.7*i,s+i)*.5**i for i in range(o))
def cri(x,y,s,o=8):
    v=0;a=1;f=1;p=1
    for i in range(o):
        n=1-np.abs(ru(x*f+13.7*i,y*f+7.1*i,s+i));n=n*n*p;p=np.clip(n*1.6,0,1);v=v+n*a;a*=.52;f*=2.03
    return v
RP=[(5.3,.6,4.5,1.7),(-5.4,24.5,8.8,2.3),(9.5,-1.5,3.6,2.6),(-11,1.5,4.4,3.0)]
def T(x,y,m=False):
    x=np.asarray(x,float);y=np.asarray(y,float);ax=np.abs(x+7*np.sin(y/60))
    h=np.where(y<0,-.62*np.abs(y)-.012*np.minimum(np.abs(y),70)**1.5,0)-.20*np.clip(y,0,None)+.20*np.clip(y-215,0,None)*ss(200,260,y)
    crest=np.exp(-(y/26)**2);h=h+crest*(ss(7,46,np.abs(x))*7+cri(x/24+3,y/24,31,6)*4.5*ss(7,24,np.abs(x)))
    w=ss(30,120,ax)*ss(-10,45,y);h=h+w*(cri(x/70+2,y/70+4,5)*42+14)
    e=ss(290,430,y);h=h+e*(cri(x/85+9,y/85,17)*62+8)
    v=ss(-110,-290,y);h=h+v*(cri(x/90+1,y/90+6,23)*78+30)
    h=h+.55*fbm(x/11,y/11,40,4)+.16*fbm(x/2.4,y/3.6,50,3);r=np.zeros_like(h)
    for(a,b,hh,ra) in RP:
        d=np.hypot((x-a),(y-b)*.8)/ra*(1+.30*ru(x*.9,y*.9,61));k=np.exp(-d**2.4);h=h+hh*k*(1+.16*ru(x*1.7,y*1.7,62)+.10*ru(x*4,y*4,63));r=np.maximum(r,ss(.10,.32,k))
    return (h,r) if m else h
T1=lambda x,y:float(T(np.array([x]),np.array([y]))[0])
def obj(nome,v,f,mat,liso=True):
    me=bpy.data.meshes.new(nome);v=np.asarray(v,'float32').reshape(-1,3);f=np.asarray(f,'int32');k=f.shape[1];me.vertices.add(len(v));me.vertices.foreach_set('co',v.ravel());me.loops.add(f.size);me.loops.foreach_set('vertex_index',f.ravel());me.polygons.add(len(f));me.polygons.foreach_set('loop_start',np.arange(0,f.size,k,dtype='int32'));me.polygons.foreach_set('use_smooth',np.full(len(f),liso));me.update(calc_edges=True);o=bpy.data.objects.new(nome,me);S.collection.objects.link(o);me.materials.append(mat);return o
# ================= materiais
def novo(n):m=bpy.data.materials.new(n);m.use_nodes=True;return m,m.node_tree,m.node_tree.nodes['Principled BSDF']
def nevoa(t,ini=55,fim=430,mx=.90):
    o=t.nodes['Material Output'];b=o.inputs[0].links[0].from_socket;e=t.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(.52,.585,.68,1);e.inputs[1].default_value=.80
    c=t.nodes.new('ShaderNodeCameraData');r=t.nodes.new('ShaderNodeMapRange');r.interpolation_type='SMOOTHSTEP';r.inputs[1].default_value=ini;r.inputs[2].default_value=fim;r.inputs[4].default_value=mx;x=t.nodes.new('ShaderNodeMixShader');L=t.links.new;L(c.outputs['View Distance'],r.inputs[0]);L(r.outputs[0],x.inputs[0]);L(b,x.inputs[1]);L(e.outputs[0],x.inputs[2]);L(x.outputs[0],o.inputs[0])
def simples(n,cor,rug=.45,met=0,suj=0):
    m,t,b=novo(n);b.inputs['Base Color'].default_value=(*cor,1);b.inputs['Roughness'].default_value=rug;b.inputs['Metallic'].default_value=met
    if suj:
        ns=t.nodes.new('ShaderNodeTexNoise');ns.inputs['Scale'].default_value=2.2;ns.inputs['Detail'].default_value=7;tc=t.nodes.new('ShaderNodeTexCoord');mp=t.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,.35,1.6);cr=t.nodes.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.30;cr.color_ramp.elements[0].color=(*[c*(1-suj) for c in cor],1);cr.color_ramp.elements[1].position=.62;cr.color_ramp.elements[1].color=(*cor,1)
        L=t.links.new;L(tc.outputs['Object'],mp.inputs[0]);L(mp.outputs[0],ns.inputs['Vector']);L(ns.outputs[0],cr.inputs[0]);L(cr.outputs[0],b.inputs['Base Color'])
    nevoa(t);return m
def terreno():
    m,t,b=novo('terra');N=t.nodes.new;L=t.links.new;g=N('ShaderNodeNewGeometry');at=N('ShaderNodeAttribute');at.attribute_name='rocha'
    n1=N('ShaderNodeTexNoise');n1.inputs['Scale'].default_value=.9;n1.inputs['Detail'].default_value=11;n1.inputs['Roughness'].default_value=.62;L(g.outputs['Position'],n1.inputs['Vector'])
    mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1.5,.45,1.5);mp.inputs['Rotation'].default_value=(0,0,.5);L(g.outputs['Position'],mp.inputs[0]);n2=N('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=1.5;n2.inputs['Detail'].default_value=8;L(mp.outputs[0],n2.inputs['Vector'])
    ad=N('ShaderNodeMath');ad.operation='MULTIPLY_ADD';ad.inputs[1].default_value=.9;ad.inputs[2].default_value=-.45;L(n1.outputs[0],ad.inputs[0]);sm=N('ShaderNodeMath');sm.operation='ADD';L(ad.outputs[0],sm.inputs[0]);L(at.outputs['Fac'],sm.inputs[1])
    mk=N('ShaderNodeMapRange');mk.inputs[1].default_value=.42;mk.inputs[2].default_value=.58;L(sm.outputs[0],mk.inputs[0])
    cr=N('ShaderNodeValToRGB');e=cr.color_ramp;e.elements[0].position=.30;e.elements[0].color=(.018,.017,.019,1);e.elements[1].position=.72;e.elements[1].color=(.135,.118,.105,1);L(n1.outputs[0],cr.inputs[0])
    cn=N('ShaderNodeValToRGB');e=cn.color_ramp;e.elements[0].position=.25;e.elements[0].color=(.66,.72,.82,1);e.elements[1].position=.70;e.elements[1].color=(.90,.92,.95,1);L(n2.outputs[0],cn.inputs[0])
    mx=N('ShaderNodeMix');mx.data_type='RGBA';L(mk.outputs[0],mx.inputs[0]);L(cn.outputs[0],mx.inputs[6]);L(cr.outputs[0],mx.inputs[7]);L(mx.outputs[2],b.inputs['Base Color'])
    hs=N('ShaderNodeMath');hs.operation='MULTIPLY';hs.inputs[1].default_value=.16;L(n2.outputs[0],hs.inputs[0]);hr=N('ShaderNodeMath');hr.operation='MULTIPLY';hr.inputs[1].default_value=.95;L(n1.outputs[0],hr.inputs[0]);hm=N('ShaderNodeMix');L(mk.outputs[0],hm.inputs[0]);L(hs.outputs[0],hm.inputs[2]);L(hr.outputs[0],hm.inputs[3])
    bp=N('ShaderNodeBump');bp.inputs['Strength'].default_value=.85;bp.inputs['Distance'].default_value=1;L(hm.outputs[0],bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal']);b.inputs['Roughness'].default_value=.72;b.inputs['Specular IOR Level'].default_value=.25;nevoa(t);return m
def nuvemmat(nome,claro,escuro,forca):
    m,t,b=novo(nome);N=t.nodes.new;L=t.links.new;t.nodes.remove(b);uv=N('ShaderNodeUVMap');uv.uv_map='uv';at=N('ShaderNodeAttribute');at.attribute_name='par';sp=N('ShaderNodeSeparateColor');L(at.outputs['Color'],sp.inputs[0]) # r=semente g=alfa
    n=N('ShaderNodeTexNoise');n.noise_dimensions='4D';n.inputs['Scale'].default_value=2.6;n.inputs['Detail'].default_value=7;n.inputs['Roughness'].default_value=.60;L(uv.outputs[0],n.inputs['Vector']);mw=N('ShaderNodeMath');mw.operation='MULTIPLY';mw.inputs[1].default_value=90;L(sp.outputs[0],mw.inputs[0]);L(mw.outputs[0],n.inputs['W'])
    vm=N('ShaderNodeVectorMath');vm.operation='DISTANCE';vm.inputs[1].default_value=(.5,.5,0);L(uv.outputs[0],vm.inputs[0]);rd=N('ShaderNodeMapRange');rd.interpolation_type='SMOOTHSTEP';rd.inputs[1].default_value=.50;rd.inputs[2].default_value=.05;L(vm.outputs['Value'],rd.inputs[0])
    a1=N('ShaderNodeMapRange');a1.interpolation_type='SMOOTHSTEP';a1.inputs[1].default_value=.36;a1.inputs[2].default_value=.70;L(n.outputs[0],a1.inputs[0]);a2=N('ShaderNodeMath');a2.operation='MULTIPLY';L(a1.outputs[0],a2.inputs[0]);L(rd.outputs[0],a2.inputs[1]);a3=N('ShaderNodeMath');a3.operation='MULTIPLY';L(a2.outputs[0],a3.inputs[0]);L(sp.outputs[1],a3.inputs[1])
    su=N('ShaderNodeSeparateXYZ');L(uv.outputs[0],su.inputs[0]);li=N('ShaderNodeMath');li.operation='MULTIPLY_ADD';li.inputs[1].default_value=.55;L(su.outputs[1],li.inputs[0]);nl=N('ShaderNodeMath');nl.operation='MULTIPLY_ADD';nl.inputs[1].default_value=.8;nl.inputs[2].default_value=-.18;L(n.outputs[0],nl.inputs[0]);L(nl.outputs[0],li.inputs[2])
    cr=N('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.12;cr.color_ramp.elements[0].color=(*escuro,1);cr.color_ramp.elements[1].position=.72;cr.color_ramp.elements[1].color=(*claro,1);L(li.outputs[0],cr.inputs[0])
    em=N('ShaderNodeEmission');em.inputs[1].default_value=forca;L(cr.outputs[0],em.inputs[0]);tr=N('ShaderNodeBsdfTransparent');mx=N('ShaderNodeMixShader');L(a3.outputs[0],mx.inputs[0]);L(tr.outputs[0],mx.inputs[1]);L(em.outputs[0],mx.inputs[2]);L(mx.outputs[0],t.nodes['Material Output'].inputs[0]);return m
TERRA=terreno();BR=simples('branco',(.80,.81,.82),.34,0,.20);CZ=simples('aluminio',(.42,.43,.45),.38,.75,.35);ES=simples('escuro',(.012,.013,.016),.18);AZ=simples('azul',(.018,.05,.19),.35,0,.15);INT=simples('dentro',(.035,.030,.026),.85);SUL=simples('sulco',(.60,.68,.79),.85);GR=simples('graos',(.93,.95,.98),.8);RO=simples('pedra',(.05,.046,.044),.85);PO=nuvemmat('po',(.97,.96,.95),(.50,.57,.68),.92);NU=nuvemmat('nuvem',(.80,.83,.88),(.36,.42,.52),.86)
# ================= terreno
xc=np.concatenate([np.linspace(-230,-42,190)[:-1],np.linspace(-42,42,400),np.linspace(42,230,190)[1:]]);yc=np.concatenate([np.linspace(-420,-24,240)[:-1],np.linspace(-24,46,300)[:-1],np.linspace(46,260,640)[:-1],np.linspace(260,470,200)])
X,Y=np.meshgrid(xc,yc);Z,R_=T(X,Y,True);n,m=len(xc),len(yc);i=(np.arange(m-1)[:,None]*n+np.arange(n-1)[None]).ravel();chao=obj('chao',np.stack([X,Y,Z],-1),np.stack([i,i+1,i+n+1,i+n],-1),TERRA)
gy=np.gradient(Z,yc,axis=0);gx=np.gradient(Z,xc,axis=1);nz=1/np.sqrt(1+gx*gx+gy*gy);roc=np.clip(np.maximum(ss(.80,.60,nz),R_),0,1);a=chao.data.attributes.new('rocha','FLOAT','POINT');a.data.foreach_set('value',roc.ravel().astype('float32'))
# ================= aviao em pecas (nariz +Y, asa direita +X)
def loft(sec,mat,seg=40,jag0=None,jag1=None,tampa=(1,1),org=(0,0,0)):
    v=[]
    for k,(y,rx,rz,cz) in enumerate(sec):
        for j in range(seg):
            a=2*math.pi*j/seg;dy=(jag0[j] if k==0 and jag0 is not None else 0)+(jag1[j] if k==len(sec)-1 and jag1 is not None else 0);v.append((rx*math.cos(a)-org[0],y+dy-org[1],cz+rz*math.sin(a)-org[2]))
    f=[(i*seg+j,i*seg+(j+1)%seg,(i+1)*seg+(j+1)%seg,(i+1)*seg+j) for i in range(len(sec)-1) for j in range(seg)]
    for t,(b,yy) in enumerate(((0,0),(len(sec)-1,1))):
        if tampa[t]:
            c=len(v);s=sec[b];v.append((0-org[0],s[0]-org[1],s[3]-org[2]));f+=[(b*seg+j,b*seg+(j+1)%seg,c,c) for j in range(seg)]
    me=bpy.data.meshes.new('l');me.from_pydata(v,[],[tuple(dict.fromkeys(q)) for q in f]);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));o=bpy.data.objects.new('l',me);S.collection.objects.link(o);me.materials.append(mat);return o
def placa(p,esp,mat,eixo='z',bev=.42):
    n=len(p);d=Vector((0,0,esp)) if eixo=='z' else Vector((esp,0,0));v=[Vector(q)-d/2 for q in p]+[Vector(q)+d/2 for q in p];f=[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
    me=bpy.data.meshes.new('p');me.from_pydata(v,[],f);o=bpy.data.objects.new('p',me);S.collection.objects.link(o);me.materials.append(mat);b=o.modifiers.new('b','BEVEL');b.width=abs(esp)*bev;b.segments=2;return o
def vazio(n):o=bpy.data.objects.new(n,None);S.collection.objects.link(o);o.rotation_mode='QUATERNION';return o
def por(o,pai,loc=None):
    o.parent=pai
    if loc is not None:o.location=loc
    return o
seg=40;jag=np.array([.30*math.sin(j*1.9)+.22*math.sin(j*4.3+1)+.16*rng.uniform(-1,1) for j in range(seg)])
FUS,CAU,ASD,ASE=[vazio(n) for n in('fus','cauda','asaD','asaE')];CC=Vector((0,-4.6,.5));CD=Vector((3.4,.4,.95));CE=Vector((-3.4,.4,.95))
sf=[(-2.4,.93,.95,0),(-1.2,.93,.95,0),(1,.93,.95,0),(3.6,.93,.95,0),(4.3,.89,.91,-.01),(4.9,.76,.77,-.05),(5.4,.55,.55,-.10),(5.75,.31,.30,-.15),(5.95,.06,.06,-.18)]
por(loft(sf,BR,seg,jag,None,(0,1)),FUS);por(loft([(-2.3,.89,.91,0),(2.5,.89,.91,0)],INT,seg,jag*.9,None,(0,1)),FUS)
for z in(-.42,):por(placa([(-.80 if z<0 else -.4,-2.2,z),(.80 if z<0 else .4,-2.2,z),(.80 if z<0 else .4,2.2,z),(-.80 if z<0 else -.4,2.2,z)],.04,INT if z<0 else CZ),FUS)
for y in(-1.9,-1.2,-.5):
    for x in(-.58,-.24,.24,.58):por(placa([(x-.14,y,-.40),(x+.14,y,-.40),(x+.14,y-.09,.22),(x-.14,y-.09,.22)],.07,AZ,'z'),FUS)
sc=[(-2.4,.93,.95,0),(-3.3,.86,.89,.05),(-4.4,.68,.71,.16),(-5.6,.40,.44,.32),(-6.5,.12,.16,.46)]
por(loft(sc,BR,seg,jag,None,(0,1),CC),CAU);por(loft([(-2.45,.89,.91,0),(-4.6,.58,.60,.18)],INT,seg,jag*.9,None,(0,1),CC),CAU)
por(placa([(0,-4.5,.62),(0,-6.05,.62),(0,-6.85,2.85),(0,-6.0,2.85)],.13,BR,'x'),CAU,-CC);por(placa([(0,-5.72,2.2),(0,-6.0,2.85),(0,-6.85,2.85),(0,-6.61,2.2)],.145,AZ,'x'),CAU,-CC)
for l in(-1,1):por(placa([(0,-5.1,.62),(l*2.45,-5.7,.72),(l*2.45,-6.25,.72),(0,-6.15,.62)][::l],.09,BR),CAU,-CC)
hel=[]
for l,pai,c in((1,ASD,CD),(-1,ASE,CE)):
    por(placa([(l*.55,1.35,.93),(l*6.8,.55,1.13),(l*6.95,.25,1.13),(l*6.8,-.28,1.13),(l*.55,-1.0,.93),(l*.72,-.3,.93),(l*.45,.5,.93)][::l],.15,BR),pai,-c);por(placa([(l*3.1,-.62,1.0),(l*6.5,-.16,1.12),(l*6.5,-.32,1.12),(l*3.1,-.86,1.0)][::l],.10,CZ),pai,-c)
    q=loft([(2.5,.17,.17,.74),(2.3,.30,.30,.74),(1.4,.37,.40,.74),(-.6,.31,.35,.76),(-1.7,.09,.11,.86)],BR,28);por(q,pai,Vector((l*2.25,0,0))-c);q=loft([(2.52,.13,.10,.60),(2.40,.13,.10,.60)],ES,20);por(q,pai,Vector((l*2.25,0,0))-c)
    h=bpy.data.objects.new('h',None);S.collection.objects.link(h);por(h,pai,Vector((l*2.25,2.58,.74))-c);hel.append(h)
    for k in range(4):o=placa([(-.02,-.06,.05),(-.02,.06,.05),(.02,.09,1.02),(.02,-.05,1.08)],.03,ES,'x');o.rotation_euler=(0,k*math.pi/2,0);o.parent=h
    bpy.ops.mesh.primitive_cone_add(vertices=24,radius1=.16,radius2=.02,depth=.38,rotation=(-math.pi/2,0,0),location=(0,.12,0));o=bpy.context.object;o.data.materials.append(CZ);o.parent=h
def nasup(y,z,rx=.93,rz=.95,cz=0):a=math.asin(max(-1,min(1,(z-cz)/rz)));return rx*math.cos(a),a
for l in(-1,1):
    for k in range(9):
        y=3.35-.66*k;pai,c=(FUS,Vector()) if y>-1.9 else (CAU,CC);x,a=nasup(y,.24);bpy.ops.mesh.primitive_uv_sphere_add(segments=18,ring_count=10,radius=1,location=Vector((l*x*.992,y,.24))-c);o=bpy.context.object;o.scale=(.022,.115,.155);o.rotation_euler=(0,-l*a,0);o.data.materials.append(ES);bpy.ops.object.shade_smooth();o.parent=pai
    x,a=nasup(0,-.12);o=placa([(0,-1.95,-.055),(0,4.1,-.055),(0,4.1,.055),(0,-1.95,.055)],.02,AZ,'x');o.location=(l*(x+.002),0,-.12);o.parent=FUS
for (y0,y1,z0,z1,w0,w1) in((5.42,4.98,.20,.52,.50,.60),):
    v=[];f=[]
    for u in range(9):
        for k in range(4):
            y=y0+(y1-y0)*k/3;rx=np.interp(y,[4.3,4.9,5.4,5.75],[.89,.76,.55,.31]);rz=np.interp(y,[4.3,4.9,5.4,5.75],[.91,.77,.55,.30]);cz=np.interp(y,[4.3,4.9,5.4,5.75],[-.01,-.05,-.10,-.15]);a=math.radians(28+124*u/8)
            if u%2==0 or True:v.append((rx*1.035*math.cos(a),y,cz+rz*1.035*math.sin(a)))
    for u in range(8):
        for k in range(3):a=u*4+k;f.append((a,a+1,a+5,a+4))
    o=obj('vidro',v,f,ES);o.parent=FUS
F=None
for c in glob.glob('/usr/share/fonts/**/*Sans-Bold.ttf',recursive=True)+glob.glob('/usr/share/fonts/**/Inter-Bold.otf',recursive=True):
    if 'Mono' not in c and 'Condensed' not in c:F=bpy.data.fonts.load(c);break
def letreiro(t,tam,pai,pos,rot):
    c=bpy.data.curves.new('t','FONT');c.body=t;c.size=tam;c.extrude=.004;c.align_x='CENTER';c.align_y='CENTER';c.resolution_u=3
    if F:c.font=F
    o=bpy.data.objects.new('t',c);S.collection.objects.link(o);c.materials.append(AZ);o.location=pos;o.rotation_euler=rot;o.parent=pai
x,a=nasup(0,.60)
letreiro('FUERZA AEREA URUGUAYA',.25,FUS,(x+.012,1.15,.60),(math.pi/2-a,0,math.pi/2));letreiro('FUERZA AEREA URUGUAYA',.25,FUS,(-x-.012,1.15,.60),(math.pi/2-a,0,-math.pi/2))
letreiro('571',.50,CAU,Vector((.075,-5.85,1.55))-CC,(math.pi/2,0,math.pi/2));letreiro('571',.50,CAU,Vector((-.075,-5.85,1.55))-CC,(math.pi/2,0,-math.pi/2))
# ================= cabine (so nos planos internos)
FORA=[o for o in S.collection.objects if o.parent is not None and o.type!='EMPTY' and (o.parent in(FUS,CAU))]
PAR=simples('painel',(.50,.47,.40),.6,0,.12);PIS=simples('piso',(.10,.085,.075),.9);TEC=simples('tecido',(.035,.085,.105),.95,0,.2);PAN=simples('pano',(.62,.59,.52),.95);ALU=simples('trilho',(.45,.45,.46),.35,.8);PEL=simples('pele',(.42,.25,.17),.6);JAQ=[simples('j%d'%k,c,.95) for k,c in enumerate([(.03,.045,.09),(.09,.03,.03),(.05,.055,.045),(.16,.14,.11),(.025,.025,.03)])];CAB=[simples('c%d'%k,c,.75) for k,c in enumerate([(.012,.009,.007),(.035,.02,.012),(.07,.045,.025)])]
DENTRO=[]
def pelo(m,esc,dist,st=(1,1,.22)):
    t=m.node_tree;b=t.nodes['Principled BSDF'];n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=esc;n.inputs['Detail'].default_value=8;g=t.nodes.new('ShaderNodeTexCoord');mp=t.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=st;bp=t.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=1;bp.inputs['Distance'].default_value=dist;L=t.links.new;L(g.outputs['Object'],mp.inputs[0]);L(mp.outputs[0],n.inputs['Vector']);L(n.outputs[0],bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal'])
for m_ in CAB:pelo(m_,9,.35)
for m_ in JAQ:pelo(m_,5,.12,(1,1,.6))
pelo(TEC,60,.012,(1,1,1))
def cil(y0,y1,pai,org,j0=None,janela=True):
    da=6;A_=np.arange(-42,223,da);ny=int(round((y1-y0)/.11));Yc=np.linspace(y0,y1,ny+1);v=[];f=[]
    for iy,y in enumerate(Yc):
        for ia,a in enumerate(A_):
            jj=(jag[int((a%360)/360*seg)%seg]*.9 if (j0==0 and iy==0) or (j0==1 and iy==ny) else 0);v.append((.89*math.cos(math.radians(a))-org[0],y+jj-org[1],.91*math.sin(math.radians(a))-org[2]))
    n=len(A_);yw=[3.35-.66*k for k in range(9)]
    for iy in range(ny):
        for ia in range(n-1):
            am=A_[ia]+da/2;ym=(Yc[iy]+Yc[iy+1])/2;al=am if am<90 else 180-am
            if janela and 6<al<25 and any(abs(ym-w_)<.115 for w_ in yw):continue
            q=iy*n+ia;f.append((q,q+1,q+n+1,q+n))
    o=obj('cil',v,f,PAR);o.parent=pai;DENTRO.append(o)
    for w_ in yw:
        if y0<w_<y1 and janela:
            for l in(-1,1):
                a=math.radians(15.6);bpy.ops.mesh.primitive_torus_add(major_radius=.135,minor_radius=.020,major_segments=28,minor_segments=8,location=Vector((l*.885*math.cos(a),w_,.91*math.sin(a)))-Vector(org),rotation=(0,math.pi/2-l*a,0));q=bpy.context.object;q.scale=(1.18,.95,1);q.data.materials.append(ALU);q.parent=pai;bpy.ops.object.shade_smooth();DENTRO.append(q)
def caixa(c,t,mat,pai,rot=(0,0,0),bv=.03):
    bpy.ops.mesh.primitive_cube_add(size=1,location=c,rotation=rot);o=bpy.context.object;o.scale=t;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);o.data.materials.append(mat);o.parent=pai
    if bv:b=o.modifiers.new('b','BEVEL');b.width=bv;b.segments=3;o.data.polygons.foreach_set('use_smooth',[True]*6)
    DENTRO.append(o);return o
cil(-2.35,4.2,FUS,(0,0,0),0);cil(-6.0,-2.3,CAU,CC,1)
caixa((0,.95,-.57),(1.55,6.5,.05),PIS,FUS,bv=0);caixa(Vector((0,-4.1,-.57))-CC,(1.45,3.4,.05),PIS,CAU,bv=0);caixa((0,4.18,.1),(1.8,.05,1.9),PAR,FUS,bv=0);caixa((0,4.14,-.02),(.42,.04,1.05),ALU,FUS);caixa(Vector((0,-5.9,0))-CC,(1.7,.05,1.8),PAR,CAU,bv=0)
for l in(-1,1):
    caixa((l*.70,.9,.60),(.30,6.4,.03),PAR,FUS);caixa((l*.555,.9,.635),(.018,6.4,.075),ALU,FUS,bv=.008);caixa(Vector((l*.70,-4.0,.60))-CC,(.30,3.0,.03),PAR,CAU)
    for k in range(11):caixa((l*rng.uniform(.68,.76),3.5-.55*k+rng.uniform(-.1,.1),.70),(rng.uniform(.14,.2),rng.uniform(.2,.36),rng.uniform(.09,.14)),[JAQ[k%5],TEC,PIS][k%3],FUS,(0,0,rng.uniform(-.2,.2)),.03)
def assento(x,y,pai,o0):
    b=Vector((x,y,0))-Vector(o0);caixa(b+Vector((0,.02,-.30)),(.30,.30,.13),TEC,pai,bv=.045);caixa(b+Vector((0,-.15,-.01)),(.30,.095,.66),TEC,pai,(.13,0,0),.04);caixa(b+Vector((0,-.215,.225)),(.235,.022,.17),PAN,pai,(.13,0,0),.008);caixa(b+Vector((0,0,-.47)),(.22,.18,.2),ALU,pai,bv=0)
    for l in(-1,1):caixa(b+Vector((l*.155,0,-.17)),(.025,.26,.05),ALU,pai,bv=.01)
GENTE=[]
def pessoa(x,y,pai):
    e=bpy.data.objects.new('g',None);S.collection.objects.link(e);e.parent=pai;e.location=(x,y-.02,-.24);jq=JAQ[rng.integers(5)];cb=CAB[rng.integers(3)];k=rng.uniform(.94,1.07)
    def el(c,t,m,sub=(24,14)):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=sub[0],ring_count=sub[1],radius=1,location=c);o=bpy.context.object;o.scale=t;o.data.materials.append(m);bpy.ops.object.shade_smooth();o.parent=e;DENTRO.append(o)
    el((0,0,.20),(.135,.095,.25),jq);el((0,.0,.375),(.165,.080,.085),jq);el((0,.005,.485),(.048,.05,.09),PEL);z=.60*k;el((0,.015,z),(.082,.098,.115),PEL);el((0,-.010,z+.022),(.089,.103,.110),cb);[el((.062*math.cos(a_)*(1 if b_<.5 else .75),-.040+.045*math.sin(a_),z-.045+.075*b_),(.034,.034,.050),cb,(10,8)) for a_ in np.linspace(-3.0,-.14,6) for b_ in(0,1)];el((0,-.012,z-.105),(.060,.058,.055),PEL)
    for l in(-1,1):el((l*.086,.02,z-.008),(.016,.024,.032),PEL,(12,8));el((l*.165,.06,.22),(.048,.07,.17),jq,(14,10))
    GENTE.append((e,rng.uniform(0,6.28),rng.uniform(.7,1.3),x))
for k in range(11):
    y=3.35-.52*k
    for x in(-.66,-.33,.33,.66):
        assento(x*.97,y,FUS,(0,0,0))
        if rng.random()<.86 and k>0:pessoa(x*.97,y,FUS)
for k in range(5):
    for x in(-.62,-.31,.31,.62):assento(x*.95,-2.95-.52*k,CAU,CC)
LUZ=[]
for y in(3.2,1.6,0,-1.6):
    d=bpy.data.lights.new('l','POINT');d.energy=2.2;d.color=(1,.80,.55);d.shadow_soft_size=.12;o=bpy.data.objects.new('l',d);S.collection.objects.link(o);o.parent=FUS;o.location=(0,y,.78);LUZ.append(d);DENTRO.append(o)
SOLTO=[]
for k in range(26):
    o=caixa((0,0,0),(rng.uniform(.07,.15),rng.uniform(.09,.18),.006 if k%3==0 else .07),[PAN,JAQ[k%5],PAN][k%3],FUS,bv=0);SOLTO.append((o,rng.uniform(-.55,.55),rng.uniform(-1.6,2.4),rng.uniform(-.1,.7),rng.uniform(1.4,3.8),rng.uniform(-6,6,3)))
# ================= simulacao (tempo tau, 0 = asa direita na crista)
DT=1/120;TI,TF=-5.,16.;NT=int((TF-TI)/DT)+1;tau=TI+np.arange(NT)*DT;T0C=T1(0,0);VOO=43.;T_CAU,T_ESQ=.13,.60
P=np.zeros((NT,3));E_=np.zeros((NT,3));p=None;solo=False;td=None;parou=None
for k,s in enumerate(tau):
    if s<=0:p=np.array([0,VOO*s,T0C+1.75-3.6*s+.12*math.sin(s*3)]);v=np.array([0,VOO,-3.6]);e=np.array([.015+.02*math.sin(s*2.2)+.16*ss(-.75,0,s),.07*math.sin(s*1.7+1)+.05*math.sin(s*4.1),.0])
    elif not solo:
        if s<T_CAU+DT:v=v+np.array([.6,-26,10.])*DT*(2.2)
        if abs(s-T_ESQ)<DT/2:v=v*np.array([1,.82,1])+np.array([1.2,0,1.0])
        v=v+np.array([0,-.8,-G*1.55])*DT;p=p+v*DT;e=e+np.array([-.24 if s>.35 else .10,(-.95 if s<T_ESQ else 1.05)*math.exp(-max(0,s-T_ESQ)*1.3),.16*math.exp(-s)])*DT
        g=T1(p[0],p[1])
        if p[2]<g+.72:solo=True;td=s;v[2]=0;vs=math.hypot(v[0],v[1])*.94
    else:
        vs=max(0,vs-(3.1+.030*vs)*DT-(4.5*DT if p[1]>198 else 0));yw=.030*math.sin((s-td)*.8);d=np.array([math.sin(yw),math.cos(yw)]);p[:2]+=d*vs*DT
        if vs==0 and parou is None:parou=s
        q=.5*T1(p[0]+3*d[0],p[1]+3*d[1])+.5*T1(p[0]-2*d[0],p[1]-2*d[1]);pt=math.atan2(T1(p[0]+3*d[0],p[1]+3*d[1])-T1(p[0]-2*d[0],p[1]-2*d[1]),5.);w=1-math.exp(-(s-td)*7);tr=min(1,vs/20)
        p[2]=max(p[2]*(1-w*.25)+(q+.66)*w*.25,q+.60)+.05*tr*math.sin(s*23)*math.exp(-(s-td)*.2);e=e+(np.array([pt+.02*tr*math.sin(s*17),.10+.05*tr*math.sin(s*9),-yw-.16*ss(td+1,td+7,s)])-e)*min(1,DT*8)
    P[k]=p;E_[k]=e
if parou is None:parou=TF
def IX(s):return int(np.clip(round((s-TI)/DT),0,NT-1))
def lin(A,s):x=np.clip((s-TI)/DT,0,NT-1.001);i=int(x);return A[i]*(1-(x-i))+A[i+1]*(x-i)
def mfus(s):return Matrix.Translation(Vector(lin(P,s)))@Euler(lin(E_,s),'XYZ').to_matrix().to_4x4()
def solta(t0,c,dv,om,r,at):
    M=mfus(t0);pp=np.array(M@c);k0=IX(t0);vv=(P[k0]-P[k0-1])/DT*np.array([1,.86,1])+np.array(dv);q=M.to_quaternion();om=np.array(om,float);o=[];qs=[]
    for k in range(k0,NT):
        vv=vv+np.array([0,0,-G*1.25])*DT;vv*=1-.10*DT;pp=pp+vv*DT;g=T1(pp[0],pp[1])
        if pp[2]<g+r:
            pp[2]=g+r
            if vv[2]<0:vv[2]=-.30*vv[2] if vv[2]<-2.5 else 0
            f=1-at*DT;vv[0]*=f;vv[1]*=f;om=om*(1-2.6*DT)
        a=np.linalg.norm(om)
        if a>1e-4:
            from mathutils import Quaternion
            q=Quaternion(Vector(om/a),a*DT)@q
        o.append(pp.copy());qs.append(q.copy())
    return k0,np.array(o),qs
SOL={'D':solta(0.,CD,[5,-17,6.5],[1.2,2.8,-3.4],.55,1.5),'C':solta(T_CAU,CC,[-1.5,-17,4.0],[-2.6,.9,1.3],.75,1.7),'E':solta(T_ESQ,CE,[-5,-15,6.0],[1.6,-3.2,2.6],.55,1.5)}
def mpeca(n,s,c):
    k0,o,q=SOL[n];t0=TI+k0*DT
    if s<=t0:return mfus(s)@Matrix.Translation(c)
    x=min((s-t0)/DT,len(o)-1.001);i=int(x);return Matrix.Translation(Vector(o[i]*(1-(x-i))+o[i+1]*(x-i)))@q[i].slerp(q[i+1],x-i).to_matrix().to_4x4()
# particulas com solucao fechada (arrasto k, gravidade g)
PT={'grao':[],'pedra':[],'metal':[],'po':[]}
def jato(tipo,N,t0,pos,esp,vel,dis,tam,vida,ts=0):
    PT[tipo].append(np.concatenate([(t0+rng.uniform(0,1,N)*ts)[:,None],np.array(pos)+rng.normal(size=(N,3))*esp,np.array(vel)+rng.normal(size=(N,3))*dis,(tam*np.exp(rng.normal(size=N)*.42))[:,None],(vida*rng.uniform(.6,1.3,N))[:,None],rng.uniform(size=(N,1))],1))
def golpe(t0,pos,f,vel):
    jato('grao',int(5200*f),t0,pos,(.7,.7,.5),vel,(6.5,9,4.6),.028,3.2,.10);jato('po',int(60*f),t0,pos,(.8,.9,.5),np.array(vel)*.75,(3.8,5.5,2.6),1.25,4.4,.14)
    jato('pedra',int(260*f),t0,pos,(.6,.5,.5),vel,(6,8,4.6),.075,9,.05);jato('metal',int(190*f),t0,pos,(.6,.7,.4),np.array(vel)*1.25,(6,8,4),.10,9,.08)
golpe(0,(5.3,.4,T0C+2.9),1.0,(1.5,17,5.5));golpe(T_CAU,(0,.6,T0C+.75),1.25,(0,16,6.0));k=IX(T_ESQ);golpe(T_ESQ,(-5.0,P[k][1]+.6,P[k][2]+1.0),1.0,(-2,14,5))
k=IX(td);jato('grao',9000,td,P[k]+np.array([0,2.5,-.6]),(1.1,2.2,.2),(0,24,6.5),(6.5,8,3.4),.030,3.0,.22);jato('po',90,td,P[k]+np.array([0,1.5,-.4]),(1.2,2.2,.3),(0,15,3.6),(4.6,5,1.8),1.5,5.5,.30)
for s in np.arange(td,min(parou,TF),1/50):
    k=IX(s);vv=np.linalg.norm(P[k]-P[k-1])/DT;c=E_[k];d=np.array([-math.sin(c[2]),math.cos(c[2]),0]);la=np.array([d[1],-d[0],0]);f=min(1,vv/26)
    if f<.04:continue
    for l in(-1,1):
        jato('grao',int(95*f)+2,s,P[k]+d*4.2+la*l*.75-np.array([0,0,.55]),(.25,.5,.12),d*vv*.62+la*l*6.0*f+np.array([0,0,4.6*f]),(1.8,2.6,1.6),.027,1.9,.02);jato('po',int(rng.random()<.62),s,P[k]+d*rng.uniform(-2,3)+la*l*1.0-np.array([0,0,.4]),(.3,.8,.12),d*vv*.40+la*l*3.0*f+np.array([0,0,2.2*f]),(1.1,1.6,.7),1.05*f+.25,4.6,.02)
for n,o in SOL.items(): # onde as pecas tocam a neve
    k0,ps,_=o;gz=T(ps[:,0],ps[:,1])
    for j in np.where(ps[:,2]<gz+.80)[0][::14][:60]:
        vv=np.linalg.norm(ps[min(j+1,len(ps)-1)]-ps[j])/DT
        if vv>3:jato('grao',90,TI+(k0+j)*DT,ps[j]-[0,0,.4],.4,(ps[min(j+1,len(ps)-1)]-ps[j])/DT*.5+[0,0,3.2],(2.4,2.8,1.4),.027,2,.03);jato('po',1,TI+(k0+j)*DT,ps[j]-[0,0,.2],.4,(ps[min(j+1,len(ps)-1)]-ps[j])/DT*.35+[0,0,1.4],1.2,.9,3.5,.02)
PT={k:np.concatenate(v) for k,v in PT.items()};AR={'grao':(1.05,G*1.3),'pedra':(.12,G*1.3),'metal':(.45,G*1.15),'po':(1.45,.55)}
def vivos(tipo,s):
    A=PT[tipo];d=s-A[:,0];A=A[(d>0)&(d<A[:,8])];d=(s-A[:,0])[:,None];k,g=AR[tipo];vt=np.array([0,0,g/k]);ex=np.exp(-k*d);p=A[:,1:4]+(A[:,4:7]+vt)*(1-ex)/k-vt*d;v=(A[:,4:7]+vt)*ex-vt
    if tipo=='po':p=p+np.array([1.6,.5,0])*np.maximum(0,d-.4)*.5 # vento
    gz=T(p[:,0],p[:,1]);b=p[:,2]<gz+.02;p[b,2]=gz[b]+.02;v[b]=0;return A,d[:,0],p,v,b
OCT=np.array([[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]],float);OF=np.array([[0,2,4],[2,1,4],[1,3,4],[3,0,4],[2,0,5],[1,2,5],[3,1,5],[0,3,5]])
def nuvem_malha(nome,mat,p,tam,cor,v,ca,vel_esc=1):
    n=len(p);r,u=np.array(ca.col[0][:3]),np.array(ca.col[1][:3]);q=np.array([[-1,-1],[1,-1],[1,1],[-1,1]]);co=(p[:,None]+(q[None,:,0:1]*r+q[None,:,1:2]*u)*tam[:,None,None]).reshape(-1,3);o=obj(nome,co,np.arange(4*n).reshape(-1,4),mat)
    l=o.data.uv_layers.new(name='uv');l.data.foreach_set('uv',np.tile(((q+1)/2),(n,1)).ravel().astype('float32'));a=o.data.attributes.new('par','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.repeat(cor,4,0).ravel().astype('float32'));o.visible_shadow=False;o.visible_diffuse=False;o.visible_glossy=False;return o
# nuvens fixas no caminho
CL=[]
for _ in range(46):CL.append((rng.normal()*17,rng.uniform(-205,-34),rng.normal()*7+7,rng.uniform(7,17),rng.uniform(.35,.85),rng.random()))
for _ in range(34):CL.append((rng.uniform(-120,120),rng.uniform(-110,-45),rng.uniform(-26,-5),rng.uniform(18,34),rng.uniform(.4,.8),rng.random()))
for _ in range(26):CL.append((rng.choice([-1,1])*rng.uniform(55,120),rng.uniform(60,330),rng.uniform(-22,16),rng.uniform(16,34),rng.uniform(.25,.55),rng.random()))
CL=np.array(CL)
# ================= luz e ceu
bpy.ops.object.light_add(type='SUN',rotation=(math.radians(58),0,math.radians(62)));sol=bpy.context.object;sol.data.energy=4.0;sol.data.angle=.035;sol.data.color=(1,.90,.78)
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;t=w.node_tree;bg=t.nodes['Background'];bg.inputs[1].default_value=.80;N=t.nodes.new;L=t.links.new;tc=N('ShaderNodeTexCoord');sp=N('ShaderNodeSeparateXYZ');mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1.3,1.3,5);ns=N('ShaderNodeTexNoise');ns.inputs['Scale'].default_value=2.6;ns.inputs['Detail'].default_value=8;ad=N('ShaderNodeMath');ad.operation='MULTIPLY_ADD';ad.inputs[1].default_value=.62;rp=N('ShaderNodeValToRGB')
L(tc.outputs['Generated'],sp.inputs[0]);L(tc.outputs['Generated'],mp.inputs[0]);L(mp.outputs[0],ns.inputs['Vector']);L(ns.outputs[0],ad.inputs[0]);L(sp.outputs[2],ad.inputs[2]);L(ad.outputs[0],rp.inputs[0]);L(rp.outputs[0],bg.inputs[0]);R=rp.color_ramp;R.elements[0].position=.22;R.elements[0].color=(.56,.60,.67,1);R.elements[1].position=.95;R.elements[1].color=(.10,.15,.24,1);e=R.elements.new(.46);e.color=(.40,.46,.55,1);e=R.elements.new(.62);e.color=(.22,.28,.38,1)
cam=bpy.data.cameras.new('c');CO=bpy.data.objects.new('c',cam);S.collection.objects.link(CO);S.camera=CO;CO.rotation_mode='QUATERNION';cam.sensor_fit='VERTICAL';cam.sensor_height=36;cam.clip_end=1200
def olhar(pos,alvo,rol=0):
    pos=Vector(pos);return Matrix.Translation(pos)@(Vector(alvo)-pos).to_track_quat('-Z','Y').to_matrix().to_4x4()@Matrix.Rotation(rol,4,'Z')
# ================= planos: (inicio, tau0, velocidade, lente)
PL=[(0.,-3.55,1.,30,'voo'),(2.6,-2.05,1.,19,'dentro'),(4.6,-.42,.36,25,'batida'),(8.1,.02,.55,19,'rasgo'),(9.9,td-.22,1.,26,'desliza'),(13.7,parou+.8,1.,27,'fim')];FIM=17.0
def plano(f):
    t=f/FPS;i=max(j for j in range(len(PL)) if t>=PL[j][0]-1e-6);return i
def tremor(t,a,b=1):return Vector((math.sin(t*31*b)+.6*math.sin(t*53*b+1),0,math.sin(t*37*b+2)+.6*math.sin(t*61*b)))*a
def camera(i,t,s):
    u=t-PL[i][0];f=Vector(lin(P,s));nm=PL[i][4]
    if nm=='dentro':
        a=.004+.012*float(ss(.7,2,u));return mfus(s)@olhar(Vector((-.10,-2.0,.60))+tremor(t,a),(.36,1.2,-.14+.02*math.sin(t*3)),.05*math.sin(t*2.1)*float(ss(0,2,u)))
    if nm=='rasgo':
        a=.006+.030*math.exp(-abs(s-T_CAU)*3.2);return mfus(s)@olhar(Vector((.05,1.5,.62))+tremor(t,a),(-.05,-2.6,.06),-.10*float(ss(.1,.8,s)))
    if nm=='voo':
        g=float(ss(0,2.9,u));c=f+Vector((-9.5+4.5*g,-15.5-3.0*g,4.6-.6*g));return olhar(c+tremor(t,.018),f+Vector((.4,3.5+5*g,.4)),.04*math.sin(t*1.3))
    if nm=='batida':
        c=Vector((-10.5,16.5,0));c.z=T1(c.x,c.y)+3.4;k=float(ss(-.30,.36,s));a0=Vector((1.9,-1.0,T0C+2.2));a=a0.lerp(f+Vector((0,-1.0,.6)),k);sh=.075*math.exp(-max(0,s)*2.2)*(s>0);return olhar(c+tremor(t,.010+sh),a,.03)
    if nm=='desliza':
        g=float(ss(0,4,u));c=f+Vector((10.5-1.5*g,14.5-7.0*g,3.6+1.7*g));c.z=max(c.z,T1(c.x,c.y)+1.7);vv=np.linalg.norm(lin(P,s+.01)-lin(P,s-.01))/.02;return olhar(c+tremor(t,.0012*vv),f+Vector((0,-.6+.4*g,.55)),-.03)
    g=float(ss(-.4,4.4,u));c=f+Vector((9-3*g,20-2*g,9+15*g));return olhar(c+tremor(t,.006,.3),f+Vector((-.5,-9-9*g,1+1.5*g)),.02)
def poe(i,f):
    t=f/FPS;s=PL[i][1]+(t-PL[i][0])*PL[i][2]
    for o,M in((FUS,mfus(s)),(CAU,mpeca('C',s,CC)),(ASD,mpeca('D',s,CD)),(ASE,mpeca('E',s,CE)),(CO,camera(i,t,s))):
        o.location=M.to_translation();q=M.to_quaternion()
        if o.name in ANT and ANT[o.name].dot(q)<0:q.negate()
        ANT[o.name]=q.copy();o.rotation_quaternion=q;o.keyframe_insert('location',frame=f);o.keyframe_insert('rotation_quaternion',frame=f)
    if PL[i][4] in('dentro','rasgo'):
        br=PL[i][4]=='rasgo';imp=math.exp(-max(0,s-.02)*2.)*(s>.0)
        for e,fa,am,x in GENTE:
            a=.020+.05*float(ss(-1.2,0,s));e.rotation_euler=((-1.02+.05*math.sin(t*13+fa)) if br else -.03-.16*float(ss(-.9,0,s))*am+a*math.sin(t*9.5+fa),a*1.5*math.sin(t*7.3+fa*2)*am,.0);e.keyframe_insert('rotation_euler',frame=f)
        for o,x,y,z,v_,w_ in SOLTO:
            d=max(0,s-T_CAU);k=max(0,s+.55) if not br else 0;o.location=(x+.12*math.sin(d*9+y),min(y,.35)-v_*d*(1+2.2*d),z+.10*math.sin(d*11+x*5)) if br else ((1 if x>0 else -1)*(.69-.42*min(1,k*2.2)),y,max(-.5,.71-2.2*k*k));o.rotation_euler=[q_*(d*2+k) for q_ in w_];o.keyframe_insert('location',frame=f);o.keyframe_insert('rotation_euler',frame=f)
    for h,t0 in zip(hel,(0.,T_ESQ)):
        a=62*min(s,t0)+ (0 if s<t0 else 62/2.5*(1-math.exp(-2.5*(s-t0))));h.rotation_euler=(0,a,0);h.keyframe_insert('rotation_euler',frame=f)
    return s
ANT={}
def sulco(s):
    if s<td+.05:return None
    ks=np.arange(IX(td),IX(s),4);q=P[ks];pl=[];n=9
    yaw=E_[ks][:,2];pr=np.linspace(-1.35,1.35,n);al=np.array([.0,.24,.10,-.02,-.05,-.02,.10,.24,.0])
    q=q[(q[:,1]<P[IX(s)][1]-.5)];
    if len(q)<4:return None
    d=np.gradient(q[:,:2],axis=0);d/=np.linalg.norm(d,axis=1)[:,None]+1e-6;la=np.stack([d[:,1],-d[:,0]],1);w=1+.12*ru(q[:,1]*.7,q[:,1]*0,90);xy=q[:,None,:2]+la[:,None]*(pr[None,:,None]*w[:,None,None]);z=T(xy[...,0],xy[...,1])+.045+al*(1+.7*ru(xy[...,0]*2.1,xy[...,1]*1.3,91));z[:,[0,-1]]-=.07
    v=np.concatenate([xy,z[...,None]],-1);m=len(v);i=(np.arange(m-1)[:,None]*n+np.arange(n-1)[None]).ravel();return obj('sulco',v,np.stack([i,i+1,i+n+1,i+n],-1),SUL)
r=S.render;r.engine='CYCLES';c=S.cycles;c.device='CPU';c.samples=SPP;c.use_denoising=True;c.max_bounces=4;c.diffuse_bounces=2;c.glossy_bounces=2;c.transparent_max_bounces=160;c.use_adaptive_sampling=True;c.adaptive_threshold=.03;r.resolution_x=W;r.resolution_y=H;r.image_settings.file_format='PNG';r.use_motion_blur=True;r.motion_blur_shutter=.45;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast'
for m_ in bpy.data.materials:m_.cycles.emission_sampling='NONE'
print('td',round(td,2),'parou',round(parou,2),'y0',round(P[IX(td)][1],1),'yf',round(P[-1][1],1),flush=True)
S.view_settings.exposure=0
for q in QS:
    t0=time.time();i=plano(q);ANT.clear();poe(i,q-1);s=poe(i,q);poe(i,q+1);S.frame_set(q);cam.lens=PL[i][3];inte=PL[i][4] in('dentro','rasgo');cam.clip_start=.02 if inte else .1;S.view_settings.exposure=(1.55 if PL[i][4]=='dentro' else 1.75) if inte else .12
    for o in DENTRO:o.hide_render=not inte
    for o in FORA:o.hide_render=inte
    for l_ in LUZ:l_.energy=3.2*((1 if math.sin(q*1.9)>-.75 or s<-1.1 else .35) if s<0 else (.25+.75*(math.sin(q*2.7)>.2)) if s<.5 else .45)
    tmp=[];ca=CO.matrix_world.copy();cp=np.array(ca.translation);esc=PL[i][2]
    for tp,mt in(('grao',GR),('pedra',RO),('metal',BR)):
        A,d,p,v,b=vivos(tp,s)
        if len(p)==0:continue
        sz=A[:,7]*(1 if tp!='grao' else np.clip((A[:,8]-d)/.8,0,1));fo=np.stack([np.ones(len(p)),.7+.5*A[:,9],.5+.4*A[:,9] if tp!='metal' else np.full(len(p),.10)],1);an=A[:,9]*50+d*(9*(1-b))*(tp!='grao');cs,sn=np.cos(an),np.sin(an);O=OCT[None]*fo[:,None]*sz[:,None,None];O=np.stack([O[...,0]*cs[:,None]-O[...,2]*sn[:,None],O[...,1],O[...,0]*sn[:,None]+O[...,2]*cs[:,None]],-1);co=(p[:,None]+O).reshape(-1,3)
        o=obj(tp,co,(OF[None]+np.arange(len(p))[:,None,None]*6).reshape(-1,3),mt,False);a=o.data.attributes.new('velocity','FLOAT_VECTOR','POINT');a.data.foreach_set('vector',np.repeat(v*esc,6,0).ravel().astype('float32'));tmp.append(o)
    A,d,p,v,b=vivos('po',s)
    if len(p):
        u=d/A[:,8];tm=A[:,7]*(1+2.5*(1-np.exp(-d*1.1))+.25*d);al=np.clip(d/.07,0,1)*(1-u)**1.4*(.62 if PL[i][4]=='desliza' else .72);dc=np.linalg.norm(p-cp,axis=1);al*=ss(1.2,5,dc);p[:,2]+=tm*.30;tmp.append(nuvem_malha('po',PO,p,tm,np.stack([A[:,9],al,al*0,al*0+1],1),v,ca))
    p=CL[:,:3].copy();dc=np.linalg.norm(p-cp,axis=1);al=CL[:,4]*ss(2,16,dc);
    nm=PL[i][4]
    if nm=='batida':al=al*(.55*(p[:,1]<-40))
    if nm in('desliza','fim'):al=al*(p[:,1]>0)
    if nm in('dentro','rasgo'):al=al*ss(26,48,dc)
    k=al>.01;p=p+np.array([1.2,0,0])*s
    if k.any():tmp.append(nuvem_malha('nu',NU,p[k],CL[k,3],np.stack([CL[k,5],al[k],al[k]*0,al[k]*0+1],1),None,ca))
    if PL[i][4]=='rasgo' and s>T_CAU:
        g_=np.random.default_rng(3);n_=1500;d=s-T_CAU;p0=np.stack([g_.uniform(-.75,.75,n_),g_.uniform(-6.5,-2.4,n_),g_.uniform(-.4,.8,n_)],1);v_=np.stack([g_.normal(0,.5,n_),g_.uniform(2.5,7,n_),g_.normal(0,.45,n_)],1);pl_=p0+v_*d;k_=pl_[:,1]>-2.4;pl_=pl_[k_];v_=v_[k_]
        if len(pl_):
            M=mfus(s);mr=np.array(M.to_3x3());pw=pl_@mr.T+np.array(M.translation);vw=v_@mr.T+(lin(P,s+.01)-lin(P,s-.01))/.02;sz=g_.uniform(.004,.013,len(pl_));o=obj('gr',(pw[:,None]+OCT[None]*sz[:,None,None]).reshape(-1,3),(OF[None]+np.arange(len(pw))[:,None,None]*6).reshape(-1,3),GR,False);a=o.data.attributes.new('velocity','FLOAT_VECTOR','POINT');a.data.foreach_set('vector',np.repeat(vw*esc,6,0).ravel().astype('float32'));tmp.append(o)
    o=sulco(s)
    if o:tmp.append(o)
    r.filepath=f'{SAIDA}/{q:04d}.png';bpy.ops.render.render(write_still=True);print('Q',q,round(time.time()-t0,1),flush=True)
    for o in tmp:me=o.data;bpy.data.objects.remove(o);bpy.data.meshes.remove(me)

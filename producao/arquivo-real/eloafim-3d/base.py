# base comum das cenas 3D do Arquivo Real (Blender por codigo)
import bpy,math,json,os,sys,time,random
from mathutils import Vector
W,H,SPP=map(int,sys.argv[1:4]);ARG=sys.argv[4];OUT=os.path.abspath(sys.argv[5]);A=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,A);T=json.load(open(A+'/tempos.json'));os.makedirs(OUT,exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;C=S.cycles;COL=S.collection;GR={};G=['x'];random.seed(4)
ss=lambda a,b,x:(lambda q:q*q*(3-2*q))(min(1,max(0,(x-a)/(b-a))));lp=lambda a,b,q:a+(b-a)*q
def add(o):COL.objects.link(o);GR.setdefault(G[0],[]).append(o);return o
# ------------------------------------------------ materiais
MT={}
def mat(n,c,r=.6,var=.35,esc=3.,bump=0.,met=0,coat=0,sub=0,st=None,poca=False):
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;N=t.nodes.new;L=t.links.new;b=t.nodes['Principled BSDF'];b.inputs['Metallic'].default_value=met;b.inputs['Coat Weight'].default_value=coat;b.inputs['Subsurface Weight'].default_value=sub;b.inputs['Subsurface Radius'].default_value=(.03,.02,.01)
    tc=N('ShaderNodeTexCoord');mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=st or (1,1,1);L(tc.outputs['Object'],mp.inputs[0]);x=N('ShaderNodeTexNoise');x.inputs['Scale'].default_value=esc;x.inputs['Detail'].default_value=9;x.inputs['Roughness'].default_value=.62;L(mp.outputs[0],x.inputs['Vector'])
    k=N('ShaderNodeMapRange');k.inputs[1].default_value=.32;k.inputs[2].default_value=.68;L(x.outputs[0],k.inputs[0]);q=N('ShaderNodeMix');q.data_type='RGBA';L(k.outputs[0],q.inputs[0]);q.inputs[6].default_value=(*[v*(1-var) for v in c],1);q.inputs[7].default_value=(*[min(1,v*(1+var*.5)) for v in c],1);L(q.outputs[2],b.inputs['Base Color'])
    if poca:
        y=N('ShaderNodeTexNoise');y.inputs['Scale'].default_value=.35;y.inputs['Detail'].default_value=5;L(tc.outputs['Object'],y.inputs['Vector']);z=N('ShaderNodeMapRange');z.inputs[1].default_value=.46;z.inputs[2].default_value=.56;z.inputs[3].default_value=.62;z.inputs[4].default_value=.06;L(y.outputs[0],z.inputs[0]);L(z.outputs[0],b.inputs['Roughness'])
    else:
        z=N('ShaderNodeMapRange');z.inputs[3].default_value=max(.02,r-.12);z.inputs[4].default_value=min(1,r+.12);L(x.outputs[0],z.inputs[0]);L(z.outputs[0],b.inputs['Roughness'])
    if bump:
        y=N('ShaderNodeTexNoise');y.inputs['Scale'].default_value=esc*9;y.inputs['Detail'].default_value=6;L(mp.outputs[0],y.inputs['Vector']);u=N('ShaderNodeBump');u.inputs['Distance'].default_value=bump;L(y.outputs[0],u.inputs['Height']);L(u.outputs[0],b.inputs['Normal'])
    MT[n]=m;return m
def emi(n,c,e,img=None):
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;t.nodes.clear();o=t.nodes.new('ShaderNodeOutputMaterial');q=t.nodes.new('ShaderNodeEmission');q.inputs[0].default_value=(*c,1);q.inputs[1].default_value=e;t.links.new(q.outputs[0],o.inputs[0])
    if img:i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(A+'/'+img);t.links.new(i.outputs[0],q.inputs[0])
    MT[n]=m;return m
def E(n,v,c=None):
    q=next(x for x in MT[n].node_tree.nodes if x.type=='EMISSION');q.inputs[1].default_value=v
    if c:q.inputs[0].default_value=(*c,1)
def malha(n,v,f,m,liso=False):
    me=bpy.data.meshes.new(n);me.from_pydata(v,[],f);o=add(bpy.data.objects.new(n,me));me.materials.append(MT[m])
    if liso:
        for q in me.polygons:q.use_smooth=True
    return o
def cx(s,p,m,b=0,rot=(0,0,0),pai=None,seg=3):
    x,y,z=(q/2 for q in s);o=malha('cx',[(i*x,j*y,k*z) for k in(-1,1) for j in(-1,1) for i in(-1,1)],[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)],m,b>0);o.location=p;o.rotation_euler=rot;o.parent=pai
    if b:q=o.modifiers.new('b','BEVEL');q.width=b;q.segments=seg;q.limit_method='NONE';o.modifiers.new('w','WEIGHTED_NORMAL')
    return o
def rev(perf,p,m,rot=(0,0,0),pai=None,n=40):
    v=[];f=[]
    for r,z in perf:
        for j in range(n):a=j*math.tau/n;v.append((r*math.cos(a),r*math.sin(a),z))
    for i in range(len(perf)-1):
        for j in range(n):f.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
    f.append(tuple(range(n))[::-1]);f.append(tuple(range((len(perf)-1)*n,len(perf)*n)));o=malha('rev',v,f,m,True);o.location=p;o.rotation_euler=rot;o.parent=pai;q=o.modifiers.new('e','EDGE_SPLIT');q.split_angle=.7;return o
cil=lambda r,h,p,m,rot=(0,0,0),pai=None,n=24:rev([(r,-h/2),(r,h/2)],p,m,rot,pai,n)
def barra(a,b,r,m,pai=None):a=Vector(a);b=Vector(b);d=b-a;return cil(r,d.length,(a+b)/2,m,d.to_track_quat('Z','Y').to_euler(),pai,12)
def no(p=(0,0,0),rot=(0,0,0),pai=None,n='no'):o=add(bpy.data.objects.new(n,None));o.location=p;o.rotation_euler=rot;o.parent=pai;return o
def txt(t,p,tam,m,rot=(0,0,0),pai=None,al='CENTER'):
    c=bpy.data.curves.new('t','FONT');c.body=t;c.size=tam;c.align_x=al;c.font=FT;c.extrude=.0002;o=add(bpy.data.objects.new('t',c));c.materials.append(MT[m]);o.location=p;o.rotation_euler=rot;o.parent=pai;return o
FT=bpy.data.fonts.load(A+'/fonte.ttf')
def luz(n,tipo,e,c,p,al=None,**k):
    d=bpy.data.lights.new(n,tipo);d.energy=e;d.color=c;o=add(bpy.data.objects.new(n,d));o.location=p;o['e']=e
    for a,b in k.items():setattr(d,a,b)
    if al is not None:o.rotation_euler=(Vector(p)-Vector(al)).to_track_quat('Z','Y').to_euler()
    if tipo=='AREA':o.visible_camera=False
    return o
mat('preto',(.012,.012,.014),.38,.2);mat('borracha',(.015,.015,.016),.8,.2);mat('lata',(.5,.5,.5),.25,.2,met=1);mat('ferro',(.05,.05,.055),.4,.3,met=.7);mat('vidro',(.012,.016,.022),.07,.2);mat('papel',(.80,.78,.72),.85,.05,4)
mat('asfalto',(.045,.046,.05),.6,.4,1.5,.006,poca=True);mat('concreto',(.25,.25,.25),.8,.4,2,.01);mat('mesa',(.30,.15,.065),.32,.45,2.2,.0015,coat=.3,st=(.6,7,7));mat('caixilho',(.50,.50,.48),.45,.2,met=.6);mat('reboco',(.46,.41,.34),.85,.45,.9,.01,st=(1,1,.35));mat('cortina',(.60,.50,.36),.95,.12,3);mat('vermelho',(.60,.02,.02),.6,0);mat('carro',(.55,.56,.58),.22,.08,coat=1);mat('carro2',(.05,.055,.065),.2,.1,coat=1);mat('amarelo',(.75,.42,.03),.4,.1,coat=.4);mat('cera',(.85,.80,.70),.45,.05,sub=.8);mat('petala',(.85,.84,.80),.55,.05,sub=.4);mat('folha',(.04,.12,.03),.5,.4)
emi('gv',(1,.02,.02),0);emi('ga',(.05,.15,1),0);emi('farolc',(1,.9,.75),12);emi('led',(1,.02,.01),30);emi('painel',(.9,.95,1),0);emi('visor',(.45,.75,1),3)
def carro(p,rz,m,pol=True):
    R=no(p,(0,0,rz));pf=[(-2.15,.35),(-2.2,.75),(-2.05,.95),(-1.45,1.0),(-.85,1.46),(.55,1.48),(1.25,1.0),(2.0,.90),(2.2,.68),(2.18,.35)];v=[];f=[]
    for s in(-1,1):
        for x,z in pf:v.append((x,s*(.86 if z<1.02 else .70),z))
    n=len(pf);f=[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)];f=[q[::-1] for q in f];o=malha('car',v,f,m,True);o.parent=R;q=o.modifiers.new('b','BEVEL');q.width=.06;q.segments=3;q.angle_limit=.3
    for s in(-1,1):
        cx((.85,.02,.34),(-.35,s*.80,1.20),'vidro',0,(s*-.34,0,0),R);cx((.70,.02,.32),(.48,s*.80,1.19),'vidro',0,(s*-.34,0,0),R)
        for x in(-1.35,1.35):cil(.33,.22,(x,s*.80,.33),'borracha',(1.5708,0,0),R);cil(.19,.235,(x,s*.80,.33),'lata',(1.5708,0,0),R)
        cx((.04,.34,.14),(2.19,s*.60,.70),'farolc',.01,pai=R);cx((.04,.30,.12),(-2.20,s*.62,.80),'gv',.01,pai=R)
    cx((.02,1.25,.50),(.95,0,1.23),'vidro',0,(0,-.96,0),R);cx((.02,1.25,.45),(-1.18,0,1.24),'vidro',0,(0,.92,0),R)
    if pol:cx((.28,1.10,.05),(-.15,0,1.52),'preto',.01,pai=R);cx((.24,.48,.11),(-.15,-.28,1.59),'gv',.03,pai=R);cx((.24,.48,.11),(-.15,.28,1.59),'ga',.03,pai=R)
    return R
def filmadora(p,al,h=1.55,led=True):
    d=Vector(al)-Vector(p);rz=math.atan2(d.y,d.x);R=no((p[0],p[1],0),(0,0,rz))
    for i in range(3):a=i*2.094+.5;barra((0,0,h-.15),(.48*math.cos(a),.48*math.sin(a),.02),.018,'ferro',R);barra((.24*math.cos(a),.24*math.sin(a),h*.47),(0,0,h*.42),.010,'ferro',R)
    cil(.05,.16,(0,0,h-.10),'preto',pai=R);K=no((0,0,h+.14),(0,-math.atan2(al[2]-h,math.hypot(d.x,d.y)),0),R);cx((.46,.15,.20),(-.05,0,0),'preto',.02,pai=K);cil(.060,.20,(.27,0,.01),'preto',(0,1.5708,0),K);cil(.082,.10,(.40,0,.01),'preto',(0,1.5708,0),K);cil(.066,.01,(.452,0,.01),'vidro',(0,1.5708,0),K);cx((.24,.03,.03),(-.02,0,.17),'preto',.01,pai=K);cx((.03,.03,.07),(.08,0,.13),'preto',pai=K);cx((.03,.03,.07),(-.12,0,.13),'preto',pai=K);cx((.16,.07,.07),(.05,.12,.06),'preto',.01,pai=K);barra((-.1,-.05,-.12),(-.55,-.10,-.30),.011,'preto',K)
    cx((.05,.17,.11),(.10,0,.24),'preto',.008,pai=K);cx((.008,.15,.09),(.128,0,.24),'painel',pai=K)
    if led:cx((.02,.03,.02),(-.285,.03,.06),'led',pai=K);cx((.012,.10,.075),(-.285,-.02,-.01),'visor',pai=K)
    return K
CD=bpy.data.cameras.new('c');CAM=bpy.data.objects.new('c',CD);COL.objects.link(CAM);S.camera=CAM;CD.dof.use_dof=True;CD.clip_start=.01;CD.dof.aperture_blades=7
WD=bpy.data.worlds.new('w');S.world=WD;WD.use_nodes=True;wt=WD.node_tree;BG=next(q for q in wt.nodes if q.type=='BACKGROUND');SK=wt.nodes.new('ShaderNodeTexSky')
for q in('MULTIPLE_SCATTERING','NISHITA'):
    try:SK.sky_type=q;break
    except Exception:pass
SOL=bpy.data.objects.new('sol',bpy.data.lights.new('sol','SUN'));COL.objects.link(SOL);SOL.data.angle=.02
def ceu(cor=None,f=1,el=None,rot=0):
    for l in list(wt.links):
        if l.to_node==BG and l.to_socket==BG.inputs[0]:wt.links.remove(l)
    BG.inputs[1].default_value=f
    if cor:BG.inputs[0].default_value=(*cor,1)
    else:SK.sun_elevation=math.radians(el);SK.sun_rotation=math.radians(rot);SK.sun_disc=False;wt.links.new(SK.outputs[0],BG.inputs[0])
def sol(e,c=(1,1,1),de=(0,0,1)):SOL.hide_render=e<=0;SOL.data.energy=max(e,0);SOL.data.color=c;SOL.rotation_euler=Vector(de).to_track_quat('Z','Y').to_euler()
def olha(c,al,lens=30,f=2.8,foco=None,rol=0):
    c=Vector(c);al=Vector(al);e=(c-al).to_track_quat('Z','Y').to_euler();e.rotate_axis('Z',rol);CAM.location=c;CAM.rotation_euler=e;CD.lens=lens;CD.dof.aperture_fstop=f;CD.dof.focus_distance=(Vector(foco)-c).length if foco else (al-c).length
mao=lambda u,a=1:Vector((.5*math.sin(u*1.9)+.25*math.sin(u*4.3+1),.3*math.sin(u*1.5+2),.45*math.sin(u*2.9+.5)+.2*math.sin(u*5.7)))*a
def giro(u):
    k=(u*2.1)%1;a=1 if k<.5 else 0;p=.5+.5*math.cos(4*math.pi*k);v=max(.05,math.sin(math.pi*((k*2)%1))**1.5);return (v if a else .04),(.04 if a else v)
R=S.render;S.render.engine='CYCLES';R.resolution_x=W;R.resolution_y=H;R.image_settings.file_format='PNG';R.image_settings.color_depth='16';C.samples=SPP;C.use_adaptive_sampling=True;C.adaptive_threshold=.015;C.max_bounces=6;C.volume_bounces=0;C.use_denoising=True;C.denoiser='OPENIMAGEDENOISE';C.denoising_input_passes='RGB_ALBEDO_NORMAL';C.denoising_prefilter='ACCURATE';C.use_light_tree=True;C.sample_clamp_indirect=4;R.use_motion_blur=True;R.motion_blur_shutter=.45

def chuva(n=900,area=(16,16),alt=7,r=.0035,comp=.34,cor=(.6,.7,.85),f=.35):
    """chuva em tile: o objeto desce e recomeca; usar chove(u)"""
    if 'gota' not in MT:emi('gota',cor,f)
    g=random.Random(9);v=[];q=[]
    for i in range(n):
        x=g.uniform(-area[0]/2,area[0]/2);y=g.uniform(-area[1]/2,area[1]/2);z=g.uniform(0,alt)
        for dz in(0,alt):
            b=len(v);v+=[(x-r,y,z+dz),(x+r,y,z+dz),(x+r,y,z+dz+comp),(x-r,y,z+dz+comp),(x,y-r,z+dz),(x,y+r,z+dz),(x,y+r,z+dz+comp),(x,y-r,z+dz+comp)];q+=[(b,b+1,b+2,b+3),(b+4,b+5,b+6,b+7)]
    o=malha('chuva',v,q,'gota');o['alt']=alt;o.visible_shadow=False;return o
def chove(o,u,p=(0,0),v=8.5):o.location=(p[0],p[1],-((u*v)%o['alt']))
def nevoeiro(s,p,d=.011,an=.35):
    m=bpy.data.materials.new('nev');m.use_nodes=True;t=m.node_tree;t.nodes.clear();o=t.nodes.new('ShaderNodeOutputMaterial');v=t.nodes.new('ShaderNodeVolumeScatter');v.inputs['Density'].default_value=d;v.inputs['Anisotropy'].default_value=an;t.links.new(v.outputs[0],o.inputs['Volume']);MT['nev%d'%len(MT)]=m;k=[q for q in MT if MT[q]==m][0];cx(s,p,k);return v
def L_(n,e=None,cor=None,p=None,al=None):
    """ajusta uma luz pelo nome"""
    o=bpy.data.objects[n]
    if e is not None:o.data.energy=e
    if cor:o.data.color=cor
    if p is not None:o.location=p
    if al is not None:o.rotation_euler=(o.location-Vector(al)).to_track_quat('Z','Y').to_euler()
    return o
_ULT=[None]
def visivel(gs):
    if _ULT[0]==gs:return   # so troca quando muda de cena (caro com milhares de objetos)
    _ULT[0]=list(gs)
    for g,os_ in GR.items():
        for o in os_:
            h=g not in gs;o.hide_render=h
            if o.type!='EMPTY' and o.hide_viewport!=h:o.hide_viewport=h
def padrao(ex=0):S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=ex
def roda(cena,mov):
    """mov: objetos com borrao de movimento (alem da camera)"""
    DUR=dict((a,c-b) for a,b,c in T);mov=[CAM]+list(mov)
    def quadro(n,u,arq,f=0):
        t0=time.time();d=DUR[n];S.frame_set(0)
        for o in mov:o.animation_data_clear()
        for df in(-1,0,1):
            cena(n,max(0,u+df/24),d)
            for o in mov:
                for c in('location','rotation_euler','scale'):o.keyframe_insert(c,frame=2+df)
        S.frame_set(2);cena(n,u,d);C.seed=f;R.filepath=arq;bpy.ops.render.render(write_still=True);print('Q',n,round(u,2),f,round(time.time()-t0,1),flush=True)
    for it in ARG.split(','):
        try:
            if ':' in it:n,u=it.split(':');quadro(n,float(u),f'{OUT}/{n}_{float(u):05.2f}.png')
            else:
                q=int(it);a=f'{OUT}/{q:04d}.png';t_=q/24
                if os.path.exists(a) and os.path.getsize(a)>0:continue
                for n,x,y in T:
                    if x-1e-6<=t_<y-1e-6:quadro(n,t_-x,a,q);break
        except Exception:
            import traceback;traceback.print_exc();print('ERRO',it,flush=True)

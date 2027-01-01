# uso: rt.py blend W H SPP cena:t,cena:t|quadros saida
import bpy,sys,os,time,json,math,numpy as np
from mathutils import Vector,Euler,Matrix
B,W,H,SPP,ARG,OUT=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5],os.path.abspath(sys.argv[6]);AQ=os.path.dirname(os.path.abspath(__file__))
bpy.ops.wm.open_mainfile(filepath=os.path.abspath(B));S=bpy.context.scene;O=bpy.data.objects;M=bpy.data.materials;T=json.load(open(AQ+'/tempos.json'));os.makedirs(OUT,exist_ok=True)
CAM=O['CAM'];CD=CAM.data;C=S.cycles;GR={}
for o in O:GR.setdefault(o.get('g','-'),[]).append(o)
for o in O:
    if o.animation_data:o.animation_data_clear()
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(min(1,max(0,(x-a)/(b-a))));lp=lambda a,b,k:a+(b-a)*k
def em(n):return next(q for q in M[n].node_tree.nodes if q.type=='EMISSION').inputs[1]
AG=[q for q in M['agua'].node_tree.nodes];SC=next(q for q in AG if q.type=='VOLUME_SCATTER');AB=next(q for q in AG if q.type=='VOLUME_ABSORPTION')
def agua(sc,ab):SC.inputs['Density'].default_value=sc;AB.inputs['Density'].default_value=ab
AZ=[o for o in GR['azul'] if o.data.type=='AREA'];FA=[o for o in GR['sub'] if o.type=='LIGHT' and o.name.startswith('farol')];BX=[o for o in GR['sub'] if o.type=='LIGHT' and o.name.startswith('baixo')];CL=[o for o in GR['sub'] if o.type=='LIGHT' and o.name.startswith('cabl')]
for o in O:
    if o.type=='LIGHT':o['e0']=o.data.energy
# luzes soltas
def luz(n,tipo,**k):
    d=bpy.data.lights.new(n,tipo);o=O.new(n,d);S.collection.objects.link(o);o['g']='lz';o.hide_render=True
    for a,b in k.items():setattr(d,a,b)
    GR.setdefault('lz',[]).append(o);return o
LZ={n:luz(n,'AREA',size=s) for n,s in(('k1',2),('k2',2),('k3',2),('sup',60))};SP=[luz('sp%d'%i,'SPOT',spot_size=.16,spot_blend=.9,shadow_soft_size=.5) for i in range(7)];SOL=luz('sol','SUN',angle=.012);SPT=luz('spt','SPOT',spot_size=.5,spot_blend=.6,shadow_soft_size=.12)
def por(o,p,alvo,e,cor):o.hide_render=False;o.location=p;o.rotation_euler=(Vector(p)-Vector(alvo)).to_track_quat('Z','Y').to_euler();o.data.energy=e;o.data.color=cor
def ceu(el,rot,f,cor=None):
    w=S.world;t=w.node_tree;bg=next(q for q in t.nodes if q.type=='BACKGROUND');sk=next((q for q in t.nodes if q.type=='TEX_SKY'),None)
    for l in list(t.links):
        if l.to_node==bg:t.links.remove(l)
    if cor is not None:bg.inputs[0].default_value=(*cor,1);bg.inputs[1].default_value=f;return
    if not sk:
        sk=t.nodes.new('ShaderNodeTexSky')
        for q in('MULTIPLE_SCATTERING','NISHITA'):
            try:sk.sky_type=q;break
            except Exception:pass
    sk.sun_elevation=math.radians(el);sk.sun_rotation=math.radians(rot);sk.sun_size=math.radians(1.2);sk.sun_intensity=.35;t.links.new(sk.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=f
def pontos(p,s,mat):
    p=np.asarray(p,'f4').reshape(-1,3);n=len(p);b=np.array([(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)],'f4');f=np.array([(0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5)]);v=(p[:,None]+b[None]*np.asarray(s,'f4').reshape(-1,1,1)).reshape(-1,3);f=(f[None]+np.arange(n)[:,None,None]*6).reshape(-1,3);me=bpy.data.meshes.new('pt');me.vertices.add(len(v));me.vertices.foreach_set('co',v.ravel());me.loops.add(f.size);me.loops.foreach_set('vertex_index',f.ravel());me.polygons.add(len(f));me.polygons.foreach_set('loop_start',np.arange(0,f.size,3));me.update(calc_edges=True);o=O.new('pt',me);S.collection.objects.link(o);me.materials.append(mat);return o
TMP=[]
def neve(c,u,n=5200,r=26,vel=(.05,.03,-.10),perto=1.2,sm=.014,seed=5):
    g=np.random.default_rng(seed);L_=2*r;p=(g.uniform(0,L_,(n,3))+np.array(vel)*u*1.0-np.array(c))%L_-r;d=np.linalg.norm(p,axis=1);k=(d>perto)&(d<r);TMP.append(pontos(p[k]+np.array(c),(.0022+sm*g.random(n)**3)[k]*np.clip(d[k]/6,.35,1.6),M['NEVE']))
def olha(c,al,rol=0,foco=None,f=1.4,lens=30):
    c=Vector(c);al=Vector(al);e=(c-al).to_track_quat('Z','Y').to_euler();e.rotate_axis('Z',rol);CAM.location=c;CAM.rotation_euler=e;CD.lens=lens;CD.dof.aperture_fstop=f;CD.dof.focus_distance=foco if foco else (al-c).length
mao=lambda u,a=1:Vector((.10*math.sin(u*2.1)+.05*math.sin(u*4.7+1),.05*math.sin(u*1.7+2),.09*math.sin(u*3.3+.5)+.04*math.sin(u*6.1)))*a
VIS=dict(surf=['mar','navio','sub'],desc=['agua','sub'],pov=['agua','janela'],press=['agua','sub'],expl=['explodido'],mesa1=['mesa'],lam=['lamina'],tela1=['monitor'],tela2=['monitor'],apaga=['agua','sub'],busca=['mar','navio','navio2','aviao'],robo=['agua','leito','robo','pecas'],mesa2=['mesa'],proa=['agua','leito','naufragio'],fim=['mar'])
MOV=dict(surf=['SUB'],desc=['SUB'],pov=['JAN'],press=['HEL0','HEL1'],expl=['EX_A','EX_B'],mesa1=['PP1','PP2'],mesa2=['PP3'],apaga=['SUB'],busca=['AVIAO','NAVIO','NAVIO2'],robo=['ROV'])
AGO=next(o for o in GR['agua'] if o.type=='MESH')
def farol(k,a=150000,b=26000):
    for o in FA:o.data.energy=a*k
    for o in BX:o.data.energy=b*k
    for o in CL:o.data.energy=300*k
    em('led').default_value=260*k;em('cab').default_value=3.2*k
def prep(n):
    for q in {x for l in MOV.values() for x in l}:O[q].animation_data_clear()
    AGO.location=(0,150,40) if n in('robo','proa') else (0,0,-55.3);AGO.scale=(300,300,110)
    for g,os_ in GR.items():
        for o in os_:o.hide_render=not(g in VIS[n] or g=='-')
    for o in GR['azul']:o.hide_render=True
    ceu(0,0,1,(0,0,0));S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=1.0;S.render.use_motion_blur=True
    C.samples=SPP;C.use_adaptive_sampling=True;C.adaptive_threshold=.015;C.max_bounces=5;C.volume_bounces=1;C.use_denoising=True;C.denoiser='OPENIMAGEDENOISE';C.denoising_input_passes='RGB_ALBEDO_NORMAL';C.denoising_prefilter='ACCURATE';C.use_light_tree=True;C.sample_clamp_indirect=4
def ondas(u):
    q=O['OCEANO'].modifiers['Ocean'];q.time=2+u*.9
def pose(n,u,d):
    k=min(1,max(0,u/d));e=k*k*(3-2*k)
    if n=='surf':
        b=.10*math.sin(u*1.5)+.05*math.sin(u*2.6+1);U=O['SUB'];U.location=(0,0,.15+b);U.rotation_euler=(.045*math.sin(u*1.3+.4),.05*math.sin(u*1.1),math.radians(205));O['NAVIO'].location=(-16,74,.1*math.sin(u*.8));O['NAVIO'].rotation_euler=(.006*math.sin(u*.7),.02*math.sin(u*.9),math.radians(62));olha(Vector((lp(7.6,5.6,e),lp(-11.5,-10.2,k),lp(1.55,1.9,k)+b*.5))+mao(u,.25),(-.6,2,1.9),.012*math.sin(u),foco=11,f=.9,lens=27)
    if n=='desc':
        U=O['SUB'];U.location=(lp(.4,-.2,k),0,lp(-4.5,-15.5,k**1.15));U.rotation_euler=(lp(-.10,-.24,k),.03*math.sin(u),math.radians(200)+.10*k);olha(Vector((lp(7.5,6.5,k),-15,lp(-21,-22.5,k)))+mao(u,.3),(-.3,0,lp(-9.5,-14.5,e)),.02*math.sin(u*.7),foco=(Vector(U.location)-Vector((7.5,-15,-21))).length,f=1.2,lens=25)
    if n=='pov':
        olha(Vector((0,0,-40))+mao(u,.06),(0,6,lp(-39.2,-42.5,e)),.025*math.sin(u*.8),foco=5,f=3.5,lens=25);bpy.context.view_layer.update();O['JAN'].matrix_world=CAM.matrix_world.copy()
    if n=='press':
        U=O['SUB'];U.location=(0,0,-60);U.rotation_euler=(-.16,.05,math.radians(180));a=lp(.95,.45,e);olha(Vector((6.4*math.sin(a),-6.6*math.cos(a),-60+lp(-1.3,.7,k)))+mao(u,.10),(0,-1.0,-60.05),.02*math.sin(u*.7),foco=6.0,f=1.1,lens=27)
        for i in(0,1):O['HEL%d'%i].rotation_euler=(0,u*15*(1 if i else -1),0)
    if n=='expl':
        q=ss(1.2,4.4,u);O['EX_A'].location=(0,1.25+1.05*q,0);O['EX_B'].location=(0,-1.25-1.05*q,0);a=lp(1.05,.62,e);D=lp(6.0,7.4,ss(.6,4.8,u))-.25*k;olha((D*math.sin(a+.25)*.95,D*math.cos(a+.25)*.95,lp(1.5,2.0,k)),(0,0,0),lp(.80,.95,k),foco=D*.93,f=3.2,lens=25)
    if n in('mesa1','mesa2'):
        for p in('PP1','PP2','PP3'):O[p].location=(5,5,0)
        if n=='mesa1':
            O['PP1'].location=(-.055,.045,.002);O['PP1'].rotation_euler=(0,0,.10);q=ss(3.55,4.0,u);O['PP2'].location=(lp(.45,.055,q),lp(-.55,-.045,q),.0045+.34*(1-q));O['PP2'].rotation_euler=((1-q)*.7,(1-q)*-.5,-.09+(1-q)*.8);c=Vector((lp(.10,.02,k),lp(-.62,-.50,k),lp(.66,.60,k)));olha(c,(0,lp(.06,.02,k),0),0,f=3.2,lens=30)
        else:
            O['PP3'].location=(0,0,.002);O['PP3'].rotation_euler=(0,0,.04);q=ss(4.6,7.0,u);olha(Vector((lp(-.12,.03,k),lp(-.60,-.50,k),lp(.70,.47,q))),(0,lp(.05,-.145,q),0),0,f=2.6,lens=30)
    if n=='lam':
        p=.0 if u<3.84 else math.exp(-(u-3.84)*3.2);tr=p*.02;olha(Vector((lp(1.05,.55,e),-2.55+.25*k,lp(.55,.30,k)))+Vector((math.sin(u*71),math.sin(u*83),math.sin(u*97)))*tr,(.05,-1.4,.0),.05*math.sin(u*40)*p,foco=1.35,f=1.3,lens=42)
    if n in('tela1','tela2'):olha(Vector((lp(.34,.10,e)*(1 if n=='tela1' else -1),lp(-1.75,-1.42,k),lp(.10,.03,k)))+mao(u,.02),(0,0,-.02),0,f=1.4,lens=30)
    if n=='apaga':
        U=O['SUB'];U.location=(lp(2.0,0,k),0,lp(-58.2,-61.0,k));U.rotation_euler=(-.20,.02*math.sin(u),math.radians(-72)+.08*k);olha(Vector((-4.5,-25+1.5*k,-64.5))+mao(u,.25),(3.2,0,-60.6),.012*math.sin(u),foco=26,f=1.0,lens=27)
    if n=='busca':
        O['NAVIO'].location=(-34,95+3.0*u,.1*math.sin(u*.8));O['NAVIO'].rotation_euler=(.008*math.sin(u*.7),.025*math.sin(u*.9),math.radians(-18));O['NAVIO2'].location=(52,250+2*u,0);O['NAVIO2'].rotation_euler=(0,0,math.radians(50));O['AVIAO'].location=(lp(75,-70,k),lp(20,330,k),lp(44,52,k));O['AVIAO'].rotation_euler=(.03,-.16,math.radians(24));olha(Vector((2,-10,lp(7.5,10,k)))+mao(u,.5),(lp(8,-6,e),100,lp(23,15,e)),.02*math.sin(u*.8),foco=110,f=4,lens=24)
    if n=='robo':
        zl=ZL;O['ROV'].location=(91.5+1.2*(1-e),143.8+1.8*e,zl+2.7+.10*math.sin(u*1.2)-.5*e);O['ROV'].rotation_euler=(-.10+.02*math.sin(u),.02*math.sin(u*1.3),.10*(1-e)+.05);olha(Vector((86.2-.4*k,139.6+.5*k,zl+1.1+.2*k))+mao(u,.10),(91.0,148.0,zl+1.25),.015*math.sin(u),foco=7.5,f=1.3,lens=25)
    if n=='proa':
        olha(Vector((lp(-16,-13.2,e),lp(162,157.5,k),lp(.6,2.2,k)))+mao(u,.15),(lp(-1.5,-1,k),135,lp(9.2,9.8,k)),.01*math.sin(u),foco=27,f=1.2,lens=23)
    if n=='fim':olha(Vector((0,-20+.8*u,3.2+.1*math.sin(u)))+mao(u,.2),(0,120,14),.01*math.sin(u),foco=40,f=4,lens=24)
try:ZL=min(o.location.z for o in O['PECAS'].children)+.92
except Exception:ZL=-3
CONV=[o for o in O if o.type=='LIGHT' and o.name.startswith('conv')]
def ambiente(n,u,d):
    """luzes, agua e materiais (sem borrao)"""
    k=min(1,max(0,u/d));farol(1)
    for o in CONV:o.data.energy=o['e0']*(.04 if n=='busca' else 1)
    if n=='surf':ondas(u);ceu(3.2,-52,.16);S.view_settings.exposure=.15;farol(.02);em('nluz').default_value=40;em('njan').default_value=5;SOL.hide_render=True
    if n=='desc':
        agua(.030,.030);S.view_settings.exposure=.75;farol(.16);f=lp(1,.55,k);por(LZ['sup'],(0,10,-.3),(0,10,-50),1700*f,(.30,.78,1))
        for i,s in enumerate(SP):x=-13+4.3*i;por(s,(x+.8*math.sin(u*.5+i),6+3*math.sin(i*2.1),-.5),(x*.75-2+.5*math.sin(u*.4+i*1.7),-3+2*math.sin(i*1.3),-60),2300*f*(.6+.4*math.sin(u*1.1+i*2.4)),(.45,.90,1))
        neve(CAM.location,u,vel=(.02,.02,.05),r=20)
    if n=='pov':
        f=(1-ss(.2,5.0,u))**1.6;agua(.045,.020);S.view_settings.exposure=1.0;O['JL'].data.energy=.55+.35*ss(3,6,u);por(LZ['sup'],(0,12,-16),(0,12,-60),15000*f+.1,(.18,.70,1));por(SPT,Vector(CAM.location)+Vector((.5,.9,.7)),Vector(CAM.location)+Vector((-.3,9,-1.6)),7500*ss(3.0,5.2,u)+.1,(.88,.96,1));SPT.data.spot_size=.9
        neve(CAM.location,u,n=9000,r=13,vel=(.05,0,2.1),perto=.95,sm=.020)
    if n=='press':
        agua(.030,.016);S.view_settings.exposure=.45;farol(.09);L=O['SUB'].location;por(LZ['k1'],L+Vector((5,2.5,4)),L,900,(.35,.72,1));por(LZ['k2'],L+Vector((-5,-3,1)),L,260,(.25,.60,1));por(LZ['k3'],L+Vector((3.4,-5,-2.5)),L,120,(1,.62,.30));neve(CAM.location,u,r=12,sm=.008,perto=1.6)
    if n=='expl':
        S.view_settings.exposure=-.1
        for o in GR['explodido']:
            if o.type=='MESH' and o.dimensions.x>30:o.hide_render=True
        por(LZ['k1'],(5,-1,5.5),(0,0,0),1050,(.80,.90,1));por(LZ['k2'],(-5,-3,2.0),(0,0,0),1300,(.25,.55,1));por(LZ['k3'],(3.5,6,-3),(0,1,0),420,(1,.60,.28));ceu(0,0,1,(.004,.008,.014))
    if n in('mesa1','mesa2'):S.view_settings.exposure=.10
    if n=='lam':
        S.view_settings.exposure=.75;por(LZ['k1'],(2.2,-1.2,2.0),(0,-1,0),85,(.70,.85,1));por(LZ['k2'],(-2.2,-2.8,1.0),(0,-1.4,0),60,(.25,.52,1));por(LZ['k3'],(1.4,-3.4,-.6),(0,-1.4,0),24,(1,.66,.36))
        pu=0 if u<3.84 else math.exp(-(u-3.84)*2.0);ab=ss(3.84,4.2,u)*.25+ss(5.3,9.2,u)*.75;em('FENDA').default_value=3.2*pu+.75*ab
        g=np.random.default_rng(3).random(16);z=0
        for i in range(16):
            o=O['L%02d'%i];z+=(.020*ab*(g[i]>.45)+.045*ab*(i in(5,6,11)))+.0;o.location=(0,0,z-.10*ab)
            if i<15:O['BR%02d'%i].hide_render=not(g[i]>.45 or i in(5,6,11))
    if n in('tela1','tela2'):
        S.view_settings.exposure=.35;em('tela_m').default_value=2.8;im=bpy.data.images['TELA'];im.filepath=f'{AQ}/telas/{n}_{int(u*24+.5):04d}.png';im.reload();por(LZ['k1'],(1.5,-1.2,1.6),(0,-.3,-.4),16,(.35,.55,1));por(LZ['k2'],(-1.6,-.8,.6),(0,-.3,-.5),7,(1,.55,.25))
    if n=='apaga':
        t0=3.35;f=1 if u<t0 else (.9 if int((u-t0)*17)%3==0 and u<t0+.55 else 0);agua(.016,.012);S.view_settings.exposure=1.15;farol(.20*f);L=Vector(O['SUB'].location);por(LZ['k1'],L+Vector((7,2,21)),L,5200*max(f,0)+.1,(.35,.72,1))
        for o in GR['sub']:
            if o.type=='MESH' and u>t0+.9:o.hide_render=True
        a=AZ[0];a.hide_render=False;a.location=(40,-6,-26);a.rotation_euler=(Vector((40,-6,-26))-Vector((0,0,-62))).to_track_quat('Z','Y').to_euler();a.data.energy=9500;neve(CAM.location,u,r=24,sm=.012)
    if n=='busca':ondas(u+20);ceu(14,-30,.10);S.view_settings.exposure=.25;em('nluz').default_value=.8;em('njan').default_value=.25;O['OCEANO'].modifiers['Ocean'].wave_scale=1.5
    else:O['OCEANO'].modifiers['Ocean'].wave_scale=.85
    for o in GR['robo']:
        if o.type=='LIGHT':o.data.energy=2300
    if n=='robo':
        agua(.045,.024);S.view_settings.exposure=.85;p=Vector(O['ROV'].location);por(LZ['k1'],p+Vector((3.5,-3.5,3)),p,300,(.35,.72,1));por(LZ['k2'],(100,156,ZL+25),(90,149,ZL),2600,(.18,.50,.85));neve(CAM.location,u,r=11,sm=.007,perto=1.2)
    if n=='proa':
        agua(.0095,.011);S.view_settings.exposure=1.25;AZ[0].hide_render=False;AZ[0].location=(-34,96,46);AZ[0].rotation_euler=(Vector((-34,96,46))-Vector((0,122,10))).to_track_quat('Z','Y').to_euler();AZ[0].data.energy=7200;f=1-.80*ss(4.6,6.5,u);x=lp(-7,-2.5,ss(0,6.5,u));por(SPT,(x,151,24),(lp(-1.5,2.6,k),131.5,lp(6,11,k)),170000*f,(.86,.95,1));SPT.data.spot_size=.50;p2=SP[0];por(p2,(x-2.2,150,24),(-9,140,-3),60000*f,(1,.90,.74));p2.data.spot_size=.7;neve(CAM.location,u,r=26)
    if n=='fim':ondas(u+50);ceu(-2.2,0,.9);S.view_settings.exposure=.25
if not M.get('NEVE'):print('sem neve')
def quadro(n,u,arq,f=0):
    t0=time.time();d=dict((a,c-b) for a,b,c in T)[n];prep(n);S.frame_set(0);mv=[O[q] for q in MOV.get(n,[])]+[CAM]
    for o in mv:o.animation_data_clear()
    if CD.animation_data:CD.animation_data_clear()
    for df in(-1,0,1):
        pose(n,u+df/24,d);bpy.context.view_layer.update()
        for o in mv:o.keyframe_insert('location',frame=1+df+1);o.keyframe_insert('rotation_euler',frame=1+df+1)
    S.frame_set(2);pose(n,u,d);bpy.context.view_layer.update();ambiente(n,u,d)
    for o in mv:pass
    S.render.resolution_x=W;S.render.resolution_y=H;S.render.resolution_percentage=100;S.render.motion_blur_shutter=.5;S.render.image_settings.file_format='PNG';S.render.image_settings.color_depth='16';C.seed=f;S.render.filepath=arq;bpy.ops.render.render(write_still=True)
    while TMP:o=TMP.pop();me=o.data;O.remove(o);bpy.data.meshes.remove(me)
    print('Q',n,round(u,2),f,round(time.time()-t0,1),flush=True)
if __name__=='__main__':
    for it in ARG.split(','):
        try:
            if ':' in it:n,u=it.split(':');quadro(n,float(u),f'{OUT}/{n}_{float(u):05.2f}.png')
            else:
                q=int(it);a=f'{OUT}/{q:04d}.png';t_=q/24
                if os.path.exists(a) and os.path.getsize(a)>0:continue
                for n,x,y in T:
                    if x-1e-6<=t_<y-1e-6:quadro(n,t_-x,a,q);break
        except Exception as ex:import traceback;traceback.print_exc();print('ERRO',it,ex,flush=True)

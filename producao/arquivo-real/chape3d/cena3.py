# Arquivo Real - caso 006 (Chapecoense). uso: cena3.py W H SPP cena:t,cena:t|frames saida
import sys,os,json
AQ=os.path.dirname(os.path.abspath(__file__));ARG=sys.argv[4];sys.argv[4]='0'
_s=open(AQ+'/cena2.py',encoding='utf8').read();exec(_s[:_s.index('exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),\'planos2.py')])
TEMPOS=json.load(open(AQ+'/tempos.json'))  # [[nome,ini,fim],...]
DUR={n:b-a for n,a,b in TEMPOS}
for o in list(S.collection.objects):o.hide_render=True
GR_.clear();FAZ.clear();c.max_bounces=6;c.transparent_max_bounces=24
def hz(m):
    nd=m.node_tree.nodes;e_=[q for q in nd if q.type=='EMISSION'];mr=[q for q in nd if q.type=='MAP_RANGE' and q.inputs[0].is_linked and q.inputs[0].links[0].from_node.type=='CAMERA']
    if e_ and mr:HZ.append((e_[0],mr[0]))
    return m
def mat(n,cor,rug=.5,met=0,suj=0):return hz(simples(n,cor,rug,met,suj))
def luzmat(n,cor,f):
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;t.nodes.clear();e=t.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(*cor,1);e.inputs[1].default_value=f;o=t.nodes.new('ShaderNodeOutputMaterial');t.links.new(e.outputs[0],o.inputs[0]);return m
def forca(m,f):[q for q in m.node_tree.nodes if q.type=='EMISSION'][0].inputs[1].default_value=f
def cubo(c_,t_,m_,pai=None,rot=(0,0,0),bv=0):
    o=caixa(c_,t_,m_,pai,rot,bv);DENTRO.remove(o);return o
def cilin(c_,ra,h,m_,pai=None,rot=(0,0,0),bv=0,n=40):
    bpy.ops.mesh.primitive_cylinder_add(vertices=n,radius=ra,depth=h,location=c_,rotation=rot);o=bpy.context.object;o.data.materials.append(m_);o.parent=pai
    if bv:b=o.modifiers.new('b','BEVEL');b.width=bv;b.segments=3
    bpy.ops.object.shade_smooth_by_angle();return o
def texto(t,tam,m_,pai,pos,rot,al='CENTER',ex=.002):
    q=bpy.data.curves.new('t','FONT');q.body=t;q.size=tam;q.extrude=ex;q.align_x=al;q.align_y='CENTER'
    if F:q.font=F
    o=bpy.data.objects.new('t',q);S.collection.objects.link(o);q.materials.append(m_);o.location=pos;o.rotation_euler=rot;o.parent=pai;return o
def pontos(p,tam,m_,nome='pts'):
    p=np.asarray(p,float);n=len(p);tam=np.broadcast_to(tam,(n,));return obj(nome,(p[:,None]+OCT[None]*tam[:,None,None]).reshape(-1,3),(OF[None]+np.arange(n)[:,None,None]*6).reshape(-1,3),m_,False)
NOITE=dict(sun=1.1,srot=(48,0,-40),scol=(.62,.75,1),wst=.16,haze=(.07,.11,.19),hst=.20,cols=[(.15,.21,.34),(.09,.13,.24),(.045,.07,.15),(.018,.028,.07)],expo=1.0,nuv=.16,po=.2,ini=60,fim=900,mx=.85)
CREP=dict(sun=3.4,srot=(80,0,125),scol=(1,.55,.30),wst=.62,haze=(.50,.36,.38),hst=.55,cols=[(.90,.46,.26),(.50,.32,.36),(.17,.20,.36),(.05,.08,.19)],expo=.35,nuv=.62,ini=80,fim=900,mx=.8)
AURO=dict(sun=2.2,srot=(74,0,60),scol=(1,.74,.52),wst=.75,haze=(.46,.50,.56),hst=.62,cols=[(.72,.62,.55),(.46,.50,.58),(.24,.32,.46),(.12,.18,.32)],expo=.35,nuv=.62,ini=30,fim=240,mx=.9)
# ================= aviao (4 jatos, asa alta, cauda em T), nariz +Y
JAN_=luzmat('janela',(1,.78,.48),2.4)
def jato4(raio=False):
    R0=vazio('av');R0.rotation_mode='XYZ';J={'raiz':R0,'fan':[]};mb=RX if raio else BRJ;mz=RX if raio else CZ
    sec=[(13.1,.10,.10,-.55),(12.8,.55,.52,-.48),(12.2,1.02,.98,-.34),(11.2,1.45,1.45,-.14),(9.8,1.72,1.74,0),(8,1.78,1.78,0),(-6.5,1.78,1.78,0),(-9,1.52,1.55,.20),(-11.5,1.02,1.12,.50),(-13.6,.55,.66,.78),(-14.9,.20,.28,.92)]
    por(loft(sec,mb,56),R0)
    for l in(-1,1):
        por(placa([(0,3.4,1.72),(l*4.6,2.35,1.48),(l*13.1,-.1,1.02),(l*13.25,-.5,1.01),(l*13.1,-1.75,1.02),(l*4.6,-1.55,1.48),(0,-1.75,1.72)][::l],.34,mb,'z',.45),R0)
        por(placa([(l*2,-1.6,1.58),(l*12,-1.60,1.06),(l*12,-2.05,1.02),(l*2,-2.15,1.52)][::l],.14,mz),R0)
        for x,y in((3.9,2.9),(6.9,2.15)):
            zc=1.52-.05*x-1.02;q=[(1.75,.60,.60,0),(1.70,.68,.68,0),(1.2,.74,.74,0),(-.3,.72,.72,0),(-1.5,.52,.52,0)];por(loft(q,mb,36,tampa=(0,1)),R0,(l*x,y,zc))
            if not raio:por(loft([(1.76,.60,.60,0),(1.1,.55,.55,0),(.9,.55,.55,0)],ESJ,36,tampa=(0,1)),R0,(l*x,y,zc))
            por(loft([(-1.4,.40,.40,0),(-2.5,.22,.22,0)],mz,24),R0,(l*x,y,zc));por(placa([(0,1.0,.60),(0,-1.6,.55),(0,-2.0,1.08),(0,.2,1.08)],.20,mb,'x'),R0,(l*x,y-.4,zc))
            h=no(R0,(l*x,y+1.05,zc));J['fan'].append(h)
            if not raio:
                for k in range(16):a=k*math.tau/16;o=placa([(-.05,0,.12),(.05,.05,.12),(.11,.05,.55),(-.09,-.03,.55)],.03,CZ,'z' if 0 else 'x');o.rotation_euler=(0,a,0);o.parent=h
                bpy.ops.mesh.primitive_cone_add(vertices=24,radius1=.17,radius2=.01,depth=.34,rotation=(-math.pi/2,0,0),location=(0,.12,0));o=bpy.context.object;o.data.materials.append(ESJ);o.parent=h
                o=cubo((.07,.20,.06),(.045,.02,.12),BRJ,h,(0,.6,0))
    por(placa([(0,-9.6,1.55),(0,-13.6,1.2),(0,-15.0,5.5),(0,-12.6,5.5)],.34,mb if raio else FAJ,'x'),R0)
    for l in(-1,1):por(placa([(0,-12.3,5.55),(l*5.4,-13.9,5.45),(l*5.4,-14.9,5.45),(0,-15.1,5.55)][::l],.20,mb),R0)
    if not raio:
        J['jan']=[]
        for l in(-1,1):
            for k in range(23):
                y=8.6-.70*k;a=math.asin(.42/1.78);bpy.ops.mesh.primitive_uv_sphere_add(segments=14,ring_count=8,radius=1,location=(l*1.78*math.cos(a)*.995,y,.42));o=bpy.context.object;o.scale=(.025,.12,.18);o.rotation_euler=(0,-l*a,0);o.data.materials.append(JAN_);o.parent=R0;J['jan'].append(o)
            o=placa([(0,-9.6,-.09),(0,10.6,-.09),(0,10.6,.09),(0,-9.6,.09)],.02,FAJ,'x');o.location=(l*1.782,0,-.18);o.parent=R0
        v=[];f=[]
        for u in range(13):
            for k in range(4):
                y=12.0-1.05*k/3;rx=np.interp(-y,[-12.8,-12.2,-11.2,-9.8],[.55,1.02,1.45,1.72]);cz=np.interp(-y,[-12.8,-12.2,-11.2,-9.8],[-.48,-.34,-.14,0]);a=math.radians(20+140*u/12);v.append((rx*1.02*math.cos(a),y,cz+rx*1.02*math.sin(a)))
        for u in range(12):
            for k in range(3):a=u*4+k;f.append((a,a+1,a+5,a+4))
        o=obj('pb',v,f,ESJ);o.parent=R0
        J['nav']=[]
        for p_,m_ in(((13.3,-.6,1.03),luzmat('nv',(.1,1,.25),60)),((-13.3,-.6,1.03),luzmat('nr',(1,.06,.04),60)),((0,-15.0,.95),luzmat('nw',(1,1,1),40)),((0,-1,-1.86),luzmat('nb',(1,.05,.03),90))):
            bpy.ops.mesh.primitive_uv_sphere_add(segments=12,ring_count=8,radius=.10,location=p_);o=bpy.context.object;o.data.materials.append(m_);o.parent=R0;J['nav'].append((o,m_))
    return J
BRJ=mat('brancoj',(.74,.75,.77),.32,0,.08);FAJ=mat('faixa',(.03,.06,.14),.35);ESJ=mat('escj',(.012,.013,.016),.2)
def raiox():
    m=bpy.data.materials.new('rx');m.use_nodes=True;t=m.node_tree;t.nodes.clear();N=t.nodes.new;L=t.links.new;lw=N('ShaderNodeLayerWeight');lw.inputs[0].default_value=.35;cr=N('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.15;cr.color_ramp.elements[0].color=(.03,.03,.03,1);cr.color_ramp.elements[1].position=.95;cr.color_ramp.elements[1].color=(.85,.85,.85,1);L(lw.outputs['Facing'],cr.inputs[0]);tr=N('ShaderNodeBsdfTransparent');e=N('ShaderNodeEmission');e.inputs[0].default_value=(.22,.62,1,1);e.inputs[1].default_value=.9;mx=N('ShaderNodeMixShader');L(cr.outputs[0],mx.inputs[0]);L(tr.outputs[0],mx.inputs[1]);L(e.outputs[0],mx.inputs[2]);o=N('ShaderNodeOutputMaterial');L(mx.outputs[0],o.inputs[0]);return m
RX=raiox();COMB=luzmat('comb',(1,.26,.01),1.0)
@grupo('av')
def _():D['av']=jato4()
@grupo('av2')
def _():D['av2']=jato4()
@grupo('rx')
def _():
    D['rx']=jato4(True);D['tq']=[];b=D['rx']['raiz']
    for l in(-1,1):o=placa([(l*.4,2.5,1.62),(l*4.6,1.75,1.48),(l*11.4,-.1,1.12),(l*11.4,-1.2,1.12),(l*4.6,-1.1,1.48),(l*.4,-1.2,1.62)][::l],.20,COMB);o.parent=b;D['tq'].append(o)
    o=cubo((0,.7,1.0),(2.2,3.0,.45),COMB,b,bv=.1);D['tq'].append(o)
# ================= cidade a noite, serra verde
def TS(x,y):
    x=np.asarray(x,float);y=np.asarray(y,float);r=np.exp(-((y-10+10*np.sin(x/60))/75)**2);return r*78+cri(x/130+4,y/130+1,71)*34*(.35+r)+1.6*fbm(x/14,y/14,73,4)+.25*fbm(x/2.5,y/2.5,75,3)-60
TS1=lambda x,y:float(TS(np.array([x]),np.array([y]))[0]);SX=8000.
@grupo('serra')
def _():
    m,t,b=novo('mata');N=t.nodes.new;L=t.links.new;g=N('ShaderNodeNewGeometry');n1=N('ShaderNodeTexNoise');n1.inputs['Scale'].default_value=.8;n1.inputs['Detail'].default_value=10;L(g.outputs['Position'],n1.inputs['Vector']);cr=N('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.35;cr.color_ramp.elements[0].color=(.015,.028,.010,1);cr.color_ramp.elements[1].position=.68;cr.color_ramp.elements[1].color=(.075,.085,.030,1);L(n1.outputs[0],cr.inputs[0]);L(cr.outputs[0],b.inputs['Base Color']);bp=N('ShaderNodeBump');bp.inputs['Distance'].default_value=.6;L(n1.outputs[0],bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal']);b.inputs['Roughness'].default_value=.95;nevoa(t);hz(m)
    xc=np.concatenate([np.linspace(-600,-60,160)[:-1],np.linspace(-60,60,240),np.linspace(60,600,160)[1:]]);yc=np.concatenate([np.linspace(-400,-60,130)[:-1],np.linspace(-60,60,240),np.linspace(60,600,150)[1:]]);X,Y=np.meshgrid(xc,yc);Z=TS(X,Y);n,k=len(xc),len(yc);i=(np.arange(k-1)[:,None]*n+np.arange(n-1)[None]).ravel();obj('serra',np.stack([X+SX,Y,Z],-1),np.stack([i,i+1,i+n+1,i+n],-1),m)
    g_=np.random.default_rng(3);bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=1);io=bpy.context.object;V=np.array([q.co for q in io.data.vertices]);Fq=np.array([q.vertices[:] for q in io.data.polygons]);bpy.data.objects.remove(io)
    al=[];tr=[]
    for q in range(5200):
        if q<1100:x,y=g_.uniform(-60,60),g_.uniform(-55,60)
        else:x,y=g_.uniform(-330,330),g_.uniform(-190,240)
        if abs(x)<11 and -16<y<17:continue
        h=g_.uniform(4,10);z=TS1(x,y);tr.append((x+SX,y,z,h))
        pt_=q<1100 and abs(x)<34 and -14<y<48
        for _ in range(150 if pt_ else 12 if q<1100 else 7):
            uu=g_.uniform(0,1);rl=h*(.24*math.sin(math.pi*min(1,uu*1.02+.08))**.7);an=g_.uniform(0,math.tau);rr=rl*math.sqrt(g_.random());sz=h*(g_.uniform(.022,.05) if pt_ else g_.uniform(.10,.18));al.append(V*(1+.35*g_.normal(size=(12,3)))*sz*np.array([1,1,.7])+[x+SX+rr*math.cos(an),y+rr*math.sin(an),z+h*(.42+.62*uu)])
    fl=(Fq[None]+np.arange(len(al))[:,None,None]*12).reshape(-1,3);ar=mat('copa',(.030,.050,.016),.95,0,.5);pelo(ar,1.4,.5,(1,1,1));obj('copas',np.concatenate(al),fl,ar)
    v=[];f=[]
    for(x,y,z,h) in tr:
        if abs(x-SX)<60 and abs(y)<60:
            b0=len(v)
            for zz,rr in((-.5,.035*h),(.75*h,.018*h)):v+=[(x+rr*math.cos(j*math.tau/7),y+rr*math.sin(j*math.tau/7),z+zz) for j in range(7)]
            f+=[(b0+j,b0+(j+1)%7,b0+7+(j+1)%7,b0+7+j) for j in range(7)]
    obj('troncos',v,f,mat('tronco',(.05,.038,.028),.95))
@grupo('cidade')
def _():
    g_=np.random.default_rng(12);p=[]
    for _ in range(38):
        cx,cy=g_.normal(0,900),g_.uniform(-1200,3200);n=int(g_.uniform(60,520));s_=g_.uniform(40,190);p.append(np.stack([cx+g_.normal(0,s_,n),cy+g_.normal(0,s_,n),np.zeros(n)],1))
    for _ in range(26):a=g_.uniform(0,3.14);cx,cy=g_.normal(0,700),g_.uniform(-900,2800);u=np.linspace(-1,1,90)*g_.uniform(150,600);p.append(np.stack([cx+u*np.cos(a)+20*np.sin(u/90),cy+u*np.sin(a),u*0],1))
    p=np.concatenate(p);k=g_.random(len(p))<.75;pontos(p[k]+[0,0,-420],g_.uniform(1.0,2.6,k.sum()),luzmat('lq',(1,.58,.22),9));pontos(p[~k]+[0,0,-420],g_.uniform(.9,2.2,(~k).sum()),luzmat('lb',(.85,.92,1),9));obj('solo',[(-9000,-9000,-424),(9000,-9000,-424),(9000,9000,-424),(-9000,9000,-424)],[(0,1,2,3)],mat('solo',(.02,.025,.02),1))
# ================= painel
@grupo('painel')
def _():
    b=D['pn']=no(None,(0,0,-900));pr=mat('pnl',(.045,.048,.052),.55,0,.15);ar=mat('aro',(.10,.10,.11),.35,.6);fc=mat('face',(.008,.009,.010),.25);w=luzmat('mk',(.80,.90,1),1.0);D['ag']=[]
    cubo((0,.10,0),(1.6,.10,1.5),pr,b,bv=.01);cubo((0,-.10,.62),(1.6,.42,.05),pr,b,bv=.02)
    for i in range(4):
        for j in range(3):
            x=-.33+.22*i;z=.22-.22*j;cilin((x,.045,z),.092,.03,ar,b,(math.pi/2,0,0),.006);cilin((x,.034,z),.080,.012,fc,b,(math.pi/2,0,0))
            for k in range(11):a=math.radians(220-26*k);cubo((x+.068*math.cos(a),.0275,z+.068*math.sin(a)),(.014 if k%5==0 else .009,.001,.0028),w if k>1 else luzmat('vm',(1,.08,.04),2.2),b,(0,-a,0))
            h=no(b,(x,.024,z));cubo((.028,0,0),(.066,.002,.0045),luzmat('ag',(1,.93,.80),1.8),h);cilin((0,0,0),.009,.006,ar,h,(math.pi/2,0,0));D['ag'].append(h)
            if j==0:texto('MOTOR %d'%(i+1),.022,w,b,(x,.045,z+.112),(math.pi/2,0,0))
            if j==1:texto('COMB. %d'%(i+1),.022,w,b,(x,.045,z+.112),(math.pi/2,0,0))
    D['al']=luzmat('alerta',(1,.22,.005),2.2);cubo((0,.035,.445),(.46,.02,.105),ar,b,bv=.006);o=cubo((0,.024,.445),(.435,.012,.082),D['al'],b,bv=.004);texto('COMBUSTÍVEL BAIXO',.036,fc,b,(0,.0165,.445),(math.pi/2,0,0))
    d=bpy.data.lights.new('pl','AREA');d.color=(.55,.70,1);d.energy=1.6;d.size=.8;o=bpy.data.objects.new('pl',d);S.collection.objects.link(o);o.parent=b;o.location=(-.5,-.9,.7);o.rotation_euler=(math.radians(60),0,math.radians(-28));d=bpy.data.lights.new('pa','POINT');d.color=(1,.45,.08);d.shadow_soft_size=.08;o=bpy.data.objects.new('pa',d);S.collection.objects.link(o);o.parent=b;o.location=(0,-.10,.42);D['pa']=d
# ================= cabine
@grupo('cabine')
def _():
    b=D['cb']=no(None,(0,0,-1500));a0=set(S.collection.objects);A_=np.arange(-35,216,5);Yc=np.linspace(-13,8,150);n=len(A_);v=[(1.70*math.cos(math.radians(a)),y,1.70*math.sin(math.radians(a))) for y in Yc for a in A_];f=[]
    yw=[7-.80*k for k in range(24)]
    for i in range(149):
        for j in range(n-1):
            am=A_[j]+2.5;ym=(Yc[i]+Yc[i+1])/2;al=am if am<90 else 180-am
            if 10<al<21 and min(abs(ym-q) for q in yw)<.15:continue
            q=i*n+j;f.append((q,q+1,q+n+1,q+n))
    pa=mat('parc',(.55,.54,.52),.6);o=obj('cil',v,f,pa);o.parent=b;te=mat('banco',(.035,.050,.090),.95,0,.2);pelo(te,60,.012,(1,1,1));cubo((0,-2.5,-1.0),(3.2,21,.06),mat('pisoc',(.06,.06,.07),.95),b);cubo((0,8,0),(3.4,.06,3.4),pa,b);cubo((0,7.95,-.1),(.75,.05,1.75),CZ,b,bv=.02);LF=D['lf']=luzmat('teto',(1,.90,.74),4.5)
    for l in(-1,1):
        cubo((l*1.18,-2.5,.86),(.70,21,.32),pa,b,bv=.09);cubo((l*.79,-2.5,.70),(.05,21,.035),LF,b)
        for k in range(24):
            y=6.6-.82*k
            for x in(.52,.98,1.42) if l>0 else(.52,.98,1.42):
                p_=(l*x,y,0);cubo((p_[0],y,-.52),(.43,.46,.16),te,b,bv=.05);cubo((p_[0],y-.24,-.05),(.42,.13,.98),te,b,(.13,0,0),.055);cubo((p_[0],y-.335,.30),(.33,.015,.24),PAN,b,(.13,0,0),.005)
    D['li']=[]
    for y in(5,1,-3,-7,-11):d=bpy.data.lights.new('c','POINT');d.color=(1,.88,.70);d.shadow_soft_size=.3;o=bpy.data.objects.new('c',d);S.collection.objects.link(o);o.parent=b;o.location=(0,y,1.1);D['li'].append(d)
    LE=luzmat('emer',(1,.10,.05),7);cubo((0,7.9,.98),(.42,.03,.13),LE,b);D['le']=LE;q_=bpy.data.lights.new('ch','AREA');q_.color=(.35,.52,1);q_.energy=0;q_.size=1.4;oq=bpy.data.objects.new('ch',q_);S.collection.objects.link(oq);oq.parent=b;oq.location=(0,-8,1.2);oq.rotation_euler=(math.radians(-62),0,0);D['az']=q_
    d=bpy.data.lights.new('lua','AREA');d.color=(.5,.68,1);d.energy=900;d.size=9;o=bpy.data.objects.new('lua',d);S.collection.objects.link(o);o.parent=b;o.location=(6,-3,3.0);o.rotation_euler=(0,math.radians(66),0)
# ================= gramado e estadio
@grupo('campo')
def _():
    gx_=mat('gb',(1,1,1),.9);m,t,b=novo('grama');N=t.nodes.new;L=t.links.new;g=N('ShaderNodeNewGeometry');n1=N('ShaderNodeTexNoise');n1.inputs['Scale'].default_value=30;n1.inputs['Detail'].default_value=8;L(g.outputs['Position'],n1.inputs['Vector']);cr=N('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.3;cr.color_ramp.elements[0].color=(.012,.050,.012,1);cr.color_ramp.elements[1].position=.72;cr.color_ramp.elements[1].color=(.055,.170,.035,1);L(n1.outputs[0],cr.inputs[0])
    sp=N('ShaderNodeSeparateXYZ');L(g.outputs['Position'],sp.inputs[0]);mm=N('ShaderNodeMath');mm.operation='PINGPONG';mm.inputs[1].default_value=5.5;L(sp.outputs[1],mm.inputs[0]);gt=N('ShaderNodeMath');gt.operation='GREATER_THAN';gt.inputs[1].default_value=2.75;L(mm.outputs[0],gt.inputs[0]);mr=N('ShaderNodeMapRange');mr.inputs[3].default_value=.72;mr.inputs[4].default_value=1.12;L(gt.outputs[0],mr.inputs[0]);hs=N('ShaderNodeHueSaturation');L(mr.outputs[0],hs.inputs['Value']);L(cr.outputs[0],hs.inputs['Color']);L(hs.outputs[0],b.inputs['Base Color']);bp=N('ShaderNodeBump');bp.inputs['Distance'].default_value=.03;L(n1.outputs[0],bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal']);b.inputs['Roughness'].default_value=.9;nevoa(t);hz(m)
    Z0=-3000;D['z0']=Z0;obj('gram',[(-46,-64,Z0),(46,-64,Z0),(46,64,Z0),(-46,64,Z0)],[(0,1,2,3)],m)
    def fx(a,b_,w=.12):a=Vector((*a,Z0+.012));b_=Vector((*b_,Z0+.012));d=(b_-a).normalized();n=Vector((-d.y,d.x,0))*w/2;obj('l',[a-n,b_-n,b_+n,a+n],[(0,1,2,3)],gx_)
    for q in((-34,-52.5,34,-52.5),(34,-52.5,34,52.5),(34,52.5,-34,52.5),(-34,52.5,-34,-52.5),(-34,0,34,0)):fx(q[:2],q[2:])
    for s_ in(-1,1):
        for w_,d_ in((20.16,16.5),(9.16,5.5)):fx((-w_,s_*52.5),(-w_,s_*(52.5-d_)));fx((w_,s_*52.5),(w_,s_*(52.5-d_)));fx((-w_,s_*(52.5-d_)),(w_,s_*(52.5-d_)))
        for a,b_ in(((-3.66,s_*52.5,Z0),(-3.66,s_*52.5,Z0+2.44)),((3.66,s_*52.5,Z0),(3.66,s_*52.5,Z0+2.44)),((-3.66,s_*52.5,Z0+2.44),(3.66,s_*52.5,Z0+2.44))):tubo(a,b_,.06,.06,gx_)
    a=np.linspace(0,math.tau,97)
    for r0,r1 in((9.09,9.21),(0,.18)):obj('c',[(rr*math.cos(q),rr*math.sin(q),Z0+.012) for q in a for rr in(r0,r1)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(96)],gx_)
    # arquibancada em anel
    v=[];f=[];deg=[]
    for k in range(27):deg+=[(k*.95,k*.62),(k*.95+.95,k*.62)]
    nb=96
    for d_,h_ in deg:
        for j in range(nb):
            q=j*math.tau/nb;ex=.55;cx=math.copysign(abs(math.cos(q))**ex,math.cos(q));cy=math.copysign(abs(math.sin(q))**ex,math.sin(q));v.append((cx*(46+d_),cy*(66+d_),Z0+1.4+h_))
    for i in range(len(deg)-1):
        for j in range(nb):f.append((i*nb+j,i*nb+(j+1)%nb,(i+1)*nb+(j+1)%nb,(i+1)*nb+j))
    obj('arq',v,f,mat('conc',(.10,.105,.115),.9),False);g_=np.random.default_rng(2);p=[];pe=[]
    for k in range(27):
        n=620;q=g_.uniform(0,math.tau,n);ex=.55;cx=np.sign(np.cos(q))*np.abs(np.cos(q))**ex;cy=np.sign(np.sin(q))*np.abs(np.sin(q))**ex;P_=np.stack([cx*(46.5+k*.95),cy*(66.5+k*.95),np.full(n,Z0+1.4+k*.62)],1);pe.append(P_+[0,0,.62]);s_=g_.random(n)<.42;p.append(P_[s_]+[0,0,1.15])
    pe=np.concatenate(pe);o=pontos(pe,.42,mat('povo',(.42,.44,.46),.95));p=np.concatenate(p);D['vl']=luzmat('vela',(1,.93,.80),16);pontos(p,.085,D['vl'])
    o=obj('ext',[(-300,-300,Z0-1),(300,-300,Z0-1),(300,300,Z0-1),(-300,300,Z0-1)],[(0,1,2,3)],mat('ext',(.02,.022,.026),1))
@grupo('velas')
def _():
    Z0=-3000;g_=np.random.default_rng(71);cp=mat('copo',(.80,.80,.78),.35);D['ch']=luzmat('chama',(1,.55,.16),26);n=0;D['velas']=[]
    # exatamente 71 velas no circulo central
    pts=[(0,0)]
    for q,rr in((8,1.5),(14,3.0),(20,4.6),(28,6.2)):pts+=[(rr*math.cos(j*math.tau/q+rr),rr*math.sin(j*math.tau/q+rr)) for j in range(q)]
    assert len(pts)==71
    for x,y in pts:
        cilin((x,y,Z0+.10),.075,.20,cp,None,bv=.01,n=20);bpy.ops.mesh.primitive_uv_sphere_add(segments=10,ring_count=8,radius=1,location=(x,y,Z0+.28));o=bpy.context.object;o.scale=(.028,.028,.062);o.data.materials.append(D['ch']);D['velas'].append(o)
    for x,y in pts[1::5]+[(0,0)]:d=bpy.data.lights.new('v','POINT');d.color=(1,.55,.20);d.energy=9;d.shadow_soft_size=.06;o=bpy.data.objects.new('v',d);S.collection.objects.link(o);o.location=(x,y,Z0+.55)
# ================= relatorio e taca
@grupo('mesa3')
def _():
    b=D['ms']=no(None,(0,0,-2000));ma=mat('madeira',(.10,.050,.025),.42,0,.45);cubo((0,0,-.03),(2.4,1.8,.06),ma,b,bv=.01);pp=mat('papel',(.80,.78,.72),.85);tt=mat('tinta',(.02,.02,.025),.8);vr=mat('carimbo',(.50,.03,.02),.8);cubo((.03,-.01,.003),(.335,.46,.006),mat('pasta',(.42,.30,.15),.8,0,.2),b,(0,0,.05));h=no(b,(0,0,.008));h.rotation_euler=(0,0,.05)
    cubo((0,0,0),(.30,.42,.003),pp,h);k=.0021;texto('RELATÓRIO FINAL',.026,tt,h,(0,.165,k),(0,0,0),ex=.0002);texto('Voo 2933 · 28/11/2016',.014,tt,h,(0,.138,k),(0,0,0),ex=.0002);cubo((0,.122,k),(.25,.0012,.0004),tt,h)
    g_=np.random.default_rng(5);y=.105
    for q in range(17):
        x=-.125
        if q in(6,12):y-=.010
        w_=.25*(.55 if q in(5,11,16) else g_.uniform(.92,1));u=0
        while u<w_-.006:l_=min(g_.uniform(.010,.034),w_-u);cubo((x+u+l_/2,y,k),(l_*.92,.0036,.0003),tt,h);u+=l_+.004
        y-=.0128
    tubo((.21,-.13,.012),(.27,.06,.012),.006,.006,ESJ,b);tubo((.27,.06,.012),(.276,.079,.012),.005,.001,CZ,b);d=bpy.data.lights.new('lum','SPOT');d.color=(1,.80,.56);d.energy=26;d.spot_size=1.1;d.spot_blend=.8;d.shadow_soft_size=.08;o=bpy.data.objects.new('lum',d);S.collection.objects.link(o);o.parent=b;o.location=(-.45,.35,.95);o.rotation_euler=(Vector((-.45,.35,.95))-Vector((0,-.02,0))).to_track_quat('Z','Y').to_euler();cam.dof.use_dof=False
@grupo('taca')
def _():
    b=D['tc']=no(None,(0,0,-2500));pt=mat('prataT',(.80,.80,.80),.16,1);ou=mat('baseT',(.03,.025,.022),.3);pf=[(0,.17),(.02,.17),(.05,.10),(.10,.055),(.20,.045),(.24,.07),(.27,.05),(.32,.09),(.42,.19),(.56,.235),(.68,.215),(.74,.225),(.76,.225),(.755,.205),(.60,.20)];n=72;v=[(rr*math.cos(j*math.tau/n),rr*math.sin(j*math.tau/n),z+.16) for z,rr in pf for j in range(n)];f=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(len(pf)-1) for j in range(n)];o=obj('tc',v,f,pt);o.parent=b
    cilin((0,0,.08),.20,.16,ou,b,bv=.012,n=72);cilin((0,0,.03),.24,.06,ou,b,bv=.012,n=72)
    for l in(-1,1):
        q=[(l*(.19+.155*math.sin(u*math.pi)),0,.52+.32*u) for u in np.linspace(0,1,15)]
        for a,b_ in zip(q,q[1:]):tubo(a,b_,.015,.015,pt,b,14)
    cubo((0,0,-.55),(.9,.9,1.1),mat('ped',(.015,.075,.035),.5,0,.2),b,bv=.02)
    for p_,e_,cc,s_ in(((-1.6,-1.6,2.2),70,(1,.90,.76),1.),((1.9,.4,1.4),45,(.45,1,.62),1.2),((.2,1.8,1.9),55,(.65,.80,1),1.),((-1.0,-2.4,.6),12,(1,1,1),1.6)):d=bpy.data.lights.new('t','AREA');d.color=cc;d.energy=e_;d.size=s_;o=bpy.data.objects.new('t',d);S.collection.objects.link(o);o.parent=b;o.location=p_;o.rotation_euler=(Vector(p_)-Vector((0,0,.5))).to_track_quat('Z','Y').to_euler()
# ================= resgate
@grupo('resg')
def _():
    d=bpy.data.lights.new('fil','AREA');d.color=(.5,.68,1);d.energy=800;d.size=5;o=bpy.data.objects.new('fil',d);S.collection.objects.link(o);D['fil']=o
    D['rs']=[];m=bpy.data.materials.new('feixe');m.use_nodes=True;t=m.node_tree;t.nodes.clear();N=t.nodes.new;L=t.links.new;uv=N('ShaderNodeAttribute');uv.attribute_name='fx';e=N('ShaderNodeEmission');e.inputs[0].default_value=(1,.93,.78,1);e.inputs[1].default_value=.85;tr=N('ShaderNodeBsdfTransparent');mx=N('ShaderNodeMixShader');lw=N('ShaderNodeLayerWeight');lw.inputs[0].default_value=.5;iv=N('ShaderNodeMath');iv.operation='SUBTRACT';iv.inputs[0].default_value=1;L(lw.outputs['Facing'],iv.inputs[1]);pw=N('ShaderNodeMath');pw.operation='POWER';pw.inputs[1].default_value=2.0;L(iv.outputs[0],pw.inputs[0]);ml=N('ShaderNodeMath');ml.operation='MULTIPLY';L(uv.outputs['Fac'],ml.inputs[0]);L(pw.outputs[0],ml.inputs[1]);L(ml.outputs[0],mx.inputs[0]);L(tr.outputs[0],mx.inputs[1]);L(e.outputs[0],mx.inputs[2]);o=N('ShaderNodeOutputMaterial');L(mx.outputs[0],o.inputs[0]);D['fx']=m
    for k in range(6):
        J=humano(k+1,mochila=k%2==0);h=no(None,(0,0,0));h.rotation_mode='QUATERNION';lg=9.;n=24;v=[];f=[];w_=[]
        for i in range(12):
            z=lg*i/11
            for j in range(n):rr=.03+z*.13;v.append((rr*math.cos(j*math.tau/n),rr*math.sin(j*math.tau/n),-z));w_.append(.20*(1-i/11)**1.6)
        for i in range(11):
            for j in range(n):f.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
        o=obj('fx',v,f,m);a=o.data.attributes.new('fx','FLOAT','POINT');a.data.foreach_set('value',np.array(w_,'float32'));o.parent=h;o.visible_shadow=False;o.visible_diffuse=False
        d=bpy.data.lights.new('sp','SPOT');d.energy=900;d.color=(1,.93,.78);d.spot_size=.36;d.spot_blend=.5;d.shadow_soft_size=.04;q=bpy.data.objects.new('sp',d);S.collection.objects.link(q);q.parent=h;bpy.ops.mesh.primitive_uv_sphere_add(segments=10,ring_count=8,radius=.05);q=bpy.context.object;q.data.materials.append(luzmat('lt',(1,.95,.85),60));q.parent=h;D['rs'].append((J,h,o,d))
exec(open(AQ+'/planos3.py',encoding='utf8').read())

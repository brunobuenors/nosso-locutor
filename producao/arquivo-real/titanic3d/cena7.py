# Arquivo Real - caso 007 (Titanic). uso: cena7.py W H SPP cena:t,cena:t|frames saida
import os
_A=os.path.dirname(os.path.abspath(__file__));exec(open(_A+'/base3.py',encoding='utf8').read())
from mathutils import noise as MN
FAZ.clear();CUT=-26.;KEEL=-10.5
def cascoy(z):return -134.+15*float(ss(3,-3,z))
def topo(y):return 11+2.0*(y/134)**2+2.6*ss(97,100,y)+2.6*ss(-101,-104,y)
def meia(y,z):
    y=np.asarray(y,float);z=np.asarray(z,float);h=np.clip((z-KEEL)/22,0,1);t=np.clip((y-38)/96,0,1);fw=1-t**(1.55+1.5*h);y0=-134.+15*ss(3,-3,z);u=np.clip((-72-y)/(-72-y0),0,1);af=np.clip(1-u**(1.3+2.6*h),0,1)**.62
    sec=np.where(z<-5,.42+.58*np.sqrt(np.clip(1-((-5-z)/5.5)**2,0,1)),1);return np.maximum(14.1*fw*af*sec,.12)
def corta(a,b):return [(a,b,0)] if a>=CUT else [(a,b,1)] if b<=CUT else [(CUT,b,0),(a,CUT,1)]
def foscor(n,cor,cor2,rug=.95,esc=1.2,bump=.05):
    m,t,b=novo(n);N=t.nodes.new;L=t.links.new;g=N('ShaderNodeTexCoord');x=N('ShaderNodeTexNoise');x.inputs['Scale'].default_value=esc;x.inputs['Detail'].default_value=10;x.inputs['Roughness'].default_value=.65;L(g.outputs['Object'],x.inputs['Vector']);cr=N('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.36;cr.color_ramp.elements[0].color=(*cor,1);cr.color_ramp.elements[1].position=.66;cr.color_ramp.elements[1].color=(*cor2,1);L(x.outputs[0],cr.inputs[0]);L(cr.outputs[0],b.inputs['Base Color']);bp=N('ShaderNodeBump');bp.inputs['Distance'].default_value=bump;L(x.outputs[0],bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal']);b.inputs['Roughness'].default_value=rug;nevoa(t);return hz(m)
PT_=mat('cpreto',(.022,.023,.027),.42,0,.25);VM=mat('cverm',(.16,.030,.022),.6,0,.3);BC=mat('cbranco',(.74,.73,.70),.5,0,.08);DK=mat('deck',(.30,.21,.13),.8,0,.25);FN=mat('funil',(.60,.33,.12),.5,0,.1);FNR=mat('funilr',(.42,.075,.04),.5,0,.1);PF=mat('pfun',(.02,.02,.022),.5);MS=mat('mastro',(.35,.22,.12),.6);CZ_=mat('czf',(.20,.21,.22),.5,.5);BRZ=mat('bronze',(.42,.24,.09),.35,.9);INTN=mat('intn',(.06,.045,.032),.95,0,.4)
JL=luzmat('janelal',(1,.72,.38),5.);JD=mat('janelad',(.02,.022,.028),.15)
def malha2(nome,v,f,m,pai):o=obj(nome,v,f,m,False);o.parent=pai;return o
def navio(tipo='t',mt=None,so_frente=False,superes=True):
    """tipo t = navio grande (4 chamines), v = vapor menor (1 chamine). raiz -> proa / popa (partem em CUT)"""
    m=dict(pt=PT_,vm=VM,bc=BC,dk=DK,fn=FN if tipo=='t' else FNR,pf=PF,ms=MS,cz=CZ_)
    if mt:m={k:mt for k in m}
    R0=no(None);R0.rotation_mode='XYZ';A=no(R0);B=no(R0);J={'raiz':R0,'proa':A,'popa':B,'jan':[]};PP=(A,B);cuts=[(CUT,134.,0)]+([] if so_frente else [(None,CUT,1)])
    zr=np.concatenate([np.linspace(KEEL,-5,9),np.linspace(-4,-.4,4)]);zp=np.linspace(-.4,1,22)
    for y0,y1,k in cuts:
        n=110 if k==0 else 90;sg=np.linspace(0,1,n)
        for q,(mm,nz) in enumerate(((m['vm'],len(zr)),(m['pt'],len(zp)))):
            v=[]
            for l in(-1,1):
                for iz in range(nz):
                    if q==0:
                        z=np.full(n,zr[iz]);a=np.full(n,CUT) if k==0 else np.full(n,cascoy(zr[iz]));y=a+(y1-a)*sg
                    else:
                        zz=zp[iz];a=np.full(n,CUT);y=a+(y1-a)*sg if k==0 else None
                        if k==1:
                            zq=-.4+(12-(-.4))*((iz)/(nz-1));a=cascoy(zq);y=a+(y1-a)*sg
                        z=-.4+(topo(y)+.4)*(iz/(nz-1))
                    v.append(np.stack([l*meia(y,z),y,z],1))
            f=[]
            for s_ in(0,1):
                b0=s_*nz*n;i=(np.arange(nz-1)[:,None]*n+np.arange(n-1)[None]).ravel()+b0;f.append(np.stack([i,i+1,i+n+1,i+n],1) if s_ else np.stack([i,i+n,i+n+1,i+1],1))
            if q==0:i=np.arange(n-1);f.append(np.stack([i,i+1,nz*n+i+1,nz*n+i],1))
            o=obj('casco',np.concatenate(v),np.concatenate(f),mm);o.parent=PP[k]
        yy=np.linspace(CUT if k==0 else -133.9,y1,n);z=topo(yy)-.9;w=meia(yy,z)-.05;v=np.concatenate([np.stack([-w,yy,z],1),np.stack([w,yy,z],1)]);i=np.arange(n-1);malha2('conves',v,np.stack([i,n+i,n+i+1,i+1],1),m['dk'],PP[k])
        # corte: conveses por dentro
        if not mt:
            for z in(-6,-2.5,.5,3.5,6.5,9.0):
                yy=np.linspace(CUT,CUT+(16 if k==0 else -16),8);w=meia(yy,np.full(8,z))-.3;v=np.concatenate([np.stack([-w,yy,z+0*yy],1),np.stack([w,yy,z+0*yy],1)]);i=np.arange(7);malha2('pisoi',v,np.stack([i,n*0+8+i,8+i+1,i+1],1),INTN,PP[k])
            zz=np.concatenate([zr,np.linspace(0,10.8,12)]);yb=CUT+(9 if k==0 else -9);w=meia(np.full(len(zz),yb),zz)-.2;v=np.concatenate([np.stack([-w,0*zz+yb,zz],1),np.stack([w,0*zz+yb,zz],1)]);i=np.arange(len(zz)-1);malha2('antep',v,np.stack([i,len(zz)+i,len(zz)+i+1,i+1],1),INTN,PP[k])
    def cx(y0,y1,hw,z0,z1,mm,bv=0):
        for a,b,k in corta(y0,y1):
            if k==1 and so_frente:continue
            cubo((0,(a+b)/2,(z0+z1)/2),(2*hw,b-a,z1-z0),mm,PP[k],bv=bv)
    ja=[[],[]]
    def janelas(l,y,z,x,wy,wz):
        k=0 if y>=CUT else 1;ja[k].append((l,y,z,x,wy,wz))
    g_=np.random.default_rng(7 if tipo=='t' else 8);op=[]
    if superes and tipo=='t':
        for a in((-62,66,13.7,11,16.6,m['bc']),(-58,61,12.7,16.6,19.4,m['bc']),(52,61,12.6,19.4,22.4,m['bc']),(-6,49,5.6,19.4,21.9,m['bc']),(-50,-16,5.6,19.4,21.7,m['bc']),(-90,-67,11.2,10.8,14.2,m['bc']),(-131,-108,6.5,13,15.6,m['bc'])):cx(*a)
        for a in((-63,67,14.0,16.6,16.85,m['dk']),(-59,62,13.4,19.4,19.65,m['dk']),(-90.5,-66.5,11.5,14.2,14.4,m['dk']),(51.5,61.5,14.6,22.4,22.6,m['bc'])):cx(*a)
        for l in(-1,1):
            for z,st in((12.6,1.9),(15.2,1.9)):
                for y in np.arange(-60,64,st):janelas(l,y,z,13.72,1.0,1.1)
            for y in np.arange(-56,59,2.4):janelas(l,y,18.0,12.72,1.5,1.3)
            for y in np.arange(-88,-68,2.2):janelas(l,y,12.6,11.22,.9,1.0)
        FU=[(47,0),(17,0),(-12,0),(-44,1)];rf=(3.4,4.3);hf=(19.4,40.5)
        MA=[(88,0,49),(-93,1,47)]
    elif superes:
        for a in((-30,52,13.2,11,15.2,m['bc']),(30,48,11.5,15.2,19,m['bc'])):cx(*a)
        cx(-31,53,13.6,15.2,15.45,m['dk'])
        for l in(-1,1):
            for y in np.arange(-28,50,3.0):janelas(l,y,13.4,13.22,1.2,1.2)
        FU=[(10,0)];rf=(4.6,5.0);hf=(15,46);MA=[(95,0,52),(62,0,52),(-50,1,52),(-88,1,52)]
    else:FU=[];MA=[(88,0,30)]
    for l in(-1,1):
        for z,st in((2.2,3.1),(5.0,3.1),(8.0,3.1)):
            for y in np.arange(-122,122,st):
                if tipo=='v' and z<4:continue
                janelas(l,y,z,float(meia(y,z))+.04,.62,.62)
    for k in(0,1):
        if k and so_frente:continue
        for lit in(0,1):
            v=[]
            for q,(l,y,z,x,wy,wz) in enumerate(ja[k]):
                on=((q*7919)%100)<(74 if tipo=='t' else 40)
                if on!=bool(lit):continue
                if z<11:
                    xa=float(meia(y-wy/2,z))+.05;xb=float(meia(y+wy/2,z))+.05
                else:xa=xb=x
                v.append([(l*xa,y-wy/2,z-wz/2),(l*xb,y+wy/2,z-wz/2),(l*xb,y+wy/2,z+wz/2),(l*xa,y-wy/2,z+wz/2)])
            if v:
                if mt:continue
                v=np.array(v).reshape(-1,3);o=malha2('jan%d'%lit,v,np.arange(len(v)).reshape(-1,4),JL if lit else JD,PP[k]);J['jan'].append((o,lit))
    for y,k in FU:
        if so_frente and k:continue
        n=40;v=[];z0,z1=hf
        for z in np.linspace(z0,z1,24):
            for j in range(n):a=j*math.tau/n;v.append((rf[0]*math.cos(a),y+rf[1]*math.sin(a)-(z-z0)*.13,z))
        i=(np.arange(23)[:,None]*n+np.arange(n)[None]).ravel();j=(np.arange(23)[:,None]*n+(np.arange(n)[None]+1)%n).ravel();f=np.stack([i,j,j+n,i+n],1);t_=i//n>=(18 if tipo=='t' else 16)
        for sel,mm in((~t_,m['fn']),(t_,m['pf'])):o=obj('fun',v,f[sel],mm);o.parent=PP[k]
        cubo((0,y,z0+1.2),(rf[0]*2.3,rf[1]*2.3,2.6),m['bc'],PP[k])
        for l in(-1,1):
            for d in(-9,9):tubo((l*2.8,y-2,z1-3),(l*12,y+d,z0+.3),.07,.07,m['pf'],PP[k],6)
    for y,k,h in MA:
        if so_frente and k:continue
        tubo((0,y,10),(0,y-h*.07,h),.55,.22,m['ms'],PP[k],14)
        for l in(-1,1):
            for d in(0,-7):tubo((0,y-h*.05,h*.78),(l*(meia(y+d,11)-.3),y+d-3,topo(y)),.06,.06,m['pf'],PP[k],6)
    if tipo=='t' and superes and not mt:
        cilin((0,87.0,29.5),1.15,1.5,m['bc'],A,n=24)
        for q in(-3.2,3.2):tubo((q*2.2,126,14.6),(q,110,14.6),.18,.18,CZ_,A,8)
        for y in(76,82,104,109):cubo((0,y,topo(y)-.4),(6,3.6,1.3),m['ms'],A,bv=.1)
        cilin((-3.5,104,15.4),.8,1.4,CZ_,A);cilin((3.5,104,15.4),.8,1.4,CZ_,A)
        for l in(-1,1):
            pts=[(l*(float(meia(y,topo(y)))-.1),y,float(topo(y))) for y in np.linspace(99.5,133.5,18)]
            for a,b in zip(pts,pts[1:]):
                tubo((a[0],a[1],a[2]+.55),(b[0],b[1],b[2]+.55),.045,.045,m['bc'],A,6);tubo((a[0],a[1],a[2]+1.05),(b[0],b[1],b[2]+1.05),.055,.055,m['bc'],A,6);tubo(a,(a[0],a[1],a[2]+1.05),.05,.05,m['bc'],A,6)
        J['botes']=[]
        for l in(-1,1):
            for y,k in((56,0),(45.5,0),(35,0),(24.5,0),(-22,0),(-32.5,1),(-43,1),(-53.5,1)):
                o=bote_obj();o.parent=PP[k];o.location=(l*13.1,y,20.4);J['botes'].append(o)
                for d in(-3.4,3.4):tubo((l*12.2,y+d,19.6),(l*12.5,y+d,22.6),.10,.09,m['bc'],PP[k],8);tubo((l*12.5,y+d,22.6),(l*13.6,y+d,23.0),.09,.07,m['bc'],PP[k],8)
    if not so_frente and not mt:
        for x,rr in((0,2.4),(-6.2,3.3),(6.2,3.3)):
            c=(x,-117,-6.4);cilin(c,.8,2.2,BRZ,B,(math.pi/2,0,0),n=20)
            for q in range(3):
                a=q*math.tau/3+.3;tubo((x,-117,-6.4),(x+rr*math.cos(a),-117.4,-6.4+rr*math.sin(a)),.55,.75,BRZ,B,10)
        cubo((0,-121.5,-5),(.9,6,9),m['vm'],B,bv=.2)
    return J
BMESH=[None]
def bote_malha():
    if BMESH[0]:return BMESH[0]
    n=25;ns=13;v=[];f=[];Y_=np.linspace(-4.6,4.6,n)
    for e_ in(0,.07):
        for y in Y_:
            w=(1-(abs(y)/4.65)**2.6)**.75*1.38;sh=.95+.35*(abs(y)/4.6)**2
            for j in range(ns):a=math.pi*j/(ns-1);v.append(((w-e_)*math.copysign(abs(math.cos(a))**.7,math.cos(a)),y*(1-e_*.2),sh-(sh-e_+.35*(1-w/1.38)*0)*math.sin(a)**.8))
    for q in(0,1):
        b0=q*n*ns
        for i in range(n-1):
            for j in range(ns-1):a=b0+i*ns+j;f.append((a,a+1,a+ns+1,a+ns))
    for i in range(n-1):
        for j in(0,ns-1):a=i*ns+j;f.append((a,a+ns,n*ns+a+ns,n*ns+a))
    o=obj('bote',v,f,BC);ms=[o]
    for y in(-3,-1.5,0,1.5,3):ms.append(cubo((0,y,.62),(2.3 if abs(y)<2 else 1.9,.34,.06),DK,None))
    for l in(-1,1):
        for y0,y1,x0,x1 in((-4.4,-2.2,.30,1.20),(-2.2,2.2,1.24,1.36),(2.2,4.4,1.22,.30)):ms.append(tubo((l*x0,y0,1.27 if abs(y0)>4 else 1.03),(l*x1 if y0>-3 else l*x1,y1,1.27 if abs(y1)>4 else 1.03),.055,.055,MS,None,8))
    for q in bpy.context.selected_objects:q.select_set(False)
    for q in ms:q.select_set(True)
    bpy.context.view_layer.objects.active=o;bpy.ops.object.join();o=bpy.context.object;BMESH[0]=o.data;bpy.data.objects.remove(o);return BMESH[0]
def bote_obj():o=bpy.data.objects.new('bote',bote_malha());S.collection.objects.link(o);return o
def gelo(seed,t,sub=6,p=(0,0,0)):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub,radius=1);o=bpy.context.object;s=Vector((seed*7.3,seed*3.1,seed*1.7))
    for q in o.data.vertices:
        c_=q.co.copy();a=MN.ridged_multi_fractal(c_*.85+s,1.0,2.1,6,1.0,2.0);b=MN.noise(c_*1.3+s*2);e=MN.cell(c_*2.6+s);r_=.62+.23*a+.36*b+.05*e;q.co=Vector((c_.x*r_*t[0],c_.y*r_*t[1],c_.z*r_*t[2]*(1.25 if c_.z>0 else 1)))
    o.data.materials.append(GE);o.location=p;bpy.ops.object.shade_smooth_by_angle(angle=.55);return o
GE=foscor('gelo',(.36,.52,.64),(.80,.88,.93),.45,.10,.8)
# ---------- mar
def marmat():
    m,t,b=novo('mar');N=t.nodes.new;L=t.links.new;g=N('ShaderNodeNewGeometry');pr=None;hs=[]
    for esc,am,st in((.045,1.0,(1,.55,1)),(.22,.24,(1,.6,1)),(.9,.045,(1,.8,1))):
        mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=st;L(g.outputs['Position'],mp.inputs[0]);x=N('ShaderNodeTexNoise');x.noise_dimensions='4D';x.inputs['Scale'].default_value=esc;x.inputs['Detail'].default_value=4;L(mp.outputs[0],x.inputs['Vector']);D.setdefault('marW',[]).append((x,esc));q=N('ShaderNodeMath');q.operation='MULTIPLY';q.inputs[1].default_value=am;L(x.outputs[0],q.inputs[0])
        if pr is None:pr=q
        else:s=N('ShaderNodeMath');s.operation='ADD';L(pr.outputs[0],s.inputs[0]);L(q.outputs[0],s.inputs[1]);pr=s
    bp=N('ShaderNodeBump');bp.inputs['Strength'].default_value=1;D['marB']=bp;L(pr.outputs[0],bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal']);b.inputs['Base Color'].default_value=(.006,.020,.034,1);D['marC']=b.inputs['Base Color'];b.inputs['Roughness'].default_value=.07;b.inputs['IOR'].default_value=1.33;nevoa(t);return hz(m)
MAR=marmat()
def espumamat():
    m=bpy.data.materials.new('espuma');m.use_nodes=True;t=m.node_tree;t.nodes.clear();N=t.nodes.new;L=t.links.new;at=N('ShaderNodeAttribute');at.attribute_name='fx';g=N('ShaderNodeTexCoord');x=N('ShaderNodeTexNoise');x.inputs['Scale'].default_value=.32;x.inputs['Detail'].default_value=9;x.inputs['Roughness'].default_value=.72;mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1.6,.5,1);D['espM']=mp;L(g.outputs['Object'],mp.inputs[0]);L(mp.outputs[0],x.inputs['Vector']);a=N('ShaderNodeMath');a.operation='MULTIPLY_ADD';a.inputs[1].default_value=1.1;a.inputs[2].default_value=-.62;L(at.outputs['Fac'],a.inputs[0]);s=N('ShaderNodeMath');s.operation='ADD';L(a.outputs[0],s.inputs[0]);L(x.outputs[0],s.inputs[1]);r_=N('ShaderNodeMapRange');r_.interpolation_type='SMOOTHSTEP';r_.inputs[1].default_value=.38;r_.inputs[2].default_value=.72;L(s.outputs[0],r_.inputs[0]);q=N('ShaderNodeMath');q.operation='MULTIPLY';L(r_.outputs[0],q.inputs[0]);L(at.outputs['Fac'],q.inputs[1]);df=N('ShaderNodeBsdfDiffuse');df.inputs[0].default_value=(.80,.86,.90,1);tr=N('ShaderNodeBsdfTransparent');mx=N('ShaderNodeMixShader');L(q.outputs[0],mx.inputs[0]);L(tr.outputs[0],mx.inputs[1]);L(df.outputs[0],mx.inputs[2]);o=N('ShaderNodeOutputMaterial');L(mx.outputs[0],o.inputs[0]);return m
ESP=espumamat()
@grupo('mar')
def _():D['mar']=obj('mar',[(-15000,-15000,0),(15000,-15000,0),(15000,15000,0),(-15000,15000,0)],[(0,1,2,3)],MAR)
@grupo('estrelas')
def _():
    g_=np.random.default_rng(5);n=2600;a=g_.uniform(0,math.tau,n);z=g_.uniform(.02,1,n);h=np.sqrt(1-z*z);p=np.stack([h*np.cos(a),h*np.sin(a),z],1)*12000;b=g_.random(n)**4;o=pontos(p,7+16*b,luzmat('estrela',(.86,.92,1),2.4));o.visible_diffuse=False
def esteira(J,forte=1.):
    v=[];f=[];w=[];ys=np.concatenate([np.linspace(133.5,-118,90),np.linspace(-122,-520,60)]);nb=7
    for l in(-1,1):
        b0=len(v)
        for y in ys:
            a0=float(meia(max(y,-118),.1))-.4 if y>-118 else max(0,12*(1-(-118-y)/60)) if y>-178 else 0;d=133.5-y;lg=1.2+d*.055 if y>-118 else 13+(-118-y)*.035+(12-a0)
            fa=(1.0*math.exp(-d/70)+.42) if y>-118 else .62*math.exp(-(-118-y)/190)
            for j in range(nb):q=j/(nb-1);v.append((l*(a0+lg*q),y,.10));w.append(forte*fa*(1-q)**1.1)
        m=len(ys);i=(np.arange(m-1)[:,None]*nb+np.arange(nb-1)[None]).ravel()+b0;f.append(np.stack([i,i+1,i+nb+1,i+nb],1))
    o=obj('esteira',v,np.concatenate(f),ESP);a=o.data.attributes.new('fx','FLOAT','POINT');a.data.foreach_set('value',np.array(w,'float32'));o.parent=J['raiz'];o.visible_shadow=False;return o
@grupo('nav')
def _():
    J=D['nav']=navio('t');J['est']=esteira(J)
    for y,e_ in((40,900),(-10,900)):
        for l in(-1,1):d=bpy.data.lights.new('dk','AREA');d.color=(1,.74,.42);d.energy=e_;d.size=3;d.size_y=70;d.shape='RECTANGLE';o=bpy.data.objects.new('dk',d);S.collection.objects.link(o);o.parent=J['proa'];o.location=(l*10,y,23.5);J.setdefault('dl',[]).append(d)
@grupo('vap')
def _():J=D['vap']=navio('v');J['raiz'].scale=(.60,)*3;J['est']=esteira(J,.8)
@grupo('ice')
def _():D['ice']=gelo(3,(30,36,24),6)
@grupo('ices')
def _():
    g_=np.random.default_rng(21);D['ices']=[]
    for k,(x,y,s) in enumerate(((-420,620,26),(330,900,34),(-900,1400,60),(760,1700,55),(120,1500,30),(-250,1050,18),(560,520,14),(-640,300,12),(1500,1500,70),(-1700,900,66))):D['ices'].append(gelo(k+5,(s*1.3,s,s*.8),4,(x,y,0)))
@grupo('placas')
def _():
    g_=np.random.default_rng(31)
    for k in range(60):
        r_=g_.uniform(6,70);a=g_.uniform(0,math.tau);s=g_.uniform(.25,1.3);o=gelo(k+40,(s*1.3,s,s*.45),3,(r_*math.cos(a),r_*math.sin(a),0));o.rotation_euler=(0,0,a*3)
# ---------- raio-x do casco
@grupo('rxn')
def _():
    RN=raiox();[n for n in RN.node_tree.nodes if n.type=='EMISSION'][0].inputs[0].default_value=(.62,.82,1,1);D['rxm']=RN;cr_=[n for n in RN.node_tree.nodes if n.type=='VALTORGB'][0].color_ramp;cr_.elements[0].position=.25;cr_.elements[0].color=(.012,.012,.012,1);cr_.elements[1].color=(.42,.42,.42,1)
    J=D['rxn']=navio('t',RN);D['ag']=[];D['rxB']=luzmat('antep',(.70,.86,1),.55);D['rxA']=[luzmat('agua%d'%k,(.002,.075,1),.75) for k in range(16)]
    ed=np.linspace(131,-117,17);D['ed']=ed
    zz=np.linspace(KEEL+.4,9.5,16)
    for e_ in ed[1:-1]:
        w=meia(np.full(16,e_),zz)*.96
        for l in(-1,1):
            for a,b in zip(range(15),range(1,16)):tubo((l*w[a],e_,zz[a]),(l*w[b],e_,zz[b]),.22,.22,D['rxB'],J['raiz'],5)
        for z,ww in((zz[0],w[0]),(zz[-1],w[-1])):tubo((-ww,e_,z),(ww,e_,z),.22,.22,D['rxB'],J['raiz'],5)
def agua_comp(k,nivel):
    """agua no compartimento k ate a cota nivel (malha nova por quadro)"""
    ed=D['ed'];y=np.linspace(ed[k]-.7,ed[k+1]+.7,9);z=np.linspace(KEEL+.3,max(nivel,KEEL+.6),14);v=[]
    for zz in z:
        w=meia(y,np.full(9,zz))*.93;v+=[(a,b,zz) for a,b in zip(w,y)]+[(-a,b,zz) for a,b in zip(w[::-1],y[::-1])]
    n=18;f=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(13) for j in range(n)]
    for i in(0,13):f+=[(i*n+j,i*n+j+1,i*n+n-2-j,i*n+n-1-j) for j in range(8)]
    o=obj('ag',v,f,D['rxA'][k],False);o.parent=D['rxn']['raiz'];return o
# ---------- radio
@grupo('radio')
def _():
    b=D['rd']=no(None,(0,0,-2000));ma=mat('mesar',(.13,.060,.028),.4,0,.4);cubo((0,0,-.03),(2.6,1.8,.06),ma,b,bv=.01);pp=mat('papr',(.78,.72,.58),.85,0,.06);tt=mat('tintar',(.03,.025,.03),.8);lat=mat('latao',(.62,.42,.14),.28,.95);pr=mat('ebon',(.012,.012,.013),.3);vz=mat('tinr',(.42,.03,.02),.8)
    cubo((.40,.10,.014),(.13,.24,.028),pr,b,bv=.006)
    for x,y in((.355,.02),(.445,.02),(.355,.19),(.445,.19)):cilin((x,y,.036),.011,.018,lat,b)
    for l in(-1,1):cubo((.40+l*.028,.11,.055),(.012,.030,.055),lat,b,bv=.002)
    h=D['tecla']=no(b,(.40,.11,.066));tubo((0,.085,0),(0,-.105,0),.0075,.0065,lat,h);cilin((0,-.105,.016),.024,.014,pr,h,bv=.004);cilin((0,-.105,.004),.010,.016,lat,h)
    # fones
    q=[(-.42+.095*math.cos(a),.27+.095*math.sin(a),.022) for a in np.linspace(-.25,math.pi+.25,17)]
    for a,c_ in zip(q,q[1:]):tubo(a,c_,.007,.007,lat,b,8)
    for p_ in(q[0],q[-1]):cilin((p_[0],p_[1]-.012,.026),.036,.040,pr,b,(math.pi/2,0,0),.006)
    D['pap']=[];g_=np.random.default_rng(9)
    for k in range(6):
        h=no(b);cubo((0,0,0),(.20,.135,.0012),pp,h);z=.0009;texto('MARCONIGRAMA',.0085,tt,h,(0,.056,z),(0,0,0),ex=.0002);cubo((0,.048,z),(.18,.0009,.0003),tt,h);texto('AVISO DE GELO',.0185,vz,h,(0,.026,z),(0,0,0),ex=.0003);cubo((0,.012,z),(.18,.0006,.0003),tt,h);y=.002
        for _q in range(4):
            u=0;w_=.17*(.5 if _q==3 else g_.uniform(.9,1))
            while u<w_-.006:l_=min(g_.uniform(.008,.022),w_-u);cubo((-.085+u+l_/2,y,z),(l_*.9,.0030,.0002),tt,h);u+=l_+.004
            y-=.0125
        texto('14 ABR 1912',.0085,tt,h,(.05,-.056,z),(0,0,0),ex=.0002);D['pap'].append(h)
    for p_,cc,e_,s_ in(((-.5,.5,1.0),(1,.72,.42),20,1.15),((.7,-.7,1.2),(.45,.62,1),5,1.2)):d=bpy.data.lights.new('lr','SPOT');d.color=cc;d.energy=e_;d.spot_size=s_;d.spot_blend=.8;d.shadow_soft_size=.06;o=bpy.data.objects.new('lr',d);S.collection.objects.link(o);o.parent=b;o.location=p_;o.rotation_euler=(Vector(p_)-Vector((0,0,0))).to_track_quat('Z','Y').to_euler()
# ---------- bote descendo com 28 pessoas
@grupo('bote28')
def _():
    b=D['b28']=no(None);o=bote_obj();o.parent=b;g_=np.random.default_rng(4);ls=[];n=0;cs=[mat('ct%d'%k,c_,.95) for k,c_ in enumerate([(.045,.05,.07),(.10,.05,.04),(.07,.065,.055),(.16,.14,.12),(.035,.035,.04),(.12,.09,.06)])];ch=[mat('ch%d'%k,c_,.95) for k,c_ in enumerate([(.02,.02,.022),(.07,.045,.03),(.20,.18,.16),(.05,.06,.09)])]
    lug=[(x,y) for y in(-3.35,-2.35,-1.45,-.55,.55,1.45,2.35,3.35) for x in(-.85,-.28,.28,.85) if abs(x)<.6 or abs(y)<3];lug=lug[:28];assert len(lug)==28
    for k,(x,y) in enumerate(lug):
        x+=g_.uniform(-.05,.05);y+=g_.uniform(-.1,.1);c1=cs[g_.integers(6)];h=1.0+g_.uniform(-.06,.08)
        elip((x,y,.92*h),(.22,.18,.34),c1,b,sg=(14,8));elip((x,y,1.13*h),(.23,.16,.12),c1,b,sg=(14,8));elip((x,y+.02,1.43*h),(.095,.105,.125),PEL,b,sg=(12,8));elip((x,y-.012,1.475*h),(.125,.135,.105),ch[g_.integers(4)],b,sg=(12,8))
        if k%3==0:cilin((x,y,1.475*h),.19,.02,ch[k%4],b,n=16)
        for l in(-1,1):elip((x+l*.19,y+.10,.90*h),(.07,.17,.10),c1,b,sg=(10,6))
    D['corda']=[tubo((0,y,1.0),(0,y,24),.035,.035,MS,b,8) for y in(-3.7,3.7)]
    for l in(-1,1):d=bpy.data.lights.new('fb','AREA');d.color=(1,.80,.55) if l<0 else (.55,.70,1);d.energy=260 if l<0 else 420;d.size=4;o=bpy.data.objects.new('fb',d);S.collection.objects.link(o);o.parent=b;o.location=(l*9,-6,6);o.rotation_euler=(Vector((l*9,-6,6))-Vector((0,0,1))).to_track_quat('Z','Y').to_euler()
@grupo('botesm')
def _():
    D['bm']=[]
    for k in range(9):
        o=bote_obj();D['bm'].append(o)
# ---------- fundo do mar
def TF_(x,y):x=np.asarray(x,float);y=np.asarray(y,float);return 2.2*fbm(x/60,y/60,81,4)+.35*fbm(x/7,y/7,83,4)+3.2*np.exp(-((np.abs(x)-17)/7)**2)*ss(-60,40,y)*ss(150,120,y)+3*np.exp(-(((y-141)/10)**2+(x/22)**2))
@grupo('fundo')
def _():
    are=foscor('areia',(.10,.095,.080),(.22,.205,.17),1,.6,.25);x=np.linspace(-260,260,420);X,Y=np.meshgrid(x,x+30);Z=TF_(X,Y)-4;n=420;i=(np.arange(n-1)[:,None]*n+np.arange(n-1)[None]).ravel();obj('leito',np.stack([X,Y,Z],-1),np.stack([i,i+1,i+n+1,i+n],-1),are)
    fr=foscor('ferrug',(.035,.016,.009),(.20,.080,.032),1,.55,.6);D['ferr']=fr;J=D['des']=navio('t',fr,True,False);J['raiz'].location=(0,0,3.0);J['raiz'].rotation_euler=(math.radians(-4),math.radians(3),0)
    g_=np.random.default_rng(15)
    A=J['proa'];cubo((0,20,13),(25,80,5),fr,A,(0,.02,0),.3);cubo((0,30,17),(23,56,2.6),fr,A,(.02,-.03,0),.3);cubo((3,40,19.4),(9,22,2.2),fr,A,(0,.08,.03),.3)
    for l in(-1,1):
        pts=[(l*(float(meia(y,topo(y)))-.1),y,float(topo(y))) for y in np.linspace(99.5,133.5,14)]
        for a,b in zip(pts,pts[1:]):tubo((a[0],a[1],a[2]+1.0),(b[0],b[1],b[2]+1.0+g_.uniform(-.15,.05)),.09,.09,fr,A,6);tubo(a,(a[0],a[1],a[2]+1.0),.08,.08,fr,A,6)
        tubo((l*4,128,14.4),(l*7.5,123,14.2),.5,.4,fr,A,10);tubo((l*(float(meia(121,9))+.4),121,10),(l*(float(meia(121,4))+.6),121,4.5),.45,.55,fr,A,10);tubo((l*(float(meia(119,4))+.8),119.4,4.8),(l*(float(meia(123,4))+.7),122.8,4.8),.4,.4,fr,A,10)
    # ferrugem escorrida
    v=[];f=[]
    for k in range(1500):
        l=g_.choice([-1,1]);y=g_.uniform(20,133);z1=g_.uniform(-3,float(topo(y))+.2);lg=g_.uniform(.8,4.2);x=l*(float(meia(y,z1))+.08);w=g_.uniform(.05,.22);b0=len(v)
        for q,(zz,ww) in enumerate(((z1,w),(z1-lg*.5,w*.9),(z1-lg,.02))):
            xx=l*(float(meia(y,max(zz,KEEL)))+.10);v+=[(xx+l*ww,y,zz),(xx,y-ww,zz),(xx,y+ww,zz)]
        for q in range(2):
            for j in range(3):f.append((b0+q*3+j,b0+q*3+(j+1)%3,b0+q*3+3+(j+1)%3,b0+q*3+3+j))
    o=obj('esc',v,f,fr);o.parent=A
    for k in range(70):
        a=g_.uniform(0,math.tau);r_=g_.uniform(26,90);x=r_*math.cos(a);y=60+r_*math.sin(a)*1.3
        if abs(x)<22 and -40<y<146:continue
        s=g_.uniform(.3,1.7);cubo((x,y,float(TF_(np.array([x]),np.array([y]))[0])-4+s*.15),(s*g_.uniform(.6,2),s,s*.4),fr,None,tuple(g_.uniform(-.5,.5,3)),.05)
@grupo('lanterna')
def _():d=bpy.data.lights.new('lz','SPOT');d.color=(.72,.90,1);d.spot_size=1.0;d.spot_blend=.9;d.shadow_soft_size=.6;o=bpy.data.objects.new('lz',d);S.collection.objects.link(o);D['lz']=o
@grupo('sub')
def _():
    R0=D['sub']=no(None);R0.rotation_mode='XYZ';am=mat('subb',(.50,.53,.56),.35);ci=mat('subc',(.10,.12,.14),.4,.4);o=loft([(3.0,.06,.06,0),(2.9,.55,.55,0),(2.6,.88,.88,0),(2.0,1.08,1.08,0),(-1.8,1.08,1.08,0),(-2.6,.80,.80,0),(-3.4,.35,.35,0),(-3.6,.05,.05,0)],am,48);o.parent=R0
    cilin((0,2.72,.05),.42,.5,ci,R0,(math.pi/2,0,0),.05);D['vig']=luzmat('vigia',(.75,.90,1),5);cilin((0,2.95,.05),.30,.12,D['vig'],R0,(math.pi/2,0,0),.02);cubo((0,-.4,1.15),(.7,2.6,.35),ci,R0,bv=.1);cubo((0,-2.9,.0),(.08,1.1,2.6),am,R0,bv=.03);cubo((0,-2.9,.0),(2.6,1.1,.08),am,R0,bv=.03)
    for l in(-1,1):
        tubo((l*.75,1.9,-1.35),(l*.75,-2.2,-1.35),.09,.09,ci,R0)
        for y in(1.3,-1.5):tubo((l*.75,y,-1.35),(l*.6,y,-.8),.07,.07,ci,R0)
        cilin((l*1.25,-1.2,.1),.24,.7,ci,R0,(math.pi/2,0,0),.03);cilin((l*.62,2.35,.95),.13,.16,D.setdefault('farol',luzmat('farol',(.85,.95,1),40)),R0,(math.pi/2,0,0),.02)
    D['fs']=[]
    for l in(-1,1):d=bpy.data.lights.new('fs','SPOT');d.color=(.80,.93,1);d.energy=60000;d.spot_size=.85;d.spot_blend=.7;d.shadow_soft_size=.15;o=bpy.data.objects.new('fs',d);S.collection.objects.link(o);o.parent=R0;o.location=(l*.62,2.6,.95);o.rotation_euler=(math.radians(72),0,-l*.12);D['fs'].append(d)
@grupo('vigiaj')
def _():
    # janela redonda do submarino vista de dentro (presa na camera, olhando para -Z)
    P0=D['pv']=no(None);ci=mat('pvin',(.16,.17,.18),.55,.3,.2);ar=mat('pvar',(.32,.33,.34),.3,.9);n=72;v=[];f=[]
    for rr,z in((.235,-.62),(.262,-.60),(.27,-.55),(.50,-.52),(1.5,-.30)):v+=[(rr*math.cos(j*math.tau/n),rr*math.sin(j*math.tau/n),z) for j in range(n)]
    for i in range(4):f+=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for j in range(n)]
    o=obj('pv',v,f,ci);o.parent=P0;bpy.ops.mesh.primitive_torus_add(major_radius=.268,minor_radius=.016,major_segments=72,minor_segments=12,location=(0,0,-.575));o=bpy.context.object;o.data.materials.append(ar);bpy.ops.object.shade_smooth();o.parent=P0
    for j in range(16):a=j*math.tau/16;cilin((.325*math.cos(a),.325*math.sin(a),-.538),.0115,.018,ar,P0,n=6)
    d=bpy.data.lights.new('pvl','POINT');d.color=(1,.78,.52);d.shadow_soft_size=.08;o=bpy.data.objects.new('pvl',d);S.collection.objects.link(o);o.parent=P0;o.location=(.25,.35,.1);D['pvl']=d
@grupo('neve_m')
def _():
    g_=np.random.default_rng(77);D['nvm']=pontos(g_.uniform(-1,1,(5200,3))*[60,60,34],g_.uniform(.02,.055,5200),luzmat('nvm',(.35,.60,.66),.35))
NVM=luzmat('nvm2',(.35,.60,.66),.4)
exec(open(_A+'/planos7.py',encoding='utf8').read())

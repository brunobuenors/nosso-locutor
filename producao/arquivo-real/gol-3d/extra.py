# pecas realistas reutilizaveis do Arquivo Real
from base import *
mat('terra',(.115,.070,.040),.92,.5,1.6,.03);mat('lama',(.060,.040,.026),.35,.5,2.2,.02);mat('mato',(.050,.095,.022),.7,.6,5);mat('mato2',(.110,.115,.035),.75,.5,5);mat('tronco',(.085,.055,.035),.9,.4,5,.02);mat('telha',(.27,.085,.045),.85,.45,3,.02,st=(1,5,1));mat('cas1',(.62,.52,.36),.85,.3,1.2,.006);mat('cas2',(.40,.50,.54),.85,.3,1.2,.006);mat('cas3',(.58,.40,.34),.85,.3,1.2,.006);mat('cas4',(.66,.64,.60),.85,.25,1.2,.006);mat('morro',(.045,.070,.030),.95,.5,.25,.3);mat('pele',(.060,.026,.014),.26,.5,9,.006,coat=.9);mat('olhoc',(.10,.004,.003),.05,.2,coat=1);mat('camisa',(.16,.17,.18),.55,.3,14,.006);mat('calca',(.030,.038,.055),.6,.3,14,.006);mat('pelecor',(.28,.15,.09),.45,.2,8);mat('cabelo',(.010,.008,.007),.35,.3,30,.01);mat('verdem',(.050,.062,.030),.5,.35,2,.003);mat('lonam',(.060,.064,.036),.9,.4,3,.012);mat('chapa',(.55,.58,.62),.24,.12,.8,met=1);mat('cortica',(.36,.21,.10),.95,.4,20,.004);mat('tinta',(.02,.02,.022),.7,0);mat('fita',(.62,.55,.34),.6,.1);mat('plaster',(.50,.47,.41),.9,.25,1.2,.003);mat('placa',(.02,.14,.06),.4,.1);mat('branco',(.82,.82,.80),.5,.03);mat('capad',(.48,.36,.17),.8,.15,6)
emi('janq',(1,.60,.25),5);emi('led2',(.55,1,.80),9);emi('estr',(.8,.9,1),4);emi('olhob',(1,.10,.03),0);emi('postl',(1,.62,.28),40)
def img(n,arq,rough=.85):
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=rough;i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(A+'/telas/'+arq);t.links.new(i.outputs[0],b.inputs['Base Color']);MT[n]=m
def folha(w,h,p,m,rot=(0,0,0),pai=None):
    o=malha('folha',[(-w/2,-h/2,0),(w/2,-h/2,0),(w/2,h/2,0),(-w/2,h/2,0)],[(0,1,2,3)],m);uv=o.data.uv_layers.new()
    for i,q in enumerate(((0,0),(1,0),(1,1),(0,1))):uv.data[i].uv=q
    o.location=p;o.rotation_euler=rot;o.parent=pai;return o
# muro: reboco com tijolo aparente onde o ruido manda
def muro_mat():
    m=mat('muro',(.42,.39,.34),.88,.5,.8,.008,st=(1,1,.5));t=m.node_tree;N=t.nodes.new;L=t.links.new;b=t.nodes['Principled BSDF'];tc=N('ShaderNodeTexCoord');mp=N('ShaderNodeMapping');mp.inputs['Rotation'].default_value=(1.5708,0,0);L(tc.outputs['Object'],mp.inputs[0]);br=N('ShaderNodeTexBrick');br.inputs['Scale'].default_value=1;br.inputs['Brick Width'].default_value=.24;br.inputs['Row Height'].default_value=.085;br.inputs['Mortar Size'].default_value=.010;br.inputs['Color1'].default_value=(.27,.085,.040,1);br.inputs['Color2'].default_value=(.19,.060,.032,1);br.inputs['Mortar'].default_value=(.22,.20,.18,1);L(mp.outputs[0],br.inputs['Vector'])
    n=N('ShaderNodeTexNoise');n.inputs['Scale'].default_value=.55;n.inputs['Detail'].default_value=7;n.inputs['Roughness'].default_value=.6;L(tc.outputs['Object'],n.inputs['Vector']);r=N('ShaderNodeMapRange');r.inputs[1].default_value=.57;r.inputs[2].default_value=.585;L(n.outputs[0],r.inputs[0]);x=N('ShaderNodeMix');x.data_type='RGBA';ant=b.inputs['Base Color'].links[0].from_socket;L(r.outputs[0],x.inputs[0]);L(ant,x.inputs[6]);L(br.outputs[0],x.inputs[7]);L(x.outputs[2],b.inputs['Base Color'])
    bp=N('ShaderNodeBump');bp.inputs['Distance'].default_value=.02;bp.invert=True;L(r.outputs[0],bp.inputs['Height']);L(b.inputs['Normal'].links[0].from_socket,bp.inputs['Normal']);L(bp.outputs[0],b.inputs['Normal'])
muro_mat()
def capim(n,area,m,alt=(.15,.5),evita=None,sem=1,den=None):
    g=random.Random(sem);v=[];f=[]
    for i in range(n):
        x=g.uniform(area[0],area[1]);y=g.uniform(area[2],area[3])
        if evita and evita(x,y):continue
        if den:x+=g.gauss(0,.1);y+=g.gauss(0,.1)
        h=g.uniform(*alt);a=g.uniform(0,6.28);w=g.uniform(.004,.010);c=g.uniform(.05,.5)*h;dx,dy=math.cos(a),math.sin(a);b=len(v)
        for q in range(4):
            k=q/3;ww=w*(1-k*.9);X=x+dx*c*k*k;Y=y+dy*c*k*k;Z=h*(k-.12*k*k);v+=[(X-dy*ww,Y+dx*ww,Z),(X+dy*ww,Y-dx*ww,Z)]
        f+=[(b+2*q,b+2*q+1,b+2*q+3,b+2*q+2) for q in range(3)]
    return malha('capim',v,f,m,True)
def arvore(x,y,e=1,sem=0,fo=2600):
    g=random.Random(sem);barra((x,y,0),(x+.15*e,y,2.2*e),.13*e,'tronco');v=[];f=[];C=[]
    for i in range(7):a=i*.9+g.random();r=g.uniform(.5,1.3)*e;z=g.uniform(2.2,3.9)*e;C.append((x+r*math.cos(a),y+r*math.sin(a),z,g.uniform(.6,1.0)*e));barra((x+.15*e,y,2.0*e),C[-1][:3],.045*e,'tronco')
    for i in range(fo):
        c=g.choice(C);a=g.uniform(0,6.28);b=math.asin(g.uniform(-1,1));r=c[3]*g.random()**.35;p=Vector((c[0]+r*math.cos(a)*math.cos(b),c[1]+r*math.sin(a)*math.cos(b),c[2]+r*math.sin(b)*.75));u=Vector((g.gauss(0,1),g.gauss(0,1),g.gauss(0,1))).normalized()*.10*e;w=u.cross(Vector((g.gauss(0,1),g.gauss(0,1),g.gauss(0,1)))).normalized()*.055*e;k=len(v);v+=[p-u,p+w,p+u,p-w];f.append((k,k+1,k+2,k+3))
    return malha('copa',v,f,'folha')
def corpo(caps,m,vox=.016,suave=6,pai=None):
    """une capsulas (a,b,ra,rb) numa malha organica so"""
    v=[];f=[]
    for a,b,ra,rb in caps:
        a=Vector(a);b=Vector(b);d=b-a;L_0=d.length;q=d.to_track_quat('Z','Y') if L_0>1e-5 else Vector((0,0,1)).to_track_quat('Z','Y');P=[(ra*math.sin(t),-ra*math.cos(t)) for t in[i*math.pi/16 for i in range(9)]]+[(rb*math.cos(t),L_0+rb*math.sin(t)) for t in[i*math.pi/16 for i in range(9)]];k=len(v);n=20
        for r,z in P:v+=[tuple(a+q@Vector((max(r,.0005)*math.cos(j*math.tau/n),max(r,.0005)*math.sin(j*math.tau/n),z))) for j in range(n)]
        f+=[(k+i*n+j,k+i*n+(j+1)%n,k+(i+1)*n+(j+1)%n,k+(i+1)*n+j) for i in range(len(P)-1) for j in range(n)];f+=[tuple(k+j for j in range(n))[::-1],tuple(k+(len(P)-1)*n+j for j in range(n))]
    o=malha('corpo',v,f,m,True);o.parent=pai;r=o.modifiers.new('r','REMESH');r.mode='VOXEL';r.voxel_size=vox;r.use_smooth_shade=True;s=o.modifiers.new('s','SMOOTH');s.factor=.6;s.iterations=suave;return o
def casa(x,y,w,d,h,c,rz=0,jan='vidro'):
    R=no((x,y,0),(0,0,rz));cx((w,d,h),(0,0,h/2),c,pai=R);t=.30;o=malha('telh',[(-w/2-.25,-d/2-.3,h-.02),(w/2+.25,-d/2-.3,h-.02),(w/2+.25,d/2+.3,h-.02),(-w/2-.25,d/2+.3,h-.02),(-w/2-.25,0,h+d*t),(w/2+.25,0,h+d*t)],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5),(0,3,2,1)],'telha');o.parent=R
    cx((.8,.05,1.95),(-w*.20,-d/2-.01,.98),'tronco',pai=R)
    for s in((w*.24,) if w<6 else(w*.12,w*.36)):cx((1.15,.06,1.0),(s,-d/2-.01,1.5),'caixilho',pai=R);cx((1.0,.07,.85),(s,-d/2-.02,1.5),jan,pai=R);cx((.04,.08,.85),(s,-d/2-.03,1.5),'caixilho',pai=R)
def aplica():
    dg=bpy.context.evaluated_depsgraph_get()
    for o in list(bpy.data.objects):
        if o.type=='MESH' and any(q.type=='REMESH' for q in o.modifiers):
            me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));o.modifiers.clear();o.data=me
            for q in me.polygons:q.use_smooth=True
def noite_(f=1.,c=(.012,.022,.052),es=.20):ceu(c,f);sol(es,(.45,.62,1),(-.5,-.7,.9))
def raios(u,ts):return sum(math.exp(-max(0,u-t)*8)*(u>=t)*(.6+.4*math.sin(u*70)) for t in ts)
def linhas(R,w,h,z,n,g,m='tinta',alt=.0022,rec=.0):
    for i in range(n):
        x=-w/2;y=h/2-i*(h/max(1,n-1));lim=w/2 if (i+1)%5 else w*.1
        while x<lim-.003:l=min(g.uniform(.006,.022),lim-x);cx((l,alt,.0003),(x+l/2,y,z),m,pai=R);x+=l+.004
def zera(ls):
    for l in ls:L_(l,0)

mat('reboco2',(.30,.33,.36),.85,.4,.9,.01,st=(1,1,.35))
emi('jan',(1,.62,.26),9);emi('jan2',(1,.72,.42),.3);emi('azulada',(.35,.55,1),.3)
for n_,c_ in(('m1',(.42,.05,.07)),('m2',(.05,.13,.30)),('m4',(.30,.12,.32)),('rosa',(.75,.25,.32))):mat(n_,c_,.75,.25,8,.002)
def predio(x0,y0,larg,and_,mr,esp=False,sem=1):
    g=random.Random(sem);h=and_*2.9+.8;cx((larg,9,h),(x0,y0+4.5,h/2),mr)
    nb=int(larg/3);ox=x0-nb*1.5+1.5
    for a in range(and_+1):cx((larg+.1,.10,.14),(x0,y0-.03,a*2.9+.35),'concreto')
    for i in range(nb+1):cx((.14,.08,h),(x0-nb*1.5+i*3,y0-.02,h/2),'concreto')
    for a in range(and_):
        for i in range(nb):
            x=ox+i*3;z=a*2.9+1.85+.9*0+.0;z=a*2.9+1.95
            if (i%4)==3:
                for r in range(6):
                    for c in range(4):cx((.30,.10,.05),(x-.6+c*.4,y0-.06,z-.75+r*.30),'concreto');cx((.05,.10,.30),(x-.8+c*.4,y0-.06,z-.6+r*.30),'concreto')
                cx((1.6,.03,1.9),(x,y0-.01,z),'vidro');continue
            eh=esp and a==2 and i==nb//2
            w=1.5;q=1.25;r=g.random();m='jan' if eh else 'jan2' if r<.10 else 'azulada' if r<.15 else 'vidro'
            cx((w,.02,q),(x,y0-.012,z),m)
            for s in(-1,1):cx((.07,.16,q+.14),(x+s*(w/2+.03),y0-.07,z),'caixilho');cx((w+.14,.16,.07),(x,y0-.07,z+s*(q/2+.03)),'caixilho')
            cx((.05,.09,q),(x,y0-.05,z),'caixilho');cx((w+.35,.26,.07),(x,y0-.12,z-q/2-.10),'concreto')
            if eh:
                for c in range(9):cx((.05+.03*(c%3),.012,q),(x-.70+c*.045*(1 if c<5 else 1)+(0 if c<5 else .97),y0-.03,z),'cortina')
            elif g.random()<.3 and m=='vidro':cx((w*g.choice((.35,.5)),.01,q),(x+g.choice((-.35,.35)),y0-.026,z),'cortina')
            if g.random()<.22:cx((.7,.34,.45),(x+.3,y0-.2,z-1.05),'caixilho',.02)
            if g.random()<.3 and a>0 and not eh:
                barra((x-.7,y0-.5,z-.75),(x+.7,y0-.5,z-.75),.012,'ferro')
                for c in range(3):cx((.32,.015,.5+.2*g.random()),(x-.45+c*.45,y0-.5,z-1.05),g.choice(('m1','m2','papel','m4','rosa')),0)
    cx((3,3,1.6),(x0+larg*.2,y0+4,h+.8),'concreto');barra((x0-larg*.3,y0+2,h),(x0-larg*.3,y0+2,h+2.6),.03,'ferro')
def filmadora(p,al,h=1.55,led=True):
    d=Vector(al)-Vector(p);rz=math.atan2(d.y,d.x);R=no((p[0],p[1],0),(0,0,rz))
    for i in range(3):a=i*2.094+.5;barra((0,0,h-.15),(.48*math.cos(a),.48*math.sin(a),.02),.018,'ferro',R);barra((.24*math.cos(a),.24*math.sin(a),h*.47),(0,0,h*.42),.010,'ferro',R)
    cil(.05,.16,(0,0,h-.10),'preto',pai=R);K=no((0,0,h+.14),(0,-math.atan2(al[2]-h,math.hypot(d.x,d.y)),0),R);cx((.46,.15,.20),(-.05,0,0),'preto',.02,pai=K);cil(.060,.20,(.27,0,.01),'preto',(0,1.5708,0),K);cil(.082,.10,(.40,0,.01),'preto',(0,1.5708,0),K);cil(.066,.01,(.452,0,.01),'vidro',(0,1.5708,0),K);cx((.24,.03,.03),(-.02,0,.17),'preto',.01,pai=K);cx((.03,.03,.07),(.08,0,.13),'preto',pai=K);cx((.03,.03,.07),(-.12,0,.13),'preto',pai=K);cx((.16,.07,.07),(.05,.12,.06),'preto',.01,pai=K);barra((-.1,-.05,-.12),(-.55,-.10,-.30),.011,'preto',K)
    cx((.05,.17,.11),(.10,0,.24),'preto',.008,pai=K);cx((.008,.15,.09),(.128,0,.24),'painel',pai=K)
    if led:cx((.02,.03,.02),(-.285,.03,.06),'led',pai=K);cx((.012,.10,.075),(-.285,-.02,-.01),'visor',pai=K)
    return K

# ---- aviacao
mat('branca',(.74,.75,.76),.22,.05,.6,coat=.6);mat('cinzaa',(.36,.37,.39),.35,.1,.6,coat=.3);mat('bordo',(.60,.60,.62),.18,.08,.6,met=1);mat('faixaa',(.55,.12,.03),.25,.08,.6,coat=.6);mat('faixab',(.05,.10,.22),.25,.08,.6,coat=.6);mat('janav',(.02,.025,.03),.08,.1);mat('nuvemm',(.86,.87,.90),1,.04,.01);mat('copam',(.030,.070,.018),.9,.55,.35,.05);mat('copam2',(.055,.095,.025),.9,.5,.4,.05);mat('chaom',(.020,.032,.012),1,.5,.1)
emi('navv',(1,.03,.02),20);emi('navg',(.05,1,.25),20);emi('navb',(1,1,1),0);emi('rastro',(1,1,1),.9)
from mathutils import noise as NZ
def asa(R,raiz,ponta,cr,cp,esp,m,winglet=0,d=0):
    """asa trapezoidal com perfil; raiz/ponta = bordo de ataque (x,y,z)"""
    P=[(0,0),(.04,.42),(.14,.80),(.32,1),(.60,.72),(1,.02),(.60,-.30),(.30,-.42),(.10,-.36),(.02,-.20)];v=[];f=[];S_=[(raiz,cr,esp,0),(ponta,cp,esp*.62,0)]
    if winglet:
        s=1 if ponta[1]>raiz[1] else -1;S_+=[((ponta[0]-cp*.10,ponta[1]+s*winglet*.10,ponta[2]+winglet*.14),cp*.92,esp*.5,1),((ponta[0]-cp*.85,ponta[1]+s*winglet*.34,ponta[2]+winglet),cp*.40,esp*.4,1)]
    n=len(P)
    for (x,y,z),c,e,vt in S_:
        for a,b in P:v.append((x-a*c,y+(b*c*e*(-1 if y>0 else 1)*.9 if vt else 0),z+(0 if vt else b*c*e)))
    for i in range(len(S_)-1):
        for j in range(n):f.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
    f.append(tuple(range(n))[::-1]);f.append(tuple(range((len(S_)-1)*n,len(S_)*n)));o=malha('asa',v,f,m,True);o.parent=R;q=o.modifiers.new('e','EDGE_SPLIT');q.split_angle=.6;return o
def deriva(R,x,z,cr,cp,h,sw,esp,m):
    P=[(0,0),(.05,.5),(.25,1),(.6,.7),(1,0),(.6,-.7),(.25,-1),(.05,-.5)];v=[]
    for xx,c,zz in((x,cr,z),(x-sw,cp,z+h)):v+=[(xx-a*c,b*c*esp,zz) for a,b in P]
    n=8;o=malha('der',v,[(j,(j+1)%n,n+(j+1)%n,n+j) for j in range(n)]+[tuple(range(n))[::-1],tuple(range(n,2*n))],m,True);o.parent=R;q=o.modifiers.new('e','EDGE_SPLIT');q.split_angle=.6
def motorj(R,x,y,z,r,L,m='branca'):
    k=no((x,y,z),(0,1.5708,0),pai=R);rev([(r*.80,-L*.02),(r,.0),(r*1.06,-L*.25),(r*.98,-L*.62),(r*.70,-L),(r*.64,-L*.98),(r*.60,-L*.5)],(0,0,0),m,pai=k,n=40);rev([(r*.94,-.01),(r*.99,.02),(r*1.01,-L*.06)],(0,0,0),'bordo',pai=k,n=40);cil(r*.80,.02,(0,0,-L*.16),'preto',pai=k,n=40);rev([(.01,-L*.02),(r*.14,-L*.08),(r*.24,-L*.16)],(0,0,0),'cinzaa',pai=k,n=24);[cx((.02,r*.66,.05),(0,0,0),'cinzaa',0,(0,0,0),no((0,0,-L*.14),(0,0,j*math.tau/18),pai=no((0,0,0),pai=k))) for j in range(0)];rev([(r*.42,-L*.80),(r*.34,-L*1.12),(.02,-L*1.28)],(0,0,0),'cinzaa',pai=k,n=28)
def fuselagem(R,perf,m,jan,zj,cj,esc=1,porta_=()):
    """perf: [(x,raio,zcentro)] do nariz para a cauda"""
    n=48;v=[];f=[]
    for x,r,zc in perf:v+=[(x,r*math.cos(j*math.tau/n),zc+r*math.sin(j*math.tau/n)*1.04) for j in range(n)]
    for i in range(len(perf)-1):
        for j in range(n):f.append((i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n))
    f.append(tuple(range(n)));f.append(tuple(range((len(perf)-1)*n,len(perf)*n))[::-1]);o=malha('fus',v,f,m,True);o.parent=R;q=o.modifiers.new('e','EDGE_SPLIT');q.split_angle=.9
    a,b,p,r,tx,tz=jan;th=math.asin(min(.95,zj/(r*1.04)))
    for s in(-1,1):
        for i in range(int((a-b)/p)+1):
            y=s*(r*math.cos(th)+.004);cx((tx,.02,tz),(a-i*p,y,cj+zj),'janav',min(tx,tz)*.30,(-s*th,0,0),R,2)
def nuvens(w,d,esc,alt,z,sem=0,n=150,cy=0):
    v=[];f=[]
    for i in range(n+1):
        for j in range(n+1):
            x=-w/2+w*i/n;y=cy-d/2+d*j/n;h=NZ.fractal(Vector((x/esc+sem,y/esc,sem*.7)),.9,2.1,6);h2=NZ.turbulence(Vector((x/esc*3.1,y/esc*3.1,sem)),4,False);v.append((x,y,z+alt*(h*.9+h2*.42)))
    for i in range(n):
        for j in range(n):a=i*(n+1)+j;f.append((a,a+n+1,a+n+2,a+1))
    return malha('nuv',v,f,'nuvemm',True)
def mata(w,d,n,esc=1,z=0,sem=1,cy=0,evita=None):
    """copa de floresta: poucas malhas repetidas milhares de vezes"""
    g=random.Random(sem);cx((w*1.6,d*1.6,.2),(0,cy,z-.1),'chaom');M=[]
    for q in range(7):
        v=[];f=[];nu=14;nv=8
        for i in range(nv+1):
            for j in range(nu):t=.5*math.pi*(i/nv)*1.25;a=j*math.tau/nu;p=Vector((math.sin(t)*math.cos(a),math.sin(t)*math.sin(a),math.cos(t)));r=1+.34*NZ.fractal(p*2.3+Vector((q*7,0,0)),.8,2.2,4)+.12*NZ.noise(p*9+Vector((q,0,0)));v.append(tuple(p*r))
        for i in range(nv):
            for j in range(nu):f.append((i*nu+j,i*nu+(j+1)%nu,(i+1)*nu+(j+1)%nu,(i+1)*nu+j))
        o=malha('copa',v,f,'copam' if q%2 else 'copam2',True);o.location=(0,-9999,0);M.append(o.data)
    for i in range(n):
        x=g.uniform(-w/2,w/2);y=cy+g.uniform(-d/2,d/2)
        if evita and evita(x,y):continue
        s=esc*g.uniform(.7,1.6);o=add(bpy.data.objects.new('cp',g.choice(M)));o.location=(x,y,z+s*g.uniform(.2,.9)+1.5*esc*NZ.noise(Vector((x/(14*esc),y/(14*esc),sem))));o.scale=(s,s,s*g.uniform(.7,1.15));o.rotation_euler=(0,0,g.uniform(0,6.28))
def boeing(n='BO'):
    R=no((0,0,0),n=n);W=(18.6,.05,-.35);r=1.88
    fuselagem(R,[(18.6,.02,-.35),(18.45,.32,-.33),(18.0,.72,-.26),(17.2,1.14,-.14),(16.2,1.50,-.04),(14.8,1.78,0),(13.2,1.88,0),(-7,1.88,0),(-10,1.72,.14),(-13,1.34,.48),(-16,.84,.92),(-18.2,.42,1.22),(-19.0,.16,1.32)],'branca',(12.6,-9.5,.52,1.88,.24,.36),.38,0)
    for s in(-1,1):
        asa(R,(4.4,s*1.3,-1.05),(-3.6,s*16.4,.35),6.8,1.55,.11,'cinzaa',2.3);motorj(R,5.4,s*4.9,-1.75,.98,3.7);asa(R,(-12.9,s*.5,.85),(-16.4,s*6.9,1.35),3.6,1.25,.09,'cinzaa');cx((.10,.10,.10),(-3.8,s*16.5,.4),'navv' if s>0 else 'navg',.03,pai=R);cx((.7,.02,.30),(16.5,s*1.08,.55),'janav',.05,(0,.35,s*-.42),R)
    cx((.55,1.3,.02),(16.95,0,.98),'janav',.05,(0,.72,0),R);deriva(R,-10.9,1.55,5.8,2.0,6.0,4.6,.05,'faixaa');return R
def jato(n='JT',quebrado=False):
    R=no((0,0,0),n=n)
    fuselagem(R,[(13.2,.02,-.25),(13.05,.20,-.24),(12.6,.48,-.18),(11.8,.80,-.08),(10.8,1.02,0),(9.6,1.13,0),(-4,1.13,0),(-7,1.02,.10),(-10,.66,.38),(-12.2,.30,.60),(-13.1,.06,.68)],'branca',(8.0,-2.8,1.05,1.13,.30,.44),.24,0)
    for s in(-1,1):
        asa(R,(1.2,s*.8,-.72),(-4.0,s*9.9,-.05),4.6,1.25,.11,'cinzaa',0 if quebrado and s<0 else 1.35);motorj(R,-4.2,s*1.95,.45,.66,3.6);cx((1.2,.7,.16),(-5.6,s*1.35,.42),'branca',.05,pai=R);asa(R,(-12.4,s*.05,4.25),(-14.2,s*3.9,4.15),1.9,1.05,.09,'cinzaa');cx((.08,.08,.08),(-4.2,s*9.95,0),'navv' if s>0 else 'navg',.02,pai=R);cx((.6,.02,.26),(11.2,s*.72,.44),'janav',.05,(0,.45,s*-.45),R)
    cx((.5,.9,.02),(11.55,0,.72),'janav',.05,(0,.80,0),R);deriva(R,-8.2,.85,4.6,2.6,3.5,4.0,.05,'faixab');cx((9,.02,.10),(2,-1.135,-.28),'faixab',0,(.25,0,0),R);cx((9,.02,.10),(2,1.135,-.28),'faixab',0,(-.25,0,0),R);return R
# ------------------------------------------------ chao visto de cima (floresta ou interior) + nuvens soltas, com neblina de distancia
def _dist(t,sh,cor,d0,d1,mx=1.):
    N=t.nodes.new;L=t.links.new;cd=N('ShaderNodeCameraData');k=N('ShaderNodeMapRange');k.interpolation_type='SMOOTHSTEP';k.inputs[1].default_value=d0;k.inputs[2].default_value=d1;k.inputs[4].default_value=mx;L(cd.outputs['View Distance'],k.inputs[0]);e=N('ShaderNodeEmission');e.inputs[0].default_value=(*cor,1);e.inputs[1].default_value=1;e.name='NEBL';m=N('ShaderNodeMixShader');L(k.outputs[0],m.inputs[0]);L(sh,m.inputs[1]);L(e.outputs[0],m.inputs[2]);o=next(q for q in t.nodes if q.type=='OUTPUT_MATERIAL');L(m.outputs[0],o.inputs['Surface'])
def neblina(cor,f=1.):
    for m in MT.values():
        q=m.node_tree.nodes.get('NEBL') if m.node_tree else None
        if q:q.inputs[0].default_value=(*cor,1);q.inputs[1].default_value=f
def _rampa(t,f,cs):
    r=t.nodes.new('ShaderNodeValToRGB');r.color_ramp.interpolation='LINEAR'
    while len(r.color_ramp.elements)<len(cs):r.color_ramp.elements.new(.5)
    for e,(p,c) in zip(r.color_ramp.elements,cs):e.position=p;e.color=(*c,1)
    t.links.new(f,r.inputs[0]);return r
def chao_aereo(tipo,z=-800,lado=1400000,neb=(.62,.66,.70),d0=900,d1=12000):
    CD.clip_end=700000
    m=bpy.data.materials.new('aer_'+tipo);m.use_nodes=True;t=m.node_tree;N=t.nodes.new;L=t.links.new;b=t.nodes['Principled BSDF'];tc=N('ShaderNodeTexCoord');MT['aer_'+tipo]=m
    def nz_(e,d=6,r=.6):x=N('ShaderNodeTexNoise');x.inputs['Scale'].default_value=e;x.inputs['Detail'].default_value=d;x.inputs['Roughness'].default_value=r;L(tc.outputs['Object'],x.inputs['Vector']);return x.outputs[0]
    def vo(e,feat='F1',vec=None):x=N('ShaderNodeTexVoronoi');x.feature=feat;x.inputs['Scale'].default_value=e;L(vec or tc.outputs['Object'],x.inputs['Vector']);return x
    b.inputs['Roughness'].default_value=.95;b.inputs['Specular IOR Level'].default_value=.12
    if tipo=='mata':
        v=vo(.16);q=_rampa(t,nz_(.006,5),((.30,(.022,.058,.018)),(.55,(.040,.098,.026)),(.75,(.080,.140,.036))));w=_rampa(t,v.outputs['Distance'],((.0,(1.5,1.55,1.3)),(.55,(.75,.78,.72)),(1.0,(.16,.20,.20))));mx=N('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1;L(q.outputs[0],mx.inputs[6]);L(w.outputs[0],mx.inputs[7]);L(mx.outputs[2],b.inputs['Base Color'])
        bp=N('ShaderNodeBump');bp.inputs['Distance'].default_value=5;bp.inputs['Strength'].default_value=.9;bp.invert=True;L(v.outputs['Distance'],bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal'])
    else:
        # talhoes de lavoura, estradas de terra claras e manchas de mata
        dz=N('ShaderNodeVectorMath');dz.operation='ADD';nv=N('ShaderNodeTexNoise');nv.inputs['Scale'].default_value=.004;L(tc.outputs['Object'],nv.inputs['Vector']);ms=N('ShaderNodeVectorMath');ms.operation='SCALE';ms.inputs[3].default_value=90;L(nv.outputs['Color'],ms.inputs[0]);L(tc.outputs['Object'],dz.inputs[0]);L(ms.outputs[0],dz.inputs[1])
        v=vo(.0062,'F1',dz.outputs[0]);sp=N('ShaderNodeSeparateColor');L(v.outputs['Color'],sp.inputs[0]);q=_rampa(t,sp.outputs[0],((.0,(.045,.085,.022)),(.25,(.075,.115,.030)),(.45,(.150,.085,.045)),(.62,(.050,.095,.028)),(.80,(.210,.180,.090)),(1.0,(.028,.060,.018))));q.color_ramp.interpolation='CONSTANT'
        ed=vo(.0062,'DISTANCE_TO_EDGE',dz.outputs[0]);er=_rampa(t,ed.outputs['Distance'],((.0,(1,1,1)),(.008,(1,1,1)),(.013,(0,0,0))));mx=N('ShaderNodeMix');mx.data_type='RGBA';L(er.outputs[0],mx.inputs[0]);L(q.outputs[0],mx.inputs[6]);mx.inputs[7].default_value=(.33,.24,.17,1)
        mt_=_rampa(t,nz_(.0045,7,.65),((.55,(0,0,0)),(.60,(1,1,1))));m2=N('ShaderNodeMix');m2.data_type='RGBA';L(mt_.outputs[0],m2.inputs[0]);L(mx.outputs[2],m2.inputs[6]);cv=vo(.11);cr=_rampa(t,cv.outputs['Distance'],((.0,(.050,.090,.030)),(1.0,(.008,.020,.006))));L(cr.outputs[0],m2.inputs[7]);fz=_rampa(t,nz_(.05,8,.7),((.25,(.72,.72,.72)),(.75,(1.25,1.25,1.25))));m3=N('ShaderNodeMix');m3.data_type='RGBA';m3.blend_type='MULTIPLY';m3.inputs[0].default_value=1;L(m2.outputs[2],m3.inputs[6]);L(fz.outputs[0],m3.inputs[7]);L(m3.outputs[2],b.inputs['Base Color'])
    _dist(t,b.outputs[0],neb,d0,d1);h=lado/2;o=malha('chaoaer',[(-h,-h,z),(h,-h,z),(h,h,z),(-h,h,z)],[(0,1,2,3)],'aer_'+tipo);return o
def rio(pts,larg,z=-798,neb=(.62,.66,.70),d0=900,d1=12000,cor=(.20,.150,.085),sem=0):
    """rio sinuoso: pts = pontos de controle; a agua reflete o ceu"""
    if 'rioa' not in MT:
        m=bpy.data.materials.new('rioa');m.use_nodes=True;t=m.node_tree;b=t.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*cor,1);b.inputs['Roughness'].default_value=.30;b.inputs['Specular IOR Level'].default_value=.35;MT['rioa']=m;_dist(t,b.outputs[0],neb,d0,d1)
        mat('praia',(.060,.075,.030),.95,.3,.02);_dist(MT['praia'].node_tree,MT['praia'].node_tree.nodes['Principled BSDF'].outputs[0],neb,d0,d1)
    P=[Vector((*p,0)) for p in pts];C_=[]
    for i in range(len(P)-1):
        a=P[max(0,i-1)];b_=P[i];c=P[i+1];d=P[min(len(P)-1,i+2)]
        for k in range(24):q=k/24;C_.append(.5*((2*b_)+(c-a)*q+(2*a-5*b_+4*c-d)*q*q+(3*b_-a-3*c+d)*q**3))
    for mt_,f,dz in(('praia',1.14,0),('rioa',1,.6)):
        v=[];fc=[]
        for i,p in enumerate(C_):
            d=(C_[min(i+1,len(C_)-1)]-C_[max(i-1,0)]).normalized();n=Vector((-d.y,d.x,0));w=larg/2*(f-1)+larg/2*(1+.55*NZ.noise(Vector((i*.17,sem,0)))+.22*NZ.noise(Vector((i*.61,sem,0))));w2=larg/2*(f-1)+larg/2*(1+.55*NZ.noise(Vector((i*.15,sem+9,0)))+.22*NZ.noise(Vector((i*.57,sem+9,0))));v+=[(*(p+n*w).xy,z+dz),(*(p-n*w2).xy,z+dz)]
        for i in range(len(C_)-1):fc.append((2*i,2*i+2,2*i+3,2*i+1))
        malha('rio',v,fc,mt_)
_CUM=[]
def cumulos(n,area,z,tam,sem=1,neb=(.62,.66,.70),d0=900,d1=9000,evita=None,cy=0,tom=(.86,.87,.90)):
    """nuvens soltas: base chata e topo fofo; nao cobrem o chao"""
    if 'cumu' not in MT:
        mat('cumu',tom,1,.02,.01,sub=.0);b=MT['cumu'].node_tree.nodes['Principled BSDF'];b.inputs['Specular IOR Level'].default_value=0;b.inputs['Emission Color'].default_value=(.70,.78,.92,1);b.inputs['Emission Strength'].default_value=.16;t=MT['cumu'].node_tree;lw=t.nodes.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.34;mr=t.nodes.new('ShaderNodeMapRange');mr.interpolation_type='SMOOTHSTEP';mr.inputs[1].default_value=.12;mr.inputs[2].default_value=.80;t.links.new(lw.outputs['Facing'],mr.inputs[0]);tp=t.nodes.new('ShaderNodeBsdfTransparent');mx=t.nodes.new('ShaderNodeMixShader');t.links.new(mr.outputs[0],mx.inputs[0]);t.links.new(b.outputs[0],mx.inputs[1]);t.links.new(tp.outputs[0],mx.inputs[2]);_dist(t,mx.outputs[0],neb,d0,d1);nb=next(x for x in t.nodes if x.name=='NEBL');ms_=next(x for x in t.nodes if x.type=='MIX_SHADER' and x!=mx);t.links.new(mx.outputs[0],ms_.inputs[1]);ad=t.nodes.new('ShaderNodeMixShader');t.links.new(mr.outputs[0],ad.inputs[0]);t.links.new(ms_.outputs[0],ad.inputs[1]);t.links.new(tp.outputs[0],ad.inputs[2]);t.links.new(ad.outputs[0],next(x for x in t.nodes if x.type=='OUTPUT_MATERIAL').inputs['Surface']);t.links.new(b.outputs[0],ms_.inputs[1])
        for q in range(6):
            g=random.Random(70+q);bolas=[(Vector((x,y,h*max(.1,1-(x/.95)**2-(y/.7)**2)*.62)),g.uniform(.10,.20)+.14*max(0,1-abs(x)-abs(y))) for x,y,h in[(max(-.9,min(.9,g.gauss(0,.40))),max(-.6,min(.6,g.gauss(0,.27))),g.random()**.5) for _ in range(46)]];mb=bpy.data.metaballs.new('mb');mb.resolution=.045;mb.render_resolution=.045;mb.threshold=.28;ob=bpy.data.objects.new('mb%d'%q,mb);COL.objects.link(ob)
            for p,r in bolas:e=mb.elements.new();e.co=p;e.radius=r*1.55
            bpy.context.view_layer.update();me=bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(ob)
            for v in me.vertices:
                p=v.co.copy();k=.050*NZ.fractal(p*4+Vector((q*9,0,0)),1.0,2.0,3)+.016*NZ.noise(p*15);v.co=p+v.normal*k;v.co.z=max(-.03+.03*NZ.noise(p*5),v.co.z)
            for f in me.polygons:f.use_smooth=True
            me.materials.clear();me.materials.append(MT['cumu']);_CUM.append(me)
    g=random.Random(sem);R_=[]
    for i in range(n):
        x=g.uniform(-area/2,area/2);y=cy+g.uniform(-area/2,area/2)
        if evita and evita(x,y):continue
        s=tam*g.uniform(.45,1.5);o=add(bpy.data.objects.new('cumulo',g.choice(_CUM)));o.location=(x,y,z+g.uniform(-.1,.1)*tam);o.scale=(s*g.uniform(.9,1.5),s,s*g.uniform(.55,.95));o.rotation_euler=(0,0,g.uniform(0,6.28));R_.append(o)
    return R_

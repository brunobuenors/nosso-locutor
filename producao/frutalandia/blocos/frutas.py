# uso: python frutas.py W H SPP frames|lista_de_segundos(s1.5,s3) saida
import bpy,math,json,os,sys,time
from mathutils import Vector
W,H,SPP=map(int,sys.argv[1:4]);ARG=sys.argv[4];OUT=sys.argv[5];A=os.path.dirname(os.path.abspath(__file__));T=json.load(open(A+'/fala.json'))
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;C=S.cycles;S.render.engine='CYCLES';C.samples=SPP;C.use_denoising=True;C.denoiser='OPENIMAGEDENOISE';C.max_bounces=6;C.sample_clamp_indirect=4
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=-.12
def hx(h):return tuple(((int(h[i:i+2],16)/255)**2.2) for i in(0,2,4))+(1,)
def mat(n,h,r=.45,sub=0,coat=.15,em=0):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=hx(h);b.inputs['Roughness'].default_value=r;b.inputs['Coat Weight'].default_value=coat;b.inputs['Subsurface Weight'].default_value=sub;b.inputs['Subsurface Radius'].default_value=(.1,.05,.03)
    if em:b.inputs['Emission Color'].default_value=hx(h);b.inputs['Emission Strength'].default_value=em
    return m
M={k:mat(k,*v) for k,v in dict(ver=('E0202E',.32,.1,.4),sem=('FFD97A',),fol=('2FA043',.5),fol2=('1F7F38',.5),ama=('F6B21B',.4,.1,.2),ama2=('D98A10',.45),azul=('2C7BE5',.7),lil=('A05CE0',.7),lil2=('FFFFFF',.7),jea=('27406B',.8),ten=('F4F4F4',.5),olho=('FFFFFF',.15,0,.6),pup=('0B0807',.75,0,0),boca=('4A0E14',.5),lin=('F0667A',.4),sof=('18A79B',.85,0,0),sof2=('118178',.85,0,0),alm=('FF9F43',.85,0,0),par=('FFD9B8',.9,0,0),par2=('FFC79C',.9,0,0),chao=('B87445',.4),tap=('F7EBDD',.95,0,0),tap2=('F27C6B',.95,0,0),mad=('8A5230',.45),ceu=('9BD8FF',.9,0,0,2.2),bra=('FFFFFF',.5),lamp=('FFE3A8',.6,0,0,5),vaso=('E86A4A',.6),cel=('1B1B22',.25,0,.6),tela=('BFE6FF',.3,0,0,1.6),blu=('FF8FB0',.6)).items()}
COL=S.collection
def vazio(n,p=(0,0,0),pai=None):
    o=bpy.data.objects.new(n,None);COL.objects.link(o);o.location=p;o.parent=pai;return o
def cx(s,p,m,pai=None,b=.04,rot=(0,0,0),taper=None,seg=4):
    x,y,z=(q/2 for q in s);v=[(i*x,j*y,k*z) for k in(-1,1) for j in(-1,1) for i in(-1,1)]
    if taper:v=[(a*(taper if c<0 else 1),b_*((taper+1)/2 if c<0 else 1) ,c) for a,b_,c in v]
    f=[(0,2,3,1),(4,5,7,6),(0,1,5,4),(2,6,7,3),(0,4,6,2),(1,3,7,5)];me=bpy.data.meshes.new('b');me.from_pydata(v,[],f);o=bpy.data.objects.new('b',me);COL.objects.link(o);me.materials.append(M[m]);o.location=p;o.rotation_euler=rot;o.parent=pai
    if b:
        q=o.modifiers.new('b','BEVEL');q.width=min(b,min(s)*.45);q.segments=seg;q.limit_method='NONE'
    for q in me.polygons:q.use_smooth=True
    if b:o.modifiers.new('w','WEIGHTED_NORMAL')
    return o
# ------------------------------------------------ sala
cx((14,10,.2),(0,0,-.1),'chao',b=0)
for i in range(-7,8):cx((.02,10,.01),(i*.9,0,.003),'mad',b=0)
cx((14,.2,9),(0,2.0,4.5),'par',b=0);cx((14,.06,.3),(0,1.88,.15),'bra');cx((14,.05,.10),(0,1.88,1.55),'bra',b=.02)
for i in range(-16,17,2):cx((.42,.02,1.3),(i*.42,1.89,.9),'par2',b=0)
cx((5.6,3.4,.05),(0,-1.5,.03),'tap',b=.02);cx((4.9,2.7,.05),(0,-1.5,.045),'tap2',b=.02);cx((4.4,2.2,.05),(0,-1.5,.06),'tap',b=.02)
# sofa
cx((4.5,1.5,.45),(0,.75,.45),'sof2',b=.1);cx((4.5,.5,1.5),(0,1.45,1.15),'sof2',b=.14)
for s in(-1,1):cx((.5,1.6,1.15),(s*2.2,.7,.72),'sof',b=.16);cx((1.92,1.25,.34),(s*.97,.55,.80),'sof',b=.12);cx((1.9,.34,1.0),(s*.97,1.15,1.45),'sof',b=.14,rot=(-.12,0,0));[cx((.14,.14,.22),(s*2.1,y,.11),'mad') for y in(.1,1.3)]
cx((.75,.24,.75),(1.72,.72,1.33),'alm',b=.1,rot=(-.25,.12,-.18));cx((.75,.24,.75),(-1.72,.72,1.33),'blu',b=.1,rot=(-.25,-.12,.18))
# janela, quadros, luminaria, planta
cx((1.9,.10,2.3),(-1.35,1.90,4.15),'bra',b=.03);cx((1.64,.06,2.04),(-1.35,1.84,4.15),'ceu',b=0);cx((.08,.10,2.1),(-1.35,1.82,4.15),'bra',b=.01);cx((1.7,.07,.08),(-1.35,1.83,4.25),'bra',b=.01)
for x,z,m in((-1.9,3.5,'fol'),(-1.5,3.35,'fol2'),(-.9,3.45,'fol')):cx((.55,.02,.55),(x+.05,1.79+.02*x,z-.05),m,b=.08)
for x,z,w,h,m,n in((1.0,4.6,1.0,1.25,'azul','ama'),(2.15,4.25,.8,1.0,'blu','ver'),(1.05,3.25,.75,.75,'alm','fol')):cx((w,.08,h),(x,1.87,z),'mad',b=.02);cx((w-.16,.06,h-.16),(x,1.83,z),m,b=0);cx((w*.38,.06,h*.38),(x,1.80,z),n,b=.06,rot=(0,.785,0))
cx((.5,.5,.06),(3.0,1.0,.03),'mad');cx((.07,.07,2.9),(3.0,1.0,1.45),'mad',b=.02);cx((.85,.85,.75),(3.0,1.0,3.1),'lamp',b=.08)
cx((.6,.6,.6),(-3.0,.9,.3),'vaso',b=.06,taper=.75)
for i in range(7):a=i*.9;cx((.26,.06,1.3),(-3.0+.28*math.cos(a),.9+.28*math.sin(a),1.15+.1*(i%3)),'fol' if i%2 else 'fol2',b=.03,rot=(.32*math.sin(a)*-1,.32*math.cos(a),a))
# ------------------------------------------------ bonecos
def boneco(x,pele,roupa,calca,ele):
    R=vazio('R',(x,.18,.97));B={'R':R};t=vazio('tronco',(0,0,0),R);B['t']=t
    cx((.80,.46,.80),(0,0,.42),roupa,t,.07)
    if ele:cx((.14,.02,.5),(0,-.235,.50),'bra',t,.01);[cx((.045,.03,.045),(0,-.245,.34+.14*i),'jea',t,.01) for i in range(3)]
    else:
        cx((.90,.60,.22),(0,-.05,.10),roupa,t,.07);cx((.5,.03,.10),(0,-.235,.72),'bra',t,.03)
        for i,j in((-.22,.5),(.05,.35),(.24,.55),(-.1,.22)):cx((.08,.03,.08),(i,-.225,j),'bra',t,.03)
    for s in(-1,1):
        cx((.34,.78,.32),(s*.20,-.42,.05),calca,R,.06);cx((.32,.32,.66),(s*.20,-.72,-.32),calca if ele else pele,R,.06);cx((.35,.48,.20),(s*.20,-.80,-.74),'ten' if ele else 'blu',R,.06)
        o=vazio('ombro',(s*.50,-.02,.74),t);B['o%d'%s]=o;cx((.25,.27,.42),(s*.02,0,-.18),roupa,o,.06);c=vazio('cot',(s*.02,0,-.36),o);B['c%d'%s]=c;cx((.215,.235,.40),(0,0,-.17),pele,c,.05);cx((.25,.26,.20),(0,0,-.42),pele,c,.07)
    h=vazio('cab',(0,-.02,.84),t);B['h']=h
    if ele:
        cx((.98,.84,1.16),(0,0,.60),'ama',h,.16);D=.43
        for face in range(4):
            a=face*math.pi/2;L_=.49 if face%2 else .42;w=.84 if face%2 else .98
            for r in range(6):
                for k in range(-2,3):
                    u=(k+(.5 if r%2 else 0))*.235;z=.13+r*.19
                    if abs(u)>w/2-.13:continue
                    if face==0 and abs(u)<.40 and .2<z<.98:continue
                    cx((.155,.05,.155),(u*math.cos(a)+L_*math.sin(a),u*math.sin(a)-L_*math.cos(a),z),'ama2',h,.03,rot=(0,math.pi/4,a) if face in(0,2) else (math.pi/4,0,a+math.pi/2) if 0 else (0,math.pi/4,a))
        B['f']=[]
        for anel,(n,r0,inc,comp) in enumerate(((7,.27,.55,.50),(6,.17,.28,.66),(4,.07,.08,.80))):
            for i in range(n):
                a=i*math.tau/n+anel*.4;p=vazio('fl',(r0*math.cos(a),r0*math.sin(a)*.85,1.15),h);p.rotation_mode='ZYX';g=vazio('fg',(0,0,0),p);p.rotation_euler=(0,0,a);cx((.06,.24,comp),(0,0,comp/2),'fol' if (i+anel)%2 else 'fol2',g,.03,taper=None);pt=vazio('pt',(0,0,comp-.03),g);cx((.05,.16,.26),(0,0,.10),'fol' if (i+anel)%2 else 'fol2',pt,.03);B['f'].append((g,pt,inc,anel,i))
    else:
        cx((1.10,.84,1.06),(0,0,.56),'ver',h,.20,taper=.70);D=.40
        for (u,z) in((-.40,.86),(.40,.86),(-.44,.62),(.44,.62),(0,.98),(-.2,.13),(.2,.13),(0,.20),(-.22,.96),(.22,.96)):cx((.05,.04,.085),(u,-.415+.03*(z<.3),z),'sem',h,.015)
        for s in(-1,1):
            for y,z in((-.2,.8),(.1,.9),(.2,.6),(-.1,.5),(-.22,.35),(.08,.28)):cx((.04,.05,.085),(s*(.385+.165*z+.005),y,z),'sem',h,.015)
        for i in range(8):a=i*math.tau/8+.2;g=vazio('fo',(.10*math.cos(a),.10*math.sin(a),1.09),h);g.rotation_euler=(0,1.42,0);p=vazio('x',(0,0,0),h);p.location=(0,0,1.10);p.rotation_euler=(0,0,a);g.parent=p;g.location=(.05,0,0);cx((.07,.26,.48),(0,0,.24),'fol' if i%2 else 'fol2',g,.03)
        cx((.14,.14,.26),(0,0,1.22),'fol2',h,.03)
        l=vazio('laco',(.40,-.30,1.16),h);l.rotation_euler=(.1,.2,.3)
        for s in(-1,1):cx((.24,.12,.22),(s*.15,0,0),'blu',l,.04,rot=(0,s*.35,0))
        cx((.11,.14,.11),(0,-.01,0),'bra',l,.03)
    F=vazio('face',(0,-D,0),h);zo=.68 if ele else .66
    for s in(-1,1):
        e=vazio('olho',(s*.21,0,zo),F);B['e%d'%s]=e;cx((.27,.07,.32),(0,0,0),'olho',e,.09);p=vazio('pu',(0,-.035,0),e);B['p%d'%s]=p;cx((.14,.03,.18),(0,0,0),'pup',p,.05);cx((.045,.02,.05),(.03,-.014,.045),'olho',p,.01)
        if not ele:[cx((.10,.03,.035),(s*.165,-.01,.11-.085*i),'pup',e,.01,rot=(0,-s*(.45-.3*i),0)) for i in range(2)]
        b=vazio('sob',(s*.21,-.02,zo+.235),F);B['b%d'%s]=b;cx((.26,.05,.055),(0,0,0),'mad' if ele else 'pup',b,.02)
        if not ele:cx((.15,.02,.08),(s*.33,0,.40),'blu',F,.03)
    bo=vazio('boca',(0,-.005,.33),F);B['m']=bo;cx((.34,.05,.24),(0,0,0),'boca',bo,.08);cx((.26,.02,.045),(0,-.022,.082),'bra',bo,.01);cx((.20,.02,.07),(0,-.022,-.07),'lin',bo,.03)
    return B
AB=boneco(-.95,'ama','azul','jea',True);MO=boneco(.95,'ver','lil','lil',False)
cel=vazio('cel',(0,-.16,-.46),AB['c1']);cx((.24,.05,.42),(0,0,0),'cel',cel,.03);cx((.20,.01,.36),(0,-.026,0),'tela',cel,.01);cel.rotation_euler=(-.5,0,math.pi)
# ------------------------------------------------ luz
def area(p,al,tam,e,cor):
    d=bpy.data.lights.new('a','AREA');d.size=tam;d.energy=e;d.color=cor;o=bpy.data.objects.new('a',d);COL.objects.link(o);o.location=p;o.rotation_euler=(Vector(p)-Vector(al)).to_track_quat('Z','Y').to_euler();o.visible_camera=False;return o
area((-4.5,-4.5,6),(0,.3,1.8),2.6,620,(1,.93,.82));area((5,-4,3.5),(0,.3,1.8),3.5,210,(.80,.88,1));area((1.5,.6,8.6),(0,.5,2.2),1.5,300,(1,.80,.60))
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(1,.90,.80,1);w.node_tree.nodes['Background'].inputs[1].default_value=.45
CD=bpy.data.cameras.new('c');CAM=bpy.data.objects.new('c',CD);COL.objects.link(CAM);S.camera=CAM;CD.dof.use_dof=True
# ------------------------------------------------ atuacao
ss=lambda a,b,x:0 if x<=a else 1 if x>=b else (lambda q:q*q*(3-2*q))((x-a)/(b-a))
lp=lambda a,b,q:a+(b-a)*q
FL={f['id']:f for f in T['falas']};I=lambda i:FL[i]['ini'];Z=lambda i:FL[i]['ini']+FL[i]['dur']
def boca(q,t):
    for f in T['falas']:
        if f['quem']==q and f['ini']-.05<=t<f['ini']+f['dur']+.1:
            k=(t-f['ini'])*24;i=int(max(0,min(k,len(f['amp'])-1)));return f['amp'][i],f['larg'][i],f['id']
    return 0,0,None
def pisca(t,se):
    for k in range(40):
        c=k*2.7+se+.9*math.sin(k*7.3+se)
        if abs(t-c)<.11:return 1-abs(t-c)/.11
    return 0
NAO=['q04','q06','q08']
def pose(t):
    for B,q,s,se in((AB,'juca',1,.6),(MO,'cida',-1,1.7)):
        a,l,fid=boca(q,t);fala=fid is not None;B['m'].scale=(lp(1.0,.72 if l<.5 else 1.12,min(1,a*1.3)),1,lp(.15,1.25,a))
        p=pisca(t,se)
        # s: lado do parceiro (+1 direita)
        olha=s*.50;incl=0;cab=0;brow=0;br=0;tr=0;pz=0;px=s*.035
        resp=.018*math.sin(t*2.2+se)
        if q=='juca':
            if t<I('q01')-.05:olha=.05;cab=.28;pz=-.05;px=.0
            if I('q03')-.45<t<I('q03') or I('q05')-.45<t<I('q05') or I('q07')-.5<t<I('q07'):olha=.10;cab=.26;pz=-.05;px=.02
            canso=sum(ss(Z(i)-.2,Z(i)+.5,t) for i in NAO)/3
            brow=.05*(1-canso);br=.30*canso;tr=.10*canso;cab+=.13*ss(Z('q08'),Z('q08')+.5,t)*(1-ss(I('q09')-.25,I('q09'),t))
            fim=ss(Z('q10')+.45,Z('q10')+.7,t);olha=lp(olha,0,fim);px=lp(px,0,fim);br=lp(br,.16,fim);cab=lp(cab,0,fim)
            for g,pt,inc,anel,i in B['f']:
                v=sum(math.exp(-max(0,t-Z(n))*3)*math.sin(max(0,t-Z(n))*17)*(.10 if t>Z(n) else 0) for n in NAO)
                murcha=canso*(1.25-.25*anel)+(.12*ss(Z('q10'),Z('q10')+.25,t));g.rotation_euler=(.05*math.sin(t*1.7+i),inc+.85*murcha+v+.03*math.sin(t*2+i),0);pt.rotation_euler=(0,.18+1.15*murcha+v,0)
            ge=a*.25
            B['o-1'].rotation_euler=(-.55-(1.0 if fala and fid!='q01' else .25)*min(1,ss(FL[fid]['ini']-.05,FL[fid]['ini']+.25,t)*(1-ss(Z(fid)-.05,Z(fid)+.1,t)) if fala else 0)-ge*.4,.12+.25*a,0);B['c-1'].rotation_euler=(-.95-.2*a,0,0)
            B['o1'].rotation_euler=(-.60,-.04,0);B['c1'].rotation_euler=(-1.05,-.10,-.15)
        else:
            olha=s*.46;ex=ss(I('q10')-.1,I('q10')+.25,t);ex2=ex*(1-ss(Z('q10')+.25,Z('q10')+.8,t))
            if t<I('q02')-.15 and t<Z('q01')-.3:olha=.05
            if fid=='q02' or (Z('q01')<t<I('q02')):pz=.06*ss(Z('q01'),I('q02'),t);px=.03;cab=-.08
            neg=0
            for n in NAO:
                if I(n)-.05<t<Z(n)+.2:neg=.17*math.sin((t-I(n))*12)*(1-ss(Z(n)-.1,Z(n)+.2,t))
            olha+=neg*(1-ex);brow=.04 if t<I('q04') else -.02;br=-.20*ss(I('q04'),I('q06'),t)-.25*ex;incl=.20*ex2;cab+=.10*ex2+.04*ex2*math.sin(t*26)
            post=ss(Z('q10')+.5,Z('q10')+.9,t);olha=lp(olha,.45,post);pz+=.03*post;cab-=.14*post
            for d in(-1,1):B['o%d'%d].rotation_euler=(lp(-.62,-1.45,ex2),lp(-.05*d*-1,-.55*d,ex2),0);B['c%d'%d].rotation_euler=(lp(-.95,-1.0,ex2)+.10*a,lp(.45*d,0,ex2)*1.,0)
        B['t'].rotation_euler=(-.05+incl-tr*-.5+resp*.5,0,0) if q=='juca' else (-.05+incl*1.2+resp*.5,0,0);B['t'].scale=(1,1,1+resp*.5)
        B['h'].rotation_euler=(cab+.06*a+.025*math.sin(t*1.3+se),.05*math.sin(t*.9+se*2)+(.10*s if (fid in('q01','q05')) else 0),olha+.03*math.sin(t*1.1+se))
        for d in(-1,1):
            B['e%d'%d].scale=(1,1,max(.06,(1-p)*(1-.25*(br>.2))));B['p%d'%d].location=(px,-.035,pz);z0=.68 if q=='juca' else .66;B['b%d'%d].location=(d*.21,-.02,z0+.235+brow+.05*a);B['b%d'%d].rotation_euler=(0,d*br,0)
def cam(c,al,lens,foco,f=2.8):
    c=Vector(c);al=Vector(al);CAM.location=c;CAM.rotation_euler=(c-al).to_track_quat('Z','Y').to_euler();CD.lens=lens;CD.dof.focus_distance=(Vector(foco)-c).length;CD.dof.aperture_fstop=f
HA=Vector((-.95,-.3,2.45));HM=Vector((.95,-.3,2.40))
def corta():
    return [('geral',0,I('q03')-.45),('ele',I('q03')-.45,I('q04')-.12),('ela',I('q04')-.12,I('q05')-.45),('geral2',I('q05')-.45,I('q06')-.12),('ela',I('q06')-.12,I('q07')-.5),('ele',I('q07')-.5,I('q08')-.1),('ela',I('q08')-.1,Z('q08')+.25),('murcho',Z('q08')+.25,Z('q09')+.15),('pov',Z('q09')+.15,Z('q10')+.35),('fim',Z('q10')+.35,T['total']+1)]
def camera(t):
    n,a,b=next(x for x in corta() if x[1]<=t<x[2]);k=(t-a)/max(.1,b-a)
    if n=='geral':cam((lp(.25,.05,k),lp(-8.3,-7.7,k),2.9),(0,.3,2.25),42,(0,-.3,2.4),5)
    if n=='geral2':cam((lp(-.5,-.3,k),-7.2,2.7),(0,.3,2.25),42,(0,-.3,2.4),5)
    if n=='ele':cam((lp(.35,.25,k),lp(-5.1,-4.8,k),2.65),(-.85,0,2.45),44,HA)
    if n=='ela':cam((lp(-.35,-.25,k),lp(-5.1,-4.8,k),2.65),(.85,0,2.32),44,HM)
    if n=='murcho':cam((lp(-.5,-.7,k),lp(-5.0,-3.9,k),2.6),(-.92,0,2.5),44,HA)
    if n=='pov':cam((lp(-.55,-.50,k)+.02*math.sin(t*9),lp(-2.1,-1.95,k),lp(2.55,2.6,k)+.02*math.sin(t*11)),(.86,-.25,2.36),26,(.8,-.5,2.4),2.8)
    if n=='fim':cam((0,lp(-7.4,-6.9,k),2.7),(0,.3,2.25),42,(0,-.3,2.4),5)
R_=S.render;R_.resolution_x=W;R_.resolution_y=H;R_.image_settings.file_format='PNG'
bpy.context.view_layer.update()
for it in ARG.split(','):
    t=float(it[1:]) if it[0]=='s' else int(it)/24;a=f"{OUT}/{it if it[0]=='s' else '%04d'%int(it)}.png"
    if it[0]!='s' and os.path.exists(a):continue
    t0=time.time();pose(t);camera(t);C.seed=int(t*24);R_.filepath=a;bpy.ops.render.render(write_still=True);print('Q',it,round(time.time()-t0,1),flush=True)

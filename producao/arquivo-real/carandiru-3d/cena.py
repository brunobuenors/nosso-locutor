from extra import *
mat('patio',(.20,.19,.175),.9,.5,.7,.012);mat('pint',(.42,.40,.35),.85,.5,.9,.006,st=(1,1,.3));mat('pintv',(.13,.19,.17),.6,.4,1.1,.003);mat('grade_',(.035,.040,.042),.45,.5,4,.002,met=.6);mat('couro',(.42,.37,.30),.6,.45,9,.004);mat('couro2',(.030,.028,.026),.55,.3,9);mat('borr',(.05,.13,.34),.6,.2);mat('borr2',(.36,.045,.04),.6,.2);mat('borr3',(.09,.09,.095),.6,.2);mat('sola',(.58,.56,.52),.7,.2);mat('colch',(.30,.29,.26),.95,.4,7,.01);mat('capac',(.018,.020,.024),.16,.2,coat=.8);mat('farda',(.050,.055,.060),.85,.3,12,.004);mat('arq',(.45,.33,.17),.8,.2,6);mat('lencol',(.62,.60,.55),.9,.2,5);mat('grama3',(.060,.135,.028),.8,.5,4);mat('casca',(.10,.07,.045),.9,.4,5,.02)
vs_=bpy.data.materials.new('visor_e');vs_.use_nodes=True;b_=vs_.node_tree.nodes['Principled BSDF'];b_.inputs['Transmission Weight'].default_value=1;b_.inputs['Roughness'].default_value=.10;b_.inputs['Base Color'].default_value=(.75,.80,.82,1);b_.inputs['IOR'].default_value=1.08;MT['acril']=vs_
emi('fogo',(1,.36,.07),0);emi('chama',(1,.50,.14),14);emi('tubo',(.80,1,.90),5);emi('sky',(.75,.85,1),3)
# ------------------------------------------------ pavilhao visto do patio
G[0]='pav';cx((90,70,.2),(0,-20,-.1),'patio');cx((46,12,15.4),(0,6,7.7),'pint')
for a in range(5):
    cx((46.2,.18,.22),(0,-.05,a*3.0+.35),'concreto')
    for i in range(-10,11):
        x=i*2.15;z=a*3.0+2.05;cx((1.0,.05,1.15),(x,-.01,z),'preto');cx((1.3,.34,.09),(x,-.12,z-.66),'concreto')
        for s in(-1,1):cx((.07,.20,1.3),(x+s*.54,-.07,z),'concreto')
        cx((1.15,.20,.07),(x,-.07,z+.62),'concreto')
        for j in range(6):cil(.014,1.15,(x-.40+j*.16,-.06,z),'grade_',n=8)
        cx((1.0,.02,.03),(x,-.06,z),'grade_')
g=random.Random(6);LE=[]
for i in range(17):
    x=g.randint(-7,7)*2.15+g.uniform(-.2,.2);z=g.randint(1,4)*3.0+1.6;w=g.uniform(.5,.9);h=g.uniform(1.0,2.4);v=[];f=[]
    for a in range(9):
        for b in range(9):v.append((x+(a/8-.5)*w,-.20-.10*math.sin(b*.7+i)-.04*math.sin(a*1.9+i),z-b/8*h))
    for a in range(8):
        for b in range(8):k=a*9+b;f.append((k,k+1,k+10,k+9))
    LE.append(malha('lencol',v,f,'lencol',True))
for s in(-1,1):cx((.5,46,7.5),(s*24,-22,3.75),'concreto')
cx((48,.5,7.5),(0,-45,3.75),'concreto');cx((3.4,3.4,4.0),(20,-3.5,13),'pint',.05);cx((4,4,.3),(20,-3.5,15.1),'concreto');cil(1.0,11,(20,-3.5,5.5),'concreto')
FJ=[]
G[0]='fogojan'
for i,(x,a) in enumerate(((-4.3,2),(2.15,3),(6.45,1),(-8.6,3))):z=a*3.0+2.05;cx((.96,.02,1.1),(x,-.035,z),'fogo');FJ.append(luz('fj%d'%i,'POINT',0,(1,.42,.12),(x,-.9,z),shadow_soft_size=.3))
G[0]='fumaca'
def fumaca(p,s,d,esc=.5,cor=(.5,.5,.5),sobe=True):
    m=bpy.data.materials.new('fum');m.use_nodes=True;t=m.node_tree;t.nodes.clear();N=t.nodes.new;L=t.links.new;o=N('ShaderNodeOutputMaterial');v=N('ShaderNodeVolumePrincipled');v.inputs['Color'].default_value=(*cor,1);v.inputs['Anisotropy'].default_value=.2;L(v.outputs[0],o.inputs['Volume']);tc=N('ShaderNodeTexCoord');mp=N('ShaderNodeMapping');L(tc.outputs['Object'],mp.inputs[0]);n=N('ShaderNodeTexNoise');n.inputs['Scale'].default_value=esc;n.inputs['Detail'].default_value=6;n.inputs['Roughness'].default_value=.58;n.inputs['Distortion'].default_value=.5;L(mp.outputs[0],n.inputs['Vector']);r=N('ShaderNodeMapRange');r.inputs[1].default_value=.47;r.inputs[2].default_value=.75;r.inputs[4].default_value=d;L(n.outputs[0],r.inputs[0])
    if sobe:
        gr=N('ShaderNodeTexGradient');gr.gradient_type='SPHERICAL';m2=N('ShaderNodeMapping');m2.inputs['Scale'].default_value=(2/s[0],2/s[1],2/s[2]);L(tc.outputs['Object'],m2.inputs[0]);L(m2.outputs[0],gr.inputs[0]);x=N('ShaderNodeMath');x.operation='MULTIPLY';L(r.outputs[0],x.inputs[0]);L(gr.outputs[0],x.inputs[1]);L(x.outputs[0],v.inputs['Density'])
    else:L(r.outputs[0],v.inputs['Density'])
    k='fum%d'%len(MT);MT[k]=m;cx(s,p,k);return mp,r
FU=[fumaca((-3,-3.5,13),(24,8,17),.55,.34,(.16,.15,.15)),fumaca((7,-2.5,9),(12,6,13),.5,.5,(.18,.17,.17))]
# ------------------------------------------------ bola e chinelos no patio
G[0]='bola';BO=no((0,0,.11),n='BO');o=rev([(.11*math.sin(i*math.pi/24),-.11*math.cos(i*math.pi/24)) for i in range(1,24)],(0,0,0),'couro',pai=BO,n=48)
for i in range(12):
    a=i*2.4;z=1-2*(i+.5)/12;r=math.sqrt(1-z*z);d=Vector((r*math.cos(a),r*math.sin(a),z));o=cil(.032,.004,tuple(d*.1098),'couro2',d.to_track_quat('Z','Y').to_euler(),BO,5)
g=random.Random(4);G[0]='lixo'
for i in range(26):cx((g.uniform(.05,.22),g.uniform(.05,.18),.004),(g.uniform(-3,3),g.uniform(-3,2),.004),g.choice(('papel','couro','lencol')),0,(g.uniform(-.2,.2),g.uniform(-.2,.2),g.uniform(0,6)))
def chinelo(R,x,c):
    k=no((x,0,0),pai=R);v=[];n=18
    for z in(0,.016):
        for i in range(n):a=i*math.tau/n;y=.13*math.sin(a);w=.046+.010*math.sin(a)-.006*math.cos(2*a);v.append((w*math.cos(a),y,z))
    o=malha('sola',v,[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],'sola');o.parent=k;o=malha('pal',[(q[0]*.96,q[1]*.97,.0165) for q in v[:n]],[tuple(range(n))],c);o.parent=k
    for s in(-1,1):
        P=[(0,.062,.016),(s*.018,.045,.040),(s*.036,.0,.040),(s*.044,-.035,.014)]
        for a,b in zip(P,P[1:]):barra(a,b,.0048,c,k)
G[0]='chin';CHN=[];g=random.Random(11);LIN=[]
for i in range(111):
    l=i//11;c=i%11;x=(c-5)*.62+g.uniform(-.03,.03)+(0 if l<10 else 3.1);y=-14+l*.78+g.uniform(-.03,.03);R=no((x,y,0),(0,0,g.uniform(-.10,.10)));co=g.choice(('borr','borr','borr2','borr3'));chinelo(R,-.06,co);chinelo(R,.065,co);CHN.append((x,y))
G[0]='velas111';VE=[];g=random.Random(3);v=[];f=[]
for i,(x,y) in enumerate(CHN):
    h=g.uniform(.05,.11);R=no((x,y+.24,0));cil(.022,h,(0,0,h/2),'cera',pai=R,n=14);o=rev([(.0006,0),(.006,.008),(.008,.017),(.0055,.030),(.0006,.046)],(0,0,h+.004),'chama',pai=R,n=10);VE.append(o)
for i in range(0,111,5):x,y=CHN[i];luz('vl%d'%i,'POINT',2.3,(1,.50,.18),(x,y+.24,.22),shadow_soft_size=.04)
# ------------------------------------------------ corredor do pavilhao
G[0]='corr';cx((3.0,34,.1),(0,15,-.05),'patio');cx((3.0,34,.1),(0,15,3.05),'pint')
for s in(-1,1):
    cx((.2,34,3.1),(s*1.6,15,1.5),'pint');cx((.02,34,1.25),(s*1.495,15,.62),'pintv')
    for i in range(12):
        y=1.2+i*2.5;cx((.05,1.0,2.1),(s*1.485,y,1.05),'preto')
        if (i*3+s)%7==2:R=no((s*1.48,y-.45,0),(0,0,s*-1.1))
        else:R=no((s*1.48,y-.45,0))
        for z in(.04,2.06):cx((.05,.92,.06),(0,.45,z),'grade_',pai=R)
        for yy in(0,.90):cx((.05,.05,2.1),(0,yy,1.05),'grade_',pai=R)
        cx((.03,.9,1.0),(0,.45,.55),'grade_',pai=R);[cil(.013,1.0,(0,.10+j*.14,1.55),'grade_',pai=R,n=8) for j in range(6)];cx((.06,.10,.14),(0,.84,1.08),'ferro',.01,pai=R)
        txt(str(301+i+(s>0)*12),(s*1.478,y-s*0,2.28),.13,'preto',(1.5708,0,-s*1.5708))
cx((3,.1,3.1),(0,32,1.5),'pint');cx((1.3,.06,1.3),(0,31.94,1.9),'sky');[cil(.018,1.3,(-.55+j*.18,31.88,1.9),'grade_',n=8) for j in range(7)]
for i,y in enumerate((3,10.5,18,25.5)):cx((.16,1.25,.07),(0,y,2.95),'caixilho');cil(.02,1.2,(0,y,2.90),'tubo',(1.5708,0,0));luz('tb%d'%i,'AREA',16,(.80,1,.92),(0,y,2.84),(0,y,0),size=.5)
luz('janf','AREA',260,(.70,.82,1),(0,31.6,1.9),(0,20,.6),size=1.2);luz('lant','SPOT',0,(1,.95,.85),(.25,0,1.3),(0,8,.9),spot_size=.55,spot_blend=.35,shadow_soft_size=.02)
G[0]='corrfum';FC=fumaca((0,15,1.5),(3.0,33,3.0),.20,.55,(.55,.55,.55),False);G[0]='corrlixo';g=random.Random(9)
for i in range(3):o=cx((.75,1.7,.11),((-1)**i*.75,7.5+i*6.3,.09),'colch',.04,(.05,.04*(-1)**i,.4*(-1)**i))
for i in range(44):cx((g.uniform(.05,.25),g.uniform(.05,.2),.004),(g.uniform(-1.3,1.3),g.uniform(1,28),.004),g.choice(('papel','lencol','couro')),0,(g.uniform(-.2,.2),g.uniform(-.2,.2),g.uniform(0,6)))
# ------------------------------------------------ tropa (silhuetas de costas, sem rosto)
G[0]='tropa';TR=[]
def soldado(x,y,f=0,esc=True):
    R=no((x,y,0),n='SD');w=.13*math.sin(f);corpo([((0,0,1.0),(0,0,1.42),.17,.215),((-.10,0,.98),(-.12,w,.50),.10,.075),((-.12,w,.50),(-.12,w*1.5,.07),.075,.062),((.10,0,.98),(.12,-w,.50),.10,.075),((.12,-w,.50),(.12,-w*1.5,.07),.075,.062),((-.23,0,1.44),(-.33,.10,1.16),.075,.058),((-.33,.10,1.16),(-.22,.34,1.14),.055,.045),((.23,0,1.44),(.33,.08,1.16),.075,.058),((.33,.08,1.16),(.24,.30,1.20),.055,.045),((0,0,1.52),(0,.01,1.62),.07,.07)],'farda',.022,4,R)
    rev([(.02,.165),(.085,.150),(.135,.095),(.150,.02),(.148,-.06),(.155,-.085),(.140,-.085)],(0,0,1.74),'capac',pai=R,n=28);cx((.34,.13,.44),(0,-.17,1.24),'farda',.04,pai=R)
    if esc:o=malha('esc',[(a,.46-.55*a*a,z) for a in(-.29,-.15,0,.15,.29) for z in(.55,1.62)],[(i*2,i*2+2,i*2+3,i*2+1) for i in range(4)],'acril',True);o.parent=R;q=o.modifiers.new('s','SOLIDIFY');q.thickness=.006;[barra((a,.46-.55*a*a-.004,.55),(a,.46-.55*a*a-.004,1.62),.009,'ferro',R) for a in(-.29,.29)]
    return R
g=random.Random(2)
for l in range(3):
    for c in range(-2,3):TR.append(soldado(c*.74+(.2 if l%2 else 0),-l*1.05,g.uniform(0,6),l==0))
G[0]='portao';cx((60,30,.2),(0,8,-.1),'patio')
for s in(-1,1):cx((14,.6,7),(s*9.1,6,3.5),'concreto');PG=no((s*2.1,6,0),n='PG%d'%s);[cx((.07,.07,4.1),(-s*i*.23,0,2.1),'grade_',pai=PG) for i in range(10)];[cx((2.1,.09,.12),(-s*1.03,0,z),'grade_',pai=PG) for z in(.15,2.1,4.1)]
cx((5,.6,2.6),(0,6,5.6),'concreto');luz('pf','AREA',2600,(.85,.92,1),(0,17,5),(0,0,1.0),size=5);NP=nevoeiro((40,34,12),(0,6,5.9),.035,.55)
# ------------------------------------------------ mesa de papeis
G[0]='mesa';cx((5,4,.1),(0,0,-.05),'mesa');G[0]='pastas';PT=[];g=random.Random(5)
for i in range(84):
    p=i%4;R=no(((p%2-.5)*.36+g.uniform(-.012,.012),(.5-p//2)*.44+g.uniform(-.012,.012),.003+(i//4)*.0105),(0,0,g.uniform(-.05,.05)));PT.append(R);cx((.25,.34,.009),(0,0,0),'arq',.001,pai=R);cx((.235,.33,.004),(.007,.0,-.001),'papel',pai=R)
    if i>=80:cx((.17,.055,.0006),(0,.09,.005),'papel',pai=R);txt('PROCESSO Nº %d'%(1092+i*7),(0,.083,.0055),.0135,'tinta',pai=R);R2=no((0,-.05,.0052),(0,0,.20+.06*(p-1)),pai=R);txt('SEM',(0,.006,0),.030,'vermelho',pai=R2);txt('CONDENAÇÃO',(0,-.028,0),.0215,'vermelho',pai=R2);[cx((.19,.0016,.0004),(0,yy,0),'vermelho',pai=R2) for yy in(-.042,.040)]
G[0]='sent';SE=no((-.02,0,.003),(0,0,.07));cx((.30,.42,.003),(0,0,0),'papel',pai=SE);txt('DECRETO DE INDULTO',(0,.155,.0018),.0205,'tinta',pai=SE);cx((.25,.001,.0004),(0,.143,.0018),'tinta',pai=SE);linhas(SE,.25,.20,.0018,13,random.Random(5));CRB=no((-.02,-.145,0),(0,0,.16),n='CRB');txt('PENAS EXTINTAS',(0,-.012,.0052),.0285,'vermelho',pai=CRB);[cx((.285,.0022,.0004),(0,y,.0052),'vermelho',pai=CRB) for y in(-.024,.022)];[cx((.0022,.046,.0004),(x,-.001,.0052),'vermelho',pai=CRB) for x in(-.1425,.1425)];CAB=no((-.02,-.145,.2),(0,0,.16),n='CAB');cx((.30,.07,.03),(0,0,.018),'madeira' if 'madeira' in MT else 'tronco',.006,pai=CAB);rev([(.022,.03),(.016,.05),(.014,.09),(.024,.12),(.020,.145),(.004,.155)],(0,0,0),'tronco',pai=CAB)
G[0]='luzmesa'
for n in('m1','m2'):luz(n,'AREA',0,(1,1,1),(0,0,1),(0,0,0),size=.25)
o=luz('abaj','SPOT',0,(1,.72,.42),(-.4,.5,1.2),(0,0,0),spot_size=1.15,spot_blend=.8,shadow_soft_size=.05);o.visible_glossy=False
# ------------------------------------------------ cela aberta e vazia
G[0]='cela';cx((3.2,5,.1),(0,2,-.05),'patio');cx((3.2,5,.1),(0,2,2.85),'pint');cx((3.2,.12,2.9),(0,4.4,1.4),'pint');[cx((.12,5,2.9),(s*1.6,2,1.4),'pint') for s in(-1,1)];cx((.80,.06,.62),(0,4.33,2.1),'sky');[cil(.016,.64,(-.33+j*.11,4.28,2.1),'grade_',n=8) for j in range(7)]
for z in(.55,1.55):cx((.80,1.95,.06),(1.14,3.2,z),'concreto',.01);cx((.74,1.85,.09),(1.14,3.2,z+.08),'colch',.03)
DCL=no((-.95,.3,0),n='DCL');[cx((1.9,.05,.06),(.95,0,z),'grade_',pai=DCL) for z in(.05,1.05,2.3)];[cil(.016,2.25,(.04+j*.152,0,1.17),'grade_',pai=DCL,n=8) for j in range(13)];cx((.12,.07,.16),(1.82,0,1.1),'ferro',.01,pai=DCL);[cx((.32,.1,2.9),(s*1.26,.3,1.4),'pint') for s in(-1,1)];cx((2.3,.1,.5),(0,.3,2.6),'pint');luz('cl1','SPOT',420,(.80,.88,1),(0,5.6,3.7),(0,1.6,0),spot_size=.5,spot_blend=.3,shadow_soft_size=.06);luz('cl2','AREA',260,(.75,.85,1),(0,4.2,2.1),(0,1.5,.2),size=.7);luz('cl3','AREA',10,(1,.75,.5),(-1,-1.6,2.3),(0,1,1),size=.8)
# ------------------------------------------------ parque
G[0]='parque';n_=60;v=[];f=[];AL=lambda x,y:.5*math.sin(x*.12)+.35*math.sin(y*.15+1)
for i in range(n_+1):
    for j in range(n_+1):X=-45+90*i/n_;Y=-14+84*j/n_;v.append((X,Y,AL(X,Y)))
for i in range(n_):
    for j in range(n_):a=i*(n_+1)+j;f.append((a,a+n_+1,a+n_+2,a+1))
malha('gr',v,f,'grama3',True);q=capim(26000,(-10,10,-9,10),'mato',(.04,.13),lambda x,y:abs(x-.9*math.sin(y*.22))<1.35,1)
for p_ in q.data.vertices:p_.co.z+=AL(p_.co.x,p_.co.y)
v=[];f=[]
for i in range(61):y=-10+i*1.1;x=.9*math.sin(y*.22);z=AL(x,y)+.10;v+=[(x-1.3,y,z),(x+1.3,y,z)]
malha('cam',v,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(60)],'terra',True)
for i,(x,y,e) in enumerate(((-5,5,1.7),(5.2,8,1.9),(-7,14,2.0),(6.5,17,1.9),(-4.5,24,2.1),(8,28,2.2),(-11,8,1.9),(12,11,2),(-13,22,2.3),(14,24,2.2),(3.5,36,2.3),(-7,38,2.4))):k=len(GR['parque']);arvore(x,y,e,60+i,3000);[setattr(o.location,'z',o.location.z+AL(x,y)) for o in GR['parque'][k:]]
for i in range(5):cx((.5,5.2,3.6-.55*i),(-9.5+i*.02,13+i*5.4,1.3-.2*i),'concreto',.02)
R=no((2.9,2.0,AL(2.9,2)+.05),(0,0,1.25));[cx((1.7,.11,.045),(0,-.2+i*.14,.46),'mesa',.01,pai=R) for i in range(4)];[cx((1.7,.045,.11),(0,.30,.60+i*.15),'mesa',.01,pai=R) for i in range(3)];[cx((.06,.5,.46),(s*.7,.02,.23),'ferro',pai=R) for s in(-1,1)];[cx((.06,.05,.95),(s*.7,.33,.48),'ferro',pai=R) for s in(-1,1)]
# ------------------------------------------------ balanca
G[0]='bal';cx((6,4,.1),(0,0,-.05),'mesa');rev([(.11,0),(.11,.018),(.085,.03),(.022,.05),(.014,.12),(.018,.2),(.012,.34),(.016,.40),(.004,.425)],(0,0,0),'lata',n=40);BR=no((0,0,.385),n='BR');barra((-.21,0,0),(.21,0,0),.0075,'lata',BR);cil(.018,.02,(0,0,0),'lata',(1.5708,0,0),BR);PR=[]
for s in(-1,1):
    R=no((s*.21,0,.385),n='PR%d'%s);PR.append(R);[barra((0,0,0),(.072*math.cos(a),.072*math.sin(a),-.20),.0012,'lata',R) for a in(.5,2.6,4.7)];rev([(.002,-.222),(.05,-.216),(.078,-.198),(.080,-.196),(.05,-.212)],(0,0,0),'lata',pai=R,n=40)
k=no((0,0,-.213),(0,0,.5),pai=PR[0]);k.scale=(.40,)*3;chinelo(k,-.06,'borr');chinelo(k,.065,'borr');k2=no((0,0,-.212),pai=PR[1]);[cx((.075,.10,.006),(0,0,.004+i*.0064),'papel' if i%2 else 'arq',.0006,(0,0,.12*math.sin(i*2)),k2) for i in range(7)]
aplica()
Q=json.load(open(A+'/marcos.json'))
def cena(n,u,d):
    k=u/d;e=ss(0,d,u);visivel(VIS[n]);padrao(0);sol(0);E('fogo',0);zera(('abaj','m1','m2','lant'))
    for i in range(4):L_('tb%d'%i,16)
    if n=='briga':
        ceu((.42,.52,.66),.55);sol(3.0,(1,.86,.66),(-.55,-.5,.75));S.view_settings.exposure=-.1;x=lp(1.9,.05,1-(1-min(1,u/(d*.72)))**2.2);BO.location=(x,-.35+.25*x,.11);BO.rotation_euler=(.3,-(x/.11),.2);olha(Vector((lp(-.10,-.28,e),lp(-2.1,-1.55,e),lp(.34,.55,e)))+mao(u,.006),(lp(.45,.02,e),lp(.2,-.2,e),.12),34,2.8,(x,-.35,.11))
    if n=='fachada':
        ceu(None,.10,24,-50);sol(2.9,(1,.84,.64),(-.7,-.7,.6));S.view_settings.exposure=-.15;olha((lp(-9,-5.5,k),lp(-33,-29,k),lp(2.4,5.2,k)),(lp(-.5,1.0,k),0,lp(7.2,7.8,k)),30,8,(0,0,8))
    if n=='rebeliao':
        ceu((.30,.33,.38),.45);sol(.8,(1,.75,.55),(-.7,-.7,.6));S.view_settings.exposure=.1;fl=.8+.2*math.sin(u*17)*math.sin(u*7.1);E('fogo',9*fl)
        for i,l in enumerate(FJ):l.data.energy=320*(.75+.25*math.sin(u*(13+i*3)+i))
        for i,(m,r) in enumerate(FU):m.inputs['Location'].default_value=(.12*u,.1*u,-.55*u-i*3)
        olha(Vector((lp(-3.5,-1.0,k),lp(-21,-17.5,k),lp(1.7,2.0,k)))+mao(u,.05),(lp(.2,.8,k),0,lp(7.6,8.6,k)),27,4,(0,0,8))
    if n=='tropa':
        ceu((.30,.36,.42),.30);S.view_settings.exposure=.35
        for i,R in enumerate(TR):R.location.z=.018*abs(math.sin(u*4.2+(i%2)*.4));R.location.y=-(i//5)*1.05+.34*u
        for s in(-1,1):bpy.data.objects['PG%d'%s].rotation_euler=(0,0,s*lp(.15,1.25,ss(.1,d*.8,u)))
        olha(Vector((lp(-.35,.25,k),lp(-5.6,-4.6,k),lp(1.35,1.55,k)))+mao(u,.02),(0,4,lp(1.9,2.1,k)),30,2.8,(0,-.6,1.4))
    if n=='corredor':
        ceu((0,0,0),0);S.view_settings.exposure=.55
        for i in range(4):L_('tb%d'%i,16*(0 if i!=1 else (1 if math.sin(u*27)>-.2 or math.sin(u*3.3)<0 else .05)))
        c=Vector((.12*math.sin(u*2.1),lp(.6,7.2,k),1.58+.035*abs(math.sin(u*3.6))))+mao(u,.02);al=Vector((.55*math.sin(u*1.15),c.y+7,1.15+.15*math.sin(u*1.7)));L_('lant',650,None,tuple(c+Vector((.22,.1,-.28))),tuple(al));E('tubo',1.2);olha(c,(al.x*.6,al.y,1.35),24,2.8,(0,c.y+5,1.3),.012*math.sin(u*3.6));E('tubo',3)
    if n=='silencio':
        ceu((.10,.14,.22),.9);sol(.7,(.62,.74,1),(-.6,-.5,.55));S.view_settings.exposure=1.0;q=ss(.1,d*.95,u);olha((lp(.05,0,q),-14+lp(-.85,-3.6,q),lp(.28,5.4,q)),(0,-14+lp(.5,4.2,q),lp(.03,0,q)),lp(36,25,q),3.2+3*q,(0,-14+lp(.1,3.5,q),0))
    if n=='processos':
        ceu((.015,.02,.03),1);S.view_settings.exposure=.25;L_('abaj',34,None,(-.55,.55,1.15),(0,0,.1));L_('m2',1.6,(.42,.60,1),(.8,-.6,.7),(0,0,.1));olha((lp(.36,.08,e),lp(-.85,-.55,e),lp(.52,.86,e)),(0,lp(0,.02,e),.17),33,4,(0,-.15,.22),lp(.08,-.02,e))
    if n=='celaaberta':
        ceu((0,0,0),0);S.view_settings.exposure=.4;DCL.rotation_euler=(0,0,-lp(.25,1.25,ss(.4,d*.7,u))+.03*math.sin(u*5)*math.exp(-u));olha(Vector((lp(.25,.0,e),lp(-4.4,-2.6,e),1.5))+mao(u,.008),(0,4,lp(1.25,1.3,e)),27,3.2,(0,2.5,1.2))
    if n=='indulto':
        t0=Q['bate'];ceu((.015,.02,.03),1);S.view_settings.exposure=.25;L_('abaj',24,None,(-.5,.5,1.0),(0,0,0));L_('m2',1.3,(.42,.60,1),(.8,-.5,.6),(0,0,0));z=lp(.34,.004,ss(t0-.28,t0,u)) if u<t0+.12 else lp(.004,.5,ss(t0+.12,t0+.7,u));CAB.location=(-.02+(.35*ss(t0+.2,t0+.8,u)),-.145,z);CRB.scale=(1,)*3 if u>=t0 else (.0001,)*3;olha((lp(.16,.02,e),lp(-.60,-.44,e),lp(.62,.56,e)),(0,lp(.02,-.03,e),0),36,4,(0,-.08,0),lp(.06,-.03,e))
    if n in('parque','fim'):
        fi=n=='fim';ceu(None,.085 if not fi else .07,26 if not fi else 5,-58);sol(3.4 if not fi else 2.4,(1,.84,.60) if not fi else (1,.58,.30),(-.75,-.35,.60) if not fi else (-.8,.55,.20));S.view_settings.exposure=.3 if not fi else .6;a=lp(-8.5,-5.6,k) if not fi else lp(-5.2,-6.6,k);x=.9*math.sin(a*.22);olha((x+.2,a,AL(x,a)+lp(1.5,1.75,k)),(lp(.5,.2,k),10,lp(2.2,2.7,k)),28,5,(0,3,1.5))
    if n=='velas':
        ceu((.016,.026,.060),.8);sol(.12,(.5,.65,1),(-.6,-.5,.55));S.view_settings.exposure=.75
        for i,o in enumerate(VE):o.scale=(1,1,1+.16*math.sin(u*9+i*1.7));o.rotation_euler=(.10*math.sin(u*3+i),.10*math.sin(u*4.1+i*2),0)
        olha((lp(-1.0,.3,k),-14+lp(-1.6,-2.8,k),lp(.62,1.9,k)),(0,-14+lp(2.6,3.4,k),.05),28,2.8,(0,-14+lp(.6,2,k),.1))
    if n=='balanca':
        ceu((.012,.016,.025),1);S.view_settings.exposure=.3;r=.16*math.sin(u*1.5)*math.exp(-u*.25)+.10*ss(.5,d,u);BR.rotation_euler=(0,r,0)
        for s,R in zip((-1,1),PR):R.location=(s*.21*math.cos(r),0,.385-s*.21*math.sin(r))
        L_('abaj',34,None,(-.6,-.35,1.0),(0,0,.22));L_('m2',5,(.42,.60,1),(.8,-.2,.6),(0,0,.25));olha((lp(.22,-.08,e),lp(-1.15,-.95,e),lp(.30,.36,e)),(0,0,.235),36,3.2,(0,0,.25))
VIS=dict(briga=['pav','bola','lixo'],fachada=['pav'],rebeliao=['pav','fogojan','fumaca'],tropa=['tropa','portao'],corredor=['corr','corrfum','corrlixo'],silencio=['pav','chin'],processos=['mesa','pastas','luzmesa'],celaaberta=['cela'],indulto=['mesa','sent','luzmesa'],parque=['parque'],velas=['pav','chin','velas111'],balanca=['bal','luzmesa'],fim=['parque'])
MOV=[BO,CAB,CRB,DCL,BR]+PR+TR+[bpy.data.objects['PG%d'%s] for s in(-1,1)]
roda(cena,MOV)

from extra import *
mat('painel',(.055,.058,.062),.55,.25,6,.001);mat('tecla',(.11,.112,.118),.45,.1);mat('poltr',(.05,.06,.075),.85,.25,9,.003);mat('plast',(.60,.60,.58),.45,.08);mat('carpete',(.05,.055,.07),.98,.3,30,.003);mat('pista',(.075,.075,.078),.75,.35,1.2,.006);mat('gramav',(.045,.075,.022),.95,.55,.25,.01);mat('gelo',(.78,.86,.93),.22,.15,14,.01,coat=.6);mat('laranja',(.62,.20,.02),.25,.08,.6,coat=.6);mat('borr',(.022,.022,.024),.6,.2);mat('helice',(.03,.03,.033),.3,.1);mat('mostr',(.012,.012,.013),.5,.05);mat('cartao',(.80,.76,.66),.85,.06,8,.0006)
emi('ambar',(1,.50,.06),3);emi('verdel',(.12,1,.30),3);emi('janl',(.75,.86,1),4);emi('pistal',(1,.86,.60),14);emi('vela',(1,.62,.22),12);emi('tela',(.16,.34,.62),.42);emi('telan',(.86,.89,.93),.75);emi('telab',(1,1,1),1.3);emi('recv',(1,.05,.03),5)
for i in range(8):emi('al%d'%i,(1,.42,.04),0)
emi('dei',(1,.45,.05),0);emi('deg',(.10,1,.28),0);emi('janc',(1,.70,.38),5)
def semtampa(o):
    import bmesh
    b=bmesh.new();b.from_mesh(o.data);bmesh.ops.delete(b,geom=[f for f in b.faces if len(f.verts)>4],context='FACES');b.to_mesh(o.data);b.free();return o
_rev=rev
def rev(perf,p,m,*a,**k):   # aneis (1o raio > .07 e perfil sem fechar) ficam abertos
    o=_rev(perf,p,m,*a,**k);return semtampa(o) if m in('cinzaa','plast') and min(r for r,_ in perf)>.07 else o
def atr(n='ATR'):
    R=no((0,0,0),n=n);fuselagem(R,[(11.3,.02,-.30),(11.15,.26,-.29),(10.7,.58,-.24),(9.9,.94,-.14),(8.8,1.24,-.04),(7.6,1.36,0),(-5,1.36,0),(-8,1.16,.12),(-11,.72,.46),(-13.6,.34,.78),(-14.6,.08,.90)],'branca',(6.6,-7.0,.80,1.36,.28,.38),.36,0)
    cx((5.2,1.9,.55),(-.3,0,1.38),'branca',.25,pai=R)
    for s in(-1,1):
        asa(R,(1.2,s*.6,1.72),(.55,s*13.5,1.90),2.6,1.45,.15,'cinzaa');k=no((3.1,s*4.05,1.45),(0,1.5708,0),pai=R);rev([(.06,.0),(.24,-.12),(.42,-.5),(.50,-1.2),(.52,-2.6),(.40,-4.2),(.10,-5.2)],(0,0,0),'branca',pai=k,n=32);rev([(.01,.42),(.14,.30),(.23,.05),(.24,-.10)],(0,0,0),'cinzaa',pai=k,n=24);H=no((0,0,.10),pai=k,n='HE%d'%(s>0));[cx((.24,1.72,.035),(0,.98,0),'helice',.02,(0,.35,0),no((0,0,0),(0,0,j*math.tau/6),H)) for j in range(6)];cx((3.6,.5,.42),(-.6,s*1.28,-1.12),'branca',.20,pai=R)
        asa(R,(-13.0,s*.05,5.05),(-13.5,s*3.7,5.05),1.5,.95,.11,'cinzaa');cx((.5,.02,.30),(9.6,s*.86,.42),'janav',.05,(0,.4,s*-.5),R)
    cx((.5,.95,.02),(9.95,0,.60),'janav',.05,(0,.75,0),R);deriva(R,-9.6,.9,4.0,2.0,4.3,2.7,.06,'laranja');return R
G[0]='camp';chao_aereo('campo',neb=(.66,.72,.80));rio([(9000,2200),(4200,900),(2300,1500),(700,820),(-900,1300),(-2500,700),(-5200,1900)],70,cor=(.10,.13,.10));cumulos(200,11000,-420,135,5,evita=lambda x,y:abs(x)<430 and abs(y)<430,tom=(.80,.82,.86));G[0]='atr';AT=atr();HE=[bpy.data.objects['HE0'],bpy.data.objects['HE1']]
# ------------------------------------------------ celular na mesa com o video parado
G[0]='mesa';cx((5,4,.1),(0,0,-.05),'mesa');G[0]='cel';CE=no((0,0,.006),(0,0,.10),n='CE');cx((.086,.176,.010),(0,0,0),'preto',.010,pai=CE);cx((.078,.166,.001),(0,0,.0053),'tela',.004,pai=CE)
def osm(p,t,m,z):
    v=[(p[0]+t[0]*math.cos(a*.3927),p[1]+t[1]*math.sin(a*.3927),z) for a in range(16)];malha('elp',v,[tuple(range(16))],m).parent=CE
for p,t in(((-.020,.030),(.018,.007)),((-.008,.036),(.014,.008)),((.022,-.020),(.016,.007)),((.010,-.016),(.013,.007)),((-.018,-.046),(.016,.006))):osm(p,t,'telan',.0060+.00005*abs(p[1])*10)
cx((.0155,.0016,.0003),(.006,.012,.0066),'borr',0,(0,0,.5),CE);cx((.0017,.021,.0003),(.007,.0125,.0067),'borr',0,(0,0,.5),CE);cx((.0012,.008,.0003),(-.0005,.0085,.0067),'borr',0,(0,0,.5),CE)
malha('play',[(-.008,-.066,.0068),(-.008,-.054,.0068),(.003,-.060,.0068)],[(0,1,2)],'telab').parent=CE;cx((.060,.0012,.0003),(0,-.073,.0066),'cinzaa',pai=CE);PB=cx((.060,.0016,.0003),(0,-.073,.0068),'recv',pai=CE);txt('09/08/2024',(0,.068,.0066),.0078,'telab',pai=CE)
# ------------------------------------------------ cabine 2+2
G[0]='cab';cx((26,2.8,.05),(0,0,-.02),'carpete')
for i in range(-8,9):
    x=i*.80
    for s in(-1,1):
        for j in range(2):
            y=s*(.46+j*.47);R=no((x,y,0));cx((.42,.43,.14),(0,0,.42),'poltr',.05,pai=R);cx((.13,.43,.70),(-.26,0,.80),'poltr',.06,(0,-.16,0),R);cx((.09,.30,.20),(-.33,0,1.20),'plast',.04,(0,-.16,0),R)
        cx((.25,.05,.34),(x+.1,s*1.345,1.10),'janl',.08);cx((.36,.03,.45),(x+.1,s*1.335,1.10),'plast',.11);cx((.25,.04,.34),(x+.1,s*1.325,1.10),'janl',.08)
for s in(-1,1):
    v=[];f=[];P=[(1.26,0),(1.38,.5),(1.39,1.0),(1.30,1.45),(1.12,1.72)]
    for x in(-13,13):v+=[(x,s*a,b) for a,b in P]
    malha('par',v,[(i,i+1,i+6,i+5) for i in range(4)],'plast',True);cx((26,.48,.36),(0,s*.98,1.80),'plast',.12);cx((26,.05,.02),(0,s*.72,1.63),'janc')
cx((26,1.3,.03),(0,0,2.02),'plast');cx((.06,2.8,2.1),(7.6,0,1.0),'plast');cx((.05,.72,1.80),(7.56,0,.92),'cinzaa',.02)
luz('cs1','SPOT',0,(.80,.88,1),(2,-7,3.4),(1,0,.7),spot_size=1.2,spot_blend=.4,shadow_soft_size=.1);luz('ca','AREA',0,(1,.86,.68),(0,0,1.95),(0,0,0),size=2.4)
# ------------------------------------------------ asa de perto com gelo (x+ = frente)
G[0]='asag';AG=no((0,0,0));asa(AG,(0,-3.2,0),(0,7.5,.12),2.5,2.1,.15,'cinzaa');asa(AG,(.012,-3.2,0),(.012,7.5,.12),.20,.18,1.30,'borr');[cx((.9,.006,.004),(-1.3,-3+i*1.1,.345+.011*i),'borr',0,(0,-.02,0),AG) for i in range(9)]
GL=[];g=random.Random(8);MG=[]
for q in range(5):
    v=[];f=[];nu=12;nv=8
    for i in range(nv+1):
        for j in range(nu):t=math.pi*i/nv;a=j*math.tau/nu;p=Vector((math.sin(t)*math.cos(a),math.sin(t)*math.sin(a),math.cos(t)));v.append(tuple(p*(1+.45*NZ.noise(p*2.2+Vector((q*5,0,0)))+.18*NZ.noise(p*6+Vector((q,3,0))))))
    for i in range(nv):
        for j in range(nu):f.append((i*nu+j,i*nu+(j+1)%nu,(i+1)*nu+(j+1)%nu,(i+1)*nu+j))
    o=malha('gl',v,f,'gelo',True);o.location=(0,-9999,0);MG.append(o.data)
for i in range(1500):
    y=g.uniform(-3.0,7.2);w=abs(g.gauss(0,.34));side=g.choice((-1,1));e=.12*(y+3.2)/10.7;xx=.02-min(w,1.3)*.42;h=.335*math.sqrt(min(1,max(0,-xx+.03)/.55))*(1 if side>0 else -.45)
    o=add(bpy.data.objects.new('g',g.choice(MG)));o.parent=AG;o.location=(xx,y,e+h*.92);s=g.uniform(.035,.085)*(1.25-min(1,w));o.rotation_euler=(g.uniform(0,6),g.uniform(0,6),0);GL.append((o,s,g.uniform(0,.75)))
G[0]='floco';FL=[]
for i in range(260):o=cx((.16,.010,.010),(0,0,0),'telan');FL.append((o,g.uniform(-4,4),g.uniform(-5,7),g.uniform(-1.6,1.9),g.uniform(.7,1.4)))
# ------------------------------------------------ paineis
G[0]='pdei';cx((1.6,.05,1.3),(0,.03,0),'painel',.01);cx((.46,.03,.34),(0,0,.02),'tecla',.01);txt('ANTIGELO',(0,-.0165,.150),.026,'plast',(1.5708,0,0))
for x,t,m in((-.11,'FAULT','dei'),(.11,'ON','deg')):cx((.15,.016,.085),(x,-.014,.075),'preto',.008);cx((.125,.006,.060),(x,-.021,.075),m,.004);txt(t,(x,-.0255,.063),.032,'borr',(1.5708,0,0))
for x in(-.15,0,.15):cil(.018,.012,(x,-.018,-.045),'cinzaa',(1.5708,0,0),None,24);barra((x,-.02,-.045),(x,-.062,-.028),.007,'bordo')
[txt(t,(x,-.0165,-.090),.013,'plast',(1.5708,0,0)) for x,t in((-.15,'ASAS'),(0,'CAUDA'),(.15,'HÉLICES'))];[cx((.030,.012,.016),(x,-.002,z),g.choice(('verdel','tecla','tecla','tecla')),.003) for x in[-.7+i*.07 for i in range(21)] for z in(.34,-.26)]
for s in(-1,1):
    for k_ in(0,1):x=s*(.33+k_*.20);cil(.082,.02,(x,-.002,-.02),'preto',(1.5708,0,0),None,40);rev([(.080,0),(.090,.006),(.084,.014)],(x,0,-.02),'cinzaa',(1.5708,0,0),n=40)
G[0]='lpain'
luz('pa1','AREA',0,(1,.70,.42),(-.9,-1.0,.9),(0,0,0),size=.3);luz('pa2','AREA',0,(.45,.62,1),(1.0,-.9,.3),(0,0,0),size=.5)
G[0]='vel';cx((2.2,.05,2.2),(0,.05,0),'painel',.01);cil(.40,.03,(0,0,0),'mostr',(1.5708,0,0),None,96);rev([(.395,0),(.44,.012),(.43,.04),(.40,.045)],(0,-.0,0),'cinzaa',(1.5708,0,0),n=96)
AN=lambda v:-2.35+4.7*(v-60)/200   # angulo do ponteiro
for v in range(60,261,10):a=AN(v);M_=v%20==0;cx((.007 if M_ else .004,.004,.050 if M_ else .030),(.345*math.sin(a),-.017,.345*math.cos(a)),'vermelho' if v<100 else 'plast',0,(0,a,0));M_ and txt(str(v),(.268*math.sin(a),-.017,.268*math.cos(a)-.016),.042,'plast',(1.5708,0,0))
txt('NÓS',(0,-.017,-.19),.034,'plast',(1.5708,0,0));txt('VELOCIDADE',(0,-.017,.10),.026,'plast',(1.5708,0,0));PT=no((0,-.026,0),n='PT');cx((.014,.005,.33),(0,0,.13),'laranja',.002,pai=PT);cil(.032,.02,(0,-.004,0),'preto',(1.5708,0,0),PT,32)
for s in(-1,1):
    for z in(-.72,.72):cil(.24,.03,(s*.52,0,z),'mostr',(1.5708,0,0),None,64);rev([(.235,0),(.27,.012),(.26,.04)],(s*.52,0,z),'cinzaa',(1.5708,0,0),n=64);[cx((.005,.004,.03),(s*.52+.20*math.sin(a),-.017,z+.20*math.cos(a)),'plast',0,(0,a,0)) for a in[q*.5236 for q in range(12)]];cx((.010,.004,.19),(s*.52+.03,-.020,z+.05),'plast',0,(0,.5*s,0))
G[0]='alr';cx((1.6,.05,1.8),(0,.03,0),'painel',.01);NA=('GELO','VELOCIDADE','ANTIGELO','VELOCIDADE','DESEMPENHO','GELO','VELOCIDADE','ESTOL')
for i,t in enumerate(NA):x=-.13+(i%2)*.26;z=.24-(i//2)*.16;cx((.235,.02,.130),(x,-.012,z),'preto',.010);cx((.210,.006,.105),(x,-.022,z),'al%d'%i,.006);txt(t,(x,-.0262,z-.011),.030 if len(t)<9 else .027,'borr',(1.5708,0,0))
# ------------------------------------------------ rua / condominio
G[0]='rua';cx((90,7,.06),(0,-4,-.03),'pista');cx((400,400,.05),(0,60,-.06),'gramav');capim(1500,(40,9),'capim' if 'capim' in bpy.data.materials else 'terra',(.08,.22),None,3) if 0 else None
g=random.Random(11)
for i in range(4):
    for f_ in range(1,7):
        if f_>1 or True:casa(-24+i*16+g.uniform(-.8,.8),10+(f_-1)*17+g.uniform(-.8,.8),g.uniform(8,10.5),g.uniform(6.5,8),g.uniform(2.9,3.4),g.choice(('papel','plast','cartao')),0 if f_%2 else 0)
for f_ in range(1,7):cx((140,5.2,.05),(0,10+(f_-1)*17+8.2,-.02),'pista')
for i in range(64):x=g.uniform(-34,34);f_=g.randint(0,5);arvore(-32.3+16*g.randint(0,4)+g.uniform(-1.2,1.2),10+f_*17+g.uniform(-4,4),g.uniform(1.0,1.5),40+i,900)
for i in range(7):carro((g.uniform(-28,28),18.2+17*g.randint(0,4)+g.choice((-1.2,1.2)),0),g.choice((0,math.pi)),g.choice(('papel','preto','cinzaa')),False)
cx((90,.25,.95),(0,2.2,.45),'plast',.02);cx((90,.32,.06),(0,2.2,.95),'cinzaa',.01)
G[0]='flor';g=random.Random(3);FV=[]
for i in range(22):
    x=g.uniform(-1.9,1.9);cil(.028,.16,(x,1.72+g.uniform(-.25,.1),.10),'papel');cx((.014,.014,.034),(x,bpy.data.objects[-1].location.y if 0 else 1.72,.20),'vela',.006) if 0 else None
for o in list(GR['flor']):p=o.location;c=cx((.016,.016,.040),(p.x,p.y,.205),'vela',.007);FV.append(c)
for i in range(60):x=g.uniform(-2.3,2.3);barra((x,2.00+g.uniform(-.12,.02),.03),(x+g.uniform(-.1,.1),2.0,.40),.006,'copam2');q=add(bpy.data.objects.new('pet',g.choice(MG)));q.data=q.data.copy();q.data.materials.clear();q.data.materials.append(bpy.data.materials[g.choice(('papel','vermelho','laranja'))]);q.location=(x,1.96,.40+g.uniform(-.05,.1));q.scale=(.055,.055,.045)
# ------------------------------------------------ documentos
def papelada(t1,t2,cb,sem):
    SP=no((0,0,.003),(0,0,.07));cx((.30,.42,.003),(0,0,0),'papel',pai=SP);txt(t1,(0,.160,.0018),.0235,'tinta',pai=SP);txt(t2,(0,.132,.0018),.0135,'tinta',pai=SP);cx((.25,.001,.0004),(0,.120,.0018),'tinta',pai=SP);return SP
G[0]='rel';SP=papelada('RELATÓRIO FINAL','CENIPA  2026',0,5);linhas(SP,.25,.18,.0018,12,random.Random(5));CRB=no((0,-.145,0),(0,0,.14),n='CRB');txt('MAIS DE',(0,.008,.0052),.0275,'vermelho',pai=CRB);txt('UMA CAUSA',(0,-.024,.0052),.0275,'vermelho',pai=CRB);[cx((.22,.0022,.0004),(0,y,.0052),'vermelho',pai=CRB) for y in(-.037,.039)];[cx((.0022,.076,.0004),(x,.001,.0052),'vermelho',pai=CRB) for x in(-.11,.11)];CAB=no((0,-.145,.2),(0,0,.14),n='CAB');cx((.24,.09,.03),(0,0,.018),'tronco',.006,pai=CAB);rev([(.022,.03),(.016,.05),(.014,.09),(.024,.12),(.020,.145),(.004,.155)],(0,0,0),'tronco',pai=CAB)
G[0]='fichas';FC=[]
for i,(t,rz) in enumerate((('PILOTOS',.06),('MANUTENÇÃO',-.05),('EMPRESA',.04),('FISCALIZAÇÃO',-.06))):
    R=no((0,.155-i*.105,.004+i*.0025),(0,0,rz),n='FC%d'%i);cx((.27,.088,.0022),(0,0,0),'cartao',.001,pai=R);cx((.24,.0012,.0004),(0,.024,.0013),'vermelho',pai=R);txt(t,(0,-.016,.0013),.030 if len(t)<11 else .0275,'tinta',pai=R);FC.append(R)
G[0]='itens';SI=papelada('ITENS SEM FUNCIONAR','ANTES DA DECOLAGEM',0,3);g=random.Random(7);XX=[]
for i in range(10):
    y=.098-i*.026;cx((.014,.014,.0004),(-.113,y,.0018),'tinta',pai=SI);cx((.011,.011,.0005),(-.113,y,.0019),'papel',pai=SI);txt('%d'%(i+1),(-.090,y-.005,.0018),.0135,'tinta',pai=SI);x=-.068
    while x<.12:l=min(g.uniform(.008,.024),.122-x);cx((l,.0028,.0003),(x+l/2,y,.0018),'tinta',pai=SI);x+=l+.005
    K_=no((-.113,y,.0024),pai=SI);[cx((.024,.0032,.0004),(0,0,0),'vermelho',0,(0,0,a),K_) for a in(.785,-.785)];XX.append(K_)
G[0]='luzmesa'
for n in('m1','m2'):luz(n,'AREA',0,(1,1,1),(0,0,1),(0,0,0),size=.3)
o=luz('abaj','SPOT',0,(1,.72,.42),(-.4,.5,1.2),(0,0,0),spot_size=1.15,spot_blend=.8,shadow_soft_size=.05);o.visible_glossy=False
# ------------------------------------------------ pista
G[0]='pista';cx((420,46,.1),(0,0,-.05),'pista');cx((700,500,.1),(0,120,-.12),'terra');[cx((7,.7,.01),(-150+i*15,0,.006),'papel') for i in range(24)];[cx((420,.45,.01),(0,s*21,.006),'papel') for s in(-1,1)];[cx((.35,.35,.35),(-160+i*14,s*23.5,.2),'pistal',.1) for i in range(26) for s in(-1,1)]
for i in range(40):arvore(-120+i*6.4,62+(i%4)*5,3.0+.4*(i%3),30+i,420)
# ------------------------------------------------ janela do passageiro
G[0]='jan';rev([(.155,0),(.20,.012),(.235,.03),(.27,.032),(1.2,.032)],(0,0,0),'plast',(1.5708,0,0),n=64).scale=(1,1.35,1);AJ=no((0,0,0),n='AJ');asa(AJ,(1.15,.34,-.03),(.55,13.5,.5),2.7,1.45,.15,'cinzaa');k_=no((2.4,4.6,-.22),(0,1.5708,0),pai=AJ);rev([(.06,.0),(.24,-.12),(.42,-.5),(.50,-1.2),(.52,-2.6),(.40,-4.2),(.10,-5.2)],(0,0,0),'branca',pai=k_,n=32);rev([(.01,.42),(.14,.30),(.23,.05),(.24,-.10)],(0,0,0),'cinzaa',pai=k_,n=24);HJ=no((0,0,.10),pai=k_,n='HJ');[cx((.24,1.72,.035),(0,.98,0),'helice',.02,(0,.35,0),no((0,0,0),(0,0,j*math.tau/6),HJ)) for j in range(6)];HE.append(HJ)
# ------------------------------------------------ GENTE
from gente import *
PI=math.pi;g=random.Random(23)
def g_(grupo,nome,p,rz=0,ps='pe',**aj):
    G[0]=grupo;a=traz(nome,add,p,rz);pose(a,dict(POSES[ps],**aj));return a
def leve(*gs):
    for gr in gs:
        for o in GR[gr]:
            for m in list(o.modifiers):
                if m.type in('SUBSURF','SOLIDIFY'):o.modifiers.remove(m)
TD=['ela4','ele5','ela1','ele3','ela6','ele1','ela2','ele6','ela5','ele4','ela3','ele2'];k=0
for i in range(-5,7):
    for s in(-1,1):
        for j in range(2):
            if g.random()<.22:continue
            nm=TD[k%12];k+=1;y=s*(.46+j*.47);g_('pax',nm,(i*.80+.04,y,-.42-(.04 if nm[:3]=='ele' else 0)),PI/2,'senta',head=(g.uniform(-2,16),0,g.choice((0,0,34*s*(1 if j==1 else -.6),12))))
# moradores e socorro na rua de Vinhedo; familias nas velas; passageira na janela
for nm,x,y,rz,ps in(('ela6',-1.7,.6,PI-.1,'maoboca'),('ele7',-1.1,.5,PI+.1,'pe'),('ela3',.2,.9,PI,'chora'),('ele1',.95,.4,PI+.15,'maos_tras'),('men1',-.5,.7,PI,'pe'),('ela1',2.0,.8,PI+.2,'maoboca')):g_('mora',nm,(x,y,15.6),rz,ps)
G[0]='mora';cx((40,14,.3),(0,-2.9,15.45),'concreto');cx((900,30,26),(0,330,13),'gramav');cx((40,.06,.06),(0,3.5,16.6),'ferro');[cx((.03,.03,1.0),(-10+i*.25,3.5,16.1),'ferro') for i in range(80)]
for nm,x,y,rz,ps in(('ela6',-.55,.55,PI-.05,'chora'),('ele5',.02,.45,PI+.1,'pe'),('ela2',.95,.65,PI+.25,'maoboca'),('ele4',-1.35,.7,PI-.25,'pe')):g_('luto',nm,(x,y,0),rz,ps,**({'head':(18,0,0)} if ps=='pe' else {}))
g_('olhaj','ela1',(-.13,-.80,-1.63),PI-.30,'pe',head=(-2,0,-16))
# ---- tres poltronas: o que cada um levava
G[0]='obj';mat('tecf',(.10,.14,.24),.9,.3,22,.002);mat('jaleco',(.74,.76,.77),.9,.06,9,.004);mat('pelu',(.36,.20,.085),1,.35,40,.006);mat('pelc',(.62,.45,.27),1,.25,40,.005);mat('cap1',(.05,.13,.22),.5,.1);mat('cap2',(.40,.06,.05),.5,.1);mat('cap3',(.13,.20,.10),.5,.1);mat('crach',(.78,.80,.80),.4,.05)
for j in range(3):
    x=-.62+j*.62;cx((.54,.52,.16),(x,0,.40),'tecf',.06);cx((.54,.14,.80),(x,.30,.82),'tecf',.07,(-.14,0,0));cx((.34,.10,.22),(x,.37,1.27),'plast',.05,(-.14,0,0));[cx((.05,.46,.05),(x+q*.31,.02,.66),'plast',.02) for q in(-1,1)]
cx((3.4,.1,2.4),(0,.62,1.1),'plast');[cx((.28,.05,.38),(-.62+j*.62,.57,1.58),'janl',.09) for j in(0,1,2)];cx((3.4,1.6,.05),(0,0,-.02),'carpete')
# jaleco dobrado com estetoscopio e cracha
for q in range(4):cx((.34-.012*q,.28-.012*q,.022),(-.62,-.02,.495+q*.022),'jaleco',.010,(0,0,.05*(q%2)))
def tubo(P,rr,m,n=10):
    for a_,b_ in zip(P,P[1:]):barra(a_,b_,rr,m)
    [rev([(.0001,-rr),(rr*.9,-rr*.4),(rr*.9,rr*.4),(.0001,rr)],p,m,n=10) for p in P[1:-1]]
TB=[(-.62+.115*math.cos(a),-.03+.085*math.sin(a),.590) for a in[q*.314 for q in range(17)]];tubo(TB,.0055,'preto');P0=TB[-1];tubo([P0,(-.66,-.13,.592),(-.60,-.155,.592),(-.565,-.135,.592)],.0055,'preto');cil(.024,.012,(-.55,-.128,.594),'cinzaa',n=28);cil(.019,.016,(-.55,-.128,.594),'plast',n=28);tubo([TB[0],(-.49,.03,.592),(-.48,.085,.592)],.004,'cinzaa')
cx((.075,.105,.003),(-.70,-.10,.588),'crach',.002,(0,0,.25));txt('CONGRESSO',(-.702,-.078,.5905),.0105,'cap1',(0,0,.25));txt('ONCOLOGIA',(-.698,-.094,.5905),.0100,'cap2',(0,0,.25));cx((.050,.004,.0005),(-.692,-.118,.5902),'cinzaa',0,(0,0,.25))
# livros do professor, oculos
for q,(m,w,a) in enumerate((('cap1',.21,.06),('cap2',.19,-.10),('cap3',.20,.16))):
    z=.497+q*.036;cx((w,.27,.030),(0,-.02,z),'papel',.002,(0,0,a));[cx((w+.008,.278,.004),(0,-.02,z+h_*.016),m,.001,(0,0,a)) for h_ in(-1,1)];cx((.004,.278,.034),(-(w/2+.003)*math.cos(a),-.02-(w/2+.003)*math.sin(a),z),m,.001,(0,0,a))
for q in(-1,1):rev([(.020,-.0015),(.0225,0),(.020,.0015)],(q*.027,-.05,.602),'preto',(.25,0,0),n=24);barra((q*.048,-.05,.604),(q*.050,.05,.596),.0016,'preto')
barra((-.006,-.05,.606),(.006,-.05,.606),.0016,'preto')
# ursinho com cinto
def bola(p,e,m):o=rev([(max(.0001,math.sin(math.pi*i/12)),-math.cos(math.pi*i/12)) for i in range(13)],p,m,n=24);o.scale=e;return o
X0=.62;bola((X0,.06,.60),(.085,.075,.10),'pelu');bola((X0,.045,.765),(.078,.072,.072),'pelu');bola((X0,-.022,.750),(.034,.028,.027),'pelc');bola((X0,-.050,.758),(.011,.008,.008),'preto');[bola((X0+q*.062,.060,.825),(.027,.016,.027),'pelu') for q in(-1,1)];[bola((X0+q*.030,-.020,.785),(.0085,.006,.0085),'preto') for q in(-1,1)];[bola((X0+q*.088,.01,.625),(.030,.050,.034),'pelu') for q in(-1,1)];[bola((X0+q*.055,-.065,.535),(.036,.070,.036),'pelu') for q in(-1,1)];[bola((X0+q*.055,-.128,.540),(.026,.012,.026),'pelc') for q in(-1,1)];cx((.24,.14,.034),(X0,.03,.575),'cap1',.010,(.35,0,0));cx((.045,.016,.036),(X0,-.045,.560),'cinzaa',.005,(.35,0,0))
luz('ob1','AREA',0,(1,.80,.58),(-1.2,-1.3,2.0),(0,0,.6),size=.5);luz('ob2','AREA',0,(.55,.72,1),(1.3,.2,1.9),(0,0,.6),size=.5)
# ---- portao errado
G[0]='por';mat('piso',(.34,.34,.33),.12,.12,1.2,.0006,coat=.4);mat('vigas',(.10,.11,.12),.4,.1);emi('plac',(1,.72,.05),1.5);cx((40,16,.1),(0,-7,-.05),'piso');cx((40,.3,.35),(0,.10,.17),'vigas');cx((40,.3,.5),(0,.10,4.4),'vigas');cx((40,14,.1),(0,-7,4.7),'plast');[cx((.10,.22,4.4),(-16+i*2.4,.10,2.2),'vigas',.01) for i in range(17)]
cx((1.7,.14,.62),(-.55,-1.6,3.15),'preto',.02);cx((1.66,.01,.58),(-.55,-1.675,3.15),'plac',.01);txt('PORTÃO 3',(-.55,-1.684,3.06),.27,'preto',(1.5708,0,0));[barra((-.55+q*.7,-1.6,3.4),(-.55+q*.7,-1.6,4.7),.015,'vigas') for q in(-1,1)]
def cadeiras(y,n,x0):
    for i in range(n):
        x=x0+i*.62;cx((.54,.48,.06),(x,y,.43),'poltr',.03);cx((.54,.06,.46),(x,y-.25,.72),'poltr',.03,(.12,0,0))
    cx((n*.62,.06,.06),(x0+(n-1)*.31,y,.34),'cinzaa');[cx((.06,.40,.34),(x0+q*(n-1)*.62,y,.17),'cinzaa') for q in(0,1)]
cadeiras(-2.2,7,-2.1)
for nm,x,y,rz,ps in(('ela1',-1.48,-2.22,PI,'senta'),('ele4',-.86,-2.22,PI-.15,'senta'),('ela4',.38,-2.22,PI+.1,'senta'),('ele5',1.00,-2.22,PI,'senta')):g_('porg',nm,(x,y,-.42-(.04 if nm[:3]=='ele' else 0)),rz,ps,head=(16 if nm in('ele4','ela4') else 2,0,0))
for nm,x,y,rz,ps in(('ele1',1.75,-1.1,PI+.2,'pe'),('ela3',2.25,-1.0,PI-.3,'conversa')):g_('porg',nm,(x,y,0),rz,ps)
# ---- casas de Vinhedo vistas de cima, com piscina, rua e arvores; o aviao gira acima
G[0]='bai';mat('agua',(.05,.26,.34),.06,.1);mat('calc',(.42,.40,.36),.9,.15,2);g=random.Random(41);chao_aereo('campo',z=-1.2,neb=(.66,.72,.80));cx((900,900,.1),(0,120,-.08),'gramav');mat('telha2',(.30,.11,.055),.85,.35,5,.02)
for f_ in range(-3,13):
    y=f_*34;cx((620,7,.06),(0,y+15,-.02),'pista');[cx((620,1.6,.10),(0,y+15+q*4.4,0),'calc') for q in(-1,1)]
    for c_ in range(-13,14):
        x=c_*17+g.uniform(-1.2,1.2)
        for q in(-1,1):
            if g.random()<.10:continue
            yy=y+(3.5 if q>0 else -8)+g.uniform(-.8,.8);casa(x,yy,g.uniform(9,12.5),g.uniform(7,8.5),g.uniform(3,3.8),g.choice(('papel','plast','cartao')),0 if q<0 else PI)
            if g.random()<.33:cx((5.2,2.6,.10),(x+g.uniform(-2,2),yy+(-7.2 if q<0 else 6.4) if 0 else y-2.2,.03),'agua',.4)
for f_ in range(-3,13,2):cx((6,620,.06),(-58+((f_*37)%90),150,-.015),'pista')
MA=[]
for i in range(900):
    x=g.uniform(-235,235);y=g.uniform(-110,420)
    if abs(((y-15+17)%34)-17)<5.5:continue
    if not MA:
        G[0]='lixo';mata(1,1,1,1,-500,9);MA=[o.data for o in GR['lixo'] if o.name.startswith('copa')];G[0]='bai'
    o=add(bpy.data.objects.new('cpb',g.choice(MA)));e_=g.uniform(1.3,2.9);o.location=(x,y,e_*.9);o.scale=(e_,e_,e_*1.1)
for i in range(46):carro((g.uniform(-190,190),15+34*g.randint(-3,10)+g.choice((-1.7,1.7)),0),g.choice((0,PI)),g.choice(('papel','preto','cinzaa')),False)
# ---- jardim quieto: balanco, regador, flores. A sombra passa.
G[0]='jar';mat('muroj',(.62,.58,.50),.9,.15,2,.004);mat('madb',(.34,.17,.07),.6,.4,3,.002,st=(.6,6,6));cx((60,40,.1),(0,8,-.05),'gramav');capim(5200,(-4.5,4.5,-2.4,6),'mato' if 'mato' in MT else 'gramav',(.05,.15),None,5);casa(0,13.5,15,8,3.4,'papel');[cx((.25,20,2.2),(q*8.2,6,1.1),'muroj') for q in(-1,1)];arvore(-4.6,7.5,1.7,5,5200);arvore(5.9,9.0,1.5,6,4200)
BAL=no((1.0,4.6,2.55),n='BAL');[barra((1.0-1.05,4.6+q*.55,0),(1.0-1.05,4.6,2.6),.045,'madb') for q in(-1,1)];[barra((1.0+1.05,4.6+q*.55,0),(1.0+1.05,4.6,2.6),.045,'madb') for q in(-1,1)];barra((-.12,4.6,2.6),(2.12,4.6,2.6),.050,'madb');[barra((q*.26,0,0),(q*.26,0,-2.05),.009,'cinzaa',BAL) for q in(-1,1)];cx((.60,.24,.04),(0,0,-2.06),'madb',.01,pai=BAL)
cx((9,.9,.30),(0,8.6,.12),'terra',.08)
for i in range(150):x=g.uniform(-4.3,4.3);y=g.uniform(8.2,9.0);barra((x,y,.2),(x+g.uniform(-.05,.05),y,.62),.006,'copam2');q=bola((x,y,.66),(.055,.055,.040),g.choice(('papel','vermelho','laranja')))
G[0]='somb';SOMB=no((0,0,0),n='SOMB');cx((27,1.9,.02),(0,0,0),'preto',pai=SOMB);cx((2.2,24,.02),(0,0,0),'preto',pai=SOMB);cx((8,1.2,.02),(0,-12,0),'preto',pai=SOMB)
for o in SOMB.children:o.visible_camera=False;o.visible_diffuse=False;o.visible_glossy=False
# ---- relogio parado as 13:22, mesa posta
G[0]='hor';cx((8,.1,5),(0,.08,2),'muroj');cil(.30,.05,(0,0,1.9),'madb',(1.5708,0,0),None,64);cil(.268,.02,(0,-.028,1.9),'papel',(1.5708,0,0),None,64)
for q in range(12):a=q*math.pi/6;cx((.012,.004,.045 if q%3==0 else .026),(.232*math.sin(a),-.040,1.9+.232*math.cos(a)),'preto',0,(0,a,0))
for a,l,w in((math.tau*(13+22/60)/12,.13,.016),(math.tau*22/60,.20,.011)):PO=no((0,-.046,1.9),(0,a,0));cx((w,.004,l),(0,0,l/2-.015),'preto',.002,pai=PO)
SEG=no((0,-.050,1.9),n='SEG');cx((.004,.003,.235),(0,0,.085),'vermelho',pai=SEG);cil(.012,.014,(0,-.046,1.9),'preto',(1.5708,0,0))
cx((2.6,1.1,.06),(0,-.75,.74),'madb',.01);[cx((.07,.07,.72),(a*1.2,-.75+b*.45,.36),'madb') for a in(-1,1) for b in(-1,1)]
def prato(x,y):rev([(.0001,.0),(.075,.0),(.125,.018),(.130,.020),(.078,.006),(.0001,.006)],(x,y,.772),'papel',n=48);barra((x-.165,y-.07,.776),(x-.165,y+.08,.776),.005,'cinzaa');barra((x+.165,y-.07,.776),(x+.165,y+.08,.776),.005,'cinzaa');rev([(.026,0),(.030,.11),(.028,.11),(.024,.004)],(x+.16,y+.17,.772),'vidro',n=28)
prato(-.55,-.85);prato(.55,-.85);rev([(.045,0),(.060,.06),(.035,.16),(.045,.20)],(0,-.55,.772),'cap1',n=36)
for q in range(7):a=q*.9;barra((0,-.55,.95),(.10*math.cos(a),-.55+.07*math.sin(a),1.16+.03*(q%3)),.004,'copam2');bola((.10*math.cos(a),-.55+.07*math.sin(a),1.18+.03*(q%3)),(.030,.030,.022),'papel')
cx((.19,.02,.25),(-.95,-.36,.90),'madb',.006,(-.16,0,.25));cx((.15,.006,.20),(-.948,-.374,.90),'crach',0,(-.16,0,.25));luz('ho1','SPOT',0,(1,.74,.44),(-2.2,-2.3,2.6),(0,-.2,1.5),spot_size=.9,spot_blend=.8,shadow_soft_size=.25);luz('ho2','AREA',0,(.45,.62,1),(2.2,-2.0,2.0),(0,0,1.3),size=1)
leve('pax','mora','porg')
aplica();C.transparent_max_bounces=12
Q=json.load(open(A+'/marcos.json'))
def dia_(f=.10,es=4,el=30,rot=-70,ex=0,c=(1,.92,.82),nb=(.74,.84,.96)):ceu(None,f,el,rot);sol(es,c,(-.75,.25,.75));neblina(nb,.80);S.view_settings.exposure=ex
def gira(u):
    for o in HE:o.rotation_euler=(0,0,u*31)
def cena(n,u,d):
    k=u/d;e=ss(0,d,u);visivel(VIS[n]);padrao(0);sol(0);zera(('abaj','m1','m2','cs1','ca','pa1','pa2','ob1','ob2','ho1','ho2'));AT.location=(0,0,0);AT.rotation_euler=(.018*math.sin(u*.9),0,0);gira(u);E('janl',4);E('dei',0);E('deg',0);E('vela',12);[E('al%d'%i,.05) for i in range(8)]
    if n=='celular':
        ceu((.012,.016,.025),1);S.view_settings.exposure=.3;L_('abaj',20,None,(-.6,.4,1.0),(0,0,0));L_('m2',1.6,(.42,.60,1),(.7,-.4,.5),(0,0,0));q=.25+.05*k;PB.scale=(q,1,1);PB.location.x=-.030*(1-q);olha((lp(.10,.0,e),lp(-.30,-.17,e),lp(.40,.27,e)),(0,lp(.0,.008,e),0),34,2.8,(0,0,.01),lp(.10,.03,e))
    if n=='decola':
        dia_(.09,3,24,50,.1);x=lp(-60,30,k**1.25);z=lp(0,8.5,ss(.35*d,d*1.05,u)**1.5);AT.location=(x,0,2.25+z);AT.rotation_euler=(0,-.17*ss(.28*d,.6*d,u),0);olha(Vector((lp(26,30,k),lp(-34,-30,k),lp(2.6,2.2,k)))+mao(u,.06),(x*.75+5,0,3.2+z*.8),28,5,(x,0,3))
    if n=='assentos':
        ceu((0,0,0),0);L_('cs1',5200);L_('ca',26);S.view_settings.exposure=.1;olha((lp(-4.6,-2.8,k),lp(.05,-.05,k),lp(1.38,1.32,k)),(4,0,lp(.98,1.0,k)),23,2.8,(lp(-2.4,0,k),.4,1))
    if n=='gelo':
        ceu((.20,.25,.32),.8);sol(1.6,(.78,.88,1),(.4,-.5,.8));S.view_settings.exposure=.15;q=.25+.85*k
        for o,s,at in GL:r_=s*ss(at*.8,at*.8+.35,q);o.scale=(max(r_,.0001),)*3
        for o,x0,y0,z0,v in FL:o.location=(4-((4-x0+u*26*v)%8),y0,z0);
        olha((lp(1.9,1.35,e),lp(-2.3,-1.5,e),lp(.95,.70,e)),(lp(-.2,-.05,e),lp(1.6,1.1,e),0),28,2.8,(0,lp(-.2,.2,e),.1),lp(-.10,-.04,e))
    if n=='degelo':
        t0=Q['falha'];ceu((.01,.012,.016),1);S.view_settings.exposure=.25;L_('pa1',9);L_('pa2',4);on=u<t0;E('deg',.55 if on else .02);E('dei',0.03 if on else (1.1 if int((u-t0)*2.4)%2==0 else .15));olha(Vector((lp(.34,.0,e),lp(-1.05,-.72,e),lp(.24,.06,e)))+mao(u,.0012),(0,0,lp(.03,.03,e)),34,2.8,(0,-.02,.05),lp(.06,0,e))
    if n=='rota':
        dia_(.09,3.2,28,-70,-.1);olha(Vector((lp(-34,-27,k),lp(-34,-37,k),lp(17,12,k)))+mao(u,.10),(lp(1,0,k),0,-.3),27,8,(0,-3,0))
    if n=='veloc':
        ceu((.01,.012,.016),1);S.view_settings.exposure=.3;L_('pa1',16);L_('pa2',7);v=lp(191,112,ss(.08*d,d*1.02,u))+1.2*math.sin(u*7);PT.rotation_euler=(0,AN(v),0);olha(Vector((lp(.34,.02,e),lp(-1.75,-1.18,e),lp(.28,.02,e)))+mao(u*1.5,.003),(0,0,0),33,3.2,(0,-.02,0),lp(.08,-.02,e))
    if n=='alertas':
        ceu((.006,.008,.012),1);S.view_settings.exposure=.25;L_('pa1',5);L_('pa2',3);t0=Q['oito']
        for i in range(8):t=u-t0-i*.24;E('al%d'%i,.05 if t<0 else .85*(.45+.55*(int(t*2.6)%2==0)))
        olha(Vector((lp(-.30,.0,e),lp(-1.25,-.98,e),lp(.14,.02,e)))+mao(u*1.6,.003),(0,0,.0),34,2.8,(0,-.02,0),lp(-.07,0,e))
    if n=='objetos':
        ceu((.20,.25,.33),.5);E('janl',2.4,(.80,.88,1));L_('ob1',26);L_('ob2',13);S.view_settings.exposure=.15;q=[(-.62,.0),(-.62,Q['o1']),(0,Q['o1']+.5),(0,Q['o2']),(.62,Q['o2']+.5),(.62,99)];x=q[0][0]
        for (a,ta),(b,tb) in zip(q,q[1:]):
            if u>=ta:x=lp(a,b,ss(ta,tb,u))
        olha((x+.10,lp(-.98,-.90,k),1.13),(x,.02,.60),33,2.8,(x,-.04,.59))
    if n=='portao':
        dia_(.10,3.2,26,-150,.15,(1,.90,.76));sol(3.2,(1,.90,.76),(.55,.45,.5));x=lp(-30,62,k);AT.location=(x,62,lp(3,15,k**1.6));AT.rotation_euler=(0,-.16,0);olha(Vector((lp(.5,.15,e),lp(-6.4,-5.2,e),lp(1.55,1.50,e)))+mao(u,.006),(lp(.1,.0,e),4,lp(1.9,2.05,e)),27,3.5,(0,-2,1.2))
    if n=='perde':
        dia_(.09,3.2,28,-70,-.05);h_=lp(150,60,k);AT.location=(0,0,h_);t_=ss(.25*d,.55*d,u);AT.rotation_euler=(.55*t_*math.sin(u*1.3+.4),.18*t_,1.9*max(0,u-.3*d)*t_);a_=-1.0;olha(Vector((lp(30,44,k),lp(-50,-60,k),h_+lp(20,34,k)))+mao(u,.25),(0,0,h_-lp(1,6,k)),lp(30,34,k),8,(0,0,h_))
    if n=='parafuso':
        dia_(.10,3.4,34,-120,-.05);h_=lp(190,66,k);AT.location=(lp(-3,4,k),150,h_);AT.rotation_euler=(.10*math.sin(u*2.1),.13,u*math.tau/3.1);neblina((.70,.80,.92),.8);olha(Vector((lp(-16,-6,k),lp(-52,-44,k),lp(96,84,k)))+mao(u,.18),(0,150,lp(104,40,k)),lp(30,36,k),8,(0,150,h_))
    if n=='vinhedo':
        ceu(None,.085,34,-120);sol(2.6,(1,.92,.80),(-.6,-.35,.65));S.view_settings.exposure=.1;h_=lp(118,44,k**1.1);AT.location=(lp(-12,-6,k),230,h_*.80+lp(14,0,k));AT.rotation_euler=(.1,.13,u*math.tau/3.1+1);olha((lp(-.7,.4,k),lp(-3.9,-3.2,k),lp(17.0,16.9,k)),(lp(-.6,.0,k),20,lp(20.5,19.0,k)),27,5,(0,.6,16.5))
    if n=='jardim':
        t0=Q['sombra'];ceu(None,.10,44,-120);sol(4.2,(1,.93,.82),(-.45,-.45,.9));q=(u-t0)/1.5;S.view_settings.exposure=.05-.0*q;SOMB.location=(lp(-17,8,q),lp(-16,6,q),lp(40,16,min(1,max(0,q))));SOMB.rotation_euler=(0,0,u*1.9);BAL.rotation_euler=(.13*math.sin(u*2.1)*math.exp(-u*.12),0,0)
        if not 0<q<1:SOMB.location=(0,-900,0)
        fl=ss(t0+1.45,t0+1.62,u);S.view_settings.exposure=lp(.05,5.5,fl) if u<t0+1.75 else lp(5.5,-.1,ss(t0+1.75,t0+2.7,u))
        olha(Vector((lp(-.7,-.2,k),lp(-4.2,-3.4,k),lp(1.45,1.35,k)))+mao(u,.01),(lp(.45,.6,k),6,lp(1.35,1.5,k)),27,4,(1,4.6,1))
    if n=='hora':
        ceu((.02,.028,.045),1);L_('ho1',210);L_('ho2',26);S.view_settings.exposure=.15;ts=Q['para'];v_=min(math.floor(u)+ss(0,.10,u%1),math.floor(ts)+.0);SEG.rotation_euler=(0,(v_-1)*math.tau/60+.0,0);olha((lp(.42,.05,e),lp(-3.6,-2.7,e),lp(1.50,1.52,e)),(0,-.2,lp(1.36,1.52,e)),30,3.2,(0,0,1.9))
    if n=='velas':
        ceu((.05,.075,.13),.7);S.view_settings.exposure=.55;E('vela',16+3*math.sin(u*9)*math.sin(u*4));olha((lp(-.9,.3,k),lp(-3.6,-3.1,k),lp(1.15,1.0,k)),(0,2.2,lp(.55,.60,k)),30,2.8,(0,1.8,.25))
    if n=='relatorio':
        t0=Q['bate'];ceu((.015,.02,.03),1);S.view_settings.exposure=.25;L_('abaj',24,None,(-.5,.5,1.0),(0,0,0));L_('m2',1.3,(.42,.60,1),(.8,-.5,.6),(0,0,0));z=lp(.34,.004,ss(t0-.28,t0,u)) if u<t0+.12 else lp(.004,.5,ss(t0+.12,t0+.7,u));CAB.location=(.35*ss(t0+.2,t0+.8,u),-.145,z);CRB.scale=(1,)*3 if u>=t0 else (.0001,)*3;olha((lp(.16,.02,e),lp(-.62,-.46,e),lp(.66,.58,e)),(0,lp(.02,-.02,e),0),36,4,(0,-.08,0),lp(.06,-.03,e))
    if n=='falhas':
        ceu((.015,.02,.03),1);S.view_settings.exposure=.25;L_('abaj',24,None,(-.5,.5,1.0),(0,0,0));L_('m2',1.3,(.42,.60,1),(.8,-.5,.6),(0,0,0))
        for i,R in enumerate(FC):q=ss(Q['f%d'%i]-.20,Q['f%d'%i],u);R.location=(.5*(1-q)*(-1)**i,.155-i*.105,.004+i*.0025+.22*(1-q));R.hide_render=False;R.scale=(1,)*3 if q>0 else (.0001,)*3
        olha((lp(-.10,.03,e),lp(-.58,-.44,e),lp(.66,.62,e)),(0,lp(.01,-.01,e),0),34,4,(0,0,0),lp(-.05,.02,e))
    if n=='itens':
        ceu((.015,.02,.03),1);S.view_settings.exposure=.25;L_('abaj',24,None,(.5,.5,1.0),(0,0,0));L_('m2',1.3,(.42,.60,1),(-.8,-.5,.6),(0,0,0))
        for i,R in enumerate(XX):q=ss(0,.12,u-Q['dez']-i*.16);R.scale=(max(.0001,q*(1.8-.8*q)),)*3
        olha((lp(-.16,.02,e),lp(-.56,-.40,e),lp(.62,.57,e)),(0,lp(.03,-.005,e),0),36,4,(0,0,0),lp(-.07,.02,e))
    if n=='janela':
        dia_(.085,3.0,22,-75,-.1,(1,.86,.70));AJ.location=(-.2,0,-1.25);AJ.rotation_euler=(.012*math.sin(u*.8),0,0);L_('ca',0);olha(Vector((lp(.22,.14,k),lp(-1.55,-1.30,k),lp(.16,.12,k)))+mao(u,.004),(lp(.02,.0,k),0,0),27,11,(0,0,0))
    if n=='fim':
        ceu(None,.085,4,-70);sol(2.6,(1,.60,.36),(-.9,.25,.14));neblina((.86,.60,.44),.56);S.view_settings.exposure=.1;AT.location=(lp(-26,58,k),105,20);AT.rotation_euler=(0,0,.25);olha((0,-30,lp(40,37,k)),(lp(-9,18,k),105,lp(15,18,k)),29,8,(0,105,18))
VIS=dict(objetos=['obj','cab'] if 0 else ['obj'],portao=['por','porg','pista','atr'],perde=['camp','atr'],parafuso=['bai','atr'],jardim=['jar','somb'],hora=['hor'],celular=['mesa','cel','luzmesa'],decola=['pista','atr'],assentos=['cab','pax'],gelo=['asag','floco'],degelo=['pdei','lpain'],rota=['camp','atr'],veloc=['vel','lpain'],alertas=['alr','lpain'],vinhedo=['rua','mora','atr'],velas=['rua','flor','luto'],relatorio=['mesa','rel','luzmesa'],falhas=['mesa','fichas','luzmesa'],itens=['mesa','itens','luzmesa'],janela=['olhaj','jan','camp'],fim=['camp','atr'])
MOV=[AT,BAL,SOMB,SEG,CAB,CRB,PT,PB]+HE+FC+XX+[x[0] for x in FL]
roda(cena,MOV)

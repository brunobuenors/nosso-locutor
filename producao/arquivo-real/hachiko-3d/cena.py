from extra import *
import numpy as np
from mathutils import noise as NZ
def veio(nome,c1,c2,esc=7):
    m=MT[nome];t=m.node_tree;N=t.nodes.new;L=t.links.new;b=t.nodes['Principled BSDF'];tc=N('ShaderNodeTexCoord');w=N('ShaderNodeTexWave');w.wave_type='BANDS';w.bands_direction='X';w.inputs['Scale'].default_value=esc*.16;w.inputs['Distortion'].default_value=0;L(tc.outputs['Object'],w.inputs['Vector']);mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=(28,28,1.3);L(tc.outputs['Object'],mp.inputs[0]);n=N('ShaderNodeTexNoise');n.inputs['Scale'].default_value=1.6;n.inputs['Detail'].default_value=8;L(mp.outputs[0],n.inputs['Vector']);k=N('ShaderNodeMapRange');k.inputs[1].default_value=.30;k.inputs[2].default_value=.70;L(n.outputs[0],k.inputs[0]);q=N('ShaderNodeMix');q.data_type='RGBA';L(k.outputs[0],q.inputs[0]);q.inputs[6].default_value=(*c1,1);q.inputs[7].default_value=(*c2,1);j=N('ShaderNodeMapRange');j.inputs[1].default_value=.0;j.inputs[2].default_value=.05;j.inputs[3].default_value=.22;j.inputs[4].default_value=1;L(w.outputs[1],j.inputs[0]);h=N('ShaderNodeMix');h.data_type='RGBA';h.blend_type='MULTIPLY';h.inputs[0].default_value=1;L(q.outputs[2],h.inputs[6]);L(j.outputs[0],h.inputs[7]);L(h.outputs[2],b.inputs['Base Color'])
    u=N('ShaderNodeBump');u.inputs['Distance'].default_value=.006;ad=N('ShaderNodeMath');ad.operation='MULTIPLY';L(n.outputs[0],ad.inputs[0]);L(j.outputs[0],ad.inputs[1]);L(ad.outputs[0],u.inputs['Height']);L(u.outputs[0],b.inputs['Normal'])
LQ=[];PT=[]
def semtampa_(o):
    import bmesh
    b=bmesh.new();b.from_mesh(o.data);bmesh.ops.delete(b,geom=[f for f in b.faces if len(f.verts)>4],context='FACES');b.to_mesh(o.data);b.free();return o
JP=bpy.data.fonts.load(A+'/jp.ttf')
def tj(t,p,tam,m,rot=(0,0,0),pai=None,ex=.004):
    o=txt(t,p,tam,m,rot,pai);o.data.font=JP;o.data.extrude=ex;o.data.align_y='CENTER';return o
MADS=[]
for i,c in enumerate(((.135,.070,.036),(.100,.052,.028),(.165,.092,.050),(.085,.050,.032))):mat('mad%d'%i,c,.62,.5,1.3,.006,st=(1,1,9) if i%2 else (9,1,1));MADS.append('mad%d'%i)
[veio('mad%d'%i,a,b) for i,(a,b) in enumerate((((.045,.022,.012),(.205,.108,.055)),((.032,.017,.010),(.150,.080,.043)),((.060,.032,.017),(.25,.140,.075)),((.028,.018,.013),(.125,.076,.050))))];mat('madc',(.25,.15,.085),.6,.4,2,.004,st=(1,1,8));mat('telha',(.085,.095,.115),.42,.45,1.2,.004);mat('telha2',(.12,.10,.095),.5,.4,1.2,.004);mat('neve',(.80,.85,.93),.62,.06,1.5,.006,sub=.25);mat('rebb',(.42,.38,.31),.9,.4,1.1,.008);mat('gelo',(.75,.85,.95),.12,.1,6,coat=.5);mat('pedra',(.16,.16,.17),.8,.4,2,.01);mat('pano',(.035,.07,.16),.9,.3,4,.002);mat('pano2',(.33,.045,.03),.9,.3,4,.002);mat('tintab',(.86,.84,.78),.8,.1);mat('tintap',(.02,.018,.016),.7,.1);mat('fio',(.01,.01,.012),.6,.1);mat('palha',(.36,.27,.12),.95,.4,6,.004);mat('pelo',(.60,.40,.215),.85,.25,5);mat('peloc',(.80,.70,.56),.88,.15,5);mat('coleira',(.14,.05,.025),.5,.2,coat=.3);mat('tijolo',(.27,.10,.065),.85,.45,2.2,.006);mat('creme',(.52,.46,.36),.8,.3,1.1,.006);mat('gente0',(.025,.028,.045),.95,.3);mat('gente1',(.07,.035,.035),.95,.3);mat('gente2',(.045,.05,.045),.95,.3);mat('sombr',(.30,.17,.08),.8,.3);mat('galho',(.045,.032,.025),.9,.4,3,.008)
emi('papelq',(1,.56,.22),3.2);emi('papelf',(1,.62,.28),1.5);emi('lanv',(1,.16,.05),3.4);emi('lanb',(1,.66,.32),4.2);emi('bulbo',(1,.72,.40),40);emi('floco',(.82,.90,1),.85);emi('estl',(1,.64,.30),6.5);emi('relog',(1,.80,.52),2.6)
rg=random.Random(7)
def telhado(R,w,c,ang,z0,y0,m,neve=.75,sem=0,passo=.265):
    """agua de telhado: desce para -y. beiral em (y0,z0), sobe para +y com comprimento c. telhas onduladas + neve"""
    nf=max(5,int(c/.27));nx=int(w/passo)*6;v=[];f=[];ca,sa=math.cos(ang),math.sin(ang)
    for i in range(nf):
        for e in(0,1):
            s=(i+e)*c/nf;h0=.045 if e==0 else .012
            for j in range(nx+1):
                x=-w/2+w*j/nx;q=math.cos(j*math.tau/6)*.5+.5;h=h0+.055*q**1.6;v.append((x,y0+s*ca-h*sa,z0+s*sa+h*ca))
    n=nx+1
    for r in range(2*nf-1):
        for j in range(nx):a=r*n+j;f.append((a,a+1,a+n+1,a+n))
    o=malha('tel',v,f,m,False);o.parent=R
    for j in range(int(w/passo)+1):cil(.062,.05,(-w/2+j*passo,y0-.01,z0+.055),m,(1.5708,0,0),R,12)
    cx((w,.05,.10),(0,y0+.05,z0-.02),'mad1',pai=R)
    for j in range(int(w/.45)+1):cx((.05,min(c*ca,1.1),.07),(-w/2+.08+j*(w-.16)/int(w/.45),y0+min(c*ca,1.1)/2,z0-.09+min(c*ca,1.1)/2*sa/ca),'mad1',0,(ang,0,0),R)
    if neve:
        mx=int(w/.07);my=int(c/.07);v=[];f=[]
        for i in range(my+1):
            for j in range(mx+1):
                x=-w/2+w*j/mx;s=-.07+(c+.13)*i/my;b=min(s/.05+.35,1,(c-s+.1)/.1)*min(1,(w/2-abs(x))/.08+.15);nn=NZ.noise(Vector((x*1.1+sem,s*1.3,sem)))+.5*NZ.noise(Vector((x*3.7,s*3.3+sem,1)));h=.045+.16*neve*max(0,b)**.5+.075*nn*min(1,b)-.10*(1-neve)
                v.append((x,y0+s*ca-h*sa,z0+s*sa+h*ca))
        k=mx+1
        for i in range(my):
            for j in range(mx):a=i*k+j;f.append((a,a+1,a+k+1,a+k))
        f+=[(j+1,j,len(v)+j,len(v)+j+1) for j in range(mx)];v+=[(v[j][0],v[j][1]+.05,v[j][2]-.075-.03*NZ.noise(Vector((v[j][0]*5,sem,0)))) for j in range(mx+1)];malha('nvt',v,f,'neve',True).parent=R;gg=random.Random(sem);[rev([(.0015,-gg.uniform(.08,.26)),(.007,-.05),(.012,0)],(gg.uniform(-w/2+.1,w/2-.1),y0-.05,z0+.01),'gelo',pai=R,n=7) for _ in range(int(w*3.2))]
def grade_(R,x,y,z,w,h,nv,nh,m='mad1',e=.022):
    [cx((e,.03,h),(x-w/2+w*i/nv,y,z),m,pai=R) for i in range(nv+1)];[cx((w,.03,e),(x,y-.004,z-h/2+h*i/nh),m,pai=R) for i in range(nh+1)]
def loja(x,y,lado,w,tipo,sem):
    """casa-loja de madeira. frente em -y local; lado=-1 esquerda da rua, 1 direita"""
    g=random.Random(sem);R=no((x,y,0),(0,0,-lado*math.pi/2));m=g.choice(MADS);d=5.0;h1=2.65;h2=g.uniform(2.1,2.5);z2=h1+.35
    cx((w,d,h1),(0,d/2+.35,h1/2),'mad1',pai=R);cx((w,d-.4,h2),(0,d/2+.55,z2+h2/2),m,pai=R)
    cx((w+.1,.5,.16),(0,.25,.08),'pedra',.02,pai=R)
    np_=4 if w>4 else 3
    for i in range(np_+1):cx((.14,.14,h1),(-w/2+.07+i*(w-.14)/np_,.25,h1/2),'madc' if i%2 else m,.012,pai=R)
    cx((w,.16,.22),(0,.24,h1-.11),m,.01,pai=R)
    vw=(w-.14)/np_
    for i in range(np_):
        xc=-w/2+.07+(i+.5)*vw;a=g.random()
        cx((vw-.14,.02,1.95),(xc,.30,1.10),'papelq' if a<.68 else 'papelf',pai=R);grade_(R,xc,.27,1.10,vw-.14,1.95,4,6);cx((vw-.14,.04,.42),(xc,.262,.36),'mad0',pai=R)
    # cortininha noren
    pn='pano' if sem%2 else 'pano2';nw=4;pw=(w*.62)/nw;x0=g.choice((-1,0,1))*w*.16
    barra((x0-w*.33,-.02,2.24),(x0+w*.33,-.02,2.24),.018,'madc',R);ch={'soba':'そば処','cha':'御茶所','livro':'古本屋','remedio':'薬種問','doce':'菓子司','sake':'酒地銘'}[tipo]
    for i in range(nw):
        xx=x0-w*.31+(i+.5)*pw;v=[(xx-pw*.47+pw*.94*a/6,-.02+.035*math.sin(a*1.3+i)*b/5+.02*b/5,2.23-.62*b/5) for b in range(6) for a in range(7)];malha('nor',v,[(b*7+a,b*7+a+1,b*7+a+8,b*7+a+7) for b in range(5) for a in range(6)],pn,True).parent=R
        if i<3:tj(ch[i],(x0-w*.31+(i+1)*pw,-.055,1.92),.30,'tintab',(1.5708,0,0),R)
    # telhadinho do terreo, letreiro em cima
    telhado(R,w+.25,1.15,.38,h1+.02,-.72,'telha' if sem%3 else 'telha2',.75,sem)
    nome={'soba':'そば','cha':'茶','livro':'本','remedio':'薬','doce':'菓子','sake':'酒'}[tipo]
    cx((w*.52,.07,.62),(0,-.10,h1+.78),'madc',.02,pai=R);cx((w*.52+.08,.05,.70),(0,-.06,h1+.78),'mad1',.02,pai=R);tj({'soba':'庵楽長','cha':'園翠松','livro':'堂文古','remedio':'房薬生','doce':'屋月花','sake':'店酒泉'}[tipo],(0,-.145,h1+.77),.40,'tintap',(1.5708,0,0),R)
    # andar de cima: janelas de treliça com luz, guarda-corpo
    for s in(-1,1):
        xc=s*w*.24;a=g.random();cx((w*.38,.03,1.15),(xc,.74,z2+1.10),'papelq' if a<.45 else 'papelf' if a<.8 else 'vidro',pai=R);grade_(R,xc,.715,z2+1.10,w*.38,1.15,9,3,'mad1',.026);cx((w*.38+.14,.10,.10),(xc,.70,z2+1.72),'madc',.01,pai=R);cx((w*.38+.14,.14,.09),(xc,.68,z2+.49),'madc',.01,pai=R)
    barra((-w/2+.05,.50,z2+.78),(w/2-.05,.50,z2+.78),.028,'madc',R);[cx((.035,.035,.55),(-w/2+.1+i*(w-.2)/14,.50,z2+.50),m,pai=R) for i in range(15)]
    # telhado principal, frente e fundo
    zt=z2+h2;telhado(R,w+.45,3.35,.50,zt-.02,-.15,'telha',.82,sem+5);R2=no((0,d+.8,0),(0,0,math.pi),R)
    v=[(-w/2-.22,2.79,zt+1.52),(w/2+.22,2.79,zt+1.52),(w/2+.22,d+.8,zt),(-w/2-.22,d+.8,zt)];malha('fun',v,[(0,1,2,3)],'telha').parent=R
    [malha('emp',[(s*w/2,.35,zt-.05),(s*w/2,d+.35,zt-.05),(s*w/2,2.8,zt+1.45)],[(0,1,2)],'rebb').__setattr__('parent',R) for s in(-1,1)];cx((w+.5,.30,.24),(0,2.80,zt+1.62),'telha',.05,pai=R);cx((w+.5,.40,.13),(0,2.80,zt+1.78),'neve',.06,pai=R)
    # placa vertical + lanternas
    xs=-w/2+.10 if g.random()<.5 else w/2-.10;K=no((xs,-.72,h1+1.35),pai=R);cx((.07,.52,1.75),(0,0,0),'madc',.015,pai=K);cx((.05,.60,1.85),(0,0,0),'mad1',.015,pai=K)
    for s in(-1,1):[tj(q,(s*.042,0,.52-j*.52),.42,'tintap',(1.5708,0,s*1.5708),K) for j,q in enumerate((nome+'処屋')[:3])]
    cx((.12,.64,.07),(0,0,.97),'neve',.03,pai=K);barra((xs,.3,h1+2.15),(xs,-.9,h1+2.15),.02,'ferro',R)
    for i in range(g.choice((2,3,3))):
        xx=-w/2+.55+i*(w-1.1)/2;zz=2.10;Lq=no((xx,-.52,zz+.52),pai=R);LQ.append((Lq,sem+i));Lq=no((0,0,-.52),pai=Lq);rev([(.07,-.235),(.13,-.20),(.175,-.10),(.185,0),(.175,.10),(.13,.20),(.07,.235)],(0,0,0),'lanv' if (sem+i)%2 else 'lanb',pai=Lq,n=20);[cil(.085,.035,(0,0,z),'tintap',pai=Lq,n=16) for z in(-.245,.245)];[rev([(r,z-.004),(r+.006,z),(r,z+.004)],(0,0,0),'mad1',pai=Lq,n=20) for r,z in((.155,-.15),(.182,-.05),(.182,.05),(.155,.15))];barra((0,0,.26),(0,0,.52),.006,'fio',Lq)
    luz('lj%d'%sem,'AREA',15,(1,.50,.20),(x-lado*1.05,y,2.05),(x-lado*2.6,y,0),size=1.6,shape='RECTANGLE',size_y=w*.7)
    cartazes(R,w,g)
    # coisas na calçada
    for i in range(g.randint(2,4)):
        xx=g.uniform(-w/2+.3,w/2-.3);q=g.random()
        if q<.4:rev([(.20,0),(.25,.18),(.26,.30),(.25,.42),(.20,.58)],(xx,-.25,0),'madc',pai=R,n=20);[rev([(r,z-.015),(r+.012,z),(r,z+.015)],(xx,-.25,0),'tintap',pai=R,n=20) for r,z in((.235,.12),(.235,.46))];cil(.20,.05,(xx,-.25,.60),'neve',pai=R,n=20)
        elif q<.75:cx((.55,.40,.34),(xx,-.28,.17),'madc',.01,(0,0,g.uniform(-.2,.2)),R);cx((.50,.36,.07),(xx,-.28,.37),'neve',.035,(0,0,0),R)
        else:barra((xx,-.10,0),(xx+.12,.16,1.45),.014,'madc',R);rev([(.02,.42),(.07,.30),(.13,0)],(xx-.01,-.13,0),'palha',pai=R,n=12)
def cartazes(R,w,g):
    for i in range(g.randint(2,4)):
        xx=g.choice((-1,1))*(w/2-.07)-0;zz=g.uniform(1.2,1.9);K=no((g.uniform(-w/2+.3,w/2-.3),.243,g.uniform(.75,1.5)),(0,g.uniform(-.04,.04),0),R);a=g.choice(('tintab','palha','pano2'));cx((.26,.008,.40),(0,0,0),a,pai=K);tj(g.choice(('大売出','新茶','酒','薬','本日','特売')),(0,-.008,.06),.085,'tintap' if a!='pano2' else 'tintab',(1.5708,0,0),K,.001);[cx((.18,.004,.008),(0,-.006,-.06-.03*j),'tintap',pai=K) for j in range(4)]
T_=('soba','cha','livro','remedio','doce','sake');y=1.2
for lado in(-1,1):
    y=2.0 if lado<0 else .2
    for i in range(6):w=rg.uniform(4.3,5.3);loja(lado*3.75,y+w/2,lado,w,T_[(i*2+(lado>0)*3+(i//3))%6],10*i+lado+3);y+=w+.28
# ------------------------------------------------ chao nevado com trilhas
rnd=np.random.default_rng(3);NX,NY=230,900;X_=np.linspace(-4.2,4.2,NX);Y_=np.linspace(-6,44,NY);XX,YY=np.meshgrid(X_,Y_);Z=np.array([[.05*NZ.noise(Vector((a*.7,b*.7,0)))+.022*NZ.noise(Vector((a*2.9,b*2.9,3)))+.008*NZ.noise(Vector((a*9,b*9,6))) for a in X_] for b in Y_])
Z+=.20*np.clip((np.abs(XX)-2.9)/1.0,0,1)**1.5
for xc in(-.62,.72):cw=xc+.18*np.sin(YY*.21+xc)+.05*np.sin(YY*.9);q=(XX-cw)/.085;Z+=-.075*np.exp(-q**4)+.030*np.exp(-((np.abs(q)-1.7)/.55)**2)
def pegada(x,y,a,l,w,p):
    i0=max(0,int((y+6-.4)/50*(NY-1)));i1=min(NY,int((y+6+.4)/50*(NY-1))+2);dx=XX[i0:i1]-x;dy=YY[i0:i1]-y;u=dx*math.cos(a)+dy*math.sin(a);v=-dx*math.sin(a)+dy*math.cos(a);r=(u/w)**2+(v/l)**2;Z[i0:i1]+=-p*np.exp(-r**2)+.25*p*np.exp(-((np.sqrt(r)-1.35)/.25)**2)
for xc,f0 in((-1.6,.1),(1.75,.5),(2.35,.2),(-2.3,.4)):
    for i in range(70):y=-5+i*.62+f0;x=xc+.45*math.sin(y*.16+xc)+(.11 if i%2 else -.11);pegada(x,y,.0+rnd.normal()*.1,.145,.06,.060)
for i in range(38):   # patinhas ate onde ele esta
    y=-4.5+i*.215;x=.25+.5*math.sin(y*.35)*max(0,(3-y)/6)+(.06 if i%2 else -.06);pegada(x,y,0,.045,.04,.045)
v=[(float(a),float(b),float(c)) for a,b,c in zip(XX.ravel(),YY.ravel(),Z.ravel())];malha('chn',v,[(r*NX+c,r*NX+c+1,(r+1)*NX+c+1,(r+1)*NX+c) for r in range(NY-1) for c in range(NX-1)],'neve',True)
cx((120,120,.1),(0,40,-.25),'neve')
# ------------------------------------------------ estação
ES=no((.15,34.5,0));cx((15,7,4.6),(0,3.5,2.3),'creme',pai=ES);cx((15.1,7.1,1.1),(0,3.5,.55),'tijolo',pai=ES);cx((5.6,8,6.6),(0,3.6,3.3),'creme',pai=ES);cx((5.7,8.1,1.1),(0,3.6,.55),'tijolo',pai=ES)
for s in(-1,1):[cx((.20,.10,6.5),(s*(2.72-j*.0),-.42,3.25),'mad0',.01,pai=ES) for j in(0,)];[(cx((1.15,.08,1.9),(s*(3.9+j*1.65),-.02,2.35),'estl',pai=ES),grade_(ES,s*(3.9+j*1.65),-.07,2.35,1.15,1.9,3,4,'mad0',.05)) for j in range(3)]
for z in(1.12,4.05,6.35):cx((5.8,.14,.16),(0,-.44,z),'mad0',.01,pai=ES)
cx((3.3,.10,2.75),(0,-.43,1.42),'estl',pai=ES);[cx((.13,.14,2.8),(x,-.50,1.42),'mad0',.01,pai=ES) for x in(-1.65,-.55,.55,1.65)];cx((3.5,.16,.16),(0,-.5,2.82),'mad0',.01,pai=ES);grade_(ES,0,-.49,2.45,3.3,.6,9,1,'mad0',.04)
cx((3.9,.10,.74),(0,-.55,3.45),'madc',.02,pai=ES);tj('驛谷澁',(0,-.615,3.44),.58,'tintap',(1.5708,0,0),ES);cil(.62,.10,(0,-.47,5.22),'relog',(1.5708,0,0),ES,48);rev([(.60,0),(.68,.04),(.66,.10),(.60,.11)],(0,-.38,5.22),'mad0',(1.5708,0,0),ES,48)
for a in range(12):cx((.03,.02,.11 if a%3 else .17),(.50*math.sin(a*.5236),-.53,5.22+.50*math.cos(a*.5236)),'tintap',0,(0,a*.5236,0),ES)
cx((.05,.02,.34),(.14,-.535,5.13),'tintap',0,(0,2.2,0),ES);cx((.04,.02,.48),(0,-.54,5.44),'tintap',0,(0,0,0),ES)
def agua4(x,y,z,w,d,h,m='telha'):   # telhado de quatro aguas + neve
    for e,mm,k in((.0,m,1),(.14,'neve',.985)):
        a,b=w/2*k,d/2*k;r=max(.1,a-b);malha('q4',[(x-a,y-b,z+e),(x+a,y-b,z+e),(x+a,y+b,z+e),(x-a,y+b,z+e),(x-r,y,z+h+e),(x+r,y,z+h+e)],[(0,1,5,4),(1,2,5),(2,3,4,5),(3,0,4),(0,3,2,1)],mm).parent=ES
agua4(0,3.5,4.6,16,8.2,1.9);agua4(0,3.6,6.6,6.7,9.0,2.1)
cx((6.4,2.2,.14),(0,-1.3,3.02),'telha',.02,pai=ES);cx((6.3,2.1,.16),(0,-1.3,3.16),'neve',.07,pai=ES);[cx((.16,.16,3.0),(s*2.95,-2.2,1.5),'mad0',.01,pai=ES) for s in(-1,1)]
for s in(-1,1):luz('es%d'%s,'AREA',120,(1,.60,.28),(s*1.2,32.4,2.7),(s*1.2,28,0),size=2.2)
# ------------------------------------------------ postes, fios, luminarias
def poste(x,y,lad):
    barra((x,y,0),(x+.04,y,7.6),.105,'mad1')
    for z,l in((7.2,1.7),(6.7,1.5),(6.2,1.1)):cx((l,.10,.11),(x,y-.08,z),'mad0',.01);cx((l,.11,.05),(x,y-.08,z+.075),'neve',.02);[rev([(.03,0),(.045,.05),(.03,.09),(.04,.13),(.015,.16)],(x-l/2+.08+j*(l-.16)/3,y-.08,z+.06),'tintab',n=10) for j in range(4)]
    b=x-lad*.95;barra((x,y,4.55),(b,y,4.75),.022,'ferro');rev([(.03,.13),(.07,.10),(.24,-.03),(.25,-.05)],(b,y,4.70),'ferro',n=20);rev([(.02,.17),(.10,.13),(.24,.0)],(b,y,4.70),'neve',n=16);rev([(.02,.06),(.07,.02),(.085,-.05),(.06,-.11),(.01,-.13)],(b,y,4.64),'bulbo',n=16);o=luz('lp%d'%int(y*10),'POINT',70,(1,.66,.34),(b,y,4.42),shadow_soft_size=.10)
PY=[(-3.25,7.5,-1),(3.3,13.5,1),(-3.25,20,-1),(3.3,26.5,1),(-3.25,30.5,-1)];[poste(*p) for p in PY]
def fio(a,b,s=.35,r=.011):
    P=[Vector(a).lerp(Vector(b),t/14)-Vector((0,0,s*4*(t/14)*(1-t/14))) for t in range(15)];c=bpy.data.curves.new('f','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=1;q=c.splines.new('POLY');q.points.add(14)
    for i,p in enumerate(P):q.points[i].co=(*p,1)
    o=add(bpy.data.objects.new('f',c));c.materials.append(MT['fio'])
for (x1,y1,_),(x2,y2,_) in zip([(3.3,1.0,1)]+PY[:-1],PY):
    for z,l in((7.35,1.7),(6.85,1.5),(6.35,1.1)):[fio((x1-l/2+.08+j*(l-.16)/3,y1,z),(x2-l/2+.08+j*(l-.16)/3,y2,z),.28+.07*j) for j in range(0,4,1 if z>7 else 3)]
# ------------------------------------------------ arvore seca com neve, à esquerda na frente
def galhos(p,d,l,r,n,g):
    q=p+d*l;barra(p,q,r,'galho')
    if r<.05:
        m_=(p+q)/2+Vector((0,0,r*.9));o=barra(p+Vector((0,0,r*.9)),q+Vector((0,0,r*.9)),r*.72,'neve')
    if n<2:PT.append(tuple(q))
    if n:
        for i in range(g.choice((2,3))):e=(d+Vector((g.gauss(0,.55),g.gauss(0,.55),g.gauss(.10,.35)))).normalized();galhos(q,e,l*g.uniform(.62,.85),r*.62,n-1,g)
for (ax,ay,ah,an,asm) in((-3.05,6.2,1.75,5,5),(3.15,10.2,1.45,4,8),(-3.1,15.2,1.45,4,9),(3.1,20.5,1.45,4,12),(-3.1,25.6,1.4,4,14)):galhos(Vector((ax,ay,0)),Vector((.06 if ax<0 else -.10,-.05,1)).normalized(),ah,.105,an,random.Random(asm))
def roda_(R,x,z,rr,y=0):
    for a in range(28):t=a*math.tau/28;u=(a+1)*math.tau/28;barra((x+rr*math.cos(t),y,z+rr*math.sin(t)),(x+rr*math.cos(u),y,z+rr*math.sin(u)),.017,'borracha',R)
    for a in range(14):t=a*math.tau/14;barra((x,y,z),(x+rr*math.cos(t),y,z+rr*math.sin(t)),.0035,'lata',R)
    cil(.035,.08,(x,y,z),'ferro',(1.5708,0,0),R,14)
def bici(x,y,rz):
    R=no((x,y,.02),(.10,0,rz));roda_(R,-.52,.34,.33);roda_(R,.55,.34,.33);P=dict(a=(-.52,0,.34),b=(-.10,0,.32),c=(-.24,0,.80),d=(.36,0,.84),e=(.55,0,.34),h=(.33,0,.98))
    for p,q in('ab','bc','ca','cd','bd','de','dh'):barra(P[p],P[q],.016,'preto',R)
    cx((.26,.15,.06),(-.26,0,.90),'coleira',.025,pai=R);cx((.24,.13,.04),(-.26,0,.945),'neve',.02,pai=R);barra((.33,-.26,1.0),(.33,.26,1.0),.012,'lata',R);cx((.34,.30,.24),(.62,0,.86),'palha',.02,pai=R);cx((.32,.28,.06),(.62,0,1.0),'neve',.03,pai=R)
bici(2.30,6.6,.42)
def lant_pedra(x,y):
    R=no((x,y,0));rev([(.26,0),(.27,.14),(.15,.18),(.10,.24),(.095,.80),(.15,.86),(.25,.92),(.25,.98)],(0,0,0),'pedra',pai=R,n=6);cx((.24,.24,.26),(0,0,1.11),'lanb',.01,pai=R);[cx((.06,.06,.28),(a*.13,b*.13,1.11),'pedra',pai=R) for a in(-1,1) for b in(-1,1)];rev([(.36,1.24),(.33,1.30),(.16,1.44),(.05,1.50),(.06,1.58),(.01,1.64)],(0,0,0),'pedra',pai=R,n=6);rev([(.33,1.31),(.28,1.40),(.14,1.50),(.02,1.53)],(0,0,0),'neve',pai=R,n=12);luz('ltp','POINT',26,(1,.58,.26),(.35,-.25,1.05),shadow_soft_size=.1).parent=R
lant_pedra(-2.15,5.9)
def riquixa(x,y,rz):
    R=no((x,y,0),(0,0,rz));roda_(R,0,.48,.47,-.42);roda_(R,0,.48,.47,.42);cx((.70,.66,.10),(0,0,.62),'tintap',.03,pai=R);cx((.10,.66,.62),(-.33,0,.95),'pano2',.05,(0,-.2,0),R);cx((.52,.58,.12),(.0,0,.74),'pano2',.05,pai=R)
    for s in(-1,1):barra((.3,s*.30,.60),(1.65,s*.24,.10),.022,'mad1',R);[barra((-.30,s*.34,.95),(-.30+.75*math.sin(a),s*.34,.95+.72*math.cos(a)),.010,'mad1',R) for a in(-.3,.35,.95)]
    v=[(-.30+.76*math.sin(-.3+1.25*i/8),yy,.95+.73*math.cos(-.3+1.25*i/8)) for i in range(9) for yy in(-.36,.36)];malha('cap',v,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(8)],'tintap',True).parent=R;v2=[(a*1.02,b,c+.05) for a,b,c in v[:12]];malha('cap2',v2,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(5)],'neve',True).parent=R
riquixa(-1.55,11.2,1.05)
# ------------------------------------------------ pessoas com guarda-chuva, longe
G[0]='proto';PROT={}
def proto(m):
    R=no((0,0,0));co=corpo([((0,0,.80),(0,0,.98),.17,.19),((0,0,.80),(0,0,1.22),.205,.195),((0,0,1.18),(0,0,1.37),.20,.10),((-.19,0,1.31),(-.265,-.03,.95),.070,.055),((.19,0,1.31),(.235,-.15,1.10) if m!='casaco' else (.255,.01,.95),.070,.050 if m!='casaco' else .055)],m,.020,5,R)
    pe=corpo([((0,0,0),(0,0,-.40),.085,.062),((0,0,-.40),(0,.0,-.76),.062,.046),((0,-.03,-.765),(0,.10,-.775),.046,.036)],'tintap',.016,3,R);ca=corpo([((0,-.022,1.500),(0,-.018,1.545),.088,.096)]+[((s*.094,.012,1.49),(s*.098,.010,1.515),.020,.022) for s in()],'tintap',.012,3,R);cb=corpo([((s*.100,.010,1.475),(s*.104,.006,1.510),.016,.021) for s in(-1,1)]+[((0,0,1.45),(0,0,1.52),.088,.098),((0,0,1.34),(0,0,1.44),.062,.062)],'pele',.013,4,R);sa=rev([(.17,1.02),(.205,.86),(.235,.60),(.262,.36),(.250,.355),(.20,.60)],(0,0,0),m,pai=R,n=28);return co,pe,cb,sa,ca
mat('pele',(.42,.25,.16),.6,.1,sub=.1)
for m in('gente0','gente1','gente2','casaco'):
    if m=='casaco':mat('casaco',(.115,.085,.062),.95,.35,9,.003)
    PROT[m]=proto(m)
aplica()
def copia(o,pai):q=add(bpy.data.objects.new('cp',o.data));q.parent=pai;return q
PES=[]
def pessoa(x,y,m,rz,gc=True,e=1,grp='pess',chap=True):
    G[0]=grp;R=no((x,y,0),(0,0,rz));R.scale=(e,)*3;B=no((0,0,0),pai=R);co,pe,cb,sa,ca=PROT[m];copia(ca,B);copia(co,B);q_=copia(sa,B);q_.scale=(1,.98,1);copia(cb,B);PP=[]
    for s in(-1,1):H_=no((s*.095,0,.82),pai=R);copia(pe,H_);PP.append(H_)
    if chap:rev([(.165,0),(.175,.012),(.108,.018),(.100,.085),(.085,.115),(.01,.118)],(0,0,1.56),'tintap' if m!='casaco' else 'chapeu',pai=B,n=24);rev([(.108,.018),(.109,.030),(.107,.042)],(0,0,1.56),'pano2',pai=B,n=24)
    if gc:
        barra((.235,-.15,1.0),(.16,-.08,2.02),.011,'madc',B);rev([(.64,-.22),(.62,-.205),(.40,-.09),(.18,-.02),(.01,0)],(.14,-.05,2.04),'sombr',pai=B,n=18);rev([(.57,-.168),(.38,-.065),(.18,.01),(.01,.035)],(.14,-.05,2.047),'neve',pai=B,n=18)
    d=dict(R=R,B=B,P=PP,x=x,y=y,rz=rz,f=x*3+y);G[0]='x';return d
mat('chapeu',(.10,.072,.05),.9,.3,8,.002)
def anda(p,u,v=.9,ativo=True):   # anda para a frente (+y local) balancando pernas
    q=u*v*3.1+p['f'];p['P'][0].rotation_euler=(.27*math.sin(q)*ativo,0,0);p['P'][1].rotation_euler=(-.27*math.sin(q)*ativo,0,0);p['B'].location=(0,0,.022*abs(math.cos(q))*ativo-.01)
    c=p['rz'];p['R'].location=(p['x']-math.sin(c)*u*v,p['y']+math.cos(c)*u*v,0)
RUA=[pessoa(-1.75,15.5,'gente0',.05),pessoa(1.95,19.5,'gente1',3.05),pessoa(2.5,16.2,'gente2',3.2),pessoa(-2.2,24,'gente2',.05),pessoa(1.5,25,'gente0',2.95),pessoa(-1.0,28,'gente1',.1),pessoa(-1.4,21,'gente0',.0)]
rg=random.Random(21);SAI=[pessoa(rg.uniform(-1.5,1.6),33.2+i*.75,('gente0','gente1','gente2')[i%3],math.pi+rg.uniform(-.10,.10),False,rg.uniform(.94,1.05),'saida') for i in range(13)]
PROF=pessoa(-.42,3.25,'casaco',-.06,False,1.02,'prof');G[0]='prof';cx((.42,.12,.28),(-.30,-.02,.72),'coleira',.03,pai=PROF['B']);cx((.10,.03,.05),(-.30,-.02,.885),'coleira',.012,pai=PROF['B']);G[0]='x'
# ------------------------------------------------ Hachiko sentado, de costas, olhando a estação (+y)
G[0]='hac';HA=no((.22,3.2,.0),(0,0,-.22),n='HA');K=[((0,-.10,.15),(0,.06,.30),.185,.17),((0,.06,.30),(0,.20,.52),.172,.150),((0,.20,.50),(0,.235,.66),.135,.105),((0,.235,.64),(0,.26,.76),.108,.108)]
K+=[((s*.125,-.04,.15),(s*.165,.13,.07),.115,.062) for s in(-1,1)]+[((s*.165,.10,.045),(s*.165,.25,.035),.048,.042) for s in(-1,1)]+[((s*.085,.24,.46),(s*.08,.285,.05),.072,.045) for s in(-1,1)]+[((s*.08,.285,.04),(s*.08,.33,.035),.044,.040) for s in(-1,1)]
HC=Vector((0,.25,.80));HZ=1.22
def hd(p,tilt=-.10):   # ponto local da cabeca (y = focinho) -> corpo
    x,y_,z=p;y2=y_*math.cos(tilt)-z*math.sin(tilt);z2=y_*math.sin(tilt)+z*math.cos(tilt);return tuple(HC+Vector((x*math.cos(HZ)-y2*math.sin(HZ),x*math.sin(HZ)+y2*math.cos(HZ),z2)))
K+=[(hd((0,-.01,0)),hd((0,.035,.012)),.112,.104),(hd((0,.09,-.030)),hd((0,.232,-.044)),.062,.037),(hd((0,.10,-.060)),hd((0,.175,-.066)),.040,.026)]+[(hd((s*.058,.035,-.045)),hd((s*.045,.085,-.045)),.064,.048) for s in(-1,1)]
KH=K[-5:];KB=K[:-5];KH.append(((0,.235,.70),(0,.252,.775),.090,.098));HN=no(tuple(HC),pai=HA,n='HN');HO=no(tuple(-HC),pai=HN);TN=no((0,-.16,.20),pai=HA,n='TN');TO=no((0,.16,-.20),pai=TN)
CH=corpo(KB,'pelo',.011,5,HA);CC=corpo(KH,'pelo',.010,4,HO)
for s in(-1,1):   # orelhas em pé, grossas
    corpo([(hd((s*.062,-.005,.070)),hd((s*.070,.002,.125)),.040,.026),(hd((s*.070,.002,.125)),hd((s*.073,.012,.178)),.026,.007)],'pelo',.006,2,HO)
ol=rev([(.001,-.010),(.011,-.004),(.011,.004),(.001,.010)],hd((.068,.098,.022)),'preto',pai=HO,n=12);ol2=rev([(.001,-.010),(.011,-.004),(.011,.004),(.001,.010)],hd((-.068,.098,.022)),'preto',pai=HO,n=12);rev([(.002,-.016),(.019,-.008),(.021,.004),(.002,.014)],hd((0,.268,-.030)),'preto',pai=HO,n=14)
# rabo enrolado sobre o lombo
TR=[]
for q in range(14):t=-1.9+q*.42;rr=.088*(1-.045*q);TR.append((.05+rr*math.cos(t),-.215-.055*math.sin(q*.24),.335+rr*math.sin(t)))
RB=corpo([(TR[i],TR[i+1],.052+.022*math.sin(i*.24),.052+.022*math.sin((i+1)*.24)) for i in range(13)]+[((.05,-.235,.335),(.05,-.255,.335),.070,.062)],'peloc',.011,3,TO)
cl_=rev([(.118,-.018),(.128,0),(.118,.018)],(0,.232,.655),'coleira',(-.22,0,0),HA,32)
aplica()
# pelo: laminas finas saindo da malha
def pelagem(o,n,comp,sem,clar):
    g=np.random.default_rng(sem);me=o.data;me.calc_loop_triangles();Vt=np.array([x.co for x in me.vertices]);Tr=np.array([t.vertices for t in me.loop_triangles]);a,b,c=Vt[Tr[:,0]],Vt[Tr[:,1]],Vt[Tr[:,2]];nr=np.cross(b-a,c-a);ar=np.linalg.norm(nr,axis=1);nr/=ar[:,None]+1e-9;i=g.choice(len(Tr),n,p=ar/ar.sum());r1=np.sqrt(g.random(n))[:,None];r2=g.random(n)[:,None];P=a[i]*(1-r1)+b[i]*r1*(1-r2)+c[i]*r1*r2;N=nr[i]
    dn=np.array([0,-.35,-1.0]);d=N*.55+dn*.75+g.normal(0,.16,(n,3));d/=np.linalg.norm(d,axis=1)[:,None];sd=np.cross(d,N);sd/=np.linalg.norm(sd,axis=1)[:,None]+1e-9;L=(comp*g.uniform(.6,1.25,n)*np.where(P[:,2]>.70,.34,.80))[:,None];w=.0016;tip=P+d*L*.9+N*L*.10+np.array([0,0,-.006]);mid=P+d*L*.5+N*L*.22
    V=np.stack([P-sd*w,P+sd*w,mid-sd*w*.8,mid+sd*w*.8,tip],1).reshape(-1,3);hx=(P-np.array(HC));fw=-hx[:,0]*math.sin(HZ)+hx[:,1]*math.cos(HZ);cl=(P[:,2]<.13)|((P[:,2]>.66)&(fw>.045)&(hx[:,2]<.02))
    nn=np.array([NZ.noise(Vector(tuple(p*16))) for p in P]);ng=(N[:,2]+.55*nn>.50)&(P[:,2]>.30);cl=cl|clar
    for k,mm in((~cl&~ng,'pelo'),(cl&~ng,'peloc'),(ng,'neve')):
        idx=np.nonzero(k)[0]
        if len(idx)==0:continue
        vv=V.reshape(-1,5,3)[idx].reshape(-1,3);f=[];[f.extend(((5*q,5*q+1,5*q+3,5*q+2),(5*q+2,5*q+3,5*q+4))) for q in range(len(idx))];z=malha('pl',[tuple(x) for x in vv],f,mm,True);z.parent=o.parent
pelagem(CH,40000,.036,1,False);pelagem(CC,15000,.036,3,False);pelagem(RB,15000,.034,2,True)
# neve em cima dele
# ------------------------------------------------ flocos
g=random.Random(2);ico=[(0,0,1)]+[(math.cos(j*.7854)*c_,math.sin(j*.7854)*c_,z_) for c_,z_ in((.75,.66),(1,0),(.75,-.66)) for j in range(8)]+[(0,0,-1)];v=[];f=[]
G[0]='floco'
for i in range(7500):
    y=.9+42*g.random()**1.25;lx=1.4+(y+4)*.30;x=g.uniform(-lx,lx);z=g.uniform(.05,9);r=g.uniform(.005,.012)*(1+.025*max(0,y));b=len(v);v+=[(x+a*r,y+c*r,z+e*r) for a,c,e in ico];f+=[(b,b+1+j,b+1+(j+1)%8) for j in range(8)]+[(b+1+q*8+j,b+9+q*8+j,b+9+q*8+(j+1)%8,b+1+q*8+(j+1)%8) for q in(0,1) for j in range(8)]+[(b+25,b+17+(j+1)%8,b+17+j) for j in range(8)]
FLK=malha('flk',v,f,'floco');FLK.visible_shadow=False;G[0]='x'

# ================================================ ESTACOES DO ANO
mt=lambda o:o.data.materials[0].name if o.type in('MESH','CURVE','FONT') and o.data.materials and o.data.materials[0] else ''
for g_ in('x','pess','saida'):
    for o in list(GR[g_]):
        if mt(o) in('neve','gelo'):GR[g_].remove(o);GR.setdefault('nv_'+g_ if g_!='x' else 'nv',[]).append(o)
for o in list(GR['hac']):
    if mt(o)=='neve':GR['hac'].remove(o);GR.setdefault('hacn',[]).append(o);G[0]='hacs';q=add(bpy.data.objects.new('pls',o.data.copy()));q.data.materials.clear();q.data.materials.append(MT['peloc' if o.parent==TO else 'pelo']);q.parent=o.parent;q.location=o.location
G[0]='seco'
def clareia(n,v):
    b=MT[n].node_tree.nodes['Principled BSDF'];c=b.inputs['Base Color'].links[0].from_socket;MT[n].node_tree.links.new(c,b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=v
mat('chaot',(.235,.165,.105),.95,.35,1.6,.010);mat('capimv',(.06,.11,.025),.9,.4,3);mat('folv',(.085,.19,.035),.7,.45,.5,sub=.15);mat('folc',(.95,.52,.60),.7,.30,.5,sub=.25);mat('folo',(.72,.20,.03),.7,.55,.5,sub=.15);mat('folha_',(.55,.22,.05),.85,.5,.7)
[clareia(a,b) for a,b in(('folc',.42),('folv',.35),('folo',.40))];gr_=next(o for o in GR['nv'] if o.name.startswith('chn'));me=gr_.data.copy();me.materials.clear();me.materials.append(MT['chaot']);o=add(bpy.data.objects.new('chs',me));o.scale=(1,1,.55);cx((120,120,.1),(0,40,-.25),'chaot')
g=random.Random(31);[rev([(.01,0),(.05,.012),(.035,.035),(.005,.04)],(g.choice((-1,1))*g.uniform(1.6,3.3),g.uniform(-1,30),.0),'pedra',n=7) for _ in range(120)]
def copas(n,tam,sem):
    g=np.random.default_rng(sem);Pp=np.array(PT);i=g.integers(0,len(Pp),n);c=Pp[i]+g.normal(0,1,(n,3))*np.array([.24,.24,.17]);a=g.normal(0,1,(n,3));a/=np.linalg.norm(a,axis=1)[:,None];b=np.cross(a,g.normal(0,1,(n,3)));b/=np.linalg.norm(b,axis=1)[:,None];w=(tam*g.uniform(.6,1.25,n))[:,None];V=np.stack([c-a*w,c-b*w*.55,c+a*w,c+b*w*.55],1).reshape(-1,3);me=bpy.data.meshes.new('fl');me.from_pydata([tuple(x) for x in V],[],[(4*k,4*k+1,4*k+2,4*k+3) for k in range(n)]);return me
def veste(grupo,me,m):G[0]=grupo;q=me.copy();q.materials.clear();q.materials.append(MT[m]);add(bpy.data.objects.new(grupo,q))
m1=copas(60000,.055,1);m2=copas(46000,.075,2);m3=copas(21000,.075,3);veste('flor',m1,'folc');veste('verde',m2,'folv');veste('outo',m3,'folo')
def espalha(grupo,n,tam,m,sem):
    G[0]=grupo;g=random.Random(sem);v=[];f=[]
    for i in range(n):
        x=g.choice((-1,1))*abs(g.gauss(2.1,1.0));y=g.uniform(-.5,32);a=g.uniform(0,6.28);t=tam*g.uniform(.6,1.2)
        if abs(x-.22)<.35 and 2.8<y<3.6:continue
        z=float(Z[min(NY-1,int((y+6)/50*(NY-1))),min(NX-1,max(0,int((x+4.2)/8.4*(NX-1))))])*.55+.014;b=len(v);v+=[(x+t*math.cos(a+q*1.5708)*(1 if q%2 else .55),y+t*math.sin(a+q*1.5708)*(1 if q%2 else .55),z+g.uniform(0,.018)) for q in range(4)];f.append((b,b+1,b+2,b+3))
    malha('esp',v,f,m)
espalha('flor',5200,.030,'folc',4);espalha('outo',4200,.055,'folo',5)
def caindo(grupo,n,tam,m,sem):   # folhas/petalas caindo, em ciclo de 9 m
    G[0]=grupo;g=random.Random(sem);v=[];f=[]
    for i in range(n):
        y=1.2+34*g.random()**1.4;lx=1.3+(y+3)*.30;x=g.uniform(-lx,lx);z=g.uniform(0,9);a=Vector((g.gauss(0,1),g.gauss(0,1),g.gauss(0,1))).normalized();b_=a.cross(Vector((g.gauss(0,1),g.gauss(0,1),g.gauss(0,1)))).normalized();t=tam*g.uniform(.6,1.2)*(1+.02*y)
        for dz in(0,9):b=len(v);c=Vector((x,y,z+dz));v+=[tuple(c-a*t),tuple(c-b_*t*.6),tuple(c+a*t),tuple(c+b_*t*.6)];f.append((b,b+1,b+2,b+3))
    o=malha('cai',v,f,m);o.visible_shadow=False;return o
CAF=caindo('cflor',900,.022,'folc',6);CAO=caindo('couto',420,.042,'folo',7)
# flocos em ciclo
me=FLK.data;vv=[tuple(q.co) for q in me.vertices];ff=[tuple(p.vertices) for p in me.polygons];n0=len(vv);GR['floco'].remove(FLK);bpy.data.objects.remove(FLK);G[0]='floco';FLK=malha('flk',vv+[(a,b,c+9) for a,b,c in vv],ff+[tuple(q+n0 for q in p) for p in ff],'floco');FLK.visible_shadow=False
# ------------------------------------------------ estatua (bronze) na praca da estacao
mat('bronze',(.20,.115,.050),.38,.45,2.5,.003,met=.85,coat=.1);G[0]='est';EY=21.5;ED=no((0,EY,0));cx((1.9,2.1,.22),(0,0,.11),'pedra',.02,pai=ED);cx((1.45,1.65,.22),(0,0,.33),'pedra',.02,pai=ED);cx((1.10,1.30,1.25),(0,0,1.06),'pedra',.025,pai=ED);cx((1.25,1.45,.12),(0,0,1.74),'pedra',.02,pai=ED);cx((.72,.03,.30),(0,-.655,1.12),'bronze',.01,pai=ED);tj('ハチ公',(0,-.675,1.12),.19,'tintap',(1.5708,0,0),ED,.002)
EB=no((0,-.02,1.80),(0,0,math.pi+.45),pai=ED);EB.scale=(1.55,)*3;EHN=no(tuple(HC),(0,0,-1.05),EB);EHO=no(tuple(-HC),pai=EHN)
for o in list(GR['hac']):
    if o.type!='MESH' or o.name.startswith('pl'):continue
    q=add(bpy.data.objects.new('br',o.data.copy()));q.data.materials.clear();q.data.materials.append(MT['bronze']);q.location=o.location;q.rotation_euler=o.rotation_euler;q.parent=EB if o.parent==HA else EHO if o.parent==HO else EB
    if o.parent not in(HA,HO):q.location=o.location
G[0]='flores';g=random.Random(3)
def flor_(x,y,rz,cor,t=1):
    R=no((x,y,.055),(0,0,rz));barra((0,-.30*t,-.012),(0,0,.012),.0045,'copam2f',R)
    for q in(-.10,-.19):cx((.045,.018,.003),(.02,q*t,.0),'copam2f',0,(0,0,.6),R)
    for c_,n_,l_,z_ in((0,8,.052,.010),(.39,8,.036,.020)):
        for p in range(n_):a=c_+p*math.tau/n_;cx((l_*.62,l_,.006),(l_*.55*math.sin(a),l_*.55*math.cos(a),z_),cor,.006,(.35,0,-a),R,2)
    rev([(.012,.018),(.014,.026),(.004,.032)],(0,0,0),'ouro_',pai=R,n=12)
mat('copam2f',(.05,.12,.03),.7,.3);mat('ouro_',(.75,.45,.05),.6,.2);mat('brf',(.92,.90,.86),.6,.05,sub=.2)
for x,y,a in((.02,3.02,.5),(.14,2.95,.15),(.27,2.93,-.15),(.40,3.00,-.5),(.20,2.86,.02)):flor_(x,y,a,'brf')
o=rev([(.118,-.018),(.128,-.014),(.128,.014),(.118,.018)],(.22,3.22,.065),'coleira',(.06,.05,0),n=40);semtampa_(o);cx((.03,.008,.035),(.22,3.09,.060),'lata',.004)
# ------------------------------------------------ mesa do professor
G[0]='mesa';cx((3.2,2.2,.08),(0,0,-.04),'mesa');cx((8,.1,5),(0,3.0,1),'rebb');cx((2.2,.06,2.5),(.1,2.93,1.35),'estl2' if 'estl2' in MT else emi('estl2',(1,.62,.34),1.7).name);[cx((.07,.10,2.6),(.1-1.1+i*.55,2.90,1.35),'mad0') for i in range(5)];[cx((2.3,.10,.06),(.1,2.90,.10+i*.62),'mad0') for i in range(5)]
g=random.Random(4);zz=0
for i,c in enumerate(('pano','coleira','pano2','capimv')):h=g.uniform(.045,.07);R=no((-.42+g.uniform(-.02,.02),.34,zz+h/2),(0,0,g.uniform(-.25,.25)));cx((.40,.29,h*.82),(0,0,0),'papel',pai=R);cx((.42,.30,.008),(0,0,h*.45),c,.002,pai=R);cx((.42,.30,.008),(0,0,-h*.45),c,.002,pai=R);cx((.012,.30,h),(-.205,0,0),c,.003,pai=R);zz+=h+.004
R=no((-.40,.33,zz),(0,0,.5));rev([(.160,0),(.170,.010),(.168,.016),(.100,.018),(.096,.080),(.085,.105),(.05,.100),(.01,.096)],(0,0,0),'chapeu',pai=R,n=48);rev([(.101,.018),(.1025,.032),(.100,.045)],(0,0,0),'pano2',pai=R,n=48)
R=no((-.02,-.14,.004),(0,0,.12));cx((.34,.46,.004),(0,0,0),'papel',pai=R);cx((.34,.46,.004),(.02,.01,-.004),'papel',pai=R);[cx((.004,.36,.0006),(-.13+i*.030,-.0,.0026),'tintap',pai=R) for i in range(0)];g=random.Random(9)
for i in range(8):
    y=.18
    while y>-.16:l=g.uniform(.010,.020);cx((.014,l,.0006),(.13-i*.036,y,.0024),'tintap',pai=R);y-=l+.007
    if i==4:break
barra((.16,-.26,.014),(.0,.02,.012),.007,'pano');barra((.0,.02,.012),(-.015,.046,.008),.004,'lata')
R=no((.37,.20,.006),(0,0,-.35));[rev([(.066,-.003),(.071,0),(.066,.003)],(s*.082,0,0),'lata',pai=R,n=32) for s in()]
for s in(-1,1):
    for a in range(24):t=a*math.tau/24;q=(a+1)*math.tau/24;barra((s*.080+.062*math.cos(t),.062*math.sin(t),.012),(s*.080+.062*math.cos(q),.062*math.sin(q),.012),.0038,'tintap',R)
    barra((s*.142,0,.014),(s*.150,.20,.010),.003,'tintap',R)
barra((-.018,.012,.014),(.018,.012,.014),.0035,'tintap',R)
RL=no((.33,-.22,.012),(0,0,-.3));rev([(.01,-.012),(.085,-.010),(.095,0),(.085,.006),(.078,.008)],(0,0,0),'ouro' if 'ouro' in MT else mat('ouro',(.72,.46,.16),.25,.2,met=1).name,pai=RL,n=48);cil(.077,.004,(0,0,.008),'tintab',pai=RL,n=48);[cx((.003,.010,.001),(.066*math.sin(a),.066*math.cos(a),.0105),'tintap',0,(0,0,-a),RL) for a in[q*.5236 for q in range(12)]];RM=no((0,0,.0112),pai=RL);cx((.004,.058,.001),(0,.026,0),'tintap',pai=RM);cx((.005,.038,.001),(.016,-.010,.0112),'tintap',0,(0,0,-2.1),RL);rev([(.010,0),(.013,.008),(.010,.016)],(0,.108,0),'ouro',(-1.57,0,0),RL,14)
luz('mj','AREA',0,(1,.62,.34),(.5,2.2,1.5),(0,0,0),size=1.4);luz('mf','AREA',0,(.45,.55,1),(-1.0,-1.6,1.3),(0,0,0),size=1.0)
# ------------------------------------------------ cidade de hoje
G[0]='mod';g=random.Random(17)
for i in range(6):emi('jn%d'%i,((1,.80,.52),(.75,.88,1),(1,.62,.35),(.95,.95,1),(.6,.75,1),(1,.72,.62))[i],(.62,.42,.62,.5,.36,.5)[i])
for c,nm in(((1,.12,.35),'ne0'),((.10,.65,1),'ne1'),((1,.55,.05),'ne2'),((.25,1,.55),'ne3')):emi(nm,c,4.5)
def torre(x,y,w,d,h):
    R=no((x,y,0));cx((w,d,h),(0,0,h/2),'preto',pai=R);nx=int(w/.75);nz=int(h/1.05);V={k:[] for k in range(6)};cor=g.randrange(6)
    for k in range(nz):
        for j in range(nx):
            if g.random()<.66:xx=-w/2+(j+.5)*w/nx;V[cor if g.random()<.7 else g.randrange(6)].append((xx,k*1.05+1.0))
    s=-1 if x>0 else 1
    for c,L in V.items():
        v=[];f=[]
        for a,z in L:b=len(v);v+=[(a-.28,-d/2-.02,z),(a+.28,-d/2-.02,z),(a+.28,-d/2-.02,z+.7),(a-.28,-d/2-.02,z+.7)];f.append((b,b+1,b+2,b+3))
        nd=int(d/.75)
        for k in range(nz):
            for j in range(nd):
                if g.random()<.10:yy=-d/2+(j+.5)*d/nd;z=k*1.05+1.0;b=len(v);v+=[(s*(w/2+.02),yy-.28,z),(s*(w/2+.02),yy+.28,z),(s*(w/2+.02),yy+.28,z+.7),(s*(w/2+.02),yy-.28,z+.7)];f.append((b,b+1,b+2,b+3))
        if f:malha('jan',v,f,'jn%d'%c).parent=R
    if g.random()<.9:z=g.uniform(3,h*.6);cx((.5,.25,g.uniform(2,4)),(-s*-0+s*(w/2+.3),-d/2+.4,z),'ne%d'%g.randrange(4),.03,pai=R)
    if g.random()<.7:cx((w*.8,.08,g.uniform(.6,1.4)),(0,-d/2-.10,g.uniform(3,6)),'ne%d'%g.randrange(4),.02,pai=R)
for x,y,w,d,h in((-9,27,6,6,15),(-8.5,35,6,7,22),(9,26,6,6,18),(8.6,34.5,6.5,7,13),(-2.8,43,6,6,26),(4.2,45,6.5,6,19),(-15,31,6,8,27),(15.5,33,6,9,24),(-9.5,20,5,6,11),(10,18.5,5,6,13)):torre(x,y,w,d,h)
cx((80,80,.1),(0,30,-.05),'pista_' if 'pista_' in MT else mat('pista_',(.050,.052,.060),.35,.4,1.5,.003,poca=True).name)
mat('gc0',(.50,.03,.05),.5,.1,coat=.4);mat('gc1',(.03,.12,.42),.5,.1,coat=.4);mat('gc2',(.62,.60,.58),.5,.1,coat=.4);mat('gc3',(.55,.36,.02),.5,.1,coat=.4);HOJ=[]
for i in range(15):
    a=g.uniform(0,6.28);r_=g.uniform(2.5,7.5);x=r_*math.cos(a);y=EY+1.2+r_*math.sin(a)*.9
    if y<EY+1.0:y=EY+1.5+g.uniform(0,7)
    if abs(x)<1.0:x+=1.7*(1 if x>0 else -1)
    p=pessoa(x,y,('gente0','gente1','gente2')[i%3],g.choice((math.pi/2,-math.pi/2,0,math.pi))+g.uniform(-.4,.4),False,g.uniform(.95,1.05),'mod',False);G[0]='mod';barra((.235,-.15,1.0),(.16,-.08,2.02),.011,'preto',p['B']);rev([(.64,-.22),(.62,-.205),(.40,-.09),(.18,-.02),(.01,0)],(.14,-.05,2.04),'gc%d'%(i%4),pai=p['B'],n=18);HOJ.append(p)
for s in(-1,1):luz('mo%d'%s,'AREA',0,((1,.45,.6),(.4,.65,1))[s>0],(s*5,EY-3,5),(0,EY,1.6),size=2)
luz('mof','SPOT',0,(1,.80,.55),(.8,EY-4.5,4.6),(0,EY,2.1),spot_size=.5,spot_blend=.8,shadow_soft_size=.25)
# ponteiros do relogio da estacao
G[0]='x';PH=[o for o in GR['x'] if mt(o)=='tintap' and o.parent==ES and o.type=='MESH' and abs(o.location.y+.535)<.008 and len(o.data.vertices)==8]
for o in PH:GR['x'].remove(o);bpy.data.objects.remove(o)
CM=no((0,-.545,5.22),pai=ES);CHh=no((0,-.540,5.22),pai=ES);cx((.035,.02,.50),(0,0,.22),'tintap',pai=CM);cx((.05,.02,.34),(0,0,.14),'tintap',pai=CHh)
G[0]='pego'   # pegadas sozinhas ja estao no chao
LUZ=[o for o in bpy.data.objects if o.type=='LIGHT' and (o.name.startswith(('lj','lp','es','ltp')))];LB={o.name:o.data.energy for o in LUZ};EB0={k:next(x for x in MT[k].node_tree.nodes if x.type=='EMISSION').inputs[1].default_value for k in('papelq','papelf','lanv','lanb','bulbo','estl','relog')}
def noiteluz(f):   # 0 = lojas apagadas (dia), 1 = acesas
    for o in LUZ:o.data.energy=LB[o.name]*f
    for k,v in EB0.items():E(k,v*max(f,.10 if k in('papelq','papelf','estl') else .22 if k=='relog' else .05))
BASE=['x'];NEVE=BASE+['nv','floco'];SEC=BASE+['seco','hacs']
CLIMA=dict(inverno=dict(ceu=(.095,.145,.34),f=.80,sol=(.38,(1,.50,.34),(.15,.9,.32)),l=1,ex=.35),manha=dict(ceu=(.62,.74,.98),f=1.35,sol=(3.2,(1,.86,.66),(-.45,-.55,.60)),l=.20,ex=-.05),dourado=dict(ceu=(.52,.45,.54),f=1.25,sol=(3.2,(1,.56,.27),(-.35,-.30,.34)),l=.9,ex=.30),verao=dict(ceu=(.62,.78,1.0),f=1.4,sol=(4.2,(1,.94,.80),(.45,-.50,.95)),l=.12,ex=-.20),outono=dict(ceu=(.58,.50,.50),f=1.15,sol=(3.0,(1,.62,.33),(-.55,-.35,.42)),l=.7,ex=.15),noite=dict(ceu=(.035,.065,.19),f=.75,sol=(.22,(.50,.64,1),(-.35,-.4,.85)),l=.8,ex=.75),cidade=dict(ceu=(.05,.055,.14),f=.7,sol=(0,(1,1,1),(0,0,1)),l=0,ex=.75),sala=dict(ceu=(.05,.06,.10),f=.5,sol=(0,(1,1,1),(0,0,1)),l=0,ex=.25))
MARC=json.load(open(A+'/marcos.json'))
def clima(c,l=None):
    q=CLIMA[c];ceu(q['ceu'],q['f']);sol(*q['sol']);noiteluz(q['l'] if l is None else l);padrao(q['ex']);return c
def cena(n,u,d):
    k=u/d;e=ss(0,d,u);visivel(VIS[n]);zera(('mj','mf','mo1','mo-1','mof'))
    HA.location=(.22,3.2,0);HA.rotation_euler=(0,0,-.22);HN.rotation_euler=(0,0,.10*math.sin(u*.8));TN.rotation_euler=(0,.05*math.sin(u*1.3),0);FLK.location=(.25*math.sin(u*.6),0,-((u*.95)%9));CAF.location=(.5*math.sin(u*.5),0,-((u*.55)%9));CAO.location=(.6*math.sin(u*.6),0,-((u*.75)%9));CM.rotation_euler=(0,0,0);CHh.rotation_euler=(0,math.radians(120),0)
    for o,f in LQ:o.rotation_euler=(.07*math.sin(u*1.7+f),.05*math.sin(u*1.3+f*2),0)
    if 'pess' in VIS[n]:
        for p in RUA:anda(p,u)
    if n=='inverno':
        c=clima('inverno');HN.rotation_euler=(0,0,lp(0,-.95,ss(d*.55,d*.75,u)));olha((-.10,lp(-1.75,-.15,e),lp(1.85,1.15,e)),(.20,12,lp(2.45,2.0,e)),27,22,(.22,3.2,.6))
    if n=='juntos':
        c=clima('manha');t0=MARC['vai'];HN.rotation_euler=(0,0,lp(-.1,-1.15,ss(t0,t0+.7,u)));TN.rotation_euler=(0,.34*math.sin(u*13)*(1-.75*ss(t0+1,t0+2,u)),0);anda(PROF,max(0,u-t0),1.25,u>t0);olha((lp(-.05,.1,k),lp(-.9,-1.2,k),lp(1.30,1.55,k)),(-.05,12,lp(2.1,2.3,k)),27,22)
    if n=='perto':
        c=clima('dourado');HN.rotation_euler=(.0,0,lp(0,.25,ss(1,2,u)));TN.rotation_euler=(0,.36*math.sin(u*13),0);anda(PROF,0,1,False);olha((lp(.35,.15,k),lp(.55,.25,k),lp(.60,.80,k)),(-.13,5.5,lp(1.60,1.55,k)),25,22)
    if n=='mesa':
        c=clima('sala');L_('mj',60);L_('mf',9);RM.rotation_euler=(0,0,-.1*min(u,d*.62));olha((lp(.34,.10,e),lp(-1.55,-1.20,e),lp(1.20,.98,e)),(lp(.0,.02,e),lp(.10,.04,e),0),27,22)
    if n=='trem':
        c=clima('dourado',.9);HA.location=(.22,24.6,0);HN.rotation_euler=(0,0,lp(-.75,-1.5,.5+.5*math.sin(u*1.5)));[anda(p,u,.85) for p in SAI];olha((lp(.55,.35,k),lp(20.9,21.6,k),lp(1.0,.80,k)),(.0,33,lp(2.1,2.0,k)),26,22)
    if n=='relogio':
        q=ss(0,d,u)*3;h=q%1;c='dia3';dia=.5-.5*math.cos(q*math.tau);f=1-dia;ceu((lp(.05,.40,dia),lp(.08,.55,dia),lp(.22,.90,dia)),.75);sol(lp(.2,3.0,dia),(1,lp(.55,.9,dia),lp(.45,.72,dia)),(lp(-.9,.9,h),-.5,.6));noiteluz(f);padrao(lp(.45,-.15,dia));CM.rotation_euler=(0,q*12*math.tau/2,0);CHh.rotation_euler=(0,q*math.tau+2.1,0);HA.location=(.22,25.6,0);HN.rotation_euler=(0,0,-1.1);olha((.35,lp(22.2,22.9,k),lp(.85,.95,k)),(.12,34,lp(4.5,4.3,k)),25,22)
    if n=='volta':
        c=clima('inverno');HN.rotation_euler=(0,0,-1.1);olha((lp(.42,.10,e),lp(-3.6,-.4,e),lp(.42,.95,e)),(lp(.24,.22,e),lp(-1.4,8,e),lp(0,1.6,e)),26,22)
    if n in('verao','outono','neve2'):
        c=clima({'verao':'verao','outono':'outono','neve2':'inverno'}[n]);b={'verao':0,'outono':1,'neve2':2}[n];q=(b+k)/3;HN.rotation_euler=(0,0,-1.0+.1*math.sin(u));olha((.0,lp(-1.3,-.75,q),lp(1.50,1.25,q)),(.18,12,lp(2.25,2.05,q)),27,22)
    if n=='estatua':
        c=clima('manha');HA.location=(-.62,EY-1.75,0);HA.rotation_euler=(0,0,-.35);HN.rotation_euler=(.30*ss(.6,1.6,u),0,-1.25);TN.rotation_euler=(0,.2*math.sin(u*9),0);olha((lp(-.75,.0,e),EY-lp(4.2,5.3,e),lp(.75,1.25,e)),(lp(-.15,0,e),EY,lp(1.55,1.75,e)),27,22)
    if n=='vazio':
        c=clima('noite',lp(.9,.28,ss(d*.15,d*.8,u)));olha((lp(.24,-.02,e),lp(1.75,-.9,e),lp(.85,1.75,e)),(lp(.21,.15,e),lp(3.25,9,e),lp(.0,1.7,e)),27,22)
    if n=='hoje':
        c=clima('cidade');L_('mo1',70);L_('mo-1',70);L_('mof',900);[anda(p,u,.8) for p in HOJ];a=lp(-.32,.20,k);olha((5.0*math.sin(a),EY-5.0*math.cos(a),1.45),(0,EY,2.15),27,22)
    if n=='fim':
        c=clima('dourado');HN.rotation_euler=(0,0,lp(-.2,.10,ss(1,2,u)));TN.rotation_euler=(0,.34*math.sin(u*11),0);anda(PROF,0,1,False);olha((lp(.0,.05,k),lp(.2,-2.0,k),lp(1.0,1.75,k)),(-.05,12,lp(1.95,2.45,k)),27,22)
    return c
VIS=dict(inverno=NEVE+['hac','hacn','pess','nv_pess'],juntos=SEC+['hac','prof','flor','cflor'],perto=SEC+['hac','prof','flor','cflor'],mesa=['mesa'],trem=SEC+['hac','saida','flor','cflor'],relogio=SEC+['hac','flor'],volta=NEVE+['hac','hacn'],verao=SEC+['hac','verde','pess'],outono=SEC+['hac','outo','couto'],neve2=NEVE+['hac','hacn'],estatua=SEC+['hac','est','flor','cflor'],vazio=NEVE+['flores'],hoje=['est','mod'],fim=SEC+['hac','prof','flor','cflor'])
m=bpy.data.materials.new('aux');m.use_nodes=True;t=m.node_tree;t.nodes.clear();N=t.nodes.new;L=t.links.new;gm=N('ShaderNodeNewGeometry');cd=N('ShaderNodeCameraData');oi=N('ShaderNodeObjectInfo');vm=N('ShaderNodeVectorMath');vm.operation='DOT_PRODUCT';vm.inputs[1].default_value=(.35,.5,.2);L(gm.outputs['Normal'],vm.inputs[0]);ad=N('ShaderNodeMath');ad.inputs[1].default_value=.5;ad.use_clamp=True;L(vm.outputs['Value'],ad.inputs[0]);dv=N('ShaderNodeMath');dv.operation='DIVIDE';dv.inputs[1].default_value=60;L(cd.outputs['View Z Depth'],dv.inputs[0]);cb=N('ShaderNodeCombineColor');L(ad.outputs[0],cb.inputs[0]);L(dv.outputs[0],cb.inputs[1]);L(oi.outputs['Random'],cb.inputs[2]);e_=N('ShaderNodeEmission');L(cb.outputs[0],e_.inputs[0]);o_=N('ShaderNodeOutputMaterial');L(e_.outputs[0],o_.inputs[0]);AUX=m
CHAOS=[o for o in bpy.data.objects if o.name.startswith(('chn','chs'))]
for o in CHAOS:o.pass_index=1
def quadro(n,u,arq,f):
    R=S.render
    import pos
    t0=time.time();d=dict((a,c-b) for a,b,c in T)[n];R.use_motion_blur=False;CD.dof.use_dof=False;c=cena(n,u,d);tmp=f'/tmp/h{os.getpid()}';C.seed=f;C.samples=SPP;C.use_denoising=True;V_=S.view_layers[0];V_.material_override=None;PA=[o for o in(FLK,CAF,CAO) if not o.hide_render];R.filepath=tmp+'b.png';bpy.ops.render.render(write_still=True)
    for o in PA:o.hide_render=True
    V_.material_override=AUX;S.view_settings.view_transform='Raw';S.view_settings.look='None';S.view_settings.exposure=0;C.samples=4;C.use_denoising=False;ceu((0,1,0),1);R.filepath=tmp+'a.png';bpy.ops.render.render(write_still=True);V_.material_override=None
    for o in PA:o.hide_render=False
    pos.acaba(tmp+'b.png',tmp+'a.png',arq,c,n,u,u/d,f,CAM,CD);print('Q',n,round(u,2),f,round(time.time()-t0,1),flush=True)
if __name__=='__main__':
    for it in ARG.split(','):
        try:
            if ':' in it:n,u=it.split(':');quadro(n,float(u),f'{OUT}/{n}_{float(u):05.2f}.png',0)
            else:
                q=int(it);a=f'{OUT}/{q:04d}.png';t_=q/24
                if os.path.exists(a) and os.path.getsize(a)>0:continue
                for n,x,y in T:
                    if x-1e-6<=t_<y-1e-6:quadro(n,t_-x,a,q);break
        except Exception:
            import traceback;traceback.print_exc();print('ERRO',it,flush=True)

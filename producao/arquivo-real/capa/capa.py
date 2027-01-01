"""Capa padrao do Arquivo Real (dossie). uso: capa.gera(pasta, 'N', ['LINHA 1','LINHA 2'], 'LOCAL • ANO')
gera capa.png (post), pasta.png (sem carimbo) e carimbo.png (transparente) e abertura.wav"""
import subprocess,numpy as np,wave,os
FT="Anton";FB="Archivo Black";FM="Liberation Mono"
DEFS='''<defs><radialGradient id="mesa" cx="50%" cy="40%" r="75%"><stop offset="0%" stop-color="#2a3446"/><stop offset="100%" stop-color="#0a0f18"/></radialGradient>
<filter id="sh" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="14" stdDeviation="16" flood-color="#000" flood-opacity="0.55"/></filter>
<radialGradient id="glow"><stop offset="0%" stop-color="#e8fdff" stop-opacity="0.95"/><stop offset="100%" stop-color="#7dd3fc" stop-opacity="0"/></radialGradient></defs>'''
def t(x,y,s,size,col="#1b2433",font=FB,extra=""):return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{font}" font-size="{size}" fill="{col}" {extra}>{s}</text>'
def sv(b,bg=True):return f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1920">{DEFS}'+('<rect width="1080" height="1920" fill="url(#mesa)"/>' if bg else '')+b+'</svg>'
def gera(d,num,linhas,local,abrir=True):
    os.makedirs(d,exist_ok=True);tam=min([80]+[int(720/(len(l)*.74)) for l in linhas])
    p=f'''<circle cx="540" cy="760" r="420" fill="url(#glow)" opacity="0.5"/>
<g filter="url(#sh)"><path d="M150,330 h260 l40,50 h480 a20,20 0 0 1 20,20 v900 a20,20 0 0 1 -20,20 h-780 a20,20 0 0 1 -20,-20 v-950 a20,20 0 0 1 20,-20 z" fill="#b8925a"/>
<rect x="130" y="390" width="820" height="930" rx="20" fill="#d9b77c"/></g>
<rect x="200" y="470" width="680" height="120" rx="8" fill="#f4ecd8"/>{t(538,558,"ARQUIVO REAL",72,"#1b2433",FT,"letter-spacing='8'")}
{t(540,700,"CASO Nº "+num,46,"#3b2f1c",FM,"font-weight='bold' letter-spacing='3'")}
<line x1="260" y1="735" x2="820" y2="735" stroke="#3b2f1c" stroke-width="3" stroke-dasharray="10 8"/>
{t(540,850,linhas[0],tam)}{t(540,950,linhas[1],tam)}
{t(540,1040,local,42,"#3b2f1c",FM,"font-weight='bold' letter-spacing='1'")}'''
    c='''<g transform="translate(540,1190) rotate(-8)" opacity="0.93"><rect x="-372" y="-76" width="744" height="140" rx="12" fill="#0b1220" fill-opacity="0.35" stroke="#d62828" stroke-width="11"/>'''+t(0,23,"CONFIDENCIAL",80,"#d62828",FB,"textLength='660' lengthAdjust='spacingAndGlyphs'")+'</g>'
    # capa do post: pasta ampliada e centralizada (grade do perfil corta em 3:4, y 240-1680); na abertura do video fica mais alta por causa da legenda
    K=1.2;post=f'<g transform="translate({540-540*K},{960-825*K}) scale({K})">{p+c}</g>'
    for n,b,bg in(('capa',post,True),('pasta',p,True),('carimbo',c,False)):
        open(f'{d}/{n}.svg','w').write(sv(b,bg));subprocess.run(['rsvg-convert','-w','1080','-h','1920',f'{d}/{n}.svg','-o',f'{d}/{n}.png'],check=True)
    if abrir:video(d)
def video(d,D=2.4,T0=.38):
    """abertura.mov: pasta com zoom leve, carimbo bate em T0, fusao no fim (alfa)"""
    from PIL import Image
    P=Image.open(f'{d}/pasta.png').convert('RGB');C=Image.open(f'{d}/carimbo.png').convert('RGBA');S=C.crop((60,980,1020,1400));cx,cy=540,1190
    ff=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgba -s 1080x1920 -r 24 -i - -c:v qtrle {d}/abertura.mov',shell=True,stdin=subprocess.PIPE);n=int(D*24)
    for i in range(n):
        u=i/24;im=P.copy();k=min(1,max(0,(u-(T0-.14))/.14))
        if u>=T0-.14:
            e=1+1.1*(1-k)**1.5;s=S.resize((int(S.width*e),int(S.height*e)),Image.LANCZOS)
            if k<1:a=s.getchannel('A').point(lambda v:int(v*(.25+.75*k)));s.putalpha(a)
            im.paste(s,(int(cx-s.width/2),int(cy-s.height/2)),s)
        z=1.0+.035*u/D;w=u-T0;dx=dy=0
        if 0<=w<.22:dy=int(9*np.exp(-w*14)*np.cos(w*60))
        W,H=1080/z,1920/z;x=(1080-W)/2;y=(1920-H)/2+dy;im=im.transform((1080,1920),Image.EXTENT,(x,y,x+W,y+H),Image.BICUBIC).convert('RGBA');a=1-max(0,min(1,(u-(D-.42))/.40));im.putalpha(int(255*a));ff.stdin.write(im.tobytes())
    ff.stdin.close();ff.wait()
    SR=48000;N=int(SR*1.2);tt=np.arange(N)/SR;g=np.random.default_rng(1).normal(size=N);f=np.fft.rfft(g);q=np.fft.rfftfreq(N,1/SR);g=np.fft.irfft(f*(q<1100),N);g/=abs(g).max()
    x=.55*np.sin(2*np.pi*(78*tt-40*tt*tt))*np.exp(-tt*15)+.42*g*np.exp(-tt*38);x*=np.minimum(1,tt/.002);o=np.concatenate([np.zeros(int(SR*T0)),x])*.55
    w=wave.open(f'{d}/carimbo.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(o,-1,1)*32767).astype('<i2').tobytes());w.close()
if __name__=='__main__':
    gera('c005','005',['SOBREVIVENTES','DOS ANDES'],'CORDILHEIRA • 1972');gera('c006','006',['O VOO DA','CHAPECOENSE'],'MEDELLÍN • 2016');gera('c007','007',['A NOITE DO','TITANIC'],'ATLÂNTICO • 1912')

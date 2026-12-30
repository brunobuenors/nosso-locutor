"""Andes 3D no Modal, CPU. Freios: teste antes, teto de US$ 1,20 e tempo maximo por maquina."""
import os,sys,time,modal
AQUI=os.path.dirname(os.path.abspath(__file__));NUC=2.0;GB=6
CUSTO_S=NUC*.0000131+GB*.00000222;TETO=1.20;W,H,SPP=1080,1920,int(os.environ.get('SPP','20'));TOTAL=408
app=modal.App('andes-3d')
img=(modal.Image.debian_slim(python_version='3.13').apt_install('libgl1','libegl1','libxi6','libxrender1','libxkbcommon0','libsm6','libxfixes3','libxxf86vm1','libgomp1','libx11-6','fonts-dejavu-core').pip_install('bpy==5.3.1','numpy').add_local_file(os.path.join(AQUI,'cena.py'),'/root/cena.py'))
@app.function(image=img,cpu=(NUC,NUC),memory=(GB*1024,GB*1024),timeout=600,max_containers=60,retries=0)
def render(qs,w,h,spp):
    import subprocess,glob
    os.makedirs('/tmp/q',exist_ok=True);t=time.time()
    try:
        r=subprocess.run([sys.executable,'/root/cena.py',str(w),str(h),str(spp),','.join(map(str,qs)),'/tmp/q'],capture_output=True,text=True,timeout=570);o=r.stdout+r.stderr
    except subprocess.TimeoutExpired as e:o='TEMPO '+str(e.stdout)[-400:]
    f={os.path.basename(p):open(p,'rb').read() for p in glob.glob('/tmp/q/*.png')}
    return qs,f,time.time()-t,[l for l in o.splitlines() if l.startswith('Q ') or 'rror' in l][-8:]
@app.local_entrypoint()
def main():
    os.makedirs('saida',exist_ok=True);g=0
    def guarda(f):
        for n,b in f.items():open('saida/'+n,'wb').write(b)
    w,h,spp=W,H,SPP;prova=[[30,90],[150,205],[270,360]];por=[]
    for qs,f,dt,log in render.map(prova,kwargs=dict(w=w,h=h,spp=spp)):
        guarda(f);g+=dt*CUSTO_S;por+=[float(l.split()[2]) for l in log if l.startswith('Q ')];print(qs,round(dt),log)
    if len(por)<6:print('::error::teste falhou');sys.exit(1)
    m=sum(por)/len(por)*1.15;prev=g+(TOTAL*m+58*30)*CUSTO_S;print(f'media {m:.0f}s por quadro; previsao US$ {prev:.2f}')
    if prev>TETO:
        w,h,spp=864,1536,max(10,int(spp*.7));m*=.64*.78;prev=g+(TOTAL*m+58*30)*CUSTO_S;print(f'reduzindo para {w}x{h} spp {spp}: US$ {prev:.2f}')
        for n in os.listdir('saida'):os.remove('saida/'+n)
        if prev>TETO:print('::error::passaria do teto, parei');sys.exit(1)
    falta=[q for q in range(TOTAL) if not os.path.exists(f'saida/{q:04d}.png')];k=max(1,min(8,int(480/m)));L=[falta[i:i+k] for i in range(0,len(falta),k)]
    for r in render.map(L,kwargs=dict(w=w,h=h,spp=spp),order_outputs=False,return_exceptions=True):
        if isinstance(r,Exception):print('falha',r);continue
        qs,f,dt,log=r;guarda(f);g+=dt*CUSTO_S
        if g>TETO*1.15:print('::error::teto atingido');break
    print(f'quadros {len(os.listdir("saida"))}/{TOTAL} custo estimado US$ {g:.2f}')

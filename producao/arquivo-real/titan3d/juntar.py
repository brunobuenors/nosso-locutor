import json,os,subprocess,shutil
T=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/tempos.json'));os.makedirs('entrega',exist_ok=True)
for n,a,b in T:
    q=[i for i in range(int(a*24)-1,int(b*24)+2) if a-1e-6<=i/24<b-1e-6];shutil.rmtree('s',True);os.makedirs('s');u=None;fal=[]
    ok=[i for i in q if os.path.exists(f'f/{i:04d}.png') and os.path.getsize(f'f/{i:04d}.png')>0]
    if not ok:print('SEM',n);continue
    for k,i in enumerate(q):
        if i in ok:u=i
        else:fal.append(i)
        os.symlink(os.path.abspath(f'f/{u if u is not None else ok[0]:04d}.png'),f's/{k:04d}.png')
    print(n,len(q),'FALTA',fal);subprocess.run(f'ffmpeg -v error -y -framerate 24 -i s/%04d.png -c:v libx264 -preset slow -crf 8 -pix_fmt yuv420p10le entrega/{n}.mp4',shell=True,check=True)

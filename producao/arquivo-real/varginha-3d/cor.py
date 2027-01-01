import json,os,sys,subprocess,imageio.v3 as ii
from multiprocessing import Pool
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H)
from grade import grade
n=sys.argv[1];a,b=[(x,y) for m,x,y in json.load(open(H+'/tempos.json')) if m==n][0]
Q=[i for i in range(int(a*24)-1,int(b*24)+2) if a-1e-6<=i/24<b-1e-6];os.makedirs('o',exist_ok=True);os.makedirs('entrega',exist_ok=True)
def um(z):
    k,i=z;f=f'f/{i:04d}.png'
    if not(os.path.exists(f) and os.path.getsize(f)>0):return i
    u=f'/tmp/u{i}.png';subprocess.run(f'ffmpeg -v error -y -i {f} -vf scale=1080:1920:flags=lanczos,unsharp=5:5:0.4 -pix_fmt rgb48be {u}',shell=True,check=True);ii.imwrite(f'o/{k:04d}.png',grade(u,i),compress_level=1);os.remove(u)
if __name__=='__main__':
    with Pool(4) as p:F=[x for x in p.map(um,list(enumerate(Q))) if x is not None]
    print(n,len(Q),'FALTA',F);open(f'entrega/{n}.txt','w').write(f'{n} {len(Q)} FALTA {F}\n')
    for k in range(len(Q)):
        if not os.path.exists(f'o/{k:04d}.png'):
            v=next((j for d in range(1,len(Q)) for j in(k-d,k+d) if os.path.exists(f'o/{j:04d}.png') and not os.path.islink(f'o/{j:04d}.png')),None);os.symlink(f'{v:04d}.png',f'o/{k:04d}.png')
    subprocess.run(f'ffmpeg -v error -y -framerate 24 -i o/%04d.png -c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p entrega/{n}.mp4',shell=True,check=True)

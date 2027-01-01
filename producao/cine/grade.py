# tratamento de cinema: brilho nas luzes, risco anamorfico leve, cor, vinheta, grao
import sys,numpy as np,imageio.v3 as ii
from scipy.ndimage import gaussian_filter as G,gaussian_filter1d as G1,zoom
def grade(a,f=0,graos=True):
    x=ii.imread(a)[...,:3].astype('f4');x/=65535. if x.max()>255 else 255.;H,W=x.shape[:2];e=W/1080
    lin=x**2.2;l=lin.max(2);m=np.clip((l-.55)/.45,0,1)[...,None]*lin;q=max(1,int(4*e));s=m[::q,::q]
    b=sum(w*np.stack([G(s[...,c],r*e/q) for c in range(3)],-1) for r,w in((7,.35),(26,.30),(85,.35)));st=np.stack([G1(G(s[...,c],1.5*e/q),170*e/q,axis=1) for c in range(3)],-1)*np.array([.35,.75,1.25]);b=b*.75+st*1.3
    b=np.stack([zoom(b[...,c],(H/b.shape[0],W/b.shape[1]),order=1) for c in range(3)],-1);lin=1-(1-np.clip(lin,0,1))*(1-np.clip(b,0,1));x=lin**(1/2.2)
    y=(x@np.array([.2126,.7152,.0722],'f4'))[...,None];x=x+(1-y)**3*np.array([-.012,.004,.016])+y**1.5*np.array([.030,.008,-.030]);x=y+(x-y)*1.08;x=np.clip(x,0,1);x=x+.16*(x*x*(3-2*x)-x)
    yy,xx=np.mgrid[0:H,0:W];r=np.hypot((xx/W-.5)*.9,(yy/H-.46)*1.05);x*=(1-.55*np.clip((r-.28)/.5,0,1)**1.6)[...,None]
    if graos:g=np.random.default_rng(f);n=G(g.normal(size=(H,W)),.65*e).astype('f4');n/=n.std();x+=n[...,None]*.014*(1-.5*y)
    return (np.clip(x,0,1)*255+np.random.default_rng(f+9).random((H,W,1))).clip(0,255).astype('u1')
if __name__=='__main__':
    for i,a in enumerate(sys.argv[2:]):ii.imwrite(f'{sys.argv[1]}/{a.split("/")[-1]}',grade(a,i))

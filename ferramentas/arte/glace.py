"""Biscoito com glace real: cada camada vira relevo (altura) e depois e iluminada."""
import numpy as np, cv2, cairosvg
from scipy.ndimage import distance_transform_edt as edt
W,H=1700,2125; OX,OY=50,72
class Obra:
    def __init__(s,esc=1.0,semente=7):
        s.e=esc; s.w=int(W*esc); s.h=int(H*esc); s.rng=np.random.default_rng(semente)
        s.alt=np.zeros((s.h,s.w),np.float32); s.cor=np.zeros((s.h,s.w,3),np.float32)
        s.brilho=np.zeros((s.h,s.w),np.float32); s.cob=np.zeros((s.h,s.w),np.float32)
    def ruido(s,esc,oit=4,sem=0):
        r=np.random.default_rng(sem+99); out=np.zeros((s.h,s.w),np.float32); a=1;t=0
        for i in range(oit):
            c=max(esc*s.e/2**i,1.0); g=r.standard_normal((int(s.h/c)+3,int(s.w/c)+3)).astype(np.float32)
            g=cv2.resize(g,(int(g.shape[1]*c)+1,int(g.shape[0]*c)+1),interpolation=cv2.INTER_CUBIC)[:s.h,:s.w]
            out+=a*g;t+=a*a;a*=.5
        return out/np.sqrt(t)
    def mask(s,frag):
        svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="{-OX} {-OY} {W} {H}"><g fill="#fff" stroke-linecap="round" stroke-linejoin="round">{frag}</g></svg>'
        b=cairosvg.svg2png(svg.encode(),output_width=s.w,output_height=s.h)
        return cv2.imdecode(np.frombuffer(b,np.uint8),cv2.IMREAD_UNCHANGED)[:,:,3].astype(np.float32)/255
    def treme(s,m,amp=3,esc=40,sem=0):
        if amp==0: return m
        X,Y=np.meshgrid(np.arange(s.w,dtype=np.float32),np.arange(s.h,dtype=np.float32))
        return cv2.remap(m,(X+s.ruido(esc,3,sem)*amp*s.e).astype(np.float32),(Y+s.ruido(esc,3,sem+1)*amp*s.e).astype(np.float32),cv2.INTER_LINEAR)
    def poe(s,m,cor,alt=16,raio=26,brilho=.6,assenta=10,var=.03,forma=None):
        """assenta: quanto o glace nivela o que esta embaixo"""
        if isinstance(m,str): m=s.mask(m)
        ys,xs=np.where(m>.004)
        if len(ys)==0: return
        p=int(40*s.e); y0,y1=max(ys.min()-p,0),min(ys.max()+p,s.h); x0,x1=max(xs.min()-p,0),min(xs.max()+p,s.w)
        S=np.s_[y0:y1,x0:x1]; mm=m[S]
        d=edt((mm if forma is None else forma[S])>.5)/s.e; t=np.clip(d/raio,0,1); prof=alt*np.sqrt(np.clip(1-(1-t)**2,0,1))
        if raio>9: prof=cv2.GaussianBlur(prof.astype(np.float32),(0,0),1.6*s.e)*(mm>.02)
        base=cv2.GaussianBlur(s.alt[S],(0,0),assenta*s.e) if assenta else s.alt[S]
        s.alt[S]=s.alt[S]*(1-mm)+(base+prof)*mm
        c=np.array([int(cor[i:i+2],16) for i in(1,3,5)],np.float32)/255 if isinstance(cor,str) else cor[S]
        c=c**2.2
        n=s.ruido(120,3,int(abs(m.sum()))%997)[S][...,None]
        s.cor[S]=s.cor[S]*(1-mm[...,None])+np.clip(c*(1+var*n),0,1)*mm[...,None]
        s.brilho[S]=s.brilho[S]*(1-mm)+brilho*mm
        s.cob[S]=np.maximum(s.cob[S],mm)
    def pelo(s,m,direcao,cor,passo=26,comp=44,larg=9,alt=5,brilho=.45,borda=6,jit=.15,varia=.25):
        """fios de glace puxados com bico fino, em tons levemente diferentes"""
        dist=edt(m>.5)/s.e; pts=[]; y=0
        while y<H:
            x=(passo/2 if int(y/passo)%2 else 0)
            while x<W:
                px=x+s.rng.uniform(-.3,.3)*passo; py=y+s.rng.uniform(-.3,.3)*passo
                i,j=int((py+OY)*s.e),int((px+OX)*s.e)
                if 0<=i<s.h and 0<=j<s.w and dist[i,j]>borda: pts.append((px,py))
                x+=passo
            y+=passo*.8
        grupos=[[],[],[]]
        for px,py in pts:
            a=direcao(px,py)+s.rng.normal(0,jit); L=comp*s.rng.uniform(.75,1.2); g=larg*s.rng.uniform(.8,1.15)
            c,q=np.cos(a),np.sin(a); k=s.rng.uniform(-.22,.22)*L
            def P(u,v): return f'{px+u*c-v*q:.1f} {py+u*q+v*c:.1f}'
            grupos[s.rng.integers(3)].append(f'<path d="M{P(-L/2,-g*.35)} Q{P(-L*.62,0)} {P(-L/2,g*.35)} Q{P(0,g*.75+k)} {P(L/2,k*.3)} Q{P(0,-g*.65+k)} {P(-L/2,-g*.35)}Z"/>')
        base=np.array([int(cor[i:i+2],16) for i in(1,3,5)],float)
        for f,g in zip((1-varia,1,1+varia),grupos):
            cc='#'+''.join(f'{int(min(255,v*f)):02x}' for v in base)
            mk=s.mask(''.join(g))*np.clip(cv2.GaussianBlur(m,(0,0),1),0,1)
            s.poe(mk,cc,alt,larg*.5,brilho,assenta=2.5,var=0)
    def luz(s,fundo_cor,fundo_alt,sil):
        """fundo + biscoito iluminados juntos; luz da janela no alto a esquerda"""
        e=s.e; al=fundo_alt*(1-sil)+(s.alt+26)*sil; cor=fundo_cor*(1-sil[...,None])+s.cor*sil[...,None]
        a=cv2.GaussianBlur(al.astype(np.float32),(0,0),.8*e)
        gx=cv2.Sobel(a,cv2.CV_32F,1,0,ksize=3)/8*e; gy=cv2.Sobel(a,cv2.CV_32F,0,1,ksize=3)/8*e
        n=np.dstack([-gx,-gy,np.ones_like(gx)]); n/=np.linalg.norm(n,axis=2,keepdims=True)
        L=np.array([-.52,-.62,.75]);L/=np.linalg.norm(L)
        dif=np.clip(n@L.astype(np.float32),0,1)
        somb=np.zeros_like(a); tot=0
        for k,ang in enumerate((-.22,-.11,0,.11,.22)):      # janela larga = sombra macia
            dx,dy=-.62*np.cos(ang)+.78*np.sin(ang),-.78*np.cos(ang)-.62*np.sin(ang); oc=np.zeros_like(a)
            for st in np.geomspace(2,85,20):
                M=np.float32([[1,0,-dx*st*e],[0,1,-dy*st*e]])
                sh=cv2.warpAffine(a,M,(s.w,s.h),borderMode=cv2.BORDER_REPLICATE)
                oc=np.maximum(oc,np.clip((sh-a-st*.85)/(2+st*.12),0,1))
            somb+=oc;tot+=1
        somb=cv2.GaussianBlur(somb/tot,(0,0),2*e)
        ao=np.zeros_like(a)
        for r,p in((5,.35),(16,.35),(45,.3)): ao+=p*np.clip((cv2.GaussianBlur(a,(0,0),r*e)-a)/(r*.75),0,1)
        key=np.array([1.0,.95,.86])*1.42; amb=np.array([.60,.66,.76])*.62
        ilum=(dif*(1-.85*somb))[...,None]*key+((.55+.45*n[...,2])*(1-.8*ao))[...,None]*amb
        img=cor*ilum
        V=np.array([0,0,1.]);Hh=L+V;Hh/=np.linalg.norm(Hh)
        nh=np.clip(n@Hh.astype(np.float32),0,1)
        br=s.brilho*sil
        sp=(.55*nh**130+.16*nh**28)*(1-somb)*br
        rim=np.clip(1-n[...,2],0,1)**2*.10*br
        img=img+sp[...,None]*np.array([1,.97,.9])+rim[...,None]*np.array([.7,.85,1])
        img=img*1.02; img=np.where(img>.7,.7+.3*np.tanh((img-.7)/.3),img)
        return np.clip(img,0,1)**(1/2.2)

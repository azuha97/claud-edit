"""Baiki tepi kiri botol yang terlindung tag 100ML pada poster. Hasil: botol.png"""
import numpy as np,cv2
P='../nanorev-injector/assets/'
im=cv2.imread(P+'produk-botol.png',-1).astype(np.float32); h,w=im.shape[:2]
ss=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
rng=np.random.default_rng(1); X=70
dark=im[285:297,40:44,:3].mean((0,1))
orig=im.copy()
for y in range(296,420):
    e=36.5-21.5*ss((y-338)/58)
    e=min(e,36.5)
    for x in range(0,X):
        if x<e-1: im[y,x,3]=0; continue
        t=(x-e)/(X-e); ref=orig[y,X:X+4,:3].mean(0)
        if y>=392: ref=orig[388,X:X+4,:3].mean(0)
        u=ss((y-296)/50); lo=orig[294,min(int(37+t*(X-37)),X),:3]; c=(lo*(1-u)+(dark*(1-ss(t))+ref*ss(t))*u)
        lab=39+max(0,398-y)**2*.12
        if y>=393 and x>=lab and y<418:
            c=orig[y,2*X-x,:3]
        elif y>=400 and x<lab: c=orig[424,min(x,37),:3]
        elif y>=418: c=orig[y,x,:3]
        im[y,x,:3]=c+rng.normal(0,1.5); im[y,x,3]=255*np.clip(x-e+1,0,1)
a=im[...,3]; a[a<120]*=.4
im[712:,:,3]=0
for x in range(w):
    if x<34 : im[int(712-((34-x)/20)**2*3.2):,x,3]=0
n,l,st,_=cv2.connectedComponentsWithStats((im[...,3]>10).astype(np.uint8)); k=1+st[1:,4].argmax(); im[...,3][l!=k]=0
im=np.clip(im,0,255).astype(np.uint8)
rgb=cv2.resize(im[...,:3],None,fx=3,fy=3,interpolation=cv2.INTER_LANCZOS4)
rgb=cv2.addWeighted(rgb,1.45,cv2.GaussianBlur(rgb,(0,0),2.2),-.45,0)
al=cv2.GaussianBlur(cv2.erode(cv2.resize(im[...,3],None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC),np.ones((5,5))),(0,0),1.2)
o=np.dstack([rgb,al]); cv2.imwrite('botol.png',o)
g=np.full(rgb.shape,(150,150,150),np.float32); A=al[...,None]/255.; cv2.imwrite('chk.png',cv2.resize((rgb*A+g*(1-A)).astype(np.uint8),None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA))

import numpy as np
from PIL import Image
from scipy import ndimage as nd
import sys
U=''
def key(src,out,w):
    im=np.asarray(Image.open(U+src).convert('RGB')).astype(np.float32)
    edge=np.concatenate([im[:3].reshape(-1,3),im[:,-3:].reshape(-1,3),im[:,:3].reshape(-1,3)])
    C=np.median(edge,0);green=C[1]>200
    d=np.sqrt(((im-C)**2).sum(2))
    a=np.clip((d-35)/70,0,1)
    # background = near-key pixels connected to the border; anything enclosed stays solid
    lab,n=nd.label(d<120)
    border=np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]]))
    bg=np.isin(lab,border[border>0])
    near=nd.binary_dilation(bg,iterations=3)
    a=np.where(near,a,np.clip((d-20)/25,0,1))
    a3=a[...,None]
    F=np.clip(np.where(a3>0.01,(im-(1-a3)*C)/np.maximum(a3,0.01),0),0,255)
    soft=(a<0.98)
    if green:
        ex=np.clip(F[...,1]-np.maximum(F[...,0],F[...,2]),0,None);F[...,1]-=ex*soft
    else:
        ex=np.clip(np.minimum(F[...,0],F[...,2])-F[...,1],0,None);F[...,0]-=ex*soft;F[...,2]-=ex*soft
    I=Image.fromarray(np.dstack([F,a*255]).astype(np.uint8),'RGBA');bb=I.getbbox();I=I.crop(bb)
    s=w/I.width;I=I.resize((round(I.width*s),round(I.height*s)),Image.LANCZOS);I.save(out,'WEBP',quality=88,method=6);print(out,bb,I.size)
# usage: python3 tools/key_piece.py <picture.png> <out.webp> <width>   (green #00FF00 or magenta #FF00FF background, found from the edges)
# Background = key colour connected to the border (soft edge + despill); key-coloured holes inside keep only pure key pixels out,
# so purple mold on magenta and green leaves on green stay solid. Used for the iso map pieces (2026-12-20).
if __name__=='__main__': key(sys.argv[1],sys.argv[2],int(sys.argv[3]))

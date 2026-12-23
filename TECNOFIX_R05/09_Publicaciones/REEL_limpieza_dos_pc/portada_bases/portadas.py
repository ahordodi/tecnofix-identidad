"""Portadas del reel de limpieza sobre las imágenes generadas por el usuario (corcho.jpg y pc3d.jpg): fotos reales enteras y títulos en Space Grotesk.
Se corre dentro de una carpeta hermana de vox/ (carpeta del collage, por la tipografía) y fotos/."""
import cv2, numpy as np; from PIL import Image, ImageDraw, ImageFont
F="../vox/fonts/SpaceGrotesk-700.ttf"; TINTA=(20,44,58); NAR=(240,138,37)
def texto(im, txt, x, y, s, ang, col=TINTA, op=.95):
    L=Image.new("L",(im.shape[1],im.shape[0]),0); d=ImageDraw.Draw(L); d.multiline_text((x,y),txt,font=ImageFont.truetype(F,s),fill=255,anchor="mm",align="center",spacing=int(s*.08)); L=L.rotate(ang,resample=Image.BICUBIC,center=(x,y))
    a=np.asarray(L,np.float32)[...,None]/255*op; g=im.mean(2,keepdims=True); t=np.float32(col[::-1])*np.clip(g/cv2.GaussianBlur(im.mean(2),(0,0),9)[...,None],.8,1.2); return im*(1-a)+t*a
def medir(s,t): return ImageFont.truetype(F,s).getlength(t)
# --- corcho
c=cv2.imread("corcho.jpg").astype(np.float32); H,W=c.shape[:2]; k=W/1125; print(c.shape)
hsv=cv2.cvtColor(c.astype(np.uint8),cv2.COLOR_BGR2HSV); gris=((hsv[...,1]<22)&(hsv[...,2]>120)&(hsv[...,2]<216)).astype(np.uint8)
for n,(x0,y0,x1,y1) in {"amd_antes":(150,960,540,1440),"amd_despues":(595,860,980,1330)}.items():
    m=np.zeros((H,W),np.uint8); a=[int(v*k) for v in (x0,y0,x1,y1)]; m[a[1]:a[3],a[0]:a[2]]=gris[a[1]:a[3],a[0]:a[2]]
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); q=max(cs,key=cv2.contourArea); (cx,cy),(rw,rh),an=cv2.minAreaRect(cv2.convexHull(q))
    if rw>rh: rw,rh,an=rh,rw,an-90
    an=(an+90)%180-90
    print(n,round(cx),round(cy),round(rw),round(rh),round(an,1),"prop",round(rw/rh,3))
    P=cv2.imread(f"../fotos/{n}.png").astype(np.float32); ph,pw=P.shape[:2]; b=max(0,int(ph*rw/rh-pw)//2); P=cv2.copyMakeBorder(P,0,0,b,b,cv2.BORDER_CONSTANT,value=(222,232,236)); pw+=2*b; caja=cv2.boxPoints(((cx,cy),(rw+4,rh+4),an)); s=caja[np.argsort(caja[:,1])]; tl,tr=sorted(s[:2],key=lambda p:p[0]); bl,br=sorted(s[2:],key=lambda p:p[0])
    M=cv2.getPerspectiveTransform(np.float32([[0,0],[pw,0],[0,ph],[pw,ph]]),np.float32([tl,tr,bl,br])); w=cv2.warpPerspective(cv2.GaussianBlur(P,(0,0),pw/rw*.4),M,(W,H),flags=cv2.INTER_AREA); al=cv2.GaussianBlur(cv2.warpPerspective(np.ones((ph,pw),np.float32),M,(W,H)),(0,0),.8)
    sat=c.max(2)-c.min(2); al=al*(1-cv2.GaussianBlur(np.clip((sat-34)/30,0,1),(0,0),.8)); som=np.clip(cv2.GaussianBlur(c.mean(2),(0,0),2)/205,.45,1)[...,None]; som=np.where(cv2.dilate((sat>60).astype(np.uint8),np.ones((9,9)))[...,None]>0,np.minimum(som,.9),som)
    c=c*(1-al[...,None])+w*som*al[...,None]; rot=-(an if abs(an)<45 else an-90)
    r=np.radians(-rot); d=rh/2+52*k; texto_x,texto_y=cx-np.sin(r)*d,cy+np.cos(r)*d; c=texto(c,"ANTES" if "antes" in n else "DESPUÉS",texto_x,texto_y,int(60*k),rot,TINTA if "antes" in n else (214,104,10))
c=texto(c,"¿TU COMPU\nRESPIRA?",580*k,618*k,int(116*k),-.6)
x0,y0,x1=60*k,95*k,1085*k; e=1080/(x1-x0); o=cv2.warpAffine(c,np.float32([[e,0,-x0*e],[0,e,-y0*e]]),(1080,1920),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REFLECT); cv2.imwrite("vox.png",np.clip(o,0,255).astype(np.uint8))
# --- 3D
d=cv2.imread("pc3d.jpg").astype(np.float32); print(d.shape); k=1080/d.shape[1]; e=.9*k; M=np.float32([[e,0,54],[0,e,36]]); b=cv2.warpAffine(d,M,(1080,1920),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
m=np.zeros((1920,1080),np.float32); m[36:int(36+1920*.9),54:54+972]=1; m=cv2.GaussianBlur(cv2.erode(m,np.ones((41,41))),(0,0),14)[...,None]; f=cv2.GaussianBlur(b,(0,0),40); b=b*m+f*(1-m)+np.random.default_rng(1).normal(0,1.2,b.shape)*(1-m)
t="TAPADO DE TIERRA"; s=100; w=medir(s,t)+76; L=Image.new("L",(1080,1920),0); ImageDraw.Draw(L).rounded_rectangle((540-w/2,304,540+w/2,460),22,fill=255); a=np.asarray(L,np.float32)/255; sh=cv2.GaussianBlur(np.roll(a,12,0),(0,0),16)[...,None]*.3; b=b*(1-sh); b=b*(1-a[...,None])+np.float32(NAR[::-1])*a[...,None]; b=texto(b,t,540,380,s,0,op=1); cv2.imwrite("d3.png",np.clip(b,0,255).astype(np.uint8))
g=lambda i:cv2.rectangle(cv2.resize(cv2.imread(i),(720,1280),interpolation=cv2.INTER_AREA),(0,190),(719,1089),(0,0,255),1); cv2.imwrite("ver.jpg",np.hstack([g("vox.png"),g("d3.png")]))

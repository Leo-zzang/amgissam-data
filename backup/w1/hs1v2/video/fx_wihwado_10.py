# 10곡 40장면(위화도 회군)을 그림 한 장에서 움직이는 장면으로: 강물 일렁임, 군사들 걷는 흔들림, 비, 앞으로 다가가는 드론. → clip10/00/NNNN.jpg (24fps)
import cv2,numpy as np,os,sys
os.chdir(os.path.dirname(os.path.abspath(__file__)));O='clip10/00/';os.makedirs(O,exist_ok=True)
W,H,N=1920,1080,100;rng=np.random.default_rng(3)
im=cv2.resize(cv2.imread('img10/40_3.jpg'),(W,H),interpolation=cv2.INTER_LANCZOS4)
# 군사(어둡고 자잘한 곳)와 물(매끈한 곳) 나누기
g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32);d=cv2.GaussianBlur(np.abs(cv2.Laplacian(g,cv2.CV_32F)),(0,0),14)
hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV);dark=cv2.GaussianBlur(((g<75)|((hsv[...,1]>150)&(hsv[...,2]<215)&(hsv[...,0]<6))).astype(np.float32),(0,0),16)
men=cv2.GaussianBlur(np.clip((dark-.18)*5,0,1),(0,0),6);wat=1-men
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);dep=.35+.65*yy/H
rain=[(rng.uniform(0,W),rng.uniform(0,H),rng.uniform(26,60),rng.uniform(26,40)) for _ in range(260)]
for f in range(N):
    t=f/24
    wx=3.2*np.sin(yy/11/dep+t*3.1)+1.6*np.sin(xx/37+yy/19-t*4.3);wy=1.8*np.sin(xx/29-t*2.6)+1.4*np.sin((xx+yy)/23+t*3.7)
    ph=np.floor(xx/34)*1.7+np.floor(yy/52)*2.3                       # 말과 사람마다 다른 걸음
    ph=cv2.GaussianBlur(ph,(0,0),7)
    mx=1.5*np.sin(t*5.2+ph)*dep;my=2.4*np.sin(t*7.5+ph*1.3)*dep
    z=1+.13*(f/N);cx,cy=W*.45,H*.62
    X=(xx-cx)/z+cx+wat*wx*dep+men*mx;Y=(yy-cy)/z+cy+wat*wy*dep+men*my
    F=cv2.remap(im,X,Y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    L=np.zeros((H,W),np.uint8)
    for x,y,l,v in rain:
        yy0=(y+v*f)%(H+80)-40;xx0=(x-v*.18*f)%W;cv2.line(L,(int(xx0),int(yy0)),(int(xx0-l*.18),int(yy0+l)),90,1,cv2.LINE_AA)
    F=cv2.add(F,cv2.merge([L,L,L]))
    cv2.imwrite(f'{O}{f+1:04d}.jpg',F,[1,92])

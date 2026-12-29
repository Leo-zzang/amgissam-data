import cv2,numpy as np,sys
def swap(dst,src,dp,sp,out,mscale=1.0,slim=.07,mix=0):
  D=cv2.imread(dst);S=cv2.imread(src);K=3
  D=cv2.resize(D,None,fx=K,fy=K,interpolation=cv2.INTER_LANCZOS4)
  dp=np.float32(dp)*K;sp=np.float32(sp)
  M=cv2.getAffineTransform(sp,dp)
  W=cv2.warpAffine(S,M,(D.shape[1],D.shape[0]),flags=cv2.INTER_LANCZOS4)
  le,re,ch=dp;c=(le+re)/2;d=np.linalg.norm(re-le);up=(ch-c)/np.linalg.norm(ch-c);rt=np.array([-up[1],up[0]]);rt=-rt if rt[0]<0 else rt
  # 얼굴 안쪽 윤곽 (눈 사이 거리 d 단위: 가로, 아래)
  P=[(-1.06,-.12),(-.9,-.4),(-.4,-.47),(.4,-.47),(.9,-.4),(1.06,-.12),(1.07,.4),(1.03,.9),(.84,1.4),(.45,1.8),(0,1.92),(-.45,1.8),(-.84,1.4),(-1.03,.9),(-1.07,.4)]
  L=np.linalg.norm(ch-c)/d/2.0
  pts=np.int32([c+rt*x*d*mscale+up*(y*d*(L if y>0 else 1)) for x,y in P])
  m=np.zeros(D.shape[:2],np.uint8);cv2.fillPoly(m,[pts],255)
  m=cv2.GaussianBlur(m,(0,0),d*.06);mb=(m>127).astype(np.uint8)*255
  # 색 맞추기
  a=D[mb>0].reshape(-1,3).astype(float);b=W[mb>0].reshape(-1,3).astype(float)
  W2=np.clip((W.astype(float)-b.mean(0))*(a.std(0)/b.std(0)*.5+.5)+a.mean(0)*1.0,0,255).astype(np.uint8)
  x,y,w,h=cv2.boundingRect(mb)
  R=cv2.seamlessClone(W2,D,mb.copy(),(x+w//2,y+h//2),cv2.NORMAL_CLONE)
  s=cv2.GaussianBlur(mb,(0,0),d*.05).astype(float)[...,None]/255
  R=(R*s+D*(1-s)).astype(np.uint8)
  if mix:
    e=cv2.erode(mb,np.ones((3,3),np.uint8),iterations=int(d*.10));q=cv2.GaussianBlur(e,(0,0),d*.075).astype(float)[...,None]/255
    core=cv2.erode(mb,np.ones((3,3),np.uint8),iterations=int(d*.15))>0
    W3=np.clip(W.astype(float)*(D[core].mean(0)/W[core].mean(0)),0,255)
    A=W3*q+D*(1-q);R=np.clip(A*mix+R*(1-mix),0,255).astype(np.uint8)
  h0,w0=R.shape[:2];yy,xx=np.mgrid[0:h0,0:w0].astype(np.float32);rx=(xx-c[0])*rt[0]+(yy-c[1])*rt[1];ry=(xx-c[0])*up[0]+(yy-c[1])*up[1]
  g=slim*np.exp(-((ry-1.35*d*L)/(.55*d))**2)*np.exp(-(np.abs(rx)/(1.35*d))**4)
  R=cv2.remap(R,xx+rx*g*rt[0],yy+rx*g*rt[1],cv2.INTER_LANCZOS4)
  cv2.imwrite(out,cv2.resize(R,None,fx=2/K,fy=2/K,interpolation=cv2.INTER_AREA))

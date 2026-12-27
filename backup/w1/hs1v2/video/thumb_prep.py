# 롱폼 썸네일 그림 밝게 다듬기: python3 thumb_prep.py 원본.png 출력.jpg [잘라낼 배율 0~1] [가로 위치 0~1] [세로 위치 0~1] [감마]
import sys
from PIL import Image,ImageEnhance,ImageFilter
a=sys.argv;z,cx,cy,g=[float(x) for x in (a[3:]+['1','1','1','.88'][len(a)-3:])]
im=Image.open(a[1]).convert('RGB');W,H=im.size;w=W*z;h=min(H,w*9/16);w=h*16/9
if w>W: w=W;h=W*9/16
x=(W-w)*cx;y=(H-h)*cy
im=im.crop((round(x),round(y),round(x+w),round(y+h))).resize((1920,1080),Image.LANCZOS)
im=im.point([int(255*(i/255)**g) for i in range(256)]*3)
im=ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.2)).enhance(1.05)
im.filter(ImageFilter.UnsharpMask(2,80,2)).save(a[2],quality=94)

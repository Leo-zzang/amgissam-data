from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
import sys,json
f=instantiateVariableFont(TTFont('video/fonts/NotoSansKR.ttf'),{'wght':900});gs=f.getGlyphSet();cm=f.getBestCmap();u=f['head'].unitsPerEm
asc,desc=f['hhea'].ascent,f['hhea'].descent;print(u,asc,desc,file=sys.stderr)
P={};
def line(t,size,ls,cx,top,lh):
    s=size/u;w=sum(gs[cm[ord(c)]].width*s+ls for c in t);x=cx-w/2
    base=top+(lh*size-(asc-desc)*s)/2+asc*s;o=[]
    for c in t:
        if c!=' ':
            if c not in P:
                p=SVGPathPen(gs,ntos=lambda v:str(round(v)));gs[cm[ord(c)]].draw(p);P[c]=p.getCommands()
            o.append([c,round(x,1),round(base,1),round(s,4)])
        x+=gs[cm[ord(c)]].width*s+ls
    return o,w
json.dump
# thumb_short.html 자리: 학년 150px top120, 제목 두 줄 크기는 폭 980 이내(최대 186), 아래 70
def build(g,h,t1,t2):
    def fit(t):
        f_=190
        while True:
            f_-=4
            if line(t,f_,-3,540,0,1.14)[1]<=980 or f_<=60: return f_
    a,b=fit(t1),fit(t2)
    y2=1920-70-1.14*b;y1=y2-1.14*a
    L=[('#FFD84D',line(g,150,-2,540,120,1.1)[0]),('#fff',line(t1,a,-3,540,y1,1.14)[0]),('#fff',line(t2,b,-3,540,y2,1.14)[0])]
    hh,hw=line(h,74,0,540,y1-22-16-84.4-12+12-4,1.14)
    return L,hh,hw,y1
L,hh,hw,y1=build(*sys.argv[1:5])
print(json.dumps({'P':P,'L':L,'H':hh,'hw':round(hw),'y1':round(y1)},ensure_ascii=False,separators=(',',':')))

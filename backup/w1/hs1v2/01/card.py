# 장면 + 오른쪽 실제 자료 카드 + 가사 한 줄 → 확인용 화면(1920x1080)
import sys
from PIL import Image,ImageDraw,ImageFont,ImageEnhance,ImageFilter
F='/tmp/w/fonts/'
fo=lambda n,s:ImageFont.truetype(F+n+'.ttf',s)
SUB=80 # 12-25 형님: 자막 더 크게(예전 58). 새 20곡 모두 80px, 1760px 넘으면 두 줄
def wrap(d,t,f):
    w=t.split(' ');k=min(range(1,len(w)),key=lambda i:abs(d.textlength(' '.join(w[:i]),font=f)-d.textlength(' '.join(w[i:]),font=f)))
    return [' '.join(w[:k]),' '.join(w[k:])]
def lower(im,down):
    a=im.crop((700,0,1220,6)).resize((1920,40+down),Image.BICUBIC).filter(ImageFilter.GaussianBlur(45))
    n=Image.new('RGB',im.size)
    n.paste(im,(0,down))
    g=Image.linear_gradient('L').rotate(180).resize((1920,40))
    k=Image.new('L',a.size,255)
    k.paste(g,(0,down))
    n.paste(a,(0,0),k)
    return n
def make(src,out,lyr,rel=None,name='',cap='',kind='실제 유물',bright=1.12,flip=False,w=430,h=400,table=None,down=0):
    im=Image.open(src).convert('RGB')
    if flip: im=im.transpose(Image.FLIP_LEFT_RIGHT)
    r=max(1920/im.width,1080/im.height);im=im.resize((round(im.width*r),round(im.height*r)),Image.LANCZOS)
    x=(im.width-1920)//2;y=(im.height-1080)//2;im=im.crop((x,y,x+1920,y+1080))
    if down:  # 카드가 얼굴을 가릴 때: 맨 위 하늘만 늘려 그림을 아래로 내림
        im=lower(im,down)
    im=ImageEnhance.Color(ImageEnhance.Brightness(im).enhance(bright)).enhance(1.1)
    if rel:
        p=Image.open(rel).convert('RGB');k=min(w/p.width,h/p.height);p=p.resize((round(p.width*k),round(p.height*k)),Image.LANCZOS)
        cw=max(p.width,360,int(ImageDraw.Draw(im).textlength(cap,font=fo('GothicA1Black',19)))+8)+32;ch=p.height+32+100;X=1920-56-cw;Y=48
        sh=Image.new('L',im.size,0);ImageDraw.Draw(sh).rounded_rectangle((X,Y+10,X+cw,Y+ch+10),20,fill=150)
        im.paste((0,0,0),mask=sh.filter(ImageFilter.GaussianBlur(16)))
        d=ImageDraw.Draw(im);d.rounded_rectangle((X,Y,X+cw,Y+ch),20,fill='#FFFDF5',outline='#E3B341',width=4)
        im.paste(p,(X+(cw-p.width)//2,Y+22))
        d.text((X+cw/2,Y+p.height+54),name,font=fo('GothicA1Black',36),fill='#222',anchor='mm')
        d.text((X+cw/2,Y+p.height+96),cap,font=fo('GothicA1Black',19),fill='#666',anchor='mm')
        t=fo('GothicA1Black',25);tw=d.textlength(kind,font=t);d.rounded_rectangle((X+20,Y-20,X+48+tw,Y+20),16,fill='#C0392B');d.text((X+34,Y),kind,font=t,fill='white',anchor='lm')
    if table:
        t0,ls,hi,sr=table;cw=470;ch={2:236,5:378}.get(len(ls),330);X=1920-50-cw;Y=48;d=ImageDraw.Draw(im)
        d.rounded_rectangle((X,Y,X+cw,Y+ch),20,fill='#FFFDF5',outline='#E3B341',width=4)
        d.text((X+cw/2,Y+44),t0,font=fo('GothicA1Black',42),fill='#C0392B',anchor='mm')
        for i,l in enumerate(ls):
            y=Y+104+i*48
            if i==hi: d.rounded_rectangle((X+16,y-23,X+cw-16,y+23),10,fill='#FFE08A')
            d.text((X+30,y),l.replace('→',':').replace(' :',':'),font=fo('GothicA1Black',29),fill='#222',anchor='lm')
        d.text((X+cw/2,Y+ch-26),sr,font=fo('GothicA1Black',19),fill='#666',anchor='mm')
    d=ImageDraw.Draw(im);f=fo('GothicA1Black',SUB)
    ls=[lyr] if d.textlength(lyr,font=f)<=1760 else wrap(d,lyr,f)
    for i,l in enumerate(ls): d.text((960,1080-78-(len(ls)-1-i)*96),l,font=f,fill='white',stroke_width=9,stroke_fill='#111',anchor='mm')
    im.save(out,quality=92)
if __name__=='__main__':
    M='/tmp/w/mj/';O='/mnt/project-files/hanguksa1/songs_v2/01/'
    make(M+'02c_2.png',O+'01_주먹도끼.jpg','구석기는 돌을 깨뜨린 뗀석기','relics/02_handaxe.jpg','주먹도끼','연천 전곡리 · 국립중앙박물관',bright=1.15)
    make(M+'08c_1.png',O+'02_움집.jpg','강가에 움집 짓고 머물러 살며','relics/08_amsadong.jpg','서울 암사동 움집','복원 · 사진 G41rn8 · CC BY-SA 4.0','실제 유적',1.15,w=560)
    make(M+'11b_0.png',O+'03_고인돌.jpg','고인돌은 지배자의 무덤','relics/11_dolmen.jpg','탁자식 고인돌','인천 강화 · 위키미디어 · CC BY-SA 4.0','실제 유적',1.15,w=330,h=240)
    make(M+'19_1.png',O+'04_8조법.jpg','다치게 하면 곡식으로 갚고',bright=1.2,table=('8조법',['사람을 죽이면 → 사형','다치게 하면 → 곡식으로 배상','도둑질하면 → 노비','용서받으려면 → 50만 전'],1,'출처: 한서 지리지'))

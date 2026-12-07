import json,re,sys
sys.path.insert(0,'.')
import k1_mod2
from k1_mod import M
T=[('G','국어 비상(박현숙)',[('1','마음을 비추는 글',[('(1) 문학과 성장',['성장']),('(2) 진솔한 글 쓰기',['진솔'])]),('2','다채로운 단어',[('(1) 단어의 짜임과 새말',['짜임','새말']),('(2) 어휘의 양상과 쓰임',['어휘'])])]),
   ('I','국어 비상(박영민)',[('1','정보의 숲에서 길을 찾기',[('(1) 요약하며 읽기',['요약']),('(2) 정보를 전달하는 글 쓰기',['정보글'])]),('2','단어는 나누어 보고, 매체는 견주어 보고',[('(1) 품사의 종류와 특성',['품사']),('(2) 대중 매체와 개인 인터넷 방송의 비교',['대중매체'])])])]
st=lambda s:re.sub(r'\{\{|\}\}','',s)
SDX={};LYX={};EPS={};NAMES={}
for ti,(key,name,units) in enumerate(T):
    notes=[];qs=[];eps=[]
    for un,ut,subs in units:
        for si,(stitle,mods) in enumerate(subs,1):
            nid='L%d%s%d'%(ti,un,si)
            if mods==['짜임','새말']:
                flow=M['짜임'][0]+' → 새말';pts=M['짜임'][1][:6]+M['새말'][1][:3]+[M['새말'][1][5]]
                tips=[M['짜임'][2][0],M['새말'][2][0]];ql=M['짜임'][3][:14]+M['새말'][3]
            else:
                m=M[mods[0]];flow,pts,tips,ql=m[0],m[1],m[2],m[3]
            title=stitle.split(') ',1)[1]
            notes.append([nid,title,flow,[st(p) for p in pts],[st(p) for p in tips]])
            qs+= [[nid,q,o,0,e] for q,o,e in ql]
            LYX[nid]=['📌 %s · 핵심요점정리'%title]+pts+['💡 '+p for p in tips]
            eps.append({'n':nid,'lab':'%s-%d'%(un,si),'u':'%s. %s'%(un,ut),'t':title,'d':'','img':None,'url':None})
    SDX[key]={'notes':notes,'qs':qs};EPS[key]=eps;NAMES[key]=name
t=open('sdx2.js').read();i=t.index('window.LYX=')
sdx=json.loads(t[11:i].strip().rstrip(';'));lyx=json.loads(t[i+11:].strip().rstrip(';'))
assert not set(SDX)&set(sdx) and not set(LYX)&set(lyx)
sdx.update(SDX);lyx.update(LYX)
open('sdx3.js','w').write('window.SDX='+json.dumps(sdx,ensure_ascii=False)+';\nwindow.LYX='+json.dumps(lyx,ensure_ascii=False)+';\n')
json.dump({'EPS':EPS,'NAMES':NAMES},open('k1_data1.json','w'),ensure_ascii=False)
print({k:(len(v['notes']),len(v['qs'])) for k,v in SDX.items()})

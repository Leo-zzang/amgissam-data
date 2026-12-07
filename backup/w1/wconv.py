import re,json,sys
sys.path.insert(0,'/home/claude/m2')
import os; cwd=os.getcwd(); os.chdir('/home/claude/m2'); from conv import yr; os.chdir(cwd)
FIX=[('17세기','십칠 세기'),('18세기','십팔 세기'),('19세기','십구 세기'),('20세기','이십 세기'),('98퍼센트','구십팔 퍼센트'),('13개','열세 개'),
('찰스 1세','찰스 일 세'),('찰스 2세','찰스 이 세'),('제임스 2세','제임스 이 세'),('제임스 1세','제임스 일 세'),('루이 16세','루이 십육 세'),('샤를 10세','샤를 십 세'),
('7월 14일','칠월 십사 일'),('7월 4일','칠월 사 일'),('7월 혁명','칠월 혁명'),('2월 혁명','이월 혁명'),('3월 혁명','삼월 혁명'),('11월 혁명','십일월 혁명'),
('제1신분','제일 신분'),('제2신분','제이 신분'),('제3신분','제삼 신분'),('다섯 명','다섯 명'),('14개조','십사 개조'),('5개년','오 개년'),('7월 2월','칠월 이월'),('빌헬름 1세','빌헬름 일 세'),('알렉산드르 2세','알렉산드르 이 세'),('라마 5세','라마 오 세'),('8개국','팔 개국'),('2천 년','이천 년'),('4대 강령','사대 강령'),('제2차','제이 차'),('삼국 간섭','삼국 간섭')]
def sung(t):
    for a,b in FIX: t=t.replace(a,b)
    return re.sub(r'(?<!\d)(1[0-9]{3}|20[0-9]{2})(?!\d)',lambda m:yr(m.group(1)),t)
TAG={'남':'[Male Vocal]','여':'[Female Vocal]','함께':'[Male & Female Vocals]'}
res=[]
for blk in open(sys.argv[1]).read().split('## ')[1:]:
    head,body=blk.split('\n',1)
    k,title,unit=[x.strip() for x in head.split('|')]
    L=body.strip().split('\n');style=L[0].replace('STYLE:','').strip();L=L[1:]
    sg=[];disp=[]
    for l in L:
        m=re.match(r'^\((남|여|함께)\)\s*(.*)$',l)
        if m: sg.append(TAG[m.group(1)]); sg.append(sung(m.group(2))); disp.append(m.group(2)); continue
        if l.startswith('(아재개그 타임!)'): sg.append('아재개그 타임! '+sung(l[len('(아재개그 타임!)'):].strip())); disp.append(l); continue
        sg.append(sung(l)); disp.append(l)
    res.append({'k':k,'title':title,'unit':unit,'style':style,'disp':[x for x in disp if x and not x.startswith('[')],'sung':'\n'.join(sg).strip()})
json.dump(res,open(sys.argv[2],'w'),ensure_ascii=False,indent=1)
for r in res: print(r['k'],len(r['sung']),len(r['disp']),re.findall(r'\d+',re.sub(r'\[[^\]]*\]','',r['sung'])))

import json,sys,re,importlib.util,copy
sys.path.insert(0,'/home/claude/w1')
from shuf import shuffle
SRC=open('/home/claude/w1/ts2/mkhard.py').read()
TPL=SRC[SRC.index("html=r'''")+9:SRC.index("'''",SRC.index("html=r'''")+9)]

def load(path):
    spec=importlib.util.spec_from_file_location('m'+str(abs(hash(path))),path);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return copy.deepcopy(m.H)

def restyle(t):
    t=t.replace('family=Gowun+Batang:wght@400;700&family=Noto+Sans+KR:wght@400;500;700','family=Nanum+Myeongjo:wght@400;700;800&family=Noto+Sans+KR:wght@400;500;700')
    t=re.sub(r':root\{color-scheme:light dark;[^}]*\}',':root{color-scheme:light;--bg:#ffffff;--paper:#ffffff;--ink:#111111;--sub:#444444;--navy:#2d4a78;--gold:#3f5f95;--line:#bbbbbb;--ok:#1b7a3a;--no:#c0392b}',t)
    t=t.replace(':root[data-theme=dark]{color-scheme:dark}','')
    t=re.sub(r'light-dark\(([^,()]+),[^()]+\)',r'\1',t)
    t=t.replace('font:16px/1.65 "Noto Sans KR",system-ui,sans-serif','font:16px/1.75 "Nanum Myeongjo","HY신명조","바탕",Batang,serif')
    t=re.sub(r'header\{background:#[0-9a-f]+;color:#fff;','header{background:#fff;color:#111;border-bottom:3px double #111;',t)
    t=t.replace('Gowun Batang','Nanum Myeongjo')
    t=t.replace('</style>','*{font-family:"Nanum Myeongjo","HY신명조","바탕",Batang,serif!important}header *{color:#111!important}.opts button,.opts button *{font-weight:700!important;color:#000}</style>',1)
    return t

EXIT='<style>#exitBtn{position:fixed;top:12px;right:12px;z-index:50;background:#fff;color:#3a2f10;border:1px solid #c9a227;border-radius:999px;padding:7px 14px;font:800 14px "Nanum Myeongjo",serif;box-shadow:0 2px 6px rgba(120,90,10,.25);cursor:pointer}#exitBtn:hover{background:#fffaf0}@media print{#exitBtn{display:none}}header h1{padding-right:96px}</style><button id="exitBtn" type="button" onclick="try{window.close()}catch(e){};setTimeout(function(){location.href=\'https://www.amgissam.com/\'},300)">✕ 나가기</button>'
def add_exit(t):
    return t if 'id="exitBtn"' in t else t.replace('</body>',EXIT+'</body>',1)

def build(out,title,lead,footer,units,parts,seed=7):
    H=[]
    for p in parts: H+=load(p)
    order=[u[0] for u in units];H.sort(key=lambda q:order.index(q['u']))
    H=shuffle(H,seed)
    data=json.dumps(H,ensure_ascii=False).replace('</','<\\/')
    t=TPL
    t=re.sub(r'<title>.*?</title>',f'<title>{title}</title>',t,count=1)
    t=re.sub(r'<header><h1>.*?</h1>',f'<header><h1>{title} · 심화문제 {len(H)}</h1>',t,count=1,flags=re.S)
    t=re.sub(r'(<header><h1>.*?</h1>\n)<p>.*?</p>',lambda m:m.group(1)+f'<p>{lead}</p>',t,count=1,flags=re.S)
    t=t.replace('0 / 15 풀었어요',f'0 / {len(H)} 풀었어요')
    t=re.sub(r'<footer>.*?</footer>',f'<footer>{footer}</footer>',t,count=1)
    t=re.sub(r"const units=\[.*?\];",'const units='+json.dumps([['all','전체']]+units,ensure_ascii=False)+';',t,count=1)
    t=t.replace('__DATA__',data)
    t=add_exit(restyle(t))
    open(out,'w').write(t)
    from collections import Counter
    print(out,len(H),'answers',dict(sorted(Counter(q['a'] for q in H).items())),'units',dict(Counter(q['u'] for q in H)))

if __name__=='__main__':
    W='/home/claude/w1/'
    build('hard_o2.html','통합사회2 2학기 2회고사','소단원마다 자료 해석·입장 비교·사례 적용·보기 고르기·통합형 5문제. 보기를 누르면 정답과 자세한 해설이 나와요.',
          '암기쌤 · amgissam.com · 2022 개정 통합사회2 Ⅲ-3~Ⅴ(2학기 2회고사) 기준',
          [['Ⅲ-3','Ⅲ-3 금융'],['Ⅲ-4','Ⅲ-4 무역'],['Ⅳ-1','Ⅳ-1 세계화'],['Ⅳ-2','Ⅳ-2 평화'],['Ⅳ-3','Ⅳ-3 분단·동아시아'],['Ⅴ-1','Ⅴ-1 인구'],['Ⅴ-2','Ⅴ-2 에너지·기후'],['Ⅴ-3','Ⅴ-3 미래·세계시민']],
          [W+'ts2/t2_hard_2b.py',W+'ts2/t2_hard_iv.py'])
    build('hard_c2.html','통합과학2 2학기 2회고사','단원마다 자료 해석·실험 탐구·계산 그래프·보기 고르기·통합형. 보기를 누르면 정답과 자세한 해설이 나와요.',
          '암기쌤 · amgissam.com · 2022 개정 통합과학2 Ⅱ 환경과 에너지·Ⅲ 과학과 미래 사회(2학기 2회고사) 기준',
          [['06','06 생태계 구성'],['07','07 생태계평형'],['08','08 지구 환경 변화'],['09','09 태양 에너지'],['10','10 발전·송전'],['11','11 에너지 효율'],['12','12 과학 기술 활용'],['13','13 쟁점·과학 윤리']],
          [W+'tg2/tg2_hard_ii1.py',W+'tg2/tg2_hard_ii2.py'])

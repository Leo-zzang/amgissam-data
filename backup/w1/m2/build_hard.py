import sys,json,re
sys.path.insert(0,'/home/claude/w1/hardweb');sys.path.insert(0,'/home/claude/w1/m2')
import mkgen
d=json.load(open('/home/claude/w1/m2/figs.json'))
orig_load=mkgen.load
def load(p):
    H=orig_load(p)
    for h in H:
        if h['q'] in d['H']: h['fig'],h['sfig']=d['H'][h['q']]
    return H
mkgen.load=load
T0=mkgen.TPL
t=T0.replace("<h3>${i+1}. ${esc(q.q)}</h3>${q.box?","<h3>${i+1}. ${esc(q.q)}</h3>${q.fig?`<div class=\"fig\">${q.fig}</div>`:''}${q.box?").replace(
 "<h4>정답 ${N[q.a-1]} — 근거</h4><p>${esc(q.why)}</p>",
 "<h4>정답 ${N[q.a-1]} — 풀이</h4>${q.sfig?`<div class=\"fig sfig\">${q.sfig}</div>`:''}<p>${esc(q.why).replace(/ → /g,'<br>→ ')}</p>").replace(
 "</style>",".fig{margin:6px 0 14px;text-align:center}.fig svg{max-width:360px!important}.sfig{border:1px dashed #d0302f;border-radius:8px;padding:6px;background:#fffafa}</style>",1)
assert t.count('<div class="fig">')==1 and t.count('fig sfig')==1
mkgen.TPL=t
mkgen.build('/home/claude/w1/m2/hard_m2.html','중2 수학 2학기 2회고사','학교 시험 마지막 고난도 문항 수준, 단원마다 10문제. 보기를 누르면 그림 풀이와 자세한 해설이 나와요.','암기쌤 · amgissam.com · 중2 수학 닮음의 활용 ~ 확률(2학기 2회고사) 기준',[['01','01 평행선과 비'],['02','02 중점·무게중심'],['03','03 넓이·부피비·활용'],['04','04 피타고라스'],['05','05 경우의 수'],['06','06 확률']],['/home/claude/w1/m2/m2_hard.py'])
s=open('/home/claude/w1/m2/hard_m2.html').read();print(s.count('<svg'),len(s))

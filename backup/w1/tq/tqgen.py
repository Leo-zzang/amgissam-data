"""단계별 문제 페이지 생성기: 기초 / 예상기출 / 심화 탭
사용: python3 tqgen.py out.html "제목" key1 key2 ...  (tq/{key}.py 의 Q, UNIT 사용)"""
import sys, json, importlib.util, re
CIR = '①②③④⑤'

def load(key):
    spec = importlib.util.spec_from_file_location(key, f'/home/claude/w1/tq/{key}.py')
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m

def remap_ex(ex, mp):
    ex = ''.join(CIR[mp[CIR.index(c)]] if c in CIR else c for c in ex)
    # 바로잡기 줄 순서 정렬
    L = ex.split('\n'); out = []; buf = []
    def flush():
        buf.sort(key=lambda s: CIR.index(s[0])); out.extend(buf); buf.clear()
    for l in L:
        if l[:1] in CIR: buf.append(l)
        else: flush(); out.append(l)
    flush()
    return '\n'.join(out)

def balance(Q):
    """옵션 순서를 회전하여 단계별 정답 번호가 고르게 분포하도록 함 (ㄱㄴㄷ 조합형은 그대로)"""
    for tier in 'beh':
        qs = [q for q in Q if q['t'] == tier and q.get('o')]
        fixed = [q for q in qs if (q.get('fix') and '→' not in q['o'][0]) or ((q['o'][0][:1] in 'ㄱ㉠갑을(' or re.match(r'^[\d.,/²⁰¹²³⁴⁵⁶⁷⁸⁹⁻ ]+[^\s]{0,4}$', q['o'][0]) or q['o'][0][:2] in ('X재','a ')) and ' – ' not in q['o'][0])]
        cnt = {i: 0 for i in range(1, 6)}
        for q in fixed: cnt[q['a']] += 1
        for q in qs:
            if q in fixed: continue
            tgt = min(cnt, key=lambda k: (cnt[k], k))
            sh = tgt - q['a']  # 회전량
            mp = {i: (i + sh) % 5 for i in range(5)}  # old idx -> new idx
            no = [None] * 5
            for i, o in enumerate(q['o']): no[mp[i]] = o
            q['o'] = no; q['ex'] = remap_ex(q['ex'], mp); q['a'] = tgt; cnt[tgt] += 1
    return Q

CSS = r'''
:root{--ink:#111;--sub:#444;--navy:#2d4a78;--gold:#c9a227;--line:#bbb;--ok:#1b7a3a;--no:#c0392b}
*{box-sizing:border-box;font-family:"Nanum Myeongjo","HY신명조","바탕",Batang,serif}
body{margin:0;background:#fff;color:var(--ink);font-size:16px;line-height:1.75}
header{border-bottom:3px double #111;padding:16px 18px 10px;text-align:center}
header h1{margin:0;font-size:20px;padding:0 84px 0 0;text-align:left}header p{text-align:left}header p{margin:6px 0 0;color:var(--sub);font-size:14px}
.wrap{max-width:880px;margin:0 auto;padding:12px 14px 60px}
.row{display:flex;flex-wrap:wrap;gap:6px;margin:10px 0}
.row button{border:1px solid var(--gold);background:#fff;border-radius:999px;padding:6px 12px;font-weight:700;cursor:pointer;font-size:14px}
.row button.on{background:#2d4a78;color:#fff;border-color:#2d4a78}
.tiers button{font-size:15px;padding:8px 16px}.tiers small{font-weight:400;opacity:.8}
.stat{font-size:14px;color:var(--sub);margin:6px 0}
.qcard{border-top:1px solid var(--line);padding:16px 2px}
.qn{font-weight:800;margin-right:6px}.qt{font-weight:700}
.bx{border:1px solid #333;padding:10px 12px;margin:10px 0;font-size:15px}
.bogi{border:1px solid #333;padding:8px 12px;margin:10px 0;font-size:15px}
table.tb{border-collapse:collapse;margin:10px 0;font-size:14px;width:100%}
table.tb th,table.tb td{border:1px solid #444;padding:5px 7px;text-align:center}table.tb th{background:#f3f3f3}
svg.fg{width:100%;max-width:420px;display:block;margin:8px auto}
.opts{display:grid;gap:6px;margin-top:8px}
.opts button{text-align:left;background:#fff;border:1px solid var(--line);border-radius:8px;padding:8px 10px;font-size:15px;font-weight:700;color:#000;cursor:pointer}
.opts button.ok{border-color:var(--ok);background:#eef8f0}.opts button.no{border-color:var(--no);background:#fdeeee}
.ex{display:none;margin-top:10px;border-left:4px solid var(--gold);background:#fffbf0;padding:10px 12px;font-size:15px;white-space:pre-wrap}
.ex.show{display:block}.ex b.r{color:var(--ok)}.ex b.w{color:var(--no)}
.showbtn{margin-top:8px;border:1px solid var(--gold);background:#fff;border-radius:999px;padding:6px 14px;font-weight:700;cursor:pointer}
.tag{display:inline-block;font-size:12px;border:1px solid #999;border-radius:4px;padding:0 5px;margin-right:6px;color:#555}
#exitBtn{position:absolute;top:12px;right:12px;z-index:50;background:#fff;border:1px solid var(--gold);border-radius:999px;padding:7px 14px;font-weight:800;cursor:pointer}
#prt{border:1px solid #999;background:#fff;border-radius:6px;padding:3px 10px;font-size:12px;cursor:pointer;float:right}
@media print{#exitBtn,#prt,.row,.showbtn{display:none}.ex{display:block!important}.qcard{break-inside:avoid}}
'''

JS = r'''
const D=__DATA__, UNITS=__UNITS__;
const TN={b:'기초문제',e:'예상기출문제',h:'심화문제'};
const LS={get(k,d){try{return JSON.parse(localStorage.getItem(k))??d}catch(e){return d}},set(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}};
let cur=LS.get('tq-u-'+PAGE,UNITS[0][0]), tier=LS.get('tq-t-'+PAGE,'b'), done=LS.get('tq-d-'+PAGE,{});
const $=id=>document.getElementById(id);
function esc(s){return s}
function fmtEx(s){return s.replace(/\[([^\]]+)\]/g,'<b>[$1]</b>').replace(/ ○/g,' <b class="r">○</b>').replace(/([^\d²]) ×(?! ?[\d(])/g,'$1 <b class="w">×</b>')}
function render(){
  $('units').innerHTML=UNITS.map(u=>`<button data-u="${u[0]}" class="${u[0]==cur?'on':''}">${u[1]}</button>`).join('');
  const qs=D.filter(q=>q.u==cur);
  $('tiers').innerHTML=['b','e','h'].map(t=>`<button data-t="${t}" class="${t==tier?'on':''}">${TN[t]} <small>${qs.filter(q=>q.t==t).length}</small></button>`).join('');
  document.querySelectorAll('#units button').forEach(b=>b.onclick=()=>{cur=b.dataset.u;LS.set('tq-u-'+PAGE,cur);render();scrollTo(0,0)});
  document.querySelectorAll('#tiers button').forEach(b=>b.onclick=()=>{tier=b.dataset.t;LS.set('tq-t-'+PAGE,tier);render()});
  const L=qs.filter(q=>q.t==tier);
  if(!qs.length){$('stat').innerHTML='';$('list').innerHTML='<div class="bx" style="text-align:center">이 단원의 새 문제를 만들고 있어요. 곧 올라와요!<br><a href="hard_o2.html?v=3" target="_blank">기존 심화문제 보기 →</a></div>';return}
  const solved=L.filter(q=>done[q.id]!==undefined).length, right=L.filter(q=>done[q.id]===true).length;
  $('stat').innerHTML=`${solved} / ${L.length} 풀었어요 · 맞힌 문제 ${right} <button id="reset" class="showbtn" style="margin:0 0 0 8px;padding:2px 10px;font-size:12px">다시 풀기</button>`;
  $('reset').onclick=()=>{L.forEach(q=>delete done[q.id]);LS.set('tq-d-'+PAGE,done);render()};
  $('list').innerHTML=L.map((q,i)=>{
    let h=`<div class="qcard" id="${q.id}"><div><span class="qn">${i+1}.</span><span class="tag">${TN[q.t]}</span><span class="qt">${q.q}</span></div>`;
    if(q.box)h+=q.box; if(q.extra)h+=q.extra;
    if(q.o){h+='<div class="opts">'+q.o.map((o,k)=>`<button data-k="${k+1}">${'①②③④⑤'[k]} ${o}</button>`).join('')+'</div>';}
    else h+=`<button class="showbtn" data-show="1">예시 답안과 채점 기준 보기</button>`;
    h+=`<div class="ex">${fmtEx(q.ex)}</div></div>`;return h}).join('');
  L.forEach(q=>{const c=$(q.id);
    const show=(k)=>{c.querySelector('.ex').classList.add('show');
      if(q.o){c.querySelectorAll('.opts button').forEach(b=>{const n=+b.dataset.k;if(n==q.a)b.classList.add('ok');else if(n==k)b.classList.add('no')})}};
    if(done[q.id]!==undefined&&done[q.id]!==null&&q.o){show(LS.get('tq-k-'+q.id,q.a))}
    c.querySelectorAll('.opts button').forEach(b=>b.onclick=()=>{if(done[q.id]!==undefined)return;const k=+b.dataset.k;done[q.id]=(k==q.a);LS.set('tq-d-'+PAGE,done);LS.set('tq-k-'+q.id,k);show(k);
      const L2=D.filter(x=>x.u==cur&&x.t==tier);$('stat').firstChild.nodeValue=`${L2.filter(x=>done[x.id]!==undefined).length} / ${L2.length} 풀었어요 · 맞힌 문제 ${L2.filter(x=>done[x.id]===true).length} `});
    const sb=c.querySelector('[data-show]');if(sb)sb.onclick=()=>{c.querySelector('.ex').classList.toggle('show')};
  });
}
render();
'''

def build(out, title, keys, page):
    D = []; units = []
    import os
    ALL = dict(o09='09 금융·자산 관리', o10='10 국제 분업·무역', o11='11 세계화', o12='12 평화·행위 주체', o13='13 남북 분단·동아시아', o14='14 인구', o15='15 자원·에너지', o16='16 지속가능·미래')
    C2 = dict(c07='07 생물과 환경', c08='08 생태계평형', c09='09 지구 환경 변화', c10='10 태양 에너지', c11='11 발전·전기 에너지', c12='12 에너지 효율·신재생', c13='13 과학의 유용성', c14='14 빅데이터', c15='15 미래 사회', c16='16 과학 윤리')
    if keys == ['o2']: keys = list(ALL)
    C1 = dict(c01='01 지질시대의 환경과 생물', c02='02 자연선택과 생물의 진화', c03='03 생물다양성과 보전', c04='04 산화와 환원', c05='05 산·염기와 중화 반응', c06='06 물질 변화에서 에너지의 출입')
    if keys == ['c2']: keys = list(C2)
    if keys == ['c1']: keys = list(C1)
    K2 = dict(K06='06 냉전·통일 정부 수립 운동', K07='07 정부 수립·6·25 전쟁', K08='08 민주화를 위한 노력', K09='09 산업화·사회 변화', K10='10 6월 항쟁 이후·외환 위기', K11='11 분단 극복·동아시아 평화')
    if keys == ['K2']: keys = list(K2)
    S2 = dict(S06='06 전기의 발생', S07='07 전류, 전압, 저항', S08='08 전기 에너지', S09='09 전류의 자기 작용', S10='10 별까지의 거리', S11='11 별의 성질', S12='12 은하와 우주')
    if keys == ['S2']: keys = list(S2)
    ALL.update(S2)
    ALL.update(K2)
    ALL.update(C1)
    ALL.update(C2)
    for key in keys:
        if not os.path.exists(f'/home/claude/w1/tq/{key}.py'):
            units.append([key, ALL.get(key, key) + ' (준비 중)']); continue
        m = load(key)
        Q = balance(m.Q)
        units.append([key, m.UNIT])
        for i, q in enumerate(Q):
            d = dict(id=f'{key}_{q["t"]}{i}', u=key, t=q['t'], q=q['q'], o=q.get('o'), a=q.get('a'), ex=q['ex'])
            if q.get('box'): d['box'] = q['box']
            if q.get('extra'): d['extra'] = q['extra']
            D.append(d)
    data = json.dumps(D, ensure_ascii=False).replace('</', '<\\/')
    js = JS.replace('__DATA__', data).replace('__UNITS__', json.dumps(units, ensure_ascii=False))
    html = f'''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · 단계별 문제</title><link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Nanum+Myeongjo:wght@400;700;800&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<button id="exitBtn" type="button" onclick="try{{window.close()}}catch(e){{}};setTimeout(function(){{location.href='https://www.amgissam.com/'}},300)">✕ 나가기</button>
<header><h1>{title}</h1><p>기초 → 예상기출 → 심화 순서로 풀어 보세요. 보기를 누르면 정답과 자세한 해설이 나와요.</p></header>
<div class="wrap"><div class="row" id="units"></div><div class="row tiers" id="tiers"></div>
<div class="stat"><span id="stat"></span><button id="prt" onclick="print()">인쇄</button></div><div id="list"></div>
<p style="text-align:center;color:#666;font-size:13px;margin-top:30px">암기쌤 · amgissam.com · 2022 개정 교육과정 기준 · 문제와 해설은 암기쌤이 새로 만든 것입니다.</p></div>
<script>const PAGE="{page}";{js}</script></body></html>'''
    open(out, 'w').write(html)
    from collections import Counter
    for key in keys:
        if any(d['u']==key for d in D): print(key, {t: dict(sorted(Counter(d['a'] for d in D if d['u'] == key and d['t'] == t).items(), key=lambda x: (x[0] is None, x[0] or 0))) for t in 'beh'})

if __name__ == '__main__':
    build(sys.argv[1], sys.argv[2], sys.argv[4:], sys.argv[3])

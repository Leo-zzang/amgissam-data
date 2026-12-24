"""중등 수학 새 학기(중등수학 유형) → 저장소 루트 데이터(tqd_<KEY>.js, sdx_mx.js) + 스킨 블록(mx_block.js) + 적용 스크립트(apply_mx.js)
사용: python3 mk_skin.py data          (루트 데이터 파일 만들기: 만든 모든 키)
      python3 mk_skin.py skin HASH     (데이터 전용 커밋 해시로 스킨 블록·적용 스크립트 만들기)"""
import json, sys, os, shutil, re
E = os.path.dirname(os.path.abspath(__file__)) + '/'
ROOT = os.path.abspath(E + '../../../') + '/'
TS = ROOT + 'backup/w1/tskin/'
# 키: (학년, 시험, 제목, {uid: 대단원})
CFG = {
 'MF2': ('중3', '2-2', '중3 수학 2학기 2회고사 (원주각 · 통계)',
         {'MF04': 'Ⅱ 원의 성질', 'MF05': 'Ⅲ 통계', 'MF06': 'Ⅲ 통계'}),
 'MF1': ('중3', '2-1', '중3 수학 2학기 1회고사 (삼각비 · 원과 직선)',
         {'MF01': 'Ⅰ 삼각비', 'MF02': 'Ⅰ 삼각비', 'MF03': 'Ⅱ 원의 성질'}),
 'ME2': ('중3', '1-2', '중3 수학 1학기 2회고사 (이차방정식 · 이차함수)',
         {'ME04': 'Ⅲ 이차방정식', 'ME05': 'Ⅳ 이차함수'}),
 'ME1': ('중3', '1-1', '중3 수학 1학기 1회고사 (제곱근과 실수 · 다항식의 곱셈과 인수분해)',
         {'ME01': 'Ⅰ 제곱근과 실수', 'ME02': 'Ⅰ 제곱근과 실수', 'ME03': 'Ⅱ 다항식의 곱셈과 인수분해'}),
 'MC2': ('중2', '1-2', '중2 수학 1학기 2회고사 (연립방정식 · 일차함수)',
         {'MC04': 'Ⅳ 방정식', 'MC05': 'Ⅴ 일차함수와 그래프', 'MC06': 'Ⅴ 일차함수와 그래프'}),
 'MC1': ('중2', '1-1', '중2 수학 1학기 1회고사 (유리수와 순환소수 · 식의 계산 · 부등식)',
         {'MC01': 'Ⅰ 수와 연산', 'MC02': 'Ⅱ 식의 계산', 'MC03': 'Ⅲ 부등식'}),
 'MB2': ('중1', '2-2', '중1 수학 2학기 2회고사 (입체도형 · 통계)',
         {'MB07': 'Ⅲ 입체도형', 'MB08': 'Ⅲ 입체도형', 'MB09': 'Ⅲ 입체도형', 'MB10': 'Ⅳ 통계', 'MB11': 'Ⅳ 통계'}),
 'MB1': ('중1', '2-1', '중1 수학 2학기 1회고사 (기본 도형 · 평면도형)',
         {'MB01': 'Ⅰ 기본 도형', 'MB02': 'Ⅰ 기본 도형', 'MB03': 'Ⅰ 기본 도형', 'MB04': 'Ⅰ 기본 도형', 'MB05': 'Ⅱ 평면도형', 'MB06': 'Ⅱ 평면도형'}),
 'MA2': ('중1', '1-2', '중1 수학 1학기 2회고사 (문자와 식 · 좌표평면과 그래프)',
         {'MA05': 'Ⅲ 문자와 식', 'MA06': 'Ⅲ 문자와 식', 'MA07': 'Ⅲ 문자와 식', 'MA08': 'Ⅳ 좌표평면과 그래프', 'MA09': 'Ⅳ 좌표평면과 그래프'}),
 'MA1': ('중1', '1-1', '중1 수학 1학기 1회고사 (소인수분해 · 정수와 유리수)',
         {'MA01': 'Ⅰ 소인수분해', 'MA02': 'Ⅰ 소인수분해', 'MA03': 'Ⅱ 정수와 유리수', 'MA04': 'Ⅱ 정수와 유리수'}),
 'MD1': ('중2', '2-1', '중2 수학 2학기 1회고사 (삼각형의 성질 · 사각형의 성질)',
         {'MD01': 'Ⅰ 삼각형의 성질', 'MD02': 'Ⅰ 삼각형의 성질', 'MD03': 'Ⅱ 사각형의 성질', 'MD04': 'Ⅱ 사각형의 성질'}),
}
BOOK = {'MA1': '1-1', 'MA2': '1-1', 'MB1': '1-2', 'MB2': '1-2', 'MC1': '2-1', 'MC2': '2-1', 'MD1': '2-2', 'ME1': '3-1', 'ME2': '3-1', 'MF1': '3-2', 'MF2': '3-2'}
KEYS = [k for k in CFG if os.path.exists(E + f'tqd_{k}.js')]
RX = '^M[A-F][12]$'

if sys.argv[1] == 'data':
    SDX = {}; LYX = {}; FIG = {}
    for k in KEYS:
        shutil.copy(E + f'tqd_{k}.js', ROOT + f'tqd_{k}.js')
        d = json.load(open(E + f'sdx_{k}.json'))
        SDX[k] = {'notes': d['notes'], 'qs': d['qs']}; LYX.update(d['lyx'])
        s = open(E + f'efig_{k}.js').read()
        FIG.update(json.loads(s[s.index('Object.assign(EFIG,') + 19:s.rindex(');')].replace('<\\/', '</')))
    out = 'window.SDX=window.SDX||{};window.LYX=window.LYX||{};window.EFIG=window.EFIG||{};Object.assign(SDX,%s);Object.assign(LYX,%s);Object.assign(EFIG,%s);' % tuple(json.dumps(x, ensure_ascii=False) for x in (SDX, LYX, FIG))
    open(ROOT + 'sdx_mx.js', 'w').write(out.replace('</', '<\\/'))
    print(KEYS, {k: len(v['notes']) for k, v in SDX.items()}, len(LYX), len(FIG), len(out))
    sys.exit()

H = sys.argv[2]
CDN = 'https://cdn.jsdelivr.net/gh/Leo-zzang/amgissam-data@%s/' % H
C = []; D = []
for k in KEYS:
    g, ex, tt, UG = CFG[k]
    d = json.load(open(E + f'sdx_{k}.json'))
    eps = [{'n': uid, 'lab': uid[2:], 'u': UG.get(uid, ''), 't': lab.split(' ', 1)[1], 'd': '', 'img': None, 'url': None} for uid, lab in d['units']]
    C.append("C.%s={g:%s,name:'수학',short:%s,title:%s,total:%d,nosong:1,eps:%s};" % (k, json.dumps(g, ensure_ascii=False), json.dumps(g + ' · 수학', ensure_ascii=False), json.dumps(tt, ensure_ascii=False), len(eps), json.dumps(eps, ensure_ascii=False)))
    D.append("DATA[%s]=DATA[%s]||{};DATA[%s][%s]=DATA[%s][%s]||{};DATA[%s][%s]['수학']=[%s];" % ((json.dumps(g, ensure_ascii=False),) * 3 + (json.dumps(ex),) + (json.dumps(g, ensure_ascii=False), json.dumps(ex)) + (json.dumps(g, ensure_ascii=False), json.dumps(ex)) + (json.dumps(k),)))
LEGS = {k: '<div class="amstarMX" style="margin:6px 0 10px;padding:7px 10px;border:1px dashed #c9a227;border-radius:8px;background:#fffbea;font-size:13px;line-height:1.6;color:#5a4a10"><b>★ 빈출 표시</b> (단원별 유형의 중요도·출제 빈도를 기준으로 정리) &nbsp; ★ 가끔 · ★★★ 자주 · ★★★★★ 매우 자주 · 그림 문제는 새로 그린 것</div>' for k in KEYS}
LEGJS = "var LEGS=%s;setInterval(function(){try{var c=window.__amgi&&window.__amgi.cur?window.__amgi.cur():(typeof cur!=='undefined'?cur:null);var L=LEGS[c];['ptq','pnote'].forEach(function(id){var r=document.getElementById(id);if(!r)return;var l=r.querySelector('.amstarMX');if(L&&!l&&r.firstElementChild){var d=document.createElement('div');d.innerHTML=L;r.insertBefore(d.firstChild,r.children[1]||null)}else if(!L&&l){l.remove()}})}catch(e){}},900);" % json.dumps(LEGS, ensure_ascii=True).replace('</', '<\\/')
hs2 = open(E + '../hs2/mk_skin.py').read()
FIGJS = re.search(r'FIGJS = r"""(.*?)"""', hs2, re.S).group(1).replace('RX', RX).replace('amgi hs2 fig', 'amgi mx fig')
CSS2 = "var st2=document.createElement('style');st2.textContent='#amgi-home details.nt .nb li.efig .cap{position:static!important;text-align:center!important;font-size:13px!important;color:#555!important;display:block!important;width:auto!important;transform:none!important}#amgi-home details.nt .nb li.efig::before{content:none!important;display:none!important}#amgi-home details.nt .nb li.efig svg{min-width:min(100%,360px)}';document.head.appendChild(st2);"
NOBLANK = "setInterval(function(){try{var c0=(typeof cur!=='undefined'&&typeof C!=='undefined')?C[cur]:null;var m=!!(c0&&c0.name==='수학');var b=document.querySelector('#modes [data-m=lyric]');if(!b)return;if(b.hidden!==m)b.hidden=m;if(m&&b.classList.contains('on')){var n=document.querySelector('#modes [data-m=note]');if(n)n.click()}}catch(e){}},400);"
# 교과서풍 그림 정리(전 과목 글자 그림 hfig·윤리/사회 도식 svg): tbstyle.css
CSS3 = "var st3=document.createElement('style');st3.id='amtb';st3.textContent=" + json.dumps(open(E + 'tbstyle.css').read().replace('\n', '')).replace('</', '<\\/') + ";document.head.appendChild(st3);"
block = "/*AMGI-MX*/(function(){try{" + ''.join(C) + ''.join(D) + LEGJS + CSS2 + CSS3 + FIGJS + NOBLANK + open(E + 'mxfmt.js').read().replace('\n', ' ').replace('</', '<\\/') + "}catch(e){console.log('amgi MX',e)}})();\n"
open(TS + 'mx_block.js', 'w').write(block)
TQ = ",".join("%s:'%stqd_%s.js'" % (k, CDN, k) for k in KEYS)
apply = """(()=>{const EB=%s;const TQS=%s;const H=%s;const KEYS=%s;
const m=monaco.editor.getModels()[0];let v=m.getValue();window.__bakMX=v;const c={};
const has=s=>v.indexOf(s)>=0;
c.sdx=0;if(!has('/sdx_mx.js')){v=v.replace(/<script[^>]*amgissam-data@[0-9a-f]{40}\\/sdx_hs2\\.js[^>]*><\\/script>/,t=>{c.sdx=1;return t+'\\n'+t.replace(/@[0-9a-f]{40}\\/sdx_hs2\\.js/,'@'+H+'/sdx_mx.js')})}else{v=v.replace(/amgissam-data@[0-9a-f]{40}\\/sdx_mx\\.js/,'amgissam-data@'+H+'/sdx_mx.js');c.sdx=2}
KEYS.forEach(k=>{v=v.replace(new RegExp(k+":'[^']*tqd_"+k+"\\\\.js',",'g'),'')});
c.tq=0;v=v.replace('const TQ={',()=>{c.tq=1;return 'const TQ={'+TQS+','});
c.blk=0;if(has('/*AMGI-MX*/')){const i0=v.indexOf('/*AMGI-MX*/');const T="console.log('amgi MX',e)}})();";const i1=v.lastIndexOf(T);if(i1>i0){let e1=i1+T.length;if(v[e1]==='\\n')e1++;v=v.slice(0,i0)+EB+v.slice(e1);c.blk=2}}else if(has('/*AMGI-HOOK*/')){v=v.replace('/*AMGI-HOOK*/',()=>{c.blk=1;return EB+'/*AMGI-HOOK*/'})}
c.g3=0;v=v.replace(/<button type="button" class="soon" disabled(="")?>\s*<i>Middle 3<\/i>\s*<b>중3<\/b>\s*<\/button>/,()=>{c.g3++;return '<button type="button" data-hg="중3"><i>Middle 3</i><b>중3</b></button>'});
v=v.replace(/<div class="gr off">\s*<div class="en">Middle 3<\/div>\s*<h4>중3<\/h4>\s*<p>준비 중이에요<\/p>\s*<\/div>/,()=>{c.g3++;return '<a class="gr" href="#now" data-g="중3"><div class="en">Middle 3</div><h4>중3</h4><p>수학 · 1학기 · 2학기</p></a>'});
v=v.replace(/<button type="button" data-g="중3" class="soon">\s*<i>Middle 3<\/i>\s*<b>중3<\/b>\s*<span class="msg">준비 중<\/span>\s*<\/button>/,()=>{c.g3++;return '<button type="button" data-g="중3"><i>Middle 3</i><b>중3</b><span>수학</span></button>'});
c.xi=0;v=v.replace(' / 자이스토리 그림 문제는 자이스토리 중등수학 2-2의 유형 빈출도',()=>{c.xi++;return ' / 그림 문제는 유형별 출제 빈도'});c.xileft=(v.match(/자이스토리|\\\\uc790\\\\uc774\\\\uc2a4\\\\ud1a0\\\\ub9ac/g)||[]).length;
c.lab=0;if(!has('M[A-F][12]$/.test(cur)?n[0].slice(2)')){v=v.replace('?n[0].slice(1):n[0];',()=>{c.lab=1;return '?(/^M[A-F][12]$/.test(cur)?n[0].slice(2):n[0].slice(1)):n[0];'})}
return JSON.stringify({c,len:v.length,apply:(window.__ok=v,1)});})()
""" % (json.dumps(block, ensure_ascii=True), json.dumps(TQ), json.dumps(H), json.dumps(KEYS))
open(TS + 'apply_mx.js', 'w').write(apply)
print(KEYS, len(block), len(apply))

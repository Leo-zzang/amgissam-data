"""고2 미적분Ⅰ(CA1·CA2) · 고3 확률과 통계(PS1·PS2) → 저장소 루트 데이터(tqd_CA?.js, tqd_PS?.js, sdx_hx.js) + 스킨 블록(hx_block.js) + 적용 스크립트(apply_hx.js)
사용: python3 mk_skin_hx.py data        (루트 데이터 파일)
      python3 mk_skin_hx.py skin HASH   (데이터 전용 커밋 해시로 스킨 블록·적용 스크립트)
스킨 변경: /*AMGI-HX*/ 블록(AMGI-HOOK 앞), sdx_hx.js 스크립트 태그(sdx_mx.js 다음), TQ 맵, 단원 번호 라벨 정규식 앞에 CA·PS 추가,
AMGI-VID의 채널 목록 CH에 수악중독(sak)이 없으면 한 줄 추가. 영상은 실행 중 window.__amgiVID에 CA1·CA2·PS1·PS2를 더한다(대수 AL과 같은 방식)."""
import json, sys, os, shutil
E = os.path.dirname(os.path.abspath(__file__)) + '/'
ROOT = os.path.abspath(E + '../../../') + '/'
TS = ROOT + 'backup/w1/tskin/'
sys.path.insert(0, E)
from vid_hx import VID
I, II, III = 'Ⅰ', 'Ⅱ', 'Ⅲ'
CFG = {
 'CA1': ('고2', '2-1', '고2 미적분Ⅰ 2학기 1회고사 (함수의 극한과 연속 · 미분계수와 도함수 · 접선과 평균값 정리)',
         {'CA01': I + ' 함수의 극한과 연속', 'CA02': I + ' 함수의 극한과 연속', 'CA03': II + ' 미분', 'CA04': II + ' 미분'}),
 'CA2': ('고2', '2-2', '고2 미적분Ⅰ 2학기 2회고사 (도함수의 활용 · 부정적분 · 정적분과 활용)',
         {'CA05': II + ' 미분', 'CA06': II + ' 미분', 'CA07': III + ' 적분', 'CA08': III + ' 적분', 'CA09': III + ' 적분'}),
 'PS1': ('고2', '2-1', '확률과 통계 1회고사 (여러 가지 순열 · 중복조합 · 이항정리 · 확률) · 고2 2학기 / 고3 1학기',
         {'PS01': I + ' 경우의 수', 'PS02': I + ' 경우의 수', 'PS03': I + ' 경우의 수', 'PS04': II + ' 확률'}),
 'PS2': ('고2', '2-2', '확률과 통계 2회고사 (조건부확률 · 독립시행 · 확률분포 · 통계적 추정) · 고2 2학기 / 고3 1학기',
         {'PS05': II + ' 확률', 'PS06': II + ' 확률', 'PS07': III + ' 통계', 'PS08': III + ' 통계', 'PS09': III + ' 통계'}),
 'CM1': ('고1', '1-1', '고1 공통수학1 1학기 1회고사 (다항식의 연산 · 나머지정리 · 인수분해 · 복소수 · 이차방정식)',
         {'CM01': I + ' 다항식', 'CM02': I + ' 다항식', 'CM03': I + ' 다항식', 'CM04': II + ' 방정식과 부등식', 'CM05': II + ' 방정식과 부등식'}),
 'CM2': ('고1', '1-2', '고1 공통수학1 1학기 2회고사 (이차함수 · 여러 가지 방정식·부등식 · 경우의 수 · 순열과 조합 · 행렬)',
         {'CM06': II + ' 방정식과 부등식', 'CM07': II + ' 방정식과 부등식', 'CM08': II + ' 방정식과 부등식', 'CM09': III + ' 경우의 수', 'CM10': III + ' 경우의 수', 'CM11': 'Ⅳ 행렬'}),
 'CN1': ('고1', '2-1', '고1 공통수학2 2학기 1회고사 (평면좌표 · 직선의 방정식 · 원의 방정식 · 도형의 이동)',
         {'CN01': I + ' 도형의 방정식', 'CN02': I + ' 도형의 방정식', 'CN03': I + ' 도형의 방정식', 'CN04': I + ' 도형의 방정식'}),
 'CN2': ('고1', '2-2', '고1 공통수학2 2학기 2회고사 (집합 · 명제 · 함수 · 유리함수 · 무리함수)',
         {'CN05': II + ' 집합과 명제', 'CN06': II + ' 집합과 명제', 'CN07': II + ' 집합과 명제', 'CN08': III + ' 함수와 그래프', 'CN09': III + ' 함수와 그래프', 'CN10': III + ' 함수와 그래프'}),
}
# 과목 버튼 이름과 놓을 자리(학년, 시험). 확통은 학교마다 고2 2학기 또는 고3 1학기에 배워 두 곳에 모두 둔다(형님 질문 2026-12-20)
PLACE = {'CA1': ('미적분Ⅰ', [('고2', '2-1')]), 'CA2': ('미적분Ⅰ', [('고2', '2-2')]),
         'PS1': ('확률과 통계', [('고2', '2-1'), ('고3', '1-1')]), 'PS2': ('확률과 통계', [('고2', '2-2'), ('고3', '1-2')]),
         'CM1': ('공통수학1', [('고1', '1-1')]), 'CM2': ('공통수학1', [('고1', '1-2')]),
         'CN1': ('공통수학2', [('고1', '2-1')]), 'CN2': ('공통수학2', [('고1', '2-2')])}
KEYS = [k for k in CFG if os.path.exists(E + f'tqd_{k}.js')]
J = lambda x: json.dumps(x, ensure_ascii=False)
if sys.argv[1] == 'data':
    SDX = {}
    for k in KEYS:
        shutil.copy(E + f'tqd_{k}.js', ROOT + f'tqd_{k}.js')
        d = json.load(open(E + f'sdx_{k}.json')); SDX[k] = {'notes': d['notes'], 'qs': d['qs']}
    out = 'window.SDX=window.SDX||{};Object.assign(SDX,%s);' % J(SDX)
    open(ROOT + 'sdx_hx.js', 'w').write(out.replace('</', '<\\/'))
    print(KEYS, {k: len(v['qs']) for k, v in SDX.items()}, len(out)); sys.exit()
H = sys.argv[2]
CDN = 'https://cdn.jsdelivr.net/gh/Leo-zzang/amgissam-data@%s/' % H
parts = []
for k in KEYS:
    g, ex, tt, UG = CFG[k]
    d = json.load(open(E + f'sdx_{k}.json'))
    eps = [{'n': uid, 'lab': uid[2:], 'u': UG.get(uid, ''), 't': lab.split(' ', 1)[1], 'd': '', 'img': None, 'url': None} for uid, lab in d['units']]
    sub, pl = PLACE[k]
    parts.append("C.%s={g:%s,name:'수학',short:%s,title:%s,total:%d,nosong:1,eps:%s};" % (k, J(g), J('·'.join(x for x, _ in pl) + ' · ' + sub), J(tt), len(eps), J(eps)))
    for g2, ex2 in pl:
        parts.append("DATA[%s]=DATA[%s]||{};DATA[%s][%s]=DATA[%s][%s]||{};DATA[%s][%s][%s]=[%s];" % (J(g2), J(g2), J(g2), J(ex2), J(g2), J(ex2), J(g2), J(ex2), J(sub), J(k)))
V = {}
for k in KEYS:
    V[k] = {}
    for n, v in VID[k].items():
        V[k][n] = [list(x) for x in v]
        for al in ('L' + n, k[1] + n, k[:2] + n): V[k][al] = n  # 단원 라벨이 'A01'·'CA01' 꼴로 보여도 찾게
parts.append("var VHX=%s;for(var k0 in VHX)for(var n0 in VHX[k0])if(typeof VHX[k0][n0]==='string')VHX[k0][n0]=VHX[k0][VHX[k0][n0]];setInterval(function(){var W=window.__amgiVID;if(W)for(var k in VHX)if(W[k]!==VHX[k])W[k]=VHX[k]},700);" % json.dumps(V, ensure_ascii=False, separators=(',', ':')))
LEG = '<div class="amstarMX" style="margin:6px 0 10px;padding:7px 10px;border:1px dashed #c9a227;border-radius:8px;background:#fffbea;font-size:13px;line-height:1.6;color:#5a4a10"><b>★ 빈출 표시</b> (단원별 유형의 중요도·출제 빈도를 기준으로 정리) &nbsp; ★ 가끔 · ★★★ 자주 · ★★★★★ 매우 자주 · 그림 문제는 새로 그린 것</div>'
parts.append("var LEGHX=%s,KHX=%s;setInterval(function(){try{var c=window.__amgi&&window.__amgi.cur?window.__amgi.cur():null;if(KHX.indexOf(c)<0)return;var r=document.getElementById('ptq');if(!r||!r.firstElementChild)return;if(!r.querySelector('.amstarMX')){var d=document.createElement('div');d.innerHTML=LEGHX;r.insertBefore(d.firstChild,r.children[1]||null)}}catch(e){}},900);" % (json.dumps(LEG, ensure_ascii=True).replace('</', '<\\/'), J(KEYS)))
parts.append("if(!document.getElementById('amhxst')){var sth=document.createElement('style');sth.id='amhxst';sth.textContent='#amgi-home .qt sup,#amgi-home .qc sup,#amgi-home .qx sup{font-size:.68em;vertical-align:.55em;line-height:0}#amgi-home .qt sub,#amgi-home .qc sub{font-size:.68em;vertical-align:-.25em;line-height:0}';document.head.appendChild(sth)}")
block = "/*AMGI-HX*/(function(){try{" + ''.join(parts) + "}catch(e){console.log('amgi HX',e)}})();\n"
open(TS + 'hx_block.js', 'w').write(block)
TQ = ",".join("%s:'%stqd_%s.js'" % (k, CDN, k) for k in KEYS)
apply = """(()=>{const EB=%s;const TQS=%s;const H=%s;const KEYS=%s;
const m=monaco.editor.getModels()[0];let v=m.getValue();window.__bakHX=v;const c={};
const has=s=>v.indexOf(s)>=0;
c.sdx=0;if(!has('/sdx_hx.js')){v=v.replace(/<script[^>]*amgissam-data@[0-9a-f]{40}\\/sdx_mx\\.js[^>]*><\\/script>/,t=>{c.sdx=1;return t+'\\n'+t.replace(/@[0-9a-f]{40}\\/sdx_mx\\.js/,'@'+H+'/sdx_hx.js')})}else{v=v.replace(/amgissam-data@[0-9a-f]{40}\\/sdx_hx\\.js/,()=>{c.sdx=2;return 'amgissam-data@'+H+'/sdx_hx.js'})}
KEYS.forEach(k=>{v=v.replace(new RegExp(k+":'[^']*tqd_"+k+"\\\\.js',",'g'),'')});
c.tq=0;v=v.replace('const TQ={',()=>{c.tq=1;return 'const TQ={'+TQS+','});
c.blk=0;if(has('/*AMGI-HX*/')){const i0=v.indexOf('/*AMGI-HX*/');const T="console.log('amgi HX',e)}})();";const i1=v.indexOf(T,i0);if(i1>i0){let e1=i1+T.length;if(v[e1]==='\\n')e1++;v=v.slice(0,i0)+EB+v.slice(e1);c.blk=2}}else if(has('/*AMGI-HOOK*/')){v=v.replace('/*AMGI-HOOK*/',()=>{c.blk=1;return EB+'/*AMGI-HOOK*/'})}
c.lab=0;const LX='/^(CA|PS|CM|CN)[12]$/.test(cur)||';const LX0s=['/^(CA|PS|CM)[12]$/.test(cur)||','/^(CA|PS)[12]$/.test(cur)||'];const LX0=LX0s.find(z=>has(z));if(LX0&&!has(LX)){v=v.split(LX0).join(LX);c.lab=3}else if(!has(LX)){const i=v.indexOf('.test(cur)?n[0].slice(2)');if(i>0){const j=v.lastIndexOf('/^',i);if(j>0&&i-j<60){v=v.slice(0,j)+LX+v.slice(j);c.lab=1}}}else c.lab=-1;
c.ch=0;if(!has("sak:['수악중독'")){v=v.replace("sel:['설레는 수학',",()=>{c.ch++;return "sak:['수악중독','https://www.youtube.com/@SAJD'],sel:['설레는 수학',"})}else c.ch=-1;
c.xi=(v.match(/자이스토리/g)||[]).length;
return JSON.stringify({c,len:v.length,apply:(window.__ok=v,1)});})()
""" % (json.dumps(block, ensure_ascii=True), json.dumps(TQ), json.dumps(H), json.dumps(KEYS))
open(TS + 'apply_hx.js', 'w').write(apply)
print(KEYS, len(block), len(apply))

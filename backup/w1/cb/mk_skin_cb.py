"""고3 미적분Ⅱ(CB1·CB2) → 저장소 루트 데이터(tqd_CB?.js, sdx_cb.js) + 스킨 블록(cb_block.js) + 적용 스크립트(apply_cb.js)
사용: python3 mk_skin_cb.py data        (루트 데이터 파일)
      python3 mk_skin_cb.py skin HASH   (데이터 전용 커밋 해시로 스킨 블록·적용 스크립트)
스킨 변경: /*AMGI-CB*/ 블록(AMGI-HOOK 앞), sdx_cb.js 스크립트 태그(sdx_mx.js 다음), TQ 맵, 단원 번호 라벨 정규식 앞에 CB 추가,
AMGI-VID의 채널 목록 CH에 수학대왕(mkg)·수악중독(sak) 추가. 다른 과목 블록(HX·AL·MX)은 건드리지 않는다."""
import json, sys, os, shutil, re
E = os.path.dirname(os.path.abspath(__file__)) + '/'
ROOT = os.path.abspath(E + '../../../') + '/'
TS = ROOT + 'backup/w1/tskin/'
sys.path.insert(0, E)
from vid_cb import VID
I, II, III = 'Ⅰ', 'Ⅱ', 'Ⅲ'
CFG = {
 'CB1': ('고3', '1-1', '고3 미적분Ⅱ 1학기 1회고사 (수열의 극한 · 급수 · 지수·로그함수의 미분 · 삼각함수의 덧셈정리와 미분)',
         {'CB01': I + ' 수열의 극한', 'CB02': I + ' 수열의 극한', 'CB03': II + ' 미분법', 'CB04': II + ' 미분법', 'CB05': II + ' 미분법'}),
 'CB2': ('고3', '1-2', '고3 미적분Ⅱ 1학기 2회고사 (여러 가지 미분법 · 도함수의 활용 · 여러 가지 적분법 · 정적분의 활용)',
         {'CB06': II + ' 미분법', 'CB07': II + ' 미분법', 'CB08': III + ' 적분법', 'CB09': III + ' 적분법'}),
}
# 과목 버튼 이름과 놓을 자리. C[k].name은 '수학'으로 두어야 분수·근호 서식(mxfmt)과 빈칸 숨김이 그대로 적용됨
PLACE = {'CB1': ('미적분Ⅱ', [('고3', '1-1')]), 'CB2': ('미적분Ⅱ', [('고3', '1-2')])}
KEYS = [k for k in CFG if os.path.exists(E + f'tqd_{k}.js')]
J = lambda x: json.dumps(x, ensure_ascii=False)
if sys.argv[1] == 'data':
    SDX = {}; FIG = {}
    for k in KEYS:
        shutil.copy(E + f'tqd_{k}.js', ROOT + f'tqd_{k}.js')
        d = json.load(open(E + f'sdx_{k}.json')); SDX[k] = {'notes': d['notes'], 'qs': d['qs']}
        f = open(E + f'efig_{k}.js').read(); FIG.update(json.loads(f[f.index('(EFIG,') + 6:f.rindex(');')].replace('<\\/', '</')))
    out = 'window.SDX=window.SDX||{};window.EFIG=window.EFIG||{};Object.assign(SDX,%s);Object.assign(EFIG,%s);' % (J(SDX), J(FIG))
    open(ROOT + 'sdx_cb.js', 'w').write(out.replace('</', '<\\/'))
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
parts.append("var VCB=%s;for(var k0 in VCB)for(var n0 in VCB[k0])if(typeof VCB[k0][n0]==='string')VCB[k0][n0]=VCB[k0][VCB[k0][n0]];setInterval(function(){var W=window.__amgiVID;if(W)for(var k in VCB)if(W[k]!==VCB[k])W[k]=VCB[k]},700);" % json.dumps(V, ensure_ascii=False, separators=(',', ':')))
LEG = '<div class="amstarMX" style="margin:6px 0 10px;padding:7px 10px;border:1px dashed #c9a227;border-radius:8px;background:#fffbea;font-size:13px;line-height:1.6;color:#5a4a10"><b>★ 빈출 표시</b> (단원별 유형의 중요도·출제 빈도를 기준으로 정리) &nbsp; ★ 가끔 · ★★★ 자주 · ★★★★★ 매우 자주 · 그림 문제는 새로 그린 것</div>'
parts.append("var LEGCB=%s,KCB=%s;setInterval(function(){try{var c=window.__amgi&&window.__amgi.cur?window.__amgi.cur():null;if(KCB.indexOf(c)<0)return;var r=document.getElementById('ptq');if(!r||!r.firstElementChild)return;if(!r.querySelector('.amstarMX')){var d=document.createElement('div');d.innerHTML=LEGCB;r.insertBefore(d.firstChild,r.children[1]||null)}}catch(e){}},900);" % (json.dumps(LEG, ensure_ascii=True).replace('</', '<\\/'), J(KEYS)))
CSS = open(E + 'cb.css').read().replace('\n', '')
CSS = CSS[:CSS.index('sup{font-size')] + CSS[CSS.index('.cbnw'):] + '#amgi-home .qc sup,#amgi-home .qt sup,#amgi-home .qx sup,#amgi-home .efig sup{font-size:.68em;vertical-align:.5em;line-height:0}#amgi-home .qc sub,#amgi-home .qt sub,#amgi-home .qx sub,#amgi-home .efig sub{font-size:.68em;vertical-align:-.28em;line-height:0}'
parts.append("if(!document.getElementById('amcbst')){var stc=document.createElement('style');stc.id='amcbst';stc.textContent=%s;document.head.appendChild(stc)}" % J(CSS))
# 핵심요점정리에 이름 적은 그림(EFIG) 넣기: mx 블록과 같은 방식, CB만
FJ = re.search(r'function addFig\(\)\{.*?childList:true\}\);', open(E + '../hs2/mk_skin.py').read(), re.S).group(0)
parts.append(FJ.replace('RX', '^CB[12]$').replace('amgi hs2 fig', 'amgi cb fig'))
block = "/*AMGI-CB*/(function(){try{" + ''.join(parts) + "}catch(e){console.log('amgi CB',e)}})();\n"
open(TS + 'cb_block.js', 'w').write(block)
TQ = ",".join("%s:'%stqd_%s.js'" % (k, CDN, k) for k in KEYS)
apply = """(()=>{const EB=%s;const TQS=%s;const H=%s;const KEYS=%s;
const m=monaco.editor.getModels()[0];let v=m.getValue();window.__bakCB=v;const c={};
const has=s=>v.indexOf(s)>=0;
c.sdx=0;if(!has('/sdx_cb.js')){v=v.replace(/<script[^>]*amgissam-data@[0-9a-f]{40}\\/sdx_mx\\.js[^>]*><\\/script>/,t=>{c.sdx=1;return t+'\\n'+t.replace(/@[0-9a-f]{40}\\/sdx_mx\\.js/,'@'+H+'/sdx_cb.js')})}else{v=v.replace(/amgissam-data@[0-9a-f]{40}\\/sdx_cb\\.js/,()=>{c.sdx=2;return 'amgissam-data@'+H+'/sdx_cb.js'})}
KEYS.forEach(k=>{v=v.replace(new RegExp(k+":'[^']*tqd_"+k+"\\\\.js',",'g'),'')});
c.tq=0;v=v.replace('const TQ={',()=>{c.tq=1;return 'const TQ={'+TQS+','});
c.blk=0;if(has('/*AMGI-CB*/')){const i0=v.indexOf('/*AMGI-CB*/');const T="console.log('amgi CB',e)}})();";const i1=v.indexOf(T,i0);if(i1>i0){let e1=i1+T.length;if(v[e1]==='\\n')e1++;v=v.slice(0,i0)+EB+v.slice(e1);c.blk=2}}else if(has('/*AMGI-HOOK*/')){v=v.replace('/*AMGI-HOOK*/',()=>{c.blk=1;return EB+'/*AMGI-HOOK*/'})}
c.lab=0;const LX='/^(CB)[12]$/.test(cur)||';if(!has(LX)){const i=v.indexOf('.test(cur)?n[0].slice(2)');if(i>0){let j=v.lastIndexOf('/^',i);while(j>4&&v.slice(j-2,j)==='||'){const k=v.lastIndexOf('/^',j-1);if(k<0||j-k>60)break;j=k}if(j>0&&i-j<260){v=v.slice(0,j)+LX+v.slice(j);c.lab=1}}}else c.lab=-1;
c.ch=0;const SEL="sel:['설레는 수학',";const add=t=>{if(!has(t)){v=v.replace(SEL,()=>{c.ch++;return t+SEL})}};if(!has("sak:['수악중독'"))add("sak:['수악중독','https://www.youtube.com/@SAJD'],");add("mkg:['수학대왕','https://www.youtube.com/@mathking_official'],");
c.xi=(v.match(/자이스토리/g)||[]).length;
return JSON.stringify({c,len:v.length,apply:(window.__ok=v,1)});})()
""" % (json.dumps(block, ensure_ascii=True), json.dumps(TQ), json.dumps(H), json.dumps(KEYS))
open(TS + 'apply_cb.js', 'w').write(apply)
print(KEYS, len(block), len(apply))

"""고2 대수(AL1·AL2) → 저장소 루트 데이터(tqd_AL?.js, sdx_al.js) + 스킨 블록(al_block.js) + 적용 스크립트(apply_al.js)
사용: python3 mk_skin_al.py data        (루트 데이터 파일)
      python3 mk_skin_al.py skin HASH   (데이터 전용 커밋 해시로 스킨 블록·적용 스크립트)
스킨 변경: /*AMGI-AL*/ 블록(AMGI-HOOK 앞), sdx_al.js 스크립트 태그(sdx_mx.js 다음), TQ 맵, 단원 번호 라벨 정규식에 AL[12] 추가,
AMGI-VID의 채널 목록 CH에 수악중독(sak) 한 줄 추가. 영상은 실행 중 window.__amgiVID에 AL1·AL2를 더한다."""
import json, sys, os, shutil, re
E = os.path.dirname(os.path.abspath(__file__)) + '/'
ROOT = os.path.abspath(E + '../../../') + '/'
TS = ROOT + 'backup/w1/tskin/'
sys.path.insert(0, E)
from vid_al import VID
CFG = {
 'AL1': ('고2', '1-1', '고2 대수 1학기 1회고사 (지수 · 로그 · 지수함수와 로그함수)',
         {'AL01': 'Ⅰ 지수함수와 로그함수', 'AL02': 'Ⅰ 지수함수와 로그함수', 'AL03': 'Ⅰ 지수함수와 로그함수', 'AL04': 'Ⅰ 지수함수와 로그함수'}),
 'AL2': ('고2', '1-2', '고2 대수 1학기 2회고사 (삼각함수 · 수열)',
         {'AL05': 'Ⅱ 삼각함수', 'AL06': 'Ⅱ 삼각함수', 'AL07': 'Ⅱ 삼각함수', 'AL08': 'Ⅲ 수열', 'AL09': 'Ⅲ 수열', 'AL10': 'Ⅲ 수열'}),
}
KEYS = [k for k in CFG if os.path.exists(E + f'tqd_{k}.js')]
J = lambda x: json.dumps(x, ensure_ascii=False)
if sys.argv[1] == 'data':
    SDX = {}
    for k in KEYS:
        shutil.copy(E + f'tqd_{k}.js', ROOT + f'tqd_{k}.js')
        d = json.load(open(E + f'sdx_{k}.json')); SDX[k] = {'notes': d['notes'], 'qs': d['qs']}
    out = 'window.SDX=window.SDX||{};Object.assign(SDX,%s);' % J(SDX)
    open(ROOT + 'sdx_al.js', 'w').write(out.replace('</', '<\\/'))
    print(KEYS, {k: len(v['qs']) for k, v in SDX.items()}, len(out)); sys.exit()
H = sys.argv[2]
CDN = 'https://cdn.jsdelivr.net/gh/Leo-zzang/amgissam-data@%s/' % H
parts = []
for k in KEYS:
    g, ex, tt, UG = CFG[k]
    d = json.load(open(E + f'sdx_{k}.json'))
    eps = [{'n': uid, 'lab': uid[2:], 'u': UG.get(uid, ''), 't': lab.split(' ', 1)[1], 'd': '', 'img': None, 'url': None} for uid, lab in d['units']]
    parts.append("C.%s={g:%s,name:'수학',short:%s,title:%s,total:%d,nosong:1,eps:%s};" % (k, J(g), J(g + ' · 대수학'), J(tt), len(eps), J(eps)))
    parts.append("DATA[%s]=DATA[%s]||{};DATA[%s][%s]=DATA[%s][%s]||{};DATA[%s][%s]['대수학']=[%s];" % (J(g), J(g), J(g), J(ex), J(g), J(ex), J(g), J(ex), J(k)))
V = {}
for k in KEYS:
    V[k] = {}
    for n, v in VID[k].items(): V[k][n] = [list(x) for x in v]; V[k]['L' + n] = n  # 단원 번호 라벨이 'L01'로 보일 때도 찾게(문자열이면 같은 목록 참조)
parts.append("var VAL=%s;for(var k0 in VAL)for(var n0 in VAL[k0])if(typeof VAL[k0][n0]==='string')VAL[k0][n0]=VAL[k0][VAL[k0][n0]];setInterval(function(){var W=window.__amgiVID;if(W)for(var k in VAL)if(W[k]!==VAL[k])W[k]=VAL[k]},700);" % json.dumps(V, ensure_ascii=False, separators=(',', ':')))
LEG = '<div class="amstarMX" style="margin:6px 0 10px;padding:7px 10px;border:1px dashed #c9a227;border-radius:8px;background:#fffbea;font-size:13px;line-height:1.6;color:#5a4a10"><b>★ 빈출 표시</b> (단원별 유형의 중요도·출제 빈도를 기준으로 정리) &nbsp; ★ 가끔 · ★★★ 자주 · ★★★★★ 매우 자주 · 그림 문제는 새로 그린 것</div>'
parts.append("var LEGAL=%s,KAL=%s;setInterval(function(){try{var c=window.__amgi&&window.__amgi.cur?window.__amgi.cur():null;if(KAL.indexOf(c)<0)return;var r=document.getElementById('ptq');if(!r||!r.firstElementChild)return;if(!r.querySelector('.amstarMX')){var d=document.createElement('div');d.innerHTML=LEGAL;r.insertBefore(d.firstChild,r.children[1]||null)}}catch(e){}},900);" % (json.dumps(LEG, ensure_ascii=True).replace('</', '<\\/'), J(KEYS)))
parts.append("var sta=document.createElement('style');sta.textContent='#amgi-home .qt sup,#amgi-home .qc sup,#amgi-home .qx sup{font-size:.68em;vertical-align:.55em;line-height:0}#amgi-home .qt sub,#amgi-home .qc sub{font-size:.68em;vertical-align:-.25em;line-height:0}';document.head.appendChild(sta);")
block = "/*AMGI-AL*/(function(){try{" + ''.join(parts) + "}catch(e){console.log('amgi AL',e)}})();\n"
open(TS + 'al_block.js', 'w').write(block)
TQ = ",".join("%s:'%stqd_%s.js'" % (k, CDN, k) for k in KEYS)
apply = """(()=>{const EB=%s;const TQS=%s;const H=%s;const KEYS=%s;
const m=monaco.editor.getModels()[0];let v=m.getValue();window.__bakAL=v;const c={};
const has=s=>v.indexOf(s)>=0;
c.sdx=0;if(!has('/sdx_al.js')){v=v.replace(/<script[^>]*amgissam-data@[0-9a-f]{40}\\/sdx_mx\\.js[^>]*><\\/script>/,t=>{c.sdx=1;return t+'\\n'+t.replace(/@[0-9a-f]{40}\\/sdx_mx\\.js/,'@'+H+'/sdx_al.js')})}else{v=v.replace(/amgissam-data@[0-9a-f]{40}\\/sdx_al\\.js/,()=>{c.sdx=2;return 'amgissam-data@'+H+'/sdx_al.js'})}
KEYS.forEach(k=>{v=v.replace(new RegExp(k+":'[^']*tqd_"+k+"\\\\.js',",'g'),'')});
c.tq=0;v=v.replace('const TQ={',()=>{c.tq=1;return 'const TQ={'+TQS+','});
c.blk=0;if(has('/*AMGI-AL*/')){const i0=v.indexOf('/*AMGI-AL*/');const T="console.log('amgi AL',e)}})();";const i1=v.indexOf(T,i0);if(i1>i0){let e1=i1+T.length;if(v[e1]==='\\n')e1++;v=v.slice(0,i0)+EB+v.slice(e1);c.blk=2}}else if(has('/*AMGI-HOOK*/')){v=v.replace('/*AMGI-HOOK*/',()=>{c.blk=1;return EB+'/*AMGI-HOOK*/'})}
c.lab=0;if(!has('/^AL[12]$/.test(cur)')){v=v.replace(/\\/\\^\\(?M\\[A-F\\][^\\/]*\\/\\.test\\(cur\\)/,m=>{c.lab++;return '/^AL[12]$/.test(cur)||'+m})}else c.lab=-1;
c.ch=0;if(!has("sak:['수악중독'")){v=v.replace("sel:['설레는 수학',",()=>{c.ch++;return "sak:['수악중독','https://www.youtube.com/@SAJD'],sel:['설레는 수학',"})}else c.ch=-1;
return JSON.stringify({c,len:v.length,apply:(window.__ok=v,1)});})()
""" % (json.dumps(block, ensure_ascii=True), json.dumps(TQ), json.dumps(H), json.dumps(KEYS))
open(TS + 'apply_al.js', 'w').write(apply)
print(KEYS, len(block), len(apply))

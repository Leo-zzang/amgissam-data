"""고2 국어 KE1·KE2(화법과 언어)·KF1·KF2(문학) → 저장소 루트 데이터(tqd_K??.js, sdx_kor.js) + 스킨 블록(kor_block.js) + 적용 스크립트(apply_kor.js)
사용: python3 mk_skin_kor.py data        (루트 데이터 파일)
      python3 mk_skin_kor.py skin HASH   (데이터 전용 커밋 해시로 스킨 블록·적용 스크립트)
스킨 변경: /*AMGI-KOR*/ 블록(AMGI-HOOK 앞), sdx_kor.js 스크립트 태그(sdx_hx.js 또는 sdx_mx.js 다음), TQ 맵,
단원 번호 라벨 정규식 앞에 /^K[EF][12]$/ 추가. 옛한글은 fonts/oldhangul.woff2(oldfont.js)로 보인다."""
import json, sys, os, shutil
E = os.path.dirname(os.path.abspath(__file__)) + '/'
ROOT = os.path.abspath(E + '../../../') + '/'
TS = ROOT + 'backup/w1/tskin/'
RX = '^K[EF][12]$'
CFG = {
 'KE1': ('고2', '1-1', '화법과 언어', '고2 화법과 언어 1학기 1회고사 (음운 · 단어 · 품사 · 의미)'),
 'KE2': ('고2', '1-2', '화법과 언어', '고2 화법과 언어 1학기 2회고사 (문장 · 문법 요소 · 담화 · 맞춤법 · 국어사 · 화법)'),
 'KF1': ('고2', '1-1', '문학', '고2 문학 1학기 1회고사 (문학 이론 · 현대시 · 고전 시가)'),
 'KF2': ('고2', '1-2', '문학', '고2 문학 1학기 2회고사 (현대 소설 · 고전 소설 · 극 · 수필)'),
}
KEYS = [k for k in CFG if os.path.exists(E + f'tqd_{k}.js')]
J = lambda x: json.dumps(x, ensure_ascii=False)
if sys.argv[1] == 'data':
    SDX, LYX, EF = {}, {}, ''
    for k in KEYS:
        shutil.copy(E + f'tqd_{k}.js', ROOT + f'tqd_{k}.js')
        d = json.load(open(E + f'sdx_{k}.json')); SDX[k] = {'notes': d['notes'], 'qs': d['qs']}; LYX.update(d['lyx'])
        EF += open(E + f'efig_{k}.js').read()
    out = 'window.SDX=window.SDX||{};Object.assign(SDX,%s);window.LYX=window.LYX||{};Object.assign(LYX,%s);' % (J(SDX), J(LYX))
    open(ROOT + 'sdx_kor.js', 'w').write(out.replace('</', '<\\/') + EF)
    print(KEYS, {k: len(v['notes']) for k, v in SDX.items()}, len(out) + len(EF)); sys.exit()
H = sys.argv[2]
CDN = 'https://cdn.jsdelivr.net/gh/Leo-zzang/amgissam-data@%s/' % H
parts = []
for k in KEYS:
    g, ex, nm, tt = CFG[k]
    d = json.load(open(E + f'sdx_{k}.json'))
    eps = [{'n': uid, 'lab': uid[2:], 'u': nm, 't': lab.split(' ', 1)[1], 'd': '', 'img': None, 'url': None} for uid, lab in d['units']]
    parts.append("C.%s={g:%s,name:%s,short:%s,title:%s,total:%d,nosong:1,eps:%s};" % (k, J(g), J(nm), J(g + ' · ' + nm), J(tt), len(eps), J(eps)))
    parts.append("DATA[%s]=DATA[%s]||{};DATA[%s][%s]=DATA[%s][%s]||{};DATA[%s][%s][%s]=[%s].concat((DATA[%s][%s][%s]||[]).filter(function(x){return x!==%s}));" % tuple(J(x) for x in (g, g, g, ex, g, ex, g, ex, nm, k, g, ex, nm, k)))
LEG = '<div class="amstarKO" style="margin:6px 0 10px;padding:7px 10px;border:1px dashed #c9a227;border-radius:8px;background:#fffbea;font-size:13px;line-height:1.6;color:#5a4a10"><b>★ 빈출 표시</b> (단원별 유형의 중요도·출제 빈도를 기준으로 정리) &nbsp; ★ 가끔 · ★★★ 자주 · ★★★★★ 매우 자주 · 그림은 새로 그린 것</div>'
parts.append("var LEGKO=%s,KKO=%s;setInterval(function(){try{var c=window.__amgi&&window.__amgi.cur?window.__amgi.cur():null;if(KKO.indexOf(c)<0)return;var r=document.getElementById('ptq');if(!r||!r.firstElementChild)return;if(!r.querySelector('.amstarKO')){var d=document.createElement('div');d.innerHTML=LEGKO;r.insertBefore(d.firstChild,r.children[1]||null)}}catch(e){}},900);" % (json.dumps(LEG, ensure_ascii=True).replace('</', '<\\/'), J(KEYS)))
FIG = open(E + 'addfig.js').read().replace('RX', RX)
parts.append(FIG)
OLD = open(E + 'oldfont.js').read().replace('OLDURL', CDN + 'fonts/oldhangul.woff2')
parts.append(OLD.split('*/', 1)[1].strip().replace('\n', ''))
parts.append("setInterval(function(){try{var c=window.__amgi&&window.__amgi.cur?window.__amgi.cur():null;if(KKO.indexOf(c)>=0)window.__amgiOld(document.body)}catch(e){}},700);")
block = "/*AMGI-KOR*/(function(){try{" + ''.join(parts) + "}catch(e){console.log('amgi KOR',e)}})();\n"
open(TS + 'kor_block.js', 'w').write(block)
TQ = ",".join("%s:'%stqd_%s.js'" % (k, CDN, k) for k in KEYS)
apply = """(()=>{const EB=%s;const TQS=%s;const H=%s;const KEYS=%s;
const m=monaco.editor.getModels()[0];let v=m.getValue();window.__bakKO=v;const c={};
const has=s=>v.indexOf(s)>=0;
c.sdx=0;if(!has('/sdx_kor.js')){v=v.replace(/<script[^>]*amgissam-data@[0-9a-f]{40}\\/sdx_(hx|mx)\\.js[^>]*><\\/script>/,t=>{c.sdx=1;return t+'\\n'+t.replace(/@[0-9a-f]{40}\\/sdx_(hx|mx)\\.js/,'@'+H+'/sdx_kor.js')})}else{v=v.replace(/amgissam-data@[0-9a-f]{40}\\/sdx_kor\\.js/,()=>{c.sdx=2;return 'amgissam-data@'+H+'/sdx_kor.js'})}
KEYS.forEach(k=>{v=v.replace(new RegExp(k+":'[^']*tqd_"+k+"\\\\.js',",'g'),'')});
c.tq=0;v=v.replace('const TQ={',()=>{c.tq=1;return 'const TQ={'+TQS+','});
c.lab=0;const LX='/^K[EF][12]$/.test(cur)||';if(!has(LX)){const i=v.indexOf('.test(cur)?n[0].slice(2)');if(i>0){let j=v.lastIndexOf('/^',i);const k0=v.lastIndexOf('/^(CA|',i);if(k0>0&&i-k0<120)j=k0;if(j>0&&i-j<120){v=v.slice(0,j)+LX+v.slice(j);c.lab=1}}}else c.lab=-1;
c.blk=0;if(has('/*AMGI-KOR*/')){const i0=v.indexOf('/*AMGI-KOR*/');const T="console.log('amgi KOR',e)}})();";const i1=v.indexOf(T,i0);if(i1>i0){let e1=i1+T.length;if(v[e1]==='\\n')e1++;v=v.slice(0,i0)+EB+v.slice(e1);c.blk=2}}else if(has('/*AMGI-HOOK*/')){v=v.replace('/*AMGI-HOOK*/',()=>{c.blk=1;return EB+'/*AMGI-HOOK*/'})}
c.xi=(v.match(/자이스토리/g)||[]).length;
return JSON.stringify({c,len:v.length,apply:(window.__ok=v,1)});})()
""" % (json.dumps(block, ensure_ascii=True), json.dumps(TQ), json.dumps(H), json.dumps(KEYS))
open(TS + 'apply_kor.js', 'w').write(apply)
print(KEYS, len(block), len(apply))

"""중등 과학(22개정) SA1·SA2(중1)·SC1·SC2(중2)·SE1·SE2(중3) ... → 저장소 루트 데이터(tqd_S??.js, sdx_msci.js) + 스킨 블록(msci_block.js) + 적용 스크립트(apply_msci.js)
사용: python3 mk_skin_ms.py data        (루트 데이터 파일)
      python3 mk_skin_ms.py skin HASH   (데이터 전용 커밋 해시로 스킨 블록·적용 스크립트)
스킨 변경: /*AMGI-MSCI*/ 블록(AMGI-HOOK 앞), sdx_msci.js 스크립트 태그(sdx_hx.js 또는 sdx_mx.js 다음), TQ 맵,
단원 번호 라벨 정규식 앞에 /^S[A-F][12]$/ 추가. 요점 그림(EFIG)은 이 블록의 addFig가 단다."""
import json, sys, os, shutil
E = os.path.dirname(os.path.abspath(__file__)) + '/'
ROOT = os.path.abspath(E + '../../../') + '/'
TS = ROOT + 'backup/w1/tskin/'
RX = '^S[A-F][12]$'
CFG = {
 'SA1': ('중1', '1-1', '중1 과학 1학기 1회고사 (Ⅰ 과학과 인류의 지속가능한 삶 · Ⅱ 생물의 구성과 다양성)'),
 'SA2': ('중1', '1-2', '중1 과학 1학기 2회고사 (Ⅲ 열 · Ⅳ 물질의 상태 변화)'),
 'SB1': ('중1', '2-1', '중1 과학 2학기 1회고사 (Ⅴ 힘의 작용 · Ⅵ 기체의 성질)'),
 'SB2': ('중1', '2-2', '중1 과학 2학기 2회고사 (Ⅶ 태양계)'),
 'SC1': ('중2', '1-1', '중2 과학 1학기 1회고사 (Ⅰ 물질의 특성 · Ⅱ 지권의 변화)'),
 'SC2': ('중2', '1-2', '중2 과학 1학기 2회고사 (Ⅲ 빛과 파동 · Ⅳ 물질의 구성)'),
 'SD1': ('중2', '2-1', '중2 과학 2학기 1회고사 (Ⅴ 식물과 에너지 · Ⅵ 동물과 에너지)'),
 'SD2': ('중2', '2-2', '중2 과학 2학기 2회고사 (Ⅶ 전기와 자기 · Ⅷ 별과 우주)'),
 'SE1': ('중3', '1-1', '중3 과학 1학기 1회고사 (Ⅰ 화학 반응의 규칙성 · Ⅱ 날씨와 기후 변화)'),
 'SE2': ('중3', '1-2', '중3 과학 1학기 2회고사 (Ⅲ 수권과 해수의 순환 · Ⅳ 운동과 에너지)'),
 'SF1': ('중3', '2-1', '중3 과학 2학기 1회고사 (Ⅴ 자극과 반응 · Ⅵ 생식과 유전)'),
 'SF2': ('중3', '2-2', '중3 과학 2학기 2회고사 (Ⅵ 생식과 유전 · Ⅶ 재해·재난과 안전 · Ⅷ 과학과 나의 미래)'),
}
UG = {'중1': {'Ⅰ': 'Ⅰ 과학과 인류의 지속가능한 삶', 'Ⅱ': 'Ⅱ 생물의 구성과 다양성', 'Ⅲ': 'Ⅲ 열', 'Ⅳ': 'Ⅳ 물질의 상태 변화', 'Ⅴ': 'Ⅴ 힘의 작용', 'Ⅵ': 'Ⅵ 기체의 성질', 'Ⅶ': 'Ⅶ 태양계'},
      '중2': {'Ⅰ': 'Ⅰ 물질의 특성', 'Ⅱ': 'Ⅱ 지권의 변화', 'Ⅲ': 'Ⅲ 빛과 파동', 'Ⅳ': 'Ⅳ 물질의 구성', 'Ⅴ': 'Ⅴ 식물과 에너지', 'Ⅵ': 'Ⅵ 동물과 에너지', 'Ⅶ': 'Ⅶ 전기와 자기', 'Ⅷ': 'Ⅷ 별과 우주'},
      '중3': {'Ⅰ': 'Ⅰ 화학 반응의 규칙성', 'Ⅱ': 'Ⅱ 날씨와 기후 변화', 'Ⅲ': 'Ⅲ 수권과 해수의 순환', 'Ⅳ': 'Ⅳ 운동과 에너지', 'Ⅴ': 'Ⅴ 자극과 반응', 'Ⅵ': 'Ⅵ 생식과 유전', 'Ⅶ': 'Ⅶ 재해·재난과 안전', 'Ⅷ': 'Ⅷ 과학과 나의 미래'}}
KEYS = [k for k in CFG if os.path.exists(E + f'tqd_{k}.js')]
J = lambda x: json.dumps(x, ensure_ascii=False)
if sys.argv[1] == 'data':
    SDX, LYX, EF = {}, {}, ''
    for k in KEYS:
        shutil.copy(E + f'tqd_{k}.js', ROOT + f'tqd_{k}.js')
        d = json.load(open(E + f'sdx_{k}.json')); SDX[k] = {'notes': d['notes'], 'qs': d['qs']}; LYX.update(d['lyx'])
        EF += open(E + f'efig_{k}.js').read()
    out = 'window.SDX=window.SDX||{};Object.assign(SDX,%s);window.LYX=window.LYX||{};Object.assign(LYX,%s);' % (J(SDX), J(LYX))
    open(ROOT + 'sdx_msci.js', 'w').write(out.replace('</', '<\\/') + EF)
    print(KEYS, {k: len(v['notes']) for k, v in SDX.items()}, len(out) + len(EF)); sys.exit()
H = sys.argv[2]
CDN = 'https://cdn.jsdelivr.net/gh/Leo-zzang/amgissam-data@%s/' % H
parts = []
for k in KEYS:
    g, ex, tt = CFG[k]
    d = json.load(open(E + f'sdx_{k}.json'))
    eps = [{'n': uid, 'lab': uid[2:], 'u': UG[g].get(lab.split('-')[0], ''), 't': lab.split(' ', 1)[1], 'd': '', 'img': None, 'url': None} for uid, lab in d['units']]
    parts.append("C.%s={g:%s,name:'과학',short:%s,title:%s,total:%d,nosong:1,eps:%s};" % (k, J(g), J(g + ' · 과학'), J(tt), len(eps), J(eps)))
    parts.append("DATA[%s]=DATA[%s]||{};DATA[%s][%s]=DATA[%s][%s]||{};DATA[%s][%s]['과학']=[%s].concat((DATA[%s][%s]['과학']||[]).filter(function(x){return x!==%s}));" % (J(g), J(g), J(g), J(ex), J(g), J(ex), J(g), J(ex), J(k), J(g), J(ex), J(k)))
    parts.append("DATA[%s][%s]['과학'].slice(1).forEach(function(x){if(C[x]&&C[x].name==='과학')C[x].name='과학(이전 자료)'});" % (J(g), J(ex)))
LEG = '<div class="amstarMS" style="margin:6px 0 10px;padding:7px 10px;border:1px dashed #c9a227;border-radius:8px;background:#fffbea;font-size:13px;line-height:1.6;color:#5a4a10"><b>★ 빈출 표시</b> (단원별 유형의 중요도·출제 빈도를 기준으로 정리) &nbsp; ★ 가끔 · ★★★ 자주 · ★★★★★ 매우 자주 · 그림은 새로 그린 것</div>'
parts.append("var LEGMS=%s,KMS=%s;setInterval(function(){try{var c=window.__amgi&&window.__amgi.cur?window.__amgi.cur():null;if(KMS.indexOf(c)<0)return;var r=document.getElementById('ptq');if(!r||!r.firstElementChild)return;if(!r.querySelector('.amstarMS')){var d=document.createElement('div');d.innerHTML=LEGMS;r.insertBefore(d.firstChild,r.children[1]||null)}}catch(e){}},900);" % (json.dumps(LEG, ensure_ascii=True).replace('</', '<\\/'), J(KEYS)))
FIG = open(E + 'addfig.js').read().replace('RX', RX)
parts.append(FIG)
block = "/*AMGI-MSCI*/(function(){try{" + ''.join(parts) + "}catch(e){console.log('amgi MSCI',e)}})();\n"
open(TS + 'msci_block.js', 'w').write(block)
TQ = ",".join("%s:'%stqd_%s.js'" % (k, CDN, k) for k in KEYS)
apply = """(()=>{const EB=%s;const TQS=%s;const H=%s;const KEYS=%s;
const m=monaco.editor.getModels()[0];let v=m.getValue();window.__bakMS=v;const c={};
const has=s=>v.indexOf(s)>=0;
c.sdx=0;if(!has('/sdx_msci.js')){v=v.replace(/<script[^>]*amgissam-data@[0-9a-f]{40}\\/sdx_(hx|mx)\\.js[^>]*><\\/script>/,t=>{c.sdx=1;return t+'\\n'+t.replace(/@[0-9a-f]{40}\\/sdx_(hx|mx)\\.js/,'@'+H+'/sdx_msci.js')})}else{v=v.replace(/amgissam-data@[0-9a-f]{40}\\/sdx_msci\\.js/,()=>{c.sdx=2;return 'amgissam-data@'+H+'/sdx_msci.js'})}
KEYS.forEach(k=>{v=v.replace(new RegExp(k+":'[^']*tqd_"+k+"\\\\.js',",'g'),'')});
c.tq=0;v=v.replace('const TQ={',()=>{c.tq=1;return 'const TQ={'+TQS+','});
c.lab=0;const LX='/^S[A-F][12]$/.test(cur)||';if(!has(LX)){const i=v.indexOf('.test(cur)?n[0].slice(2)');if(i>0){let j=v.lastIndexOf('/^',i);const k0=v.lastIndexOf('/^(CA|',i);if(k0>0&&i-k0<120)j=k0;if(j>0&&i-j<120){v=v.slice(0,j)+LX+v.slice(j);c.lab=1}}}else c.lab=-1;
c.blk=0;if(has('/*AMGI-MSCI*/')){const i0=v.indexOf('/*AMGI-MSCI*/');const T="console.log('amgi MSCI',e)}})();";const i1=v.indexOf(T,i0);if(i1>i0){let e1=i1+T.length;if(v[e1]==='\\n')e1++;v=v.slice(0,i0)+EB+v.slice(e1);c.blk=2}}else if(has('/*AMGI-HOOK*/')){v=v.replace('/*AMGI-HOOK*/',()=>{c.blk=1;return EB+'/*AMGI-HOOK*/'})}
c.xi=(v.match(/자이스토리/g)||[]).length;
return JSON.stringify({c,len:v.length,apply:(window.__ok=v,1)});})()
""" % (json.dumps(block, ensure_ascii=True), json.dumps(TQ), json.dumps(H), json.dumps(KEYS))
open(TS + 'apply_msci.js', 'w').write(apply)
print(KEYS, len(block), len(apply))

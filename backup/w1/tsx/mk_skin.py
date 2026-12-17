"""고1 통합사회1(새, 2022 개정) → 저장소 루트 데이터(tqd_Z1/Z2.js, sdx_ts1.js) + 스킨 블록(ts1_block.js) + 적용 스크립트(apply_ts1.js)
사용: python3 mk_skin.py data      (루트 데이터 파일 만들기)
      python3 mk_skin.py skin HASH (데이터 커밋 해시로 스킨 블록·적용 스크립트 만들기)
- 1학기 1회(Z1, Ⅰ~Ⅲ) DATA['고1']['1-1']['통합사회']의 옛 키 T를 Z1로 바꿈(다른 항목 유지)
- 1학기 2회(Z2, Ⅳ~Ⅴ) DATA['고1']['1-2']['통합사회']=['Z2'] (비어 있던 자리)
- 오늘의 10문제: 스킨 plus 블록의 const PM에 Z1·Z2 주소 추가/갱신"""
import json, sys, os, shutil
E = os.path.dirname(os.path.abspath(__file__)) + '/'
ROOT = os.path.abspath(E + '../../../') + '/'
TS = ROOT + 'backup/w1/tskin/'
KEYS = ['Z1', 'Z2']
TT = {'Z1': '고1 통합사회1 1학기 1회고사 (Ⅰ 통합적 관점 · Ⅱ 인간, 사회, 환경과 행복 · Ⅲ 자연환경과 인간)',
      'Z2': '고1 통합사회1 1학기 2회고사 (Ⅳ 문화와 다양성 · Ⅴ 생활 공간과 사회)'}
EX = {'Z1': '1-1', 'Z2': '1-2'}
RX = '^Z[12]$'

if sys.argv[1] == 'data':
    SDX = {}; LYX = {}; FIG = {}
    for k in KEYS:
        shutil.copy(E + f'tqd_{k}.js', ROOT + f'tqd_{k}.js')
        d = json.load(open(E + f'sdx_{k}.json'))
        SDX[k] = {'notes': d['notes'], 'qs': d['qs']}; LYX.update(d['lyx'])
        s = open(E + f'efig_{k}.js').read()
        FIG.update(json.loads(s[s.index('Object.assign(EFIG,') + 19:s.rindex(');')].replace('<\\/', '</')))
    out = 'window.SDX=window.SDX||{};window.LYX=window.LYX||{};window.EFIG=window.EFIG||{};Object.assign(SDX,%s);Object.assign(LYX,%s);Object.assign(EFIG,%s);' % tuple(json.dumps(x, ensure_ascii=False) for x in (SDX, LYX, FIG))
    open(ROOT + 'sdx_ts1.js', 'w').write(out.replace('</', '<\\/'))
    print({k: len(v['notes']) for k, v in SDX.items()}, len(LYX), len(FIG))
    sys.exit()

H = sys.argv[2]
CDN = 'https://cdn.jsdelivr.net/gh/Leo-zzang/amgissam-data@%s/' % H
C = []
for k in KEYS:
    d = json.load(open(E + f'sdx_{k}.json'))
    eps = [{'n': uid, 'lab': uid[1:], 'u': lab.split(' ', 1)[0], 't': lab.split(' ', 1)[1], 'd': '', 'img': None, 'url': None} for uid, lab in d['units']]
    C.append("C.%s={g:'고1',name:'통합사회',short:'고1 · 통합사회',title:%s,total:%d,nosong:1,eps:%s};" % (k, json.dumps(TT[k], ensure_ascii=False), len(eps), json.dumps(eps, ensure_ascii=False)))
FIGJS = r"""function addFig(){try{if(typeof cur==='undefined'||!/RX/.test(cur)||!window.SDX||!SDX[cur]||!window.EFIG)return;var p=document.getElementById('pnote');if(!p)return;var ds=p.querySelectorAll('details.nt');var N=SDX[cur].notes; ds.forEach(function(d,i){if(d.dataset.efig||!N[i])return;d.dataset.efig=1;var F=EFIG[N[i][0]]||[];var lis=[].slice.call(d.querySelectorAll('.nb li'));  F.forEach(function(f){var key=String(f[0]).replace(/^▶\s*/,'').trim();var at=lis.filter(function(li){return li.textContent.replace(/^▶\s*/,'').trim().indexOf(key)===0})[0];var x=document.createElement('li');x.className='efig';x.innerHTML=f[1]+'<div class="cap">'+(f[2]||'')+'</div>';if(at){var nx=at.nextElementSibling;while(nx&&!/^▶/.test(nx.textContent.trim())&&nx.className!=='efig')nx=nx.nextElementSibling;at.parentNode.insertBefore(x,nx||null)}else if(lis[0])lis[0].parentNode.appendChild(x)})})}catch(e){console.log('amgi soc fig',e)}}var po=document.getElementById('pnote');if(po&&window.MutationObserver)new MutationObserver(function(){addFig()}).observe(po,{childList:true});""".replace('RX', RX).replace('amgi soc fig', 'amgi ts1 fig')
DJS = ("DATA['고1']=DATA['고1']||{};var g=DATA['고1'];g['1-1']=g['1-1']||{};var a=g['1-1']['통합사회']||[];a=a.filter(function(x){return x!=='T'&&x!=='Z1'});a.unshift('Z1');g['1-1']['통합사회']=a;"
       "g['1-2']=g['1-2']||{};var b2=(g['1-2']['통합사회']||[]).filter(function(x){return x!=='Z2'});b2.unshift('Z2');g['1-2']['통합사회']=b2;")
block = "/*AMGI-TS1*/(function(){try{" + ''.join(C) + DJS + FIGJS + "}catch(e){console.log('amgi TS1',e)}})();\n"
open(TS + 'ts1_block.js', 'w').write(block)
TQ = ",".join("%s:'%stqd_%s.js'" % (k, CDN, k) for k in KEYS)
PMS = ",".join("%s:'%stqd_%s.js'" % (k, CDN, k) for k in KEYS)
apply = """(()=>{const EB=%s;const TQS=%s;const PMS=%s;
const m=monaco.editor.getModels()[0];let v=m.getValue();window.__bakTS1=v;const c={};
const has=s=>v.indexOf(s)>=0;
c.sdx=0;if(!has('/sdx_ts1.js')){v=v.replace(/<script[^>]*amgissam-data@[0-9a-f]{40}\\/sdx_soc\\.js[^>]*><\\/script>/,t=>{c.sdx=1;return t+'\\n'+t.replace(/@[0-9a-f]{40}\\/sdx_soc\\.js(\\?[^"']*)?/,'@%s/sdx_ts1.js')})}else{v=v.replace(/amgissam-data@[0-9a-f]{40}\\/sdx_ts1\\.js/,'amgissam-data@%s/sdx_ts1.js');c.sdx=2}
c.tq=0;if(!has('/tqd_Z1.js\\'')&&!/Z1:'[^']*tqd_Z1\\.js'/.test(v)){v=v.replace('const TQ={',()=>{c.tq=1;return 'const TQ={'+TQS+','})}else{v=v.replace(/Z1:'[^']*tqd_Z1\\.js',Z2:'[^']*tqd_Z2\\.js'/g,()=>{c.tq=(c.tq||0)+1;return TQS})}
c.pm=0;if(/const PM=\\{Z1:/.test(v)){c.pm=2}else if(has('const PM={')){v=v.replace('const PM={',()=>{c.pm=1;return 'const PM={'+PMS+','})}
c.blk=0;if(has('/*AMGI-TS1*/')){v=v.replace(/\\/\\*AMGI-TS1\\*\\/.*\\n/,()=>{c.blk=2;return EB})}else if(has('/*AMGI-HOOK*/')){v=v.replace('/*AMGI-HOOK*/',()=>{c.blk=1;return EB+'/*AMGI-HOOK*/'})}
c.lab=0;if(has("cur==='W'||cur==='H'||")&&!has("cur==='H'||/%s/.test(cur)")){v=v.split("cur==='W'||cur==='H'||").join("cur==='W'||cur==='H'||/%s/.test(cur)||");c.lab=1}
c.xi=(v.match(/자이스토리/g)||[]).length;c.lv=has('/*AMGI-LV*/')?1:0;
return JSON.stringify({c,len:v.length,apply:(window.__ok=v,1)});})()
""" % (json.dumps(block, ensure_ascii=True), json.dumps(TQ), json.dumps(PMS), H, H, RX, RX)
open(TS + 'apply_ts1.js', 'w').write(apply)
print(len(block), len(apply))

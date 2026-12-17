"""고2 생명과학(LB1·LB2)·지구과학(GZ1·GZ2) → 저장소 루트 데이터 + 스킨 블록(/*AMGI-XS*/) + 적용 스크립트(apply_xs.js)
사용: python3 mk_skin.py data       (루트에 tqd_LB1/LB2/GZ1/GZ2.js, sdx_xs.js 만들기)
      python3 mk_skin.py skin HASH  (그 커밋 해시로 tskin/xs_block.js, tskin/apply_xs.js 만들기)
예전 키(LS1·LS2·Z1·Z2)는 스킨의 TQ·C에 그대로 남겨 두어 예전 오답노트가 계속 열린다."""
import json, sys, os, shutil
E = os.path.dirname(os.path.abspath(__file__)) + '/'
O = E + 'out/'
ROOT = os.path.abspath(E + '../../../') + '/'
TS = ROOT + 'backup/w1/tskin/'
KEYS = ['LB1', 'LB2', 'GZ1', 'GZ2']
NM = {'LB': '생명과학', 'GZ': '지구과학'}
TT = {'LB1': '고2 생명과학 1학기 1회고사 (Ⅰ 생명 시스템 ~ Ⅱ-J 사람의 신경계)',
      'LB2': '고2 생명과학 1학기 2회고사 (Ⅱ-K 항상성 유지 ~ Ⅲ 유전과 진화)',
      'GZ1': '고2 지구과학 1학기 1회고사 (Ⅰ 대기와 해양 ~ Ⅱ-H 지질 시대의 생물과 환경)',
      'GZ2': '고2 지구과학 1학기 2회고사 (Ⅱ-I 마그마와 화성암 ~ Ⅲ 우주)'}
EX = {'LB1': '1-1', 'GZ1': '1-1', 'LB2': '1-2', 'GZ2': '1-2'}
RX = '^(LB|GZ)[12]$'

if sys.argv[1] == 'data':
    SDX = {}; LYX = {}; FIG = {}
    for k in KEYS:
        shutil.copy(O + f'tqd_{k}.js', ROOT + f'tqd_{k}.js')
        d = json.load(open(O + f'sdx_{k}.json'))
        SDX[k] = {'notes': d['notes'], 'qs': d['qs']}; LYX.update(d['lyx'])
        s = open(O + f'efig_{k}.js').read()
        FIG.update(json.loads(s[s.index('Object.assign(EFIG,') + 19:s.rindex(');')].replace('<\\/', '</')))
    out = 'window.SDX=window.SDX||{};window.LYX=window.LYX||{};window.EFIG=window.EFIG||{};Object.assign(SDX,%s);Object.assign(LYX,%s);Object.assign(EFIG,%s);' % tuple(json.dumps(x, ensure_ascii=False) for x in (SDX, LYX, FIG))
    open(ROOT + 'sdx_xs.js', 'w').write(out.replace('</', '<\\/'))
    print({k: len(v['notes']) for k, v in SDX.items()}, len(LYX), len(FIG))
    sys.exit()

H = sys.argv[2]
CDN = 'https://cdn.jsdelivr.net/gh/Leo-zzang/amgissam-data@%s/' % H
C = []
for k in KEYS:
    d = json.load(open(O + f'sdx_{k}.json')); nm = NM[k[:2]]
    eps = [{'n': uid, 'lab': uid[2:], 'u': lab.split(' ', 1)[0], 't': lab.split(' ', 1)[1], 'd': '', 'img': None, 'url': None} for uid, lab in d['units']]
    C.append("C.%s={g:'고2',name:'%s',short:'고2 · %s',title:%s,total:%d,nosong:1,eps:%s};" % (k, nm, nm, json.dumps(TT[k], ensure_ascii=False), len(eps), json.dumps(eps, ensure_ascii=False)))
FIGJS = r"""var st=document.createElement('style');st.textContent='#amgi-home details.nt .nb li.efig{list-style:none;background:#fff!important;border:1px solid #d9cfb8;border-radius:10px;padding:8px!important;margin:8px 0!important;text-align:center}#amgi-home details.nt .nb li.efig *{line-height:1.4!important}#amgi-home details.nt .nb li.efig svg{max-width:100%;height:auto;display:block;margin:0 auto}#amgi-home details.nt .nb li.efig .cap{font-size:12.5px;color:#555;margin-top:4px}';document.head.appendChild(st);function addFig(){try{if(typeof cur==='undefined'||!/RX/.test(cur)||!window.SDX||!SDX[cur]||!window.EFIG)return;var p=document.getElementById('pnote');if(!p)return;var ds=p.querySelectorAll('details.nt');var N=SDX[cur].notes; ds.forEach(function(d,i){if(d.dataset.efig||!N[i])return;d.dataset.efig=1;var F=EFIG[N[i][0]]||[];var lis=[].slice.call(d.querySelectorAll('.nb li'));  F.forEach(function(f){var key=String(f[0]).replace(/^▶\s*/,'').trim();var at=lis.filter(function(li){return li.textContent.replace(/^▶\s*/,'').trim().indexOf(key)===0})[0];var x=document.createElement('li');x.className='efig';x.innerHTML=f[1]+'<div class="cap">'+(f[2]||'')+'</div>';if(at){var nx=at.nextElementSibling;while(nx&&!/^▶/.test(nx.textContent.trim())&&nx.className!=='efig')nx=nx.nextElementSibling;at.parentNode.insertBefore(x,nx||null)}else if(lis[0])lis[0].parentNode.appendChild(x)})})}catch(e){console.log('amgi xs fig',e)}}var po=document.getElementById('pnote');if(po&&window.MutationObserver)new MutationObserver(function(){addFig()}).observe(po,{childList:true});""".replace('RX', RX)
block = "/*AMGI-XS*/(function(){try{" + ''.join(C) + "DATA['고2']=DATA['고2']||{};var g=DATA['고2'];" + ''.join("g['%s']=g['%s']||{};g['%s']['%s']=['%s'];" % (EX[k], EX[k], EX[k], NM[k[:2]], k) for k in KEYS) + FIGJS + "}catch(e){console.log('amgi XS',e)}})();\n"
open(TS + 'xs_block.js', 'w').write(block)
TQ = ",".join("%s:'%stqd_%s.js'" % (k, CDN, k) for k in KEYS)
TQRE = ",".join("%s:'[^']*tqd_%s\\.js'" % (k, k) for k in KEYS)
apply = """(()=>{const EB=%s;const TQS=%s;
const m=monaco.editor.getModels()[0];let v=m.getValue();window.__bakXS=v;const c={};
const has=s=>v.indexOf(s)>=0;
c.sdx=0;if(!has('/sdx_xs.js')){v=v.replace(/<script[^>]*amgissam-data@[0-9a-f]{40}\\/sdx8\\.js[^>]*><\\/script>/,t=>{c.sdx=1;return t+'\\n'+t.replace(/@[0-9a-f]{40}\\/sdx8\\.js(\\?[^"']*)?/,'@%s/sdx_xs.js')})}else{v=v.replace(/amgissam-data@[0-9a-f]{40}\\/sdx_xs\\.js/,'amgissam-data@%s/sdx_xs.js');c.sdx=2}
c.tq=0;if(!has('/tqd_LB1.js')){v=v.replace('const TQ={',()=>{c.tq=1;return 'const TQ={'+TQS+','})}else{v=v.replace(/%s/,()=>{c.tq=2;return TQS})}
c.blk=0;if(has('/*AMGI-XS*/')){v=v.replace(/\\/\\*AMGI-XS\\*\\/.*\\n/,()=>{c.blk=2;return EB})}else if(has('/*AMGI-HOOK*/')){v=v.replace('/*AMGI-HOOK*/',()=>{c.blk=1;return EB+'/*AMGI-HOOK*/'})}
c.lab=0;if(!has("||/%s/.test(cur))")){v=v.replace(/cur==='W'\\|\\|cur==='H'((\\|\\|\\/[^\\/]+\\/\\.test\\(cur\\))*)\\)/,(t,g)=>{c.lab++;return "cur==='W'||cur==='H'"+g+"||/%s/.test(cur))"})}else c.lab=2;
c.l2=0;if(has('?(/^M[A-F][12]$/.test(cur)?n[0].slice(2)')){v=v.replace('?(/^M[A-F][12]$/.test(cur)?n[0].slice(2)',()=>{c.l2=1;return '?(/^(M[A-F]|LB|GZ)[12]$/.test(cur)?n[0].slice(2)'})}else if(has('?(/^(M[A-F]|LB|GZ)[12]$/.test(cur)?n[0].slice(2)'))c.l2=2;else if(has('?n[0].slice(1):n[0];')){v=v.replace('?n[0].slice(1):n[0];',()=>{c.l2=3;return '?(/^(LB|GZ)[12]$/.test(cur)?n[0].slice(2):n[0].slice(1)):n[0];'})}
c.lv=has('/*AMGI-LV*/')?1:0;c.bio=has('/*AMGI-BIO*/')?1:0;c.geo=has('/*AMGI-GEO*/')?1:0;
c.order=(v.indexOf('/*AMGI-XS*/')>v.indexOf('/*AMGI-BIO*/')&&v.indexOf('/*AMGI-XS*/')>v.indexOf('/*AMGI-GEO*/'))?1:0;
return JSON.stringify({c,len:v.length,apply:(window.__ok=v,1)});})()
""" % (json.dumps(block, ensure_ascii=True), json.dumps(TQ), H, H, TQRE, RX, RX)
open(TS + 'apply_xs.js', 'w').write(apply)
print(len(block), len(apply))

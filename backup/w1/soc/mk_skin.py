"""고2 사회와 문화 → 저장소 루트 데이터(tqd_Y1/Y2.js, sdx_soc.js) + 스킨 블록(soc_block.js) + 적용 스크립트(apply_soc.js)
사용: python3 mk_skin.py data      (루트 데이터 파일 만들기)
      python3 mk_skin.py skin HASH (커밋 해시로 스킨 블록·적용 스크립트 만들기)"""
import json, sys, os, shutil
E = os.path.dirname(os.path.abspath(__file__)) + '/'
ROOT = os.path.abspath(E + '../../../') + '/'
TS = ROOT + 'backup/w1/tskin/'
KEYS = ['Y1', 'Y2']
TT = {'Y1': '고2 사회와 문화 1학기 1회고사 (Ⅰ 사회현상의 이해와 탐구 · Ⅱ 사회 구조와 사회 변동)',
      'Y2': '고2 사회와 문화 1학기 2회고사 (Ⅲ 일상 문화와 문화 변동 · Ⅳ 사회 불평등과 사회 복지)'}
EX = {'Y1': '1-1', 'Y2': '1-2'}
RX = '^Y[12]$'

if sys.argv[1] == 'data':
    SDX = {}; LYX = {}; FIG = {}
    for k in KEYS:
        shutil.copy(E + f'tqd_{k}.js', ROOT + f'tqd_{k}.js')
        d = json.load(open(E + f'sdx_{k}.json'))
        SDX[k] = {'notes': d['notes'], 'qs': d['qs']}; LYX.update(d['lyx'])
        s = open(E + f'efig_{k}.js').read()
        FIG.update(json.loads(s[s.index('Object.assign(EFIG,') + 19:s.rindex(');')].replace('<\\/', '</')))
    out = 'window.SDX=window.SDX||{};window.LYX=window.LYX||{};window.EFIG=window.EFIG||{};Object.assign(SDX,%s);Object.assign(LYX,%s);Object.assign(EFIG,%s);' % tuple(json.dumps(x, ensure_ascii=False) for x in (SDX, LYX, FIG))
    open(ROOT + 'sdx_soc.js', 'w').write(out.replace('</', '<\\/'))
    print({k: len(v['notes']) for k, v in SDX.items()}, len(LYX), len(FIG))
    sys.exit()

H = sys.argv[2]
CDN = 'https://cdn.jsdelivr.net/gh/Leo-zzang/amgissam-data@%s/' % H
C = []
for k in KEYS:
    d = json.load(open(E + f'sdx_{k}.json'))
    eps = [{'n': uid, 'lab': uid[1:], 'u': lab.split(' ', 1)[0], 't': lab.split(' ', 1)[1], 'd': '', 'img': None, 'url': None} for uid, lab in d['units']]
    C.append("C.%s={g:'고2',name:'사회와 문화',short:'고2 · 사회와 문화',title:%s,total:%d,nosong:1,eps:%s};" % (k, json.dumps(TT[k], ensure_ascii=False), len(eps), json.dumps(eps, ensure_ascii=False)))
FIGJS = r"""var st=document.createElement('style');st.textContent='#amgi-home details.nt .nb li.efig{list-style:none;background:#fff!important;border:1px solid #d9cfb8;border-radius:10px;padding:8px!important;margin:8px 0!important;text-align:center}#amgi-home details.nt .nb li.efig *{line-height:1.4!important}#amgi-home details.nt .nb li.efig svg{max-width:100%;height:auto;display:block;margin:0 auto}#amgi-home details.nt .nb li.efig .cap{font-size:12.5px;color:#555;margin-top:4px}#amgi-home .fig .hfig{font-size:16px!important;line-height:1.55!important}#amgi-home .fig .hfig *{max-width:none}#amgi-home li.efig .hfig{font-size:15px!important}@media(max-width:640px){#amgi-home .wrap{padding:0 1px!important}#amgi-home .panel{padding-left:1px!important;padding-right:1px!important}#amgi-home .qc{padding:10px 6px 12px!important}#amgi-home .qc .fig{margin-left:-2px;margin-right:-2px}#amgi-home .qc .qt{margin-left:0!important;margin-right:0!important}#amgi-home details.nt .nb{padding-left:6px!important;padding-right:6px!important}#amgi-home .qc .op{gap:5px!important;margin-top:6px!important}#amgi-home .qc .op>button{padding:5px 9px!important;line-height:1.4!important;min-height:0!important;margin:0!important}}#amgi-home .op.op3,#amgi-home .qopts.op3{display:grid!important;grid-template-columns:repeat(6,minmax(0,1fr))!important;gap:5px!important}#amgi-home .op.op3>*,#amgi-home .qopts.op3>*{grid-column:span 2;margin:0!important}';document.head.appendChild(st);function addFig(){try{if(typeof cur==='undefined'||!/RX/.test(cur)||!window.SDX||!SDX[cur]||!window.EFIG)return;var p=document.getElementById('pnote');if(!p)return;var ds=p.querySelectorAll('details.nt');var N=SDX[cur].notes; ds.forEach(function(d,i){if(d.dataset.efig||!N[i])return;d.dataset.efig=1;var F=EFIG[N[i][0]]||[];var lis=[].slice.call(d.querySelectorAll('.nb li'));  F.forEach(function(f){var key=String(f[0]).replace(/^▶\s*/,'').trim();var at=lis.filter(function(li){return li.textContent.replace(/^▶\s*/,'').trim().indexOf(key)===0})[0];var x=document.createElement('li');x.className='efig';x.innerHTML=f[1]+'<div class="cap">'+(f[2]||'')+'</div>';if(at){var nx=at.nextElementSibling;while(nx&&!/^▶/.test(nx.textContent.trim())&&nx.className!=='efig')nx=nx.nextElementSibling;at.parentNode.insertBefore(x,nx||null)}else if(lis[0])lis[0].parentNode.appendChild(x)})})}catch(e){console.log('amgi soc fig',e)}}var po=document.getElementById('pnote');if(po&&window.MutationObserver)new MutationObserver(function(){addFig()}).observe(po,{childList:true});function op3(){try{document.querySelectorAll('#amgi-home .op:not([data-o3]),#amgi-home .qopts:not([data-o3])').forEach(function(o){var b=[].slice.call(o.children).filter(function(x){return x.tagName==='BUTTON'||/\bopt\b/.test(x.className)});if(!b.length)return;o.dataset.o3=1;if(b.length===5&&b.every(function(x){return x.textContent.replace(/\s+/g,' ').trim().length<=12}))o.classList.add('op3')})}catch(e){}}var hm=document.getElementById('amgi-home');var o3t;if(hm&&window.MutationObserver)new MutationObserver(function(){clearTimeout(o3t);o3t=setTimeout(op3,60)}).observe(hm,{childList:true,subtree:true});op3();""".replace('RX', RX)
block = "/*AMGI-SOC*/(function(){try{" + ''.join(C) + "DATA['고2']=DATA['고2']||{};var g=DATA['고2'];" + ''.join("g['%s']=g['%s']||{};g['%s']['사회와 문화']=['%s'];" % (EX[k], EX[k], EX[k], k) for k in KEYS) + "if(typeof GRADES!=='undefined'&&GRADES.indexOf('고2')<0)GRADES.push('고2');" + FIGJS + "}catch(e){console.log('amgi SOC',e)}})();\n"
open(TS + 'soc_block.js', 'w').write(block)
TQ = ",".join("%s:'%stqd_%s.js'" % (k, CDN, k) for k in KEYS)
TQRE = ",".join("%s:'[^']*tqd_%s\\.js'" % (k, k) for k in KEYS)
apply = """(()=>{const EB=%s;const TQS=%s;
const m=monaco.editor.getModels()[0];let v=m.getValue();window.__bakSOC=v;const c={};
const has=s=>v.indexOf(s)>=0;
const b0=v.match(/<button type="button" class="soon" disabled><i>High 2<\\/i><b>고2<\\/b><\\/button>/);c.btn=b0?1:(has('data-hg="고2"')?2:0);if(b0)v=v.replace(b0[0],'<button type="button" data-hg="고2"><i>High 2</i><b>고2</b></button>');
c.sdx=0;if(!has('/sdx_soc.js')){v=v.replace(/<script[^>]*amgissam-data@[0-9a-f]{40}\\/sdx_eth\\.js[^>]*><\\/script>/,t=>{c.sdx=1;return t+'\\n'+t.replace(/@[0-9a-f]{40}\\/sdx_eth\\.js(\\?[^"']*)?/,'@%s/sdx_soc.js')})}else{v=v.replace(/amgissam-data@[0-9a-f]{40}\\/sdx_soc\\.js/,'amgissam-data@%s/sdx_soc.js');c.sdx=2}
c.tq=0;if(!has('/tqd_Y1.js')){v=v.replace('const TQ={',()=>{c.tq=1;return 'const TQ={'+TQS+','})}else{v=v.replace(/%s/,()=>{c.tq=2;return TQS})}
c.blk=0;if(has('/*AMGI-SOC*/')){v=v.replace(/\\/\\*AMGI-SOC\\*\\/.*\\n/,()=>{c.blk=2;return EB})}else if(has('/*AMGI-HOOK*/')){v=v.replace('/*AMGI-HOOK*/',()=>{c.blk=1;return EB+'/*AMGI-HOOK*/'})}
c.lab=0;if(has("cur==='W'||cur==='H'||")&&!has("cur==='H'||/%s/.test(cur)")){v=v.split("cur==='W'||cur==='H'||").join("cur==='W'||cur==='H'||/%s/.test(cur)||");c.lab=1}
return JSON.stringify({c,len:v.length,apply:(window.__ok=v,1)});})()
""" % (json.dumps(block, ensure_ascii=True), json.dumps(TQ), H, H, TQRE, RX, RX)
open(TS + 'apply_soc.js', 'w').write(apply)
print(len(block), len(apply))

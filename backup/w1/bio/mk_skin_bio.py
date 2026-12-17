"""고3 생명과학 → 저장소 루트 데이터(tqd_LS1/LS2.js, sdx_bio.js) + 스킨 블록(bio_block.js) + 적용 스크립트(apply_bio.js)
사용: python3 mk_skin.py data      (루트 데이터 파일 만들기)
      python3 mk_skin.py skin HASH (커밋 해시로 스킨 블록·적용 스크립트 만들기)"""
import json, sys, os, shutil
E = os.path.dirname(os.path.abspath(__file__)) + '/'
ROOT = os.path.abspath(E + '../../../') + '/'
TS = ROOT + 'backup/w1/tskin/'
KEYS = ['LS1', 'LS2']
TT = {'LS1': '고3 생명과학 1학기 1회고사 (Ⅰ 생명 시스템의 구성 · Ⅱ-1 신경계와 항상성)',
      'LS2': '고3 생명과학 1학기 2회고사 (Ⅱ-2 방어 작용 · Ⅲ 생명의 연속성과 다양성)'}
EX = {'LS1': '1-1', 'LS2': '1-2'}
RX = '^LS[12]$'

if sys.argv[1] == 'data':
    SDX = {}; LYX = {}; FIG = {}
    for k in KEYS:
        shutil.copy(E + f'tqd_{k}.js', ROOT + f'tqd_{k}.js')
        d = json.load(open(E + f'sdx_{k}.json'))
        SDX[k] = {'notes': d['notes'], 'qs': d['qs']}; LYX.update(d['lyx'])
        s = open(E + f'efig_{k}.js').read()
        FIG.update(json.loads(s[s.index('Object.assign(EFIG,') + 19:s.rindex(');')].replace('<\\/', '</')))
    out = 'window.SDX=window.SDX||{};window.LYX=window.LYX||{};window.EFIG=window.EFIG||{};Object.assign(SDX,%s);Object.assign(LYX,%s);Object.assign(EFIG,%s);' % tuple(json.dumps(x, ensure_ascii=False) for x in (SDX, LYX, FIG))
    open(ROOT + 'sdx_bio.js', 'w').write(out.replace('</', '<\\/'))
    print({k: len(v['notes']) for k, v in SDX.items()}, len(LYX), len(FIG))
    sys.exit()

H = sys.argv[2]
CDN = 'https://cdn.jsdelivr.net/gh/Leo-zzang/amgissam-data@%s/' % H
C = []
for k in KEYS:
    d = json.load(open(E + f'sdx_{k}.json'))
    eps = [{'n': uid, 'lab': uid[2:], 'u': lab.split(' ', 1)[0], 't': lab.split(' ', 1)[1], 'd': '', 'img': None, 'url': None} for uid, lab in d['units']]
    C.append("C.%s={g:'고3',name:'생명과학',short:'고3 · 생명과학',title:%s,total:%d,nosong:1,eps:%s};" % (k, json.dumps(TT[k], ensure_ascii=False), len(eps), json.dumps(eps, ensure_ascii=False)))
FIGJS = r"""var st=document.createElement('style');st.textContent='#amgi-home details.nt .nb li.efig{list-style:none;background:#fff!important;border:1px solid #d9cfb8;border-radius:10px;padding:8px!important;margin:8px 0!important;text-align:center}#amgi-home details.nt .nb li.efig *{line-height:1.4!important}#amgi-home details.nt .nb li.efig svg{max-width:100%;height:auto;display:block;margin:0 auto}#amgi-home details.nt .nb li.efig .cap{font-size:12.5px;color:#555;margin-top:4px}';document.head.appendChild(st);function addFig(){try{if(typeof cur==='undefined'||!/RX/.test(cur)||!window.SDX||!SDX[cur]||!window.EFIG)return;var p=document.getElementById('pnote');if(!p)return;var ds=p.querySelectorAll('details.nt');var N=SDX[cur].notes; ds.forEach(function(d,i){if(d.dataset.efig||!N[i])return;d.dataset.efig=1;var F=EFIG[N[i][0]]||[];var lis=[].slice.call(d.querySelectorAll('.nb li'));  F.forEach(function(f){var key=String(f[0]).replace(/^▶\s*/,'').trim();var at=lis.filter(function(li){return li.textContent.replace(/^▶\s*/,'').trim().indexOf(key)===0})[0];var x=document.createElement('li');x.className='efig';x.innerHTML=f[1]+'<div class="cap">'+(f[2]||'')+'</div>';if(at){var nx=at.nextElementSibling;while(nx&&!/^▶/.test(nx.textContent.trim())&&nx.className!=='efig')nx=nx.nextElementSibling;at.parentNode.insertBefore(x,nx||null)}else if(lis[0])lis[0].parentNode.appendChild(x)})})}catch(e){console.log('amgi bio fig',e)}}var po=document.getElementById('pnote');if(po&&window.MutationObserver)new MutationObserver(function(){addFig()}).observe(po,{childList:true});""".replace('RX', RX)
block = "/*AMGI-BIO*/(function(){try{" + ''.join(C) + "DATA['고3']=DATA['고3']||{};var g=DATA['고3'];" + ''.join("g['%s']=g['%s']||{};g['%s']['생명과학']=['%s'];" % (EX[k], EX[k], EX[k], k) for k in KEYS) + "if(typeof GRADES!=='undefined'&&GRADES.indexOf('고3')<0)GRADES.push('고3');" + FIGJS + "}catch(e){console.log('amgi BIO',e)}})();\n"
open(TS + 'bio_block.js', 'w').write(block)
TQ = ",".join("%s:'%stqd_%s.js'" % (k, CDN, k) for k in KEYS)
TQRE = ",".join("%s:'[^']*tqd_%s\\.js'" % (k, k) for k in KEYS)
apply = """(()=>{const EB=%s;const TQS=%s;
const m=monaco.editor.getModels()[0];let v=m.getValue();window.__bakBIO=v;const c={};
const has=s=>v.indexOf(s)>=0;
const b0=v.match(/<button type="button" class="soon" disabled><i>High 3<\\/i><b>고3<\\/b><\\/button>/);c.btn=b0?1:(has('data-hg="고3"')?2:0);if(b0)v=v.replace(b0[0],'<button type="button" data-hg="고3"><i>High 3</i><b>고3</b></button>');
c.sdx=0;if(!has('/sdx_bio.js')){v=v.replace(/<script[^>]*amgissam-data@[0-9a-f]{40}\\/sdx8\\.js[^>]*><\\/script>/,t=>{c.sdx=1;return t+'\\n'+t.replace(/@[0-9a-f]{40}\\/sdx8\\.js(\\?[^"']*)?/,'@%s/sdx_bio.js')})}else{v=v.replace(/amgissam-data@[0-9a-f]{40}\\/sdx_bio\\.js/,'amgissam-data@%s/sdx_bio.js');c.sdx=2}
c.tq=0;if(!has('/tqd_LS1.js')){v=v.replace('const TQ={',()=>{c.tq=1;return 'const TQ={'+TQS+','})}else{v=v.replace(/%s/,()=>{c.tq=2;return TQS})}
c.blk=0;if(has('/*AMGI-BIO*/')){v=v.replace(/\\/\\*AMGI-BIO\\*\\/.*\\n/,()=>{c.blk=2;return EB})}else if(has('/*AMGI-HOOK*/')){v=v.replace('/*AMGI-HOOK*/',()=>{c.blk=1;return EB+'/*AMGI-HOOK*/'})}
c.lab=0;if(!has("||/%s/.test(cur))")){v=v.replace(/cur==='W'\\|\\|cur==='H'((\\|\\|\\/[^\\/]+\\/\\.test\\(cur\\))*)\\)/,(t,g)=>{c.lab++;return "cur==='W'||cur==='H'"+g+"||/%s/.test(cur))"})}else c.lab=2;
return JSON.stringify({c,len:v.length,apply:(window.__ok=v,1)});})()
""" % (json.dumps(block, ensure_ascii=True), json.dumps(TQ), H, H, TQRE, RX, RX)
open(TS + 'apply_bio.js', 'w').write(apply)
print(len(block), len(apply))

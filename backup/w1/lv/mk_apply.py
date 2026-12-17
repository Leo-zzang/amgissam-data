"""스킨 적용 스크립트 만들기: python3 mk_apply.py <데이터커밋해시> → ../tskin/apply_lv.js
편집 탭에서 실행 → window.__lvc 확인 → monaco.editor.getModels()[0].setValue(window.__ok) → 적용. 백업 window.__bakLV"""
import sys, json, os
H = sys.argv[1]; B = os.path.dirname(os.path.abspath(__file__))
blk = open(f'{B}/lv_block.js').read().strip()
FILES = sys.argv[2:] or ['tqd_E1.js', 'plus_block.js']
js = """(()=>{const LB=%s;const H=%s;const F=%s;
const m=monaco.editor.getModels()[0];let v=m.getValue();window.__bakLV=v;const c={};
if(v.indexOf('/*AMGI-LV*/')>=0){const i=v.indexOf('/*AMGI-LV*/'),j=v.indexOf('}catch(e){console.log(\\'amgi lv\\',e)}})();',i);v=v.slice(0,i)+LB+v.slice(j+'}catch(e){console.log(\\'amgi lv\\',e)}})();'.length);c.lv=2}
else{c.lv=0;v=v.replace('/*AMGI-TQ3*/',()=>{c.lv=1;return LB+'\\n/*AMGI-TQ3*/'})}
c.tn=0;v=v.replace(/TN=\\{b:'[^']*',e:'[^']*',h:'[^']*'\\}/,()=>{c.tn++;return "TN={b:'자나기',e:'만틀기',h:'고기'}"});
c.txt=0;v=v.split('기본·예상기출·심화에서').join('자나기·만틀기·고기에서');c.txt=(v.match(/자나기·만틀기·고기에서/g)||[]).length;
F.forEach(f=>{const re=new RegExp('amgissam-data@[0-9a-f]{40}/'+f.replace('.','\\\\.'),'g');c[f]=(v.match(re)||[]).length;v=v.replace(re,'amgissam-data@'+H+'/'+f)});
window.__ok=v;window.__lvc=c;return c})()""" % (json.dumps(blk, ensure_ascii=True), json.dumps(H), json.dumps(FILES))
open(f'{B}/../tskin/apply_lv.js', 'w').write(js)
print('ok', len(js))

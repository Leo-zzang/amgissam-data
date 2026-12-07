
/*AMGI-SPLIT*/(function(){try{const sp=(k,nk,f)=>{const s=SD[k];if(!s)return;SD[nk]={notes:s.notes.filter(n=>f(n[0])),qs:s.qs.filter(q=>f(q[0]))};};
sp('c','c1',x=>x<='c06');sp('c','c2',x=>x>'c06');sp('o','o1',x=>x<='o08');sp('o','o2',x=>x>'o08');
const mk=(k,nk,f,t)=>{if(!C[k])return;C[nk]=Object.assign({},C[k],{title:t,eps:C[k].eps.filter(e=>f(e.n))});C[nk].total=C[nk].eps.length;};
mk('c','c1',x=>x<='c06','고1 통합과학2 2학기 1회고사');mk('c','c2',x=>x>'c06','고1 통합과학2 2학기 2회고사');
mk('o','o1',x=>x<='o08','고1 통합사회2 2학기 1회고사');mk('o','o2',x=>x>'o08','고1 통합사회2 2학기 2회고사');
DATA['고1']['2-1']=Object.assign(DATA['고1']['2-1']||{},{'통합사회':['o1'],'통합과학':['c1']});
DATA['고1']['2-2']['통합사회']=['o2'];DATA['고1']['2-2']['통합과학']=['c2'];}catch(e){console.log('amgi split',e)}})();
const HARD={c1:'hard_c1.html',c2:'hard_c2.html',o2:'hard_o2.html',o1:''};

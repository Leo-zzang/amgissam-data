"""고정 보기(숫자·ㄱㄴㄷ 조합·fix=True) 문제의 정답이 ①에 몰리지 않도록 보기 순서를 정리."""
import re, zlib
CIR='①②③④⑤'
def _remap(ex, mp):
    return ''.join(CIR[mp[CIR.index(c)]] if c in CIR else c for c in ex)
def _num(s):
    m=re.match(r'^\s*약?\s*([−\-]?\d+(?:\.\d+)?)(?:/(\d+))?', s.replace('−','-'))
    if not m: return None
    v=float(m.group(1)); 
    if m.group(2): v/=float(m.group(2))
    return v
def _isfixed(q):
    o=q['o'][0]
    return q.get('fix') or o[:1] in 'ㄱ㉠㉡㉢㉣㉤갑을병정무(' or re.match(r'^[\d.,/²⁰¹²³⁴⁵⁶⁷⁸⁹⁻ ]+[^\s]{0,4}$', o)
ORD='갑을병정무㉠㉡㉢㉣㉤ABCDE'
def ordered(o):
    return all(re.fullmatch(r'[갑을병정무㉠㉡㉢㉣㉤ABCDE](, [갑을병정무㉠㉡㉢㉣㉤ABCDE])*', x) for x in o)
def okey(x):
    p=x.split(', '); return (len(p),[ORD.index(c) for c in p])
def arrange(Q):
    for q in Q:
        if not q.get('o') or not _isfixed(q): continue
        o=q['o']; ans=o[q['a']-1]
        if all(x in CIR for x in o):
            new=sorted(o,key=CIR.index)
        elif all(x[:1] in 'ㄱㄴㄷㄹ' for x in o):
            new=sorted(o,key=lambda x:(len(x.split(',')),x))
        elif ordered(o):
            new=sorted(o,key=okey)
        elif all(_num(x) is not None for x in o):
            new=sorted(o,key=_num)
        else:
            h=zlib.crc32(q['q'].encode())%5
            new=o[:]; 
            # 정답을 h번 자리로 회전
            sh=(h-(q['a']-1))%5; new=[None]*5
            for i,x in enumerate(o): new[(i+sh)%5]=x
        mp={i:new.index(o[i]) for i in range(5)}
        q['o']=new; q['a']=new.index(ans)+1; q['ex']=_remap(q['ex'],mp)
        q['fix']=True
    return Q

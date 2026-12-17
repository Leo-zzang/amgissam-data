"""지구과학 예전 단원(Z08~Z14)을 새 단원으로 나누는 기준."""
import re
FOLD = r'습곡|배사|향사|절리|정단층|역단층|열곡|상반|두 단층|어느 단층|휘어진'
ABS = r'반감기|방사성|모원소|자원소|절대 연령|붕괴|탄소-14'
KOR = r'국가지질공원|지질공원|한반도|석회 동굴|제주도와 울릉도|경상도'
META = r'변성|엽리|대리암|혼펠스|규암|편마암|편암|점판암|슬레이트'
ECL = r'일식|월식|본그림자|금환|달의 위치|삭과 망'
EXO = r'외계 행성|생명 가능|시선 속도|식 현상|중력 렌즈'
GAL = r'우리은하|허블의 (은하 )?분류|타원 은하|나선 은하|불규칙|특이 은하|퀘이사|세이퍼트|전파 은하|회전 곡선|성간 물질|은하 \(가\)|구상 성단|나선팔'
def qo(q): return q['q'] + ' ' + ' '.join(q.get('o', []))
def tx(q): return qo(q) + ' ' + ' '.join(q.get('ex', []) or q.get('ans', []))
def z10_fold(q): return bool(re.search(FOLD, q['q'])) and not re.search('생성 순서|지질 단면|일어난 사건', q['q'])
def z11(q):
    if re.search(ABS, tx(q)): return 'F'
    if re.search(KOR, qo(q)): return 'J'
    return 'H'
def z09_meta(q): return bool(re.search(META, qo(q)))
def z12_ecl(q): return bool(re.search(ECL, qo(q)))
def z13(q):
    s = q['q']
    if re.search(EXO, qo(q)): return 'X'
    if '진화' in s: return 'O'
    if 'H-R' in s: return 'N'
    if re.search(r'핵융합|내부 구조|주계열 단계에 머무|적색 거성으로|초신성|철보다|중심핵|머무는 시간|크기를 일정', qo(q)): return 'O'
    return 'M'
def z14_gal(q): return bool(re.search(GAL, qo(q)))

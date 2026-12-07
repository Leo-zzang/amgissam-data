"""단원별 검색용 블로그 글 (2026-12-06): 요점 일부 + 예상문제 3개(정답·해설) + 홈페이지 연결"""
import json, html, re, random
E = html.escape
t = open('/home/claude/w1/tskin/sdx8.js').read().split('\n')
SDX = json.loads(t[0][len('window.SDX='):].rstrip(';'))
def tqd(path, key):
    s = open(path).read(); s = s[s.index('=', s.index(f'TQD["{key}"]')) + 1:].rstrip().rstrip(';')
    return json.loads(s.replace('<\\/', '</'))
TS = tqd('/home/claude/w1/tskin/tqd_S2.js', 'S'); TM = tqd('/home/claude/w1/tskin/tqd_M2.js', 'M')
YT = 'https://www.youtube.com/channel/UC4mAzED9DfkNf0IiysvZK6A'
CIR = '①②③④⑤'
def site(camp): return f'https://www.amgissam.com/?utm_source=tistory&utm_medium=post&utm_campaign={camp}'
def clean_ex(ex):
    ex = ex.split('<b>[해설 그림]</b>')[0]
    ex = re.sub(r'<table.*?</table>', '', ex, flags=re.S)
    ex = re.sub(r'<[^>]+>', '', ex)
    keep = [l for l in ex.split('\n') if l.strip() and not l.startswith('[핵심]') and not l.startswith('[함정')]
    return '<br>'.join(E(l) for l in keep[:9])
def qblock(qs, fig=False):
    h = []
    for k, q in enumerate(qs, 1):
        extra = q.get('extra', '') if fig else ''
        box = q.get('box', '')
        h.append(f'<p><b>{k}.</b> {q["q"]}</p>{box}{extra}<p>' + '<br>'.join(f'{CIR[j]} {E(o)}' for j, o in enumerate(q['o'])) + '</p>')
    h.append('<details><summary><b>👉 정답과 해설 보기 (눌러서 펼치기)</b></summary>' + ''.join(f'<p><b>{k}번</b><br>{clean_ex(q["ex"])}</p>' for k, q in enumerate(qs, 1)) + '</details>')
    return '\n'.join(h)
def pick(T, units, n=3, tier='e', fig_ok=False):
    out = []
    for u in units:
        c = [q for q in T['D'] if q['u'] == u and q['t'] == tier and q.get('o') and len(q['q']) < 160 and ('그림' not in q['q'] or (q.get('extra') and fig_ok))]
        if c: out.append(c[len(c) // 2])
        if len(out) == n: break
    return out
def notes(course, keys, per=6):
    h = []
    for n in SDX[course]['notes']:
        if n[0] not in keys: continue
        pts = [p for p in n[3] if not p.startswith('▶')][:per]
        h.append(f'<h4>{E(n[1])}</h4><p>흐름: {E(n[2])}</p><ul>' + ''.join(f'<li>{E(p)}</li>' for p in pts) + '</ul>')
    return '\n'.join(h)
def tail(path, camp):
    return (f'<h3>👉 단원별 40문제(기본·예상기출·심화) · 빈칸 채우기 · 오답노트는 홈페이지에서 무료로!</h3>'
            f'<p><a href="{site(camp)}"><b>www.amgissam.com</b></a><br>({E(path)})<br>틀린 문제는 오답노트에 자동 저장되고, 매일 바뀌는 <b>오늘의 10문제</b>도 있어요.</p>'
            f'<h3>🎵 노래로 외우는 암기송은 유튜브 암기쌤에서</h3><p><a href="{YT}">{YT}</a></p><p>시험 잘 보세요! 친구들에게도 공유해 주세요 🙌</p>')
HEAD = '<p>안녕하세요, 노래로 외우는 암기과목 <b>암기쌤</b>입니다 😊<br>{}</p>'
P = []
# 1. 중2 과학 Ⅶ 전기와 자기
K = ['S06', 'S07', 'S08', 'S09']
P.append(dict(title='중2 과학 Ⅶ 전기와 자기 요약정리 + 예상기출문제 (2학기 기말·2회고사)',
 html=HEAD.format('중2 과학 2학기 기말(2회고사) <b>Ⅶ 전기와 자기</b> 단원을 시험에 나오는 것만 골라 정리했어요. 마찰 전기, 옴의 법칙, 전력, 자기장까지 한 번에!')
 + '<h3>📚 소단원</h3><ul>' + ''.join(f'<li>{E(n[1])}</li>' for n in SDX['S']['notes'] if n[0] in K) + '</ul>'
 + '<h3>✏️ 핵심 요점정리</h3>' + notes('S', K)
 + '<h3>📝 예상기출문제 맛보기</h3>' + qblock(pick(TS, K, 3)) + tail('중2 → 2학기 2회고사 → 과학', 'sci2_elec'),
 tags=['중2과학', '전기와자기', '옴의법칙', '중2과학요약', '2학기기말', '암기쌤']))
K = ['S10', 'S11', 'S12']
P.append(dict(title='중2 과학 Ⅷ 별과 우주 요약정리 + 예상기출문제 (연주 시차·등급·은하)',
 html=HEAD.format('중2 과학 2학기 기말(2회고사) <b>Ⅷ 별과 우주</b> 단원 핵심 정리예요. 연주 시차, 겉보기 등급과 절대 등급, 별의 색과 온도, 우리은하까지!')
 + '<h3>📚 소단원</h3><ul>' + ''.join(f'<li>{E(n[1])}</li>' for n in SDX['S']['notes'] if n[0] in K) + '</ul>'
 + '<h3>✏️ 핵심 요점정리</h3>' + notes('S', K)
 + '<h3>📝 예상기출문제 맛보기</h3>' + qblock(pick(TS, K, 3)) + tail('중2 → 2학기 2회고사 → 과학', 'sci2_star'),
 tags=['중2과학', '별과우주', '연주시차', '겉보기등급', '2학기기말', '암기쌤']))
K = ['M01', 'M02', 'M03', 'M04', 'M05', 'M06']
P.append(dict(title='중2 수학 2학기 기말 닮음·피타고라스 정리·확률 핵심정리 + 예상문제 (무료)',
 html=HEAD.format('중2 수학 2학기 기말(2회고사) 범위인 <b>평행선과 선분의 길이의 비, 무게중심, 닮음의 활용, 피타고라스 정리, 경우의 수, 확률</b>을 정리했어요. 홈페이지 문제에는 그림과 보조선 해설이 있어요.')
 + '<h3>📚 시험 범위</h3><ul>' + ''.join(f'<li>{E(u[1])}</li>' for u in TM['units']) + '</ul><p>※ 학교마다 범위가 다를 수 있으니 꼭 학교 공지를 확인하세요.</p>'
 + '<h3>✏️ 꼭 외울 공식</h3>' + notes('M', K, per=4)
 + '<h3>📝 예상문제 맛보기</h3>' + qblock(pick(TM, ['M03', 'M05', 'M06'], 3)) + tail('중2 → 2학기 2회고사 → 수학', 'math2'),
 tags=['중2수학', '도형의닮음', '피타고라스정리', '확률', '2학기기말', '암기쌤']))
json.dump(P, open('/home/claude/w1/tskin/posts/batch2.json', 'w'), ensure_ascii=False)
open('/tmp/post2.html', 'w').write('<meta charset=utf-8><style>body{font-family:sans-serif;max-width:760px;margin:20px auto;line-height:1.6}</style>' + ''.join(f"<h1 style='border-top:3px solid #333'>{p['title']}</h1>{p['html']}" for p in P))
for p in P: print(p['title'], len(p['html']))

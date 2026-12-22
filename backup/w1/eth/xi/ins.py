# 자이스토리 참고 보강 문항을 단원 파일 Q 목록 끝에 붙이는 도구 (한 번만 붙도록 표시)
import sys, os
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
def ins(f, qtext, tag):
    s = open(P + f).read()
    mark = f'# XI-{tag}'
    if mark in s: print('skip', f, tag); return
    i = s.rfind('\n]\n', 0, s.index('NFIG = ['))
    s = s[:i] + '\n' + mark + '\n' + qtext.strip('\n') + s[i:]
    open(P + f, 'w').write(s); print('ok', f, tag)

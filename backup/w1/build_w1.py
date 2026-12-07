import json, re, sys, subprocess
sys.path.insert(0, '/home/claude/v01'); sys.path.insert(0, '/home/claude/m2'); sys.path.insert(0, '/home/claude/w1')
from align import align
from build_m2 import norm
W = '/home/claude/w1'

def dur(k):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'{W}/aud/s{k}.mp3']))

def build(k, songs_json, title):
    S = {s['k']: s for s in json.load(open(f'{W}/{songs_json}'))}[k]
    D_ = dur(k)
    disp = S['disp']
    sung = [l for l in S['sung'].split('\n') if l.strip() and not l.startswith('[')]
    assert len(sung) == len(disp), (len(sung), len(disp))
    chunks = []
    for c in json.load(open(f'{W}/asr/{k}.json')):
        a, b = c['timestamp']
        chunks.append({'timestamp': [a, b], 'text': norm(c['text'])})
    tim = [list(x) for x in align(sung, chunks, D_)]
    for i in range(len(tim) - 1):
        if tim[i][1] > tim[i + 1][0]: tim[i][1] = tim[i + 1][0]
    tim[-1][1] = max(tim[-1][1], min(D_ - 0.5, tim[-1][0] + 7))
    lines = [dict(t0=a, t1=b, text=re.sub(r'^\(아재개그 타임!\)\s*', '', disp[i])) for i, (a, b, c) in enumerate(tim)]
    mod = __import__(f'scn{k}')
    scenes = []
    for n, (li, im, t, cl, gag, fun) in enumerate(mod.SC):
        t0 = 0 if n == 0 else round(max(0, lines[li]['t0'] - 0.3), 2)
        sc = dict(t0=t0, img=f'img/w1_{k}_{im:02d}.png', yr='', card=dict(t=t, l=cl))
        m = re.match(r'^(\d{4})\s+(.*)$', t)
        if m: sc['yr'] = m.group(1); sc['card']['t'] = m.group(2)
        if gag: sc['gag'] = gag
        if fun: sc['fun'] = fun
        scenes.append(sc)
    for n in range(1, len(scenes)):
        if scenes[n]['t0'] < scenes[n - 1]['t0'] + 4: scenes[n]['t0'] = round(scenes[n - 1]['t0'] + 4, 2)
    first = tim[0][0]
    C = dict(dur=D_, tag=f'암기쌤 · 중2 역사① 세계사 2학기 {k}', kicker=f'중2 역사① 세계사 · 2학기 {k}', title=title,
             introEnd=min(5.0, max(2.5, first - 0.3)), scenes=scenes, lines=lines)
    json.dump(C, open(f'{W}/cfg{k}.json', 'w'), ensure_ascii=False, indent=1)
    low = [i for i, (_, _, c) in enumerate(tim) if c < 0.35]
    print(k, round(D_, 1), 'lines', len(lines), 'low', len(low), low, 'first', round(first, 1))
    for i, l in enumerate(lines): print(i, round(l['t0'], 1), round(l['t1'], 1), l['text'][:24])

if __name__ == '__main__':
    build(sys.argv[1], sys.argv[2], sys.argv[3])

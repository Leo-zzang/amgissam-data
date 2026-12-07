import json,re,sys,subprocess
sys.path.insert(0,'/home/claude/v01');sys.path.insert(0,'/home/claude/m2')
from align import align
from build_m2 import norm
def dur(k): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'aud/s{k}.mp3']))
def chunks(k):
    C=[]
    for fn,mul in [('asr/good_part1.txt',40),('asr/good_part2.txt',None)]:
        try: L=open(fn).read().split('\n')
        except: continue
        for l in L:
            if not l or l[0]=='#': continue
            p,a,b,t=l.split(' ',3)
            kk=p[1:3]
            if kk!=k: continue
            off=int(p[4:])*40 if p[0]=='p' else int(p[4:])
            C.append({'timestamp':[off+float(a),off+float(b)],'text':norm(t)})
    return sorted(C,key=lambda c:c['timestamp'][0])
def lines(k):
    S={s['k']:s for s in json.load(open('s04_08.json'))}[k]
    sung=[l for l in S['sung'].split('\n') if l.strip() and not l.startswith('[')]
    disp=[re.sub(r'^\(아재개그 타임!\)\s*','',d) for d in S['disp']]
    return sung,disp
if __name__=='__main__':
    for k in sys.argv[1:]:
        sung,disp=lines(k);D=dur(k)
        tim=align(sung,chunks(k),D)
        for i,(a,b,c) in enumerate(tim): print(k,i,a,b,c,disp[i][:22])

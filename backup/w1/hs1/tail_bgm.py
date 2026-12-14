# 12-14 형님: 끝 문구·직업탐방 카드 구간에 음악이 없어 이상함 → 가사 없는 가장 긴 간주 구간을 이어 붙여 배경음악으로 깔기
import json,subprocess,sys
def R(*a): subprocess.run(['ffmpeg','-y','-loglevel','error',*a],check=True)
def build(k,need):
    C=json.load(open(f'cfg{k}.json'));L=C['lines'][:-1]
    g=max(((L[i+1]['t0']-L[i]['t1'],L[i]['t1'],L[i+1]['t0']) for i in range(len(L)-1)))
    a,b=g[1]+0.35,g[2]+0.05; d=b-a; X=min(1.0,d/4)
    R('-i',f'aud/s{k}.mp3','-af',f'atrim={a}:{b},asetpts=PTS-STARTPTS','-ar','44100','-ac','2','/tmp/g.wav')
    n=1;tot=d
    while tot<need+1: n+=1;tot+=d-X
    ins=[];fc=[]
    for i in range(n): ins+=['-i','/tmp/g.wav']
    prev='0:a'
    for i in range(1,n):
        fc.append(f'[{prev}][{i}:a]acrossfade=d={X}:c1=tri:c2=tri[x{i}]');prev=f'x{i}'
    if n==1: R('-i','/tmp/g.wav','/tmp/tail.wav')
    else: R(*ins,'-filter_complex',';'.join(fc),'-map',f'[{prev}]','/tmp/tail.wav')
    return a,b
if __name__=='__main__': print(build(sys.argv[1],float(sys.argv[2])))

# 30초 창(20초 간격)으로 나눠 인식 → 빠진 구간 줄이기. asr2/w{k}.json
import sys,json,subprocess,numpy as np
from faster_whisper import WhisperModel
def aud(p): return np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',p,'-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout,np.float32)
M=WhisperModel(sys.argv[1],device='cpu',compute_type="int8",cpu_threads=4)
WIN,STEP=30,20
for k in sys.argv[2:]:
    A=aud(f'aud/s{k}.mp3');D=len(A)/16000;out=[];t=0
    while t<D:
        seg=A[int(t*16000):int(min(D,t+WIN)*16000)]
        segs,_=M.transcribe(seg,language='ko',word_timestamps=True,vad_filter=False,beam_size=5,condition_on_previous_text=False)
        lo=t+(0 if t==0 else (WIN-STEP)/2);hi=t+WIN-(WIN-STEP)/2 if t+WIN<D else D+1
        for s in segs:
            for w in s.words:
                a,b=t+w.start,t+w.end;m=(a+b)/2
                if lo<=m<hi: out.append([round(a,2),round(b,2),w.word.strip()])
        t+=STEP
    out.sort();json.dump(out,open(f'asr2/w{k}.json','w'),ensure_ascii=False);print(k,len(out),flush=True)

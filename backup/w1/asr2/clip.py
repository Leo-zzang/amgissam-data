import json,sys,subprocess,numpy as np
from faster_whisper import WhisperModel
k,a0,a1=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]);prompt=sys.argv[4] if len(sys.argv)>4 else None
m=WhisperModel(sys.argv[5] if len(sys.argv)>5 else 'small',device='cpu',compute_type='int8',cpu_threads=2)
a=np.frombuffer(subprocess.check_output(['ffmpeg','-loglevel','error','-ss',str(a0),'-t',str(a1-a0),'-i',f'aud/s{k}.mp3','-f','s16le','-ac','1','-ar','16000','-']),np.int16).astype(np.float32)/32768
segs,_=m.transcribe(a,language='ko',word_timestamps=True,initial_prompt=prompt,condition_on_previous_text=False)
W=[[round(w.start+a0,2),round(w.end+a0,2),w.word] for s in segs for w in s.words]
print(W)
json.dump(W,open(f'asr2/c{k}_{int(a0)}.json','w'),ensure_ascii=False)

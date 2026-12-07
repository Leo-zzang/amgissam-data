import json,sys
from faster_whisper import WhisperModel
m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=2)
for k in sys.argv[1:]:
    import subprocess,numpy as np
    a=np.frombuffer(subprocess.check_output(['ffmpeg','-loglevel','error','-i',f'aud/s{k}.mp3','-f','s16le','-ac','1','-ar','16000','-']),np.int16).astype(np.float32)/32768
    segs,_=m.transcribe(a,language='ko',word_timestamps=True,vad_filter=False,beam_size=5,condition_on_previous_text=False)
    W=[]
    for s in segs:
        for w in s.words: W.append([round(w.start,2),round(w.end,2),w.word])
    json.dump(W,open(f'asr2/w{k}.json','w'),ensure_ascii=False);print('done',k,len(W),flush=True)

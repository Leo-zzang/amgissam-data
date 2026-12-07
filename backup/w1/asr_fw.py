# faster-whisper 단어 타이밍 → asr2/w{k}.json [[a,b,w],...]
import sys,json
from faster_whisper import WhisperModel
import subprocess,numpy as np
def aud(p): return np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',p,'-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout,np.float32)
M=WhisperModel(sys.argv[1],device='cpu',compute_type='int8')
for k in sys.argv[2:]:
    segs,_=M.transcribe(aud(f'aud/s{k}.mp3'),language='ko',word_timestamps=True,vad_filter=False,beam_size=5,initial_prompt=open(f'suno{k}.md').read().split('**Lyrics**:\n')[1][:600])
    W=[[round(w.start,2),round(w.end,2),w.word.strip()] for s in segs for w in s.words]
    json.dump(W,open(f'asr2/w{k}.json','w'),ensure_ascii=False);print(k,len(W),flush=True)

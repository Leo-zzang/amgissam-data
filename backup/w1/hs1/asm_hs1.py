import json,subprocess,glob,sys
k=sys.argv[1] if len(sys.argv)>1 else 'hs1_01'
R=lambda *a:subprocess.run(['ffmpeg','-y','-loglevel','error',*a],check=True)
import os
NOC=not os.path.exists(f'seg/cred_{k}_L.mp4')
C=json.load(open(f'cfg{k}.json'));E=C['endst'];T=E+1.5 if NOC else E+float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'seg/cred_{k}_L.mp4'],capture_output=True,text=True).stdout)
fs=sorted(glob.glob(f'seg/cfg{k}_[0-9][0-9][0-9].mp4'))
open('/tmp/lk.txt','w').write(''.join(f'file /home/claude/w1/{f}\n' for f in fs))
R('-f','concat','-safe','0','-i','/tmp/lk.txt','-c','copy','/tmp/raw.mp4')
R('-i','/tmp/raw.mp4','-t',str(E),*(['-vf',f'fade=t=out:st={E-1}:d=1'] if NOC else []),'-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-r','30','/tmp/a.mp4')
if NOC: R('-f','lavfi','-i','color=c=black:s=1920x1080:r=30:d=1.5','-c:v','libx264','-pix_fmt','yuv420p','/tmp/c.mp4')
else: R('-i',f'seg/cred_{k}_L.mp4','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-r','30','/tmp/c.mp4')
open('/tmp/l2.txt','w').write('file /tmp/a.mp4\nfile /tmp/c.mp4\n')
R('-f','concat','-safe','0','-i','/tmp/l2.txt','-c','copy','/tmp/b.mp4')
AE=C.get('audEnd',E)  # 노래 끝('시험 전에 한 번 더' 앞, 12-14 형님)
cut=AE-0.6
if C.get('songFull'):
    R('-i','/tmp/b.mp4','-i',f'aud/s{k}.mp3','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-af',f'atrim=0:{T},afade=t=out:st={T-2.5}:d=2.5,apad=whole_dur={T}','-t',str(T),f'out/{k}_longform.mp4')
elif 'audEnd' in C:
    import sys as _s;_s.path.insert(0,'hs1');import tail_bgm
    tail_bgm.build(k,T-AE+1.5)
    fc=f"[1:a]atrim=0:{AE},asetpts=PTS-STARTPTS[m];[2:a]volume=0.85[t];[m][t]acrossfade=d=1.2:c1=tri:c2=tri,atrim=0:{T},afade=t=out:st={T-2}:d=2[o]"
    R('-i','/tmp/b.mp4','-i',f'aud/s{k}.mp3','-i','/tmp/tail.wav','-filter_complex',fc,'-map','0:v','-map','[o]','-c:v','copy','-c:a','aac','-b:a','192k','-t',str(T),f'out/{k}_longform.mp4')
else:
    R('-i','/tmp/b.mp4','-i',f'aud/s{k}.mp3','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-af',f'atrim=0:{cut+0.5},afade=t=out:st={cut-0.6}:d=1.1,apad=whole_dur={T}','-t',str(T),f'out/{k}_longform.mp4')
print('done',T)

import json,subprocess,sys,glob
for k in sys.argv[1:]:
    C=json.load(open(f'cfg{k}.json'));E=C['endst'];T=E+8
    fs=sorted(glob.glob(f'/home/claude/w1/seg/cfg{k}_[0-9][0-9][0-9].mp4'))
    open('/tmp/lk.txt','w').write(''.join(f'file {f}\n' for f in fs))
    R=lambda *a:subprocess.run(['ffmpeg','-y','-loglevel','error',*a],check=True)
    R('-f','concat','-safe','0','-i','/tmp/lk.txt','-c','copy','/tmp/raw.mp4')
    R('-i','/tmp/raw.mp4','-t',str(E),'-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','/tmp/a.mp4')
    open('/tmp/l2.txt','w').write('file /tmp/a.mp4\nfile /home/claude/w1/out/end_L.mp4\n')
    R('-f','concat','-safe','0','-i','/tmp/l2.txt','-c','copy','/tmp/b.mp4')
    R('-i','/tmp/b.mp4','-i',f'aud/s{k}.mp3','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-af',f'apad=whole_dur={T},afade=t=out:st={min(C["dur"],T)-2.5}:d=2.5','-t',str(T),f'out/w1_{k}_longform.mp4')
    print(k,subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'out/w1_{k}_longform.mp4']).decode().strip())

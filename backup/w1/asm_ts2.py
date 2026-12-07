import json,subprocess,sys,glob
R=lambda *a:subprocess.run(['ffmpeg','-y','-loglevel','error',*a],check=True)
for k in sys.argv[1:]:
    C=json.load(open(f'cfg{k}.json'));E=C['endst'];T=E+10
    fs=sorted(glob.glob(f'/home/claude/w1/seg/cfg{k}_[0-9][0-9][0-9].mp4'))
    open('/tmp/lk.txt','w').write(''.join(f'file {f}\n' for f in fs))
    R('-f','concat','-safe','0','-i','/tmp/lk.txt','-c','copy','/tmp/raw.mp4')
    R('-i','/tmp/raw.mp4','-t',str(E),'-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-r','30','/tmp/a.mp4')
    R('-i',f'ts2/cred_{k}_L.mp4','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-r','30','/tmp/c.mp4')
    open('/tmp/l2.txt','w').write('file /tmp/a.mp4\nfile /tmp/c.mp4\n')
    R('-f','concat','-safe','0','-i','/tmp/l2.txt','-c','copy','/tmp/b.mp4')
    R('-i','/tmp/b.mp4','-i',f'aud/s{k}.mp3','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-af',f'apad=whole_dur={T},afade=t=out:st={T-2.5}:d=2.5','-t',str(T),f'out/{k}_longform.mp4')
    # shorts + credits
    R('-i',f'out/w1_{k}_shorts.mp4','-t','48','-an','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-r','30','/tmp/sa.mp4')
    R('-i',f'ts2/cred_{k}_V.mp4','-an','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-r','30','/tmp/sb.mp4')
    open('/tmp/sl.txt','w').write('file /tmp/sa.mp4\nfile /tmp/sb.mp4\n')
    R('-f','concat','-safe','0','-i','/tmp/sl.txt','-c','copy','/tmp/sc.mp4')
    st=float(open(f'out/w1_{k}_shorts.mp4.ok').read())
    R('-i','/tmp/sc.mp4','-ss',str(st),'-t','58','-i',f'aud/s{k}.mp3','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','160k','-af','afade=t=in:d=0.5,apad,afade=t=out:st=55:d=3','-t','58',f'out/{k}_shorts.mp4')
    print(k,'done',flush=True)

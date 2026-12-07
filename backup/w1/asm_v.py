import subprocess,sys,shutil,os
R=lambda *a:subprocess.run(['ffmpeg','-y','-loglevel','error',*a],check=True)
for k in sys.argv[1:]:
    if os.path.exists(f'out/{k}_shorts.mp4'): shutil.copy(f'out/{k}_shorts.mp4',f'out/bak_blur/{k}_shorts.mp4')
    R('-i',f'out/w1_{k}_shortsV.mp4','-t','48','-an','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-r','30','/tmp/sa.mp4')
    R('-i',f'ts2/cred_{k}_V.mp4','-an','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-r','30','/tmp/sb.mp4')
    open('/tmp/sl.txt','w').write('file /tmp/sa.mp4\nfile /tmp/sb.mp4\n')
    R('-f','concat','-safe','0','-i','/tmp/sl.txt','-c','copy','/tmp/sc.mp4')
    st=float(open(f'out/w1_{k}_shortsV.mp4.ok').read())
    R('-i','/tmp/sc.mp4','-ss',str(st),'-t','58','-i',f'aud/s{k}.mp3','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','160k','-af','afade=t=in:d=0.5,apad,afade=t=out:st=55:d=3','-t','58',f'out/{k}_shorts.mp4')
    print(k,'done',flush=True)

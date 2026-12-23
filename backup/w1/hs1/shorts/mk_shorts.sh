#!/bin/bash
# usage: mk_shorts.sh NN START  (48s song part + vertical quiz). needs /tmp/rr2/vcfg_NN.json
set -e
N=$1; ST=$2; D=$(dirname "$0"); R=/tmp/rr2
cd $D
for i in 0 1 2 3; do s=$(python3 -c "print($ST+$i*12)"); VCFG=$R/vcfg_$N.json RHTML=render_hs1v5.html node rend.js $s 12 $R/p${N}_$i.mp4 > $R/p${N}_$i.log 2>&1 & done; wait
cd $R; printf "file p${N}_0.mp4\nfile p${N}_1.mp4\nfile p${N}_2.mp4\nfile p${N}_3.mp4\n" > l$N.txt
ffmpeg -y -loglevel error -f concat -i l$N.txt -c copy v$N.mp4
ffmpeg -y -loglevel error -i v$N.mp4 -ss $ST -t 48 -i /home/claude/w1/aud/shs1_$N.mp3 -map 0:v -map 1:a -af "afade=t=out:st=46:d=2" -c:v copy -c:a aac -b:a 192k -shortest m$N.mp4
ffmpeg -y -loglevel error -i /home/user/amgissam-data/backup/w1/seg/credV_hs1_$N.mp4 -f lavfi -t 9.2 -i anullsrc=r=44100:cl=stereo -map 0:v -map 1:a -c:v libx264 -pix_fmt yuv420p -r 30 -c:a aac -b:a 192k -shortest q$N.mp4
ffmpeg -y -loglevel error -i m$N.mp4 -i q$N.mp4 -filter_complex "[0:v]fps=30,format=yuv420p,setsar=1[a];[1:v]fps=30,format=yuv420p,setsar=1[b];[0:a]aresample=44100[x];[1:a]aresample=44100[y];[a][x][b][y]concat=n=2:v=1:a=1[v][au]" -map "[v]" -map "[au]" -c:v libx264 -crf 20 -preset veryfast -c:a aac -b:a 192k hs1_${N}_shorts.mp4
mkdir -p /mnt/project-files/hanguksa1/songs/video/1223/ && cp hs1_${N}_shorts.mp4 /mnt/project-files/hanguksa1/songs/video/1223/hs1_${N}_shorts_1223.mp4
rm -f fs_*.jpg; for t in 1 6 11 16 21 26 31 36 41 46 50 55; do ffmpeg -y -loglevel error -ss $t -i hs1_${N}_shorts.mp4 -frames:v 1 -vf scale=180:320 fs_$(printf %02d $t).jpg; done
python3 -c "
from PIL import Image;import glob
fs=sorted(glob.glob('fs_*.jpg'));o=Image.new('RGB',(180*6,320*2))
[o.paste(Image.open(f),((i%6)*180,(i//6)*320)) for i,f in enumerate(fs)];o.save('/tmp/fs$N.jpg')"
ffprobe -v error -show_entries format=duration -of csv=p=0 hs1_${N}_shorts.mp4

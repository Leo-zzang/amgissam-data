#!/bin/bash
# 숏츠 뽑기: mk_short.sh 번호 시작 끝 노래.mp3 출력.mp4 (4구간 병렬, 끝 0.8초 소리 줄임)
cd "$(dirname "$0")"; n=$1;a=$2;b=$3;T=$(mktemp -d)
L=$(python3 -c "import math;print(math.floor(($b-$a)*30/4)/30)")
for i in 0 1 2 3; do VCFG=scfg_$n.json node rend_short.js $(python3 -c "print($a+$i*$L)") $L $T/$i.mp4 & done; wait
for i in 0 1 2 3; do echo "file $T/$i.mp4"; done > $T/l.txt
D=$(python3 -c "print($L*4)")
ffmpeg -y -loglevel error -f concat -safe 0 -i $T/l.txt -ss $a -t $D -i "$4" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -af "afade=t=in:d=0.15,afade=t=out:st=$(python3 -c "print($D-0.8)"):d=0.8" -movflags +faststart "$5"; rm -rf $T

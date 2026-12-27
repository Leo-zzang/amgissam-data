#!/bin/bash
# 롱폼 뽑기: mk_long.sh 번호 노래.mp3 출력.mp4 (4구간 병렬)
cd "$(dirname "$0")"; n=$1; T=$(mktemp -d); N=$(python3 -c "import json;print(round(json.load(open('cfg_$n.json'))['dur']*30))"); L=$(( (N+3)/4 ))
for i in 0 1 2 3; do node rend.js cfg_$n.json $T/$i.mp4 30 1 - $((i*L)) $(( (i+1)*L )) & done; wait
for i in 0 1 2 3; do echo "file $T/$i.mp4"; done > $T/l.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i $T/l.txt -i "$2" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "$3"; rm -rf $T

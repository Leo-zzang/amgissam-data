set -e
k=$1; st=$2; cd /tmp/rr
ffmpeg -loglevel error -y -ss 48 -i old/t${k}_shorts.mp4 -an -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -r 30 b_${k}.mp4
printf "file /tmp/rr/a_${k}.mp4\nfile /tmp/rr/b_${k}.mp4\n" > l_${k}.txt
ffmpeg -loglevel error -y -f concat -safe 0 -i l_${k}.txt -c copy c_${k}.mp4
ffmpeg -loglevel error -y -i c_${k}.mp4 -ss $st -t 58 -i /mnt/project-files/videos/ts2/t${k}_longform.mp4 -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -af "afade=t=in:d=0.5,apad,afade=t=out:st=55:d=3" -t 58 new_t${k}_shorts.mp4
ffprobe -v error -show_entries format=duration -of csv=p=0 new_t${k}_shorts.mp4

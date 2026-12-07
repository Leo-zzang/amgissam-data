while pgrep -f "rec_w1.py L 07" >/dev/null; do sleep 10; done
k=07; ls seg/cfg${k}_[0-9][0-9][0-9].mp4 | sort | sed "s#^#file '$PWD/#;s/$/'/" > /tmp/l$k.txt; ffmpeg -y -loglevel error -f concat -safe 0 -i /tmp/l$k.txt -i aud/s$k.mp3 -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest out/w1_${k}_longform.mp4
python3 -c "
import glob,os
for f in glob.glob('seg/cfg05_*.mp4'): os.remove(f)"
python3 rec_w1.py L 05 0 2 3000 & python3 rec_w1.py L 05 1 2 3000; wait
k=05; ls seg/cfg${k}_[0-9][0-9][0-9].mp4 | sort | sed "s#^#file '$PWD/#;s/$/'/" > /tmp/l$k.txt; ffmpeg -y -loglevel error -f concat -safe 0 -i /tmp/l$k.txt -i aud/s$k.mp3 -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest out/w1_${k}_longform.mp4
echo ALLDONE > q05.done

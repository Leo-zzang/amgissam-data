cd /home/claude/w1
for k in t11 t12 t13; do [ -f ts2/cred_${k}_L.mp4 ] || python3 rend_cred.py $k 0 ts2/cred_${k}_L.mp4 /home/claude/w1/img/t_end1.jpg /home/claude/w1/img/t_end2.jpg; [ -f ts2/cred_${k}_V.mp4 ] || python3 rend_cred.py $k 1 ts2/cred_${k}_V.mp4 /home/claude/w1/img/t_end1.jpg /home/claude/w1/img/t_end2.jpg; done
python3 rec_w1.py L t11,t12,t13 0 2 20000 & python3 rec_w1.py L t11,t12,t13 1 2 20000 & wait
python3 recv_ts2.py t11,t12,t13
python3 asm_ts2.py t11 t12 t13
echo ALLDONE

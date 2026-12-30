# 12-30 형님 "15번 약해": 마주 선 대립 구도로 새 시안 (u3 주전 VS 주화, u4 조선 VS 청나라, u5 명 VS 후금 사이 광해군)
import json,re
s=open('thumb_v2_13_15.py').read();g={};exec(s.split("U={")[0].split("S={")[0]+"\n"+s[s.index("SA2="):s.index("U={")],g)
SA2,KI2,AR2,G,N2=(g[k] for k in('SA2','KI2','AR2','G','N2'))
MJ="authentic Manchu Qing rider dress, a polished steel helmet with a tall spike and a long red horsehair plume, a blue brocade padded coat armor with gold studs and a white fur collar"
U={
'15u3':f"two rival handsome Joseon Korean officials face each other in close side profile, almost nose to nose, shouting and glaring with burning eyes, left man in a deep red robe crushes a torn paper letter in his raised fist, right man in a bright blue robe grips the other half of the torn letter, both wearing {SA2}. torn pieces of paper and snowflakes whirl between them, torches and a snowy Korean stone mountain fortress wall at blue dusk behind them, {G}",
'15u4':f"two rival riders on rearing horses face each other in close side profile in deep snow, faces near each other, glaring with fierce eyes, left man is a handsome young Joseon Korean general on a white horse, he wears {AR2}. right man is a strong bearded Manchu general on a black horse, he wears {MJ}. powder snow explodes between them, a line of red banners far behind the left man and a line of blue banners far behind the right man, snowy mountains, dramatic sky with low golden sun, low angle, {G}",
'15u5':f"a proud young Joseon Korean king stands large in the center and looks straight at the viewer with fierce eyes, both arms stretched wide to the sides holding back two crowds of riders, he wears {KI2}. on the left side riders with red banners and on the right side riders in blue coats with blue banners gallop toward him, snow and dust explode around him, stormy golden sky, very low angle, {G}",
}
json.dump({k:f"{v} --ar 16:9 --style raw --v 8.1 {N2}" for k,v in U.items()},open('mj_thumb5.json','w'),ensure_ascii=False,indent=1);print({k:len(v) for k,v in U.items()})
# 모자 바로잡기 + 숏츠 세로판
H="authentic Joseon Korean samo, a small brimless stiff black two-step rounded cap that fits the head like a skullcap, no brim at all, only two short flat oval wings pointing straight back behind the ears"
def fx(t): return t.replace(SA2,f"{H}, a plain solid color round-neck Joseon danryeong robe with a small white inner collar and one square embroidered crane badge on the chest")
N3=N2+", brimmed hat, wide brim, gat"
T="tall vertical film still, open sky in the upper third, faces in the middle of the frame, "
V={'15u3b':f"{fx(U['15u3'])} --ar 16:9 --style raw --v 8.1 {N3}",'15w3':f"{T}{fx(U['15u3'])} --ar 9:16 --style raw --v 8.1 {N3}",
'15w4':f"{T}{U['15u4']} --ar 9:16 --style raw --v 8.1 {N2}",'15w5':f"{T}{U['15u5']} --ar 9:16 --style raw --v 8.1 {N2}"}
json.dump(V,open('mj_thumb6.json','w'),ensure_ascii=False,indent=1);print({k:len(v) for k,v in V.items()})

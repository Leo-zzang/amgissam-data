# 9번 썸네일: 더 멋있는 고려 투구·갑옷(12-29 형님). 자료: 정지 장군 갑옷(경번갑), 몽고습래회사 고려군 찰갑(검은 가죽 입힌 철찰+무늬 비단 끈)
import json,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
HE="a magnificent Goryeo dynasty Korean general's helmet, a tall smooth rounded dome of dark blue-black iron plates joined by bright gilded ribs, a wide gilded brow band engraved with fine cloud patterns, a small gold spire on top with one long flowing crimson horsehair plume, a neck and cheek guard of small lacquered scales edged with gold"
AR="splendid Goryeo dynasty lamellar armor, hundreds of small glossy black lacquered iron scales laced in neat rows with crimson silk cords, slim gold trim, a round polished gold mirror plate on the chest, close fitting rounded shoulder guards of the same scales, crimson silk scarf at the neck"
PA="thick glossy iridescent rainbow liquid paint in magenta, turquoise, gold and violet splashes and swirls around the armor and shoulders"
FA="a very handsome fierce young adult Korean general, clean face, sharp eyes look straight into the camera"
N="--no horns, wings, dragon, chinese armor, samurai, face mask, long hair, topknot, text --sref https://cdn.midjourney.com/b9e591d3-2965-425a-9322-c64fe60c3aad/0_3.webp --sw 25"
L="the general fills the right side of the frame from head to chest, whole helmet and plume inside the frame, the left half shows a wide sunny battlefield in soft focus with many Goryeo cavalry riders, crimson banners, a mountain fortress wall with a tiled pavilion and bright sky"
V="tall vertical frame, the general from head to waist in the lower two thirds, whole helmet and plume inside the frame, behind him a wide sunny battlefield in soft focus with Goryeo cavalry riders, crimson banners, a mountain fortress wall with a tiled pavilion, open bright sky at the top"
S={'t1':f"epic cinematic portrait, {FA}, he wears {HE}, and {AR}. {PA}. {L}. bright sunlight, rich detail --ar 16:9 --style raw --v 8.1 {N}",
't2':f"epic cinematic portrait, {FA}, he holds a long sword upright beside his shoulder, he wears {HE}, and {AR}. {PA}. {L}. golden rim light, low angle, rich detail --ar 16:9 --style raw --v 8.1 {N}",
't3':f"epic cinematic portrait, {FA}, he wears {HE}, and {AR}. {PA}. {V}. bright sunlight, rich detail --ar 9:16 --style raw --v 8.1 {N}"}
json.dump(S,open('mj_09t.json','w'),ensure_ascii=False,indent=1);print({k:len(v) for k,v in S.items()})

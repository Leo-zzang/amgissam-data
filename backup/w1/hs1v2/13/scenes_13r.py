# 11~13곡을 살펴보고 중국풍·긴 머리로 나온 6장면만 다시 그리기(12-29). h13_nNN, 12곡 38은 h12_n38.
import json
OFF='officials wear plain round collar robes in red, blue and green with a black leather belt and a black winged gauze official hat that hides all of their hair'
B='plain Korean wooden hall with white plaster walls, white paper doors, a polished wooden floor and a grey tiled roof'
T=lambda p,*w,l='bright sunlight':'cinematic film still, wide shot, full scene, '+p+', everyone busy in the middle of the action and nobody looks at the camera, '+', '.join(w)+', tidy Korean faces, '+l+', vivid clear colors, sharp rich detail, museum accurate Joseon dynasty costume reconstruction, traditional Korea --ar 16:9 --style raw --v 7 --no text, letters, Chinese hanfu, wuxia, loose long hair, ponytail, hair bun, lattice window, paper lantern, short hair, modern haircut'
P={
'h13_n01':T('in the yard of a grand Korean tiled roof house rich old Joseon officials sit on straw mats around low wooden tables full of food, servants in white carry in gold, silk and land papers on trays, one fat old official laughs and pats a big chest, high angle view',OFF),
'h13_n11':T('a young Joseon history official kneels at a low desk and writes in a paper book with a brush, piles of old thread bound books on wooden shelves around him, two older officials whisper behind the open paper door, side view',OFF,B,l='soft window light'),
'h13_n12':T('an old Korean teacher in a white robe and a black horsehair hat hands a folded paper to a young Joseon official who kneels and receives it with both hands, open paper books on a low desk between them, side view',OFF,B,l='warm window light'),
'h13_n24':T('five angry old Joseon officials in red robes sit in a circle on the floor of a dark room around one candle and whisper a secret plan, one hits the floor with his fist, high angle view',OFF,B,l='warm candle light with clear visible faces'),
'h13_n30':T('a proud Joseon minister in a purple robe walks laughing up the stone steps of a palace hall, behind him fallen officials without hats in plain white clothes with neat small topknots kneel in the yard and are led away by guards, side view',OFF),
'h12_n38':T('Joseon specialists work side by side in a government yard, on the left a man feels the pulse of a sick old man, in the middle two men turn a bronze armillary sphere and look at the sky, on the right a man talks with a foreign merchant and writes, side view',OFF),
}
json.dump(P,open('mj_13r.json','w'),indent=0);print(len(P),max(map(len,P.values())))

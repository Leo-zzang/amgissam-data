# 10곡 중국풍 옷·긴 머리로 나온 18장면 다시 그리기(09곡 형님 지적과 같은 문제). 09/scenes_09r.py와 같은 옷 문장.
import json
OFF='officials wear plain round collar robes in purple, red and green with a black leather belt and a low black gauze hat that hides all of their hair'
ARM='warriors wear grey iron scale armor over a red coat and a round iron helmet with a small red tassel that hides all of their hair'
FOLK='common men wear loose white hemp jackets and white trousers tied at the ankle, with a small neat topknot and a white cloth headband'
KING='a handsome young Korean king in a golden yellow round collar robe and a low black gauze hat'
MON='a Mongol envoy in a thick fur hat and a blue fur trimmed robe'
B='plain Korean wooden hall with white plaster walls, white paper doors, a polished wooden floor and a grey tiled roof'
T=lambda p,*w,l='bright sunlight':'cinematic film still, wide shot, full scene, '+p+', everyone busy in the middle of the action and nobody looks at the camera, '+', '.join(w)+', tidy Korean faces, '+l+', vivid clear colors, sharp rich detail, museum accurate Korean costume reconstruction, traditional Korea --ar 16:9 --style raw --v 7 --no text, letters, Chinese hanfu, wuxia, loose long hair, ponytail, hair bun, lattice window, european castle, short hair, modern haircut'
P={
'07':T(KING+' rides a white horse through an open stone fortress gate in the snow at the head of his army and raises one arm, townspeople in white cheer on both sides, heroic low angle',ARM,FOLK),
'08':T(KING+' steps down from a high golden seat and looks sadly at a small plain wooden seat beside it, '+MON+' points at the small seat, officials look at the floor, seen from the side',OFF,B),
'10':T('a handsome Korean general in his forties with a neat short black beard rides a black horse in heavy rain at a wide muddy river, raises his arm high and turns his horse back, a long column of soldiers behind him turns around too, heroic low angle',ARM,l='bright silver rain light'),
'13':T('at a misty river dock a Korean young woman in her twenties in a simple pink jacket and long white skirt with one long braid steps into a wooden boat and looks back with tears, her old parents in white clothes reach out their hands to her from the dock, a Mongol officer in a fur hat waits in the boat, side view',FOLK,l='soft morning light'),
'16':T('in a Mongol palace room with red pillars Korean ladies in pale green short jackets and long white skirts show a table with green celadon bowls and round honey cookies, a Mongol lady in a tall red hat tastes a cookie with delight and touches the green silk, side view'),
'18':T('ten fat rich Korean lords sit on floor cushions around one long low table covered with land maps and gold and push out a young honest official who stands alone at the door with a paper, high angle view',OFF,B),
'19':T('a rich fat Korean lord sits in an open wooden sedan chair on a hill top and points with a fan at the wide golden rice fields between a mountain and a river, servants hold a long map in front of him, farmers work far below, seen from behind and the side',OFF,FOLK),
'20':T('in the yard of a small thatched house a thin old farmer kneels and presses his red thumb on a paper, a fat steward in a green silk robe and a black hat holds the paper out to him, other men carry rice sacks out of the house, the wife cries at the door, side view',FOLK),
'21':T(KING+' holds a paper scroll and pushes with both hands against a big closed wooden palace gate, two big Mongol guards in fur hats stand in front of the gate and block it with crossed arms, side view',OFF,B),
'23':T('a cheerful old Korean scholar in a white robe and a black horsehair hat sits on a rock high above a sea of clouds and mountain peaks and writes in a big open book with a brush, side view, majestic drone view',l='golden sunrise light'),
'25':T(KING+' throws a fur trimmed Mongol robe and a Mongol fur hat down on the wooden floor of a hall, officials around him raise their arms with joy, seen from the side',OFF,B),
'31':T('young Korean scholars in white robes and black cloth hats stand in front of a palace wall where a long paper list of names hangs, one of them jumps with joy with a paper scroll in his hand, his friends lift him up, old rich officials watch with worried faces from a wooden porch',OFF,B),
'32':T('night at a shallow stream in a mountain town, a line of Korean women in white jackets and colorful long skirts with neat low hair knots bend forward side by side and make a bridge with their backs, a Korean queen in a red robe walks over the bridge and holds the hands of two maids, people with lanterns on both banks, side view',l='luminous warm lantern light with clear visible faces'),
'33':T('an old Korean general with a long white beard on a white horse and a younger Korean general with a big bow on a black horse ride side by side along a coastal hill, soldiers with blue flags follow them, small wooden ships flee on the sea below',ARM),
'36':T('on the wooden floor of a sunny Korean house an old father and mother in white hand equal bundles of cloth and rice to two grown sons on the left and two grown daughters on the right, all of them smile, the daughters wear short jackets and long skirts with neat low hair knots, side view',FOLK,B),
'38':T('in a palace hall a proud Ming envoy in a red robe and a black winged hat unrolls a large map of northern mountains on a low table, an old Korean general with a long white beard hits the table with his fist, '+KING+' stands up from his seat in anger, side view',OFF,ARM,B),
'39':T('inside an army tent an old Korean general with a long white beard points far to the north with his arm, facing him a Korean general in his forties with a neat short black beard holds up his open palm and shakes his head, a map lies on a low table between them, side view',ARM,l='warm lantern light'),
'41':T('on an old stone bridge two Korean scholars stand face to face and argue, the left one in a red round collar robe points back at an old palace, the right one in a blue round collar robe points ahead at a new city under a rising sun, side view','both men wear low black gauze hats that hide all of their hair',l='golden sunrise light'),
}
# 형님이 고르기 페이지에서 다시 그리라고 하신 장면(12-28 23:18까지)
P.update({
'01':T(MON+' rides a big horse through the open gate of a Korean palace with Mongol riders behind him and points ahead proudly, '+KING+' and rows of officials stand in the yard and bow to greet him with worried faces, side view',OFF,B),
'04':T(MON+' sits on a high seat behind a desk in a Korean government hall and points at a pile of papers with an angry face, '+KING+' and officials stand below the desk and listen with worried faces, seen from the side',OFF,B),
'05':T('Mongol soldiers in fur hats pull down an old yellow flag and raise a big blue flag on top of a Korean stone fortress gate in snowy northern mountains, Korean villagers with bundles stand outside the gate and look up with sad faces, low angle side view',FOLK),
'08':T('two servants carry away a high golden royal seat, '+KING+' stands beside a small low wooden seat that is left for him, '+MON+' points down at the small seat with one finger, officials look at the floor, seen from the side',OFF,B),
'11':T('wedding ceremony in the yard of a Korean palace, '+KING+' and a Mongol princess in a red robe and a tall red felt hat bow to each other across a red table with fruit and candles, rows of Korean officials on one side and Mongol guests in fur hats on the other side, side view',OFF,B),
'12':T('officials carry desks, books and paper scrolls out of two large office buildings on the left and on the right and squeeze together through the door of one small house in the middle, papers fall on the ground, high angle view, comic',OFF,B),
})
for k in ('10','13'): P.pop(k,0)
json.dump({'h10_n'+k:v for k,v in P.items()},open('mj_10r.json','w'),indent=0);print(len(P),max(map(len,P.values())))

# 04·05·11은 첫 판이 내용과 안 맞아 문장을 고쳐 다시 그림(04b: 왕을 빼고 짙은 파란 옷 사신, 05b: 짙은 파란 깃발만, 11b: 왕과 붉은 옷 신부가 마주 봄). 고른 순서는 redo_picker.py의 N.

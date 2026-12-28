# 형님 두 번째 고르기(12-29 00:54)에서 '다시 만들기'인데 아직 새 그림이 없던 8장면. 13/scenes_13r.py에서 잘 나온 조선풍 문장을 쓴다.
import json
OFF='officials wear plain round collar robes in red, blue and green with a black leather belt and a black gauze official hat that hides all of their hair'
FOLK='common men wear white hemp jackets and white trousers tied at the ankle and a white cloth headband that covers all of their hair'
KING='a handsome young Korean king in a golden yellow round collar robe and a black gauze hat'
B='plain Korean wooden hall with white plaster walls, white paper doors, a polished wooden floor and a grey tiled roof'
T=lambda p,*w,l='bright sunlight':'cinematic film still, wide shot, full scene, '+p+', everyone busy in the middle of the action and nobody looks at the camera, '+', '.join(w)+', tidy Korean faces, '+l+', vivid clear colors, sharp rich detail, museum accurate Korean costume reconstruction, traditional Korea --ar 16:9 --style raw --v 7 --no text, letters, Chinese hanfu, wuxia, loose long hair, ponytail, hair bun, lattice window, paper lantern, short hair, modern haircut'
P={
'15':T('Korean wedding in the yard of a tiled roof Korean house, a beautiful young Korean bride in a bright green and red ceremonial robe with a small black jeweled jokduri crown on neatly parted hair and two red dots on her cheeks bows to the groom across a table with fruit, guests in white hanbok smile, side view',OFF),
'17':T('a clever Korean interpreter in a red round collar robe and a black gauze hat stands between a Mongol envoy in a brown fur hat and dark blue fur robe and an old Korean minister in green, he talks to one side and points to the other side with an open hand, side view',OFF,B),
'26':T(KING+' stands on the stone steps of a Korean palace and points to the gate, two guards in grey armor and round iron helmets drag away a fat official in a purple robe whose black hat falls on the ground, other officials step back, side view',OFF),
'27':T('Korean guards in blue coats and black wide brim hats push two big red wooden gate doors shut and put a heavy wooden bar across them, two Mongol officers in fur hats walk away with bundles on their backs, townspeople in white cheer, side view',FOLK),
'28':T(KING+' hands a folded paper with both hands to a shaved head Korean Buddhist monk in a grey robe and a red shoulder cloth, rich officials on both sides whisper with worried faces, side view',OFF,B),
'37':T('happy second wedding of a Korean woman in her thirties, she wears a red and green Korean wedding robe with neat parted hair and a small black crown and bows to a groom in a blue round collar robe and a black gauze hat, family in white and pink hanbok clap their hands in the yard of a tiled roof Korean house, side view'),
'42':T('officials burn a big pile of old land papers in a palace yard and other officials hand new folded land papers to young officials in a line, farmers in white watch from the gate and smile, high angle view',OFF,FOLK),
'43':T('six Korean villagers and a scholar in a white coat and a black horsehair hat plant a young pine tree on a sunny green hill together, one pours water, one presses the soil, below them a village of thatched roof houses and rice fields, side view',FOLK,l='golden sunrise light'),
}
# 새 그림이 있었지만 형님 지적(내용, 상투)에 아직 안 맞는 3장면
P.update({
'12':T('two old Korean officials take down two big wooden name boards from two palace office gates side by side and carry them into one small office in the middle, other officials follow with boxes of papers and squeeze through the one door, side view',OFF,B),
'36':T('on the wooden floor of a sunny Korean tiled roof house an old father in a white coat and a black horsehair hat and an old mother give equal bundles of silk and rice to a grown son in blue and a grown daughter in a pink jacket and red skirt who sit side by side with open hands and smile, side view',B),
'39':T('in a Korean palace hall an old general with a long white beard points far to the north with his arm over a large map on a low table, facing him a general in his forties with a neat short black beard holds up his open palm and shakes his head, both wear grey iron scale armor over a red coat and a round iron helmet that hides all of their hair, side view',B),
})
json.dump({'h10_q'+k:v for k,v in P.items()},open('mj_10q.json','w'),indent=0);print(len(P),max(map(len,P.values())))

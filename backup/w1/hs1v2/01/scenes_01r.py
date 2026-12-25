# 2차: 형님이 다시 만들라고 한 6장. 기준은 ../STYLE_ERA.md
import re,json
T=", Korean faces, empty calm background on the right side of the frame, bright natural sunlight, vivid clear colors, sharp rich detail, archaeological reconstruction of prehistoric life --ar 16:9 --style raw --v 7"
NEO="with light skin and messy long black hair loosely tied at the back, bare feet, wearing plain shapeless sleeveless pullover tunics of very coarse beige plant fiber weave with frayed knee length hems and a thin rope belt, small fur vests"
BRZ="with long loose black hair tied back with cord, bare feet, wearing primitive sleeveless knee length tunics of coarse brown sackcloth tied with rope"
S={
"06e":"cinematic film still, Neolithic Korea riverside camp 4000 BC, a young woman "+NEO+", crouching on a sunny sandy river bank and pouring acorns from a small woven basket into a small knee high brown clay jar, the jar is a plain wide open cone without neck, its pointed bottom pushed into the sand, rows of slanted scratched lines all over it, two more small cone shaped jars standing in the sand by a small stone ringed hearth with grilled fish, wide sparkling river",
"07e":"cinematic film still, Neolithic Korea first farming 4000 BC, wide shot, three people "+NEO+", bending down and digging a tiny freshly cleared patch of dark soil with stone blades lashed to wooden sticks, one woman dropping millet seeds from a small basket, two wild looking dark hairy piglets tied to a stake with a rope beside a wolf like dog, wild untouched river valley and forest, spring green",
"08e":"cinematic film still, close medium shot, Neolithic Korea riverside camp 4000 BC, a hard working family "+NEO+", everyone crouching and busy with their hands, a man splitting a big fish on a flat stone, a woman tying fish onto a low branch rack, another man weaving a fishing net, far behind them two tiny low squat pit houses like small haystacks, straw thatch lying on the ground, lower than a person's height, wide blue river",
"09e":"cinematic film still, Neolithic Korea camp 4000 BC, seven people of all ages "+NEO+", sitting close together in an equal circle on the sand around a stone ringed hearth, handing out pieces of grilled fish to each other and smiling, in the foreground a woman spinning plant fiber thread with a small hanging stick spindle with a round clay disc, one small squat straw thatched pit house like a low haystack far behind them, golden light",
"10e":"cinematic film still, Bronze Age rice farming village 800 BC, on the left a proud chief with long black hair and beard, bearskin cape over a bare shoulder, big necklace of green jade tubes, bronze ornament on the chest, sitting on a log seat on top of a raised log platform piled with rice sheaves and big plain clay jars, below him thin tired farmers "+BRZ+", bent under heavy bundles of rice sheaves, vertical log palisade and low straw thatched pit houses behind, clear contrast of rich and poor",
"14e":"cinematic film still, epic wide shot from behind, four light skinned Korean men standing on top of a sacred mountain peak in a glowing sea of clouds beside one giant old sacred tree, the tall leader in the middle with long loose black hair blowing in the wind, a big white fur cape over a plain rough undyed knee length tunic with a rope belt, the three others in brown fur capes over the same plain rough tunics, bare heads, raising their arms to call wind, rain and dark swirling clouds, a curtain of rain falling on one side, golden sunbeams, wild green river valley with small millet fields far below, mythic Bronze Age Korea",
}
from scenes_01 import BAN
if __name__=='__main__':
    o=[]
    for k,p in S.items():
        f=p+T;b=re.findall(BAN,f,re.I)
        if b: print('BAN',k,b)
        o.append({'id':k,'prompt':f});print(k,len(f),f,'\n')
    json.dump(o,open('mj_01r.json','w'),ensure_ascii=False,indent=1)

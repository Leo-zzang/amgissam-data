import json,re,sys
TAIL=(", the historical scene fills the frame, photorealistic real-location background, strong chiaroscuro lighting, no text, no letters, no flags"
 " --sref https://cdn.midjourney.com/bd46a4c0-520b-4186-965c-b197710d0de9/0_3.png --sw 60 --oref https://cdn.midjourney.com/1eafb593-3079-4dab-be73-fac10b5a671a/0_3.png --ow 5 --ar 16:9 --v 7")
HEAD="all characters are cute 3D vinyl chibi animals, no humans. "
GUIDE=". far at the {side} edge, very small in the corner: a tiny apricot curly toy poodle puppy in a red beret {a} and a tiny black and white Border Collie puppy with brass goggles and green scarf {b}"
S09=[
("01","제국주의 경쟁, 식민지를 더 많이","a grand European conference hall in 1910, diplomats of many empires (a British bulldog, a French cat, a German dachshund, a Russian bear) in gold-braided coats leaning over a giant globe on a table, each pulling colorful ribbons toward different continents, tall windows and crystal chandeliers","left","holding the base of the globe","untangling ribbons"),
("02","삼국 동맹 : 독일 오스트리아 이탈리아","Vienna Hofburg palace hall 1910, three statesmen shaking hands in a circle: a German dachshund with an upturned moustache and spiked helmet under its arm, an Austrian white Persian cat in a white imperial coat, an Italian greyhound in a dark blue uniform, marble columns","right","carrying a tray of coffee","straightening a velvet rope"),
("03","삼국 협상 : 영국 프랑스 러시아","a Paris salon 1910, three statesmen around a round table with tea and a samovar: a British bulldog in a frock coat, a French cat in a red kepi, a Russian brown bear in a fur-trimmed coat, Eiffel Tower seen through the window","left","pouring tea","pulling out a chair"),
("04","범게르만주의 대 범슬라브주의","a dramatic Balkan mountain pass 1912, two big crowds facing each other across a narrow stone bridge, on one side many dachshunds and German shepherd dogs with tall green banners, on the other side many Samoyed dogs and huskies with blue banners without symbols, stormy sky with lightning","right","holding an umbrella","raising both paws to calm them"),
("05","발칸반도, 유럽의 화약고","an old Balkan market town square 1913 at dusk, wooden barrels and crates stacked high everywhere, little sparks flying from a blacksmith's anvil toward them, worried goats, cats and dogs in Balkan costume stepping back, minarets and church domes behind","left","pouring a bucket of water on the sparks","pushing a barrel away"),
("06","1914 사라예보 사건","Sarajevo riverside street by the old Latin Bridge in June 1914, an empty open-top vintage motor car stopped in the street, a fallen green plumed hat lying on the cobblestones, a crowd of cats and dogs in 1914 clothes frozen in shock and looking toward the car, a pocket watch on the ground, dramatic stillness","right","picking up the hat","covering its eyes"),
("07","오스트리아가 세르비아에 선전 포고","Vienna imperial office 1914, an elderly white Persian cat emperor with long white side whiskers in a white uniform signing a declaration on a large desk, grim dog ministers standing around, rain on the window","left","holding the ink pot nervously","holding a telegram"),
("08","동맹 따라 줄줄이, 세계 대전 시작","a busy European telegraph office 1914, cat and dog operators tapping telegraph keys, long paper tapes flying, a wall map of Europe with lines of light spreading from country to country like falling dominoes, a row of toy dominoes falling on a desk","right","catching paper tape","running with telegrams"),
("09","서부 전선 참호 파고 몇 년을 버텨","a muddy Western Front trench in northern France 1916, long zigzag earthen trenches with wooden planks and sandbags, tired soldier dogs in grey-blue and khaki uniforms and helmets resting and writing letters, misty field with bare broken trees","left","handing out bread","holding a candle"),
("10","탱크 비행기 독가스 기관총, 처음 보는 신무기","a misty field in 1916 France, a huge rhomboid early tank with caterpillar tracks rolling over a hill, early biplanes in the grey sky, soldier dogs in round gas masks standing nearby, no fighting","right","looking up with binoculars","wearing a tiny gas mask"),
("11","총력전, 여성은 군수 공장으로","a huge British factory hall 1916, rows of female cats and dogs in overalls and head scarves operating machines and lathes, long assembly lines of metal canisters, sparks and golden light","left","carrying a toolbox","oiling a machine"),
("12","식민지 사람들까지 전쟁에 끌려가","a busy Marseille port 1915, ships unloading soldier dogs from India in turbans and from Africa in red fezzes marching down gangplanks with backpacks, families of cats waving, cranes and steamships","right","offering a canteen of water","carrying a backpack"),
("13","이탈리아는 협상국 편으로, 일본도 참전","a split scene, left side an Italian greyhound statesman in a dark coat stepping across a painted line on a palace floor from one group of diplomats to another, right side Japanese Shiba Inu naval officers in white uniforms on a grey steamship deck","left","pointing at the line","saluting"),
("14","1917 독일의 무제한 잠수함 작전","the stormy dark North Atlantic Ocean 1917, a long grey German submarine surfacing between huge waves with a dachshund captain at the periscope, a large ocean liner far away on the horizon, cold blue light","right","holding a lifebuoy","peeking from the hatch"),
("15","미국이 참전","New York harbor 1917, Boston terrier and beagle soldiers in olive drab uniforms and round helmets boarding huge troop ships, families of cats and dogs waving handkerchiefs, the Statue of Liberty in the mist","left","waving a handkerchief","carrying a duffel bag"),
("16","같은 해 러시아 혁명, 전쟁에서 빠져","Petrograd 1917 snowy square in front of the Winter Palace, crowds of husky and Samoyed workers and soldiers in long grey coats with red banners without symbols, a bear soldier setting down his helmet and walking home along a snowy road","right","holding a lantern","wrapping a scarf around a soldier"),
("17","1918 독일 킬 군항 수병 봉기","Kiel naval harbor November 1918, dachshund and German shepherd sailors in navy uniforms gathering on the decks of large grey naval ships and the pier, raising their caps and cheering, surprised officers, dark sky clearing","left","holding a sailor cap","climbing a rope ladder"),
("18","황제는 물러나고 독일은 공화국","Berlin Reichstag building November 1918, a large crowd of dogs and cats in coats and hats in front of the stone building, a German shepherd speaking from a balcony, an empty imperial throne with a fallen crown seen through a palace window","right","clapping","picking up the crown"),
("19","1918 독일 항복, 전쟁 끝","the Compiegne forest in France November 1918 at dawn, a wooden railway dining carriage among autumn trees, Allied bulldog and cat officers and dachshund envoys stepping out after signing the armistice, soldier dogs far away throwing their helmets into the air in joy","left","handing out flowers","ringing a small bell"),
("20","동맹국의 패배, 협상국의 승리 · 정리","an epic sunrise over Europe 1918, a large old paper map spread on a hill, the Central Powers animals (dachshund, white Persian cat, Ottoman goat) sitting tired on one side and the Allied animals (bulldog, French cat, Boston terrier) standing and celebrating on the other, peaceful fields of red poppies","right","holding an open history book","planting a red poppy"),
]
def build(S,pref):
    out=[]
    BAN=r'\b(war|battle|attack|invad|conquer|gun|rifle|cannon|sword|bayonet|weapon|blood|kill|dead|death|corpse|massacre|execut|guillotine|slave|chain|whip|opium|drug|burn|fire|bomb|riot|loot|shoot|assassin|violen)'
    for n,ly,sc,side,a,b in S:
        p=HEAD+sc+GUIDE.format(side=side,a=a,b=b)+TAIL
        h=re.findall(BAN,p.split(' --sref')[0],re.I)
        if h: print('BAN',pref,n,h)
        out.append([pref+'_'+n,ly,p])
    return out
if __name__=='__main__':
    o=build(S09,'09');json.dump(o,open('mj09b.json','w'),ensure_ascii=False,indent=0)
    json.dump({'P':[x[2][len(HEAD):-len(TAIL)] for x in o],'L':[x[1] for x in o]},open('/tmp/mj09b.json','w'),ensure_ascii=False)
    print(len(o))

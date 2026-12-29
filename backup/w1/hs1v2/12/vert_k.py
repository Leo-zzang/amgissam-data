# 12곡 숏츠용 세로 그림(조선 관복, v8.1). 이름 v01~v15 = 숏츠 장면 순서, v14·v15는 썸네일 후보
import json,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
exec(open('redo8.py').read().split("S={",1)[0].replace("os.chdir(os.path.dirname(os.path.abspath(__file__)))",""))
S={
'01':"three old white-bearded state ministers in deep red robes sit close around a low wooden table in a palace hall, lean in and talk over one paper. "+SA,
'02':"high view down a long straight wide palace avenue in old Seoul with tiled government halls on both sides, officials in red and blue robes walk toward the great palace gate and a high rocky mountain at the end. "+SA,
'03':"a cheerful handsome young official in a red robe points at a wooden wall board of name tablets, newly chosen young officials behind him cheer. "+SA,
'04':"officials in blue robes measure golden rice with a wooden box beside high piles of straw rice sacks, one of them writes in an account book. "+SA,
'05':"officials in red robes stand in two lines along a red carpet in a palace yard and bow to welcome foreign guests in long silk robes, red parasols, green willow trees, high view. "+SA,
'06':"a very handsome Joseon general in a black lacquered iron helmet with a tall gold spike and red tassel and a red velvet coat armor with round brass studs raises one fist on a stone fortress wall, soldiers in dark blue coats and black felt hats cheer behind him, blue banners without writing",
'07':"a stern judge in a red robe sits on the raised wooden porch of a government office and points forward, two men in white kneel in the yard seen from behind. "+SA+". "+CO,
'08':"cheerful carpenters lift a huge wooden beam together with ropes at a tall palace building site, blue sky. "+CO,
'10':"high drone view of hundreds of officials in long rows of red, blue and green robes in the wide stone yard of a grand Joseon palace hall, high mountain behind, morning mist. "+SA,
'11':"funny scene, three handsome young royal secretaries in bright blue robes run through a palace corridor toward the viewer with arms full of paper scrolls, papers fly in the air. "+SA,
'12':"night, stern Joseon royal guards in dark red coats and round black felt hats with red tassels carry torches and walk through a big wooden gate toward the viewer, warm torch light",
'13':"three handsome officials, one in a red robe, one in a blue robe, one in a green robe, walk side by side down wide palace steps toward the viewer with papers in their hands. "+SA,
'09':"a brave handsome young official in a blue robe raises a paper scroll high with both arms in a sunny palace yard, low angle. "+SA,
'14':"a very handsome young scholar who won first place in the state exam rides a white horse toward the viewer and smiles, he wears a plain green round-neck Joseon danryeong robe and a black samo hat with two tall sprays of colorful paper flowers, pink petals rain down, a cheering crowd in white clothes and black gat hats",
'15':"close waist up portrait of a very handsome young scholar who won first place in the state exam, plain green round-neck Joseon danryeong robe with a white inner collar, black samo hat with two tall sprays of colorful paper flowers, he sits on a white horse and looks straight at the viewer with a proud bright smile, pink petals rain down, palace gate behind him",
}
json.dump({k:f"tall vertical cinematic film still, {v}. open sky or plain background in the upper third. {T} --ar 9:16 --style raw --v 8.1 {N}" for k,v in S.items()},open('mj_12vk.json','w'),ensure_ascii=False,indent=1);print(len(S))

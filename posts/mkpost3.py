import json,re,importlib.util,html
def load(u):
    sp=importlib.util.spec_from_file_location(u,f'/home/claude/w1/sci22/{u}.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);return m
G=[('Ⅵ 동물과 에너지',['S61','S62','S63','S64'],'소화·순환·호흡·배설','sci2_animal',['중2과학','동물과에너지','소화','순환','호흡','배설']),
   ('Ⅶ 전기와 자기',['S71','S72','S73'],'마찰 전기, 옴의 법칙, 직렬·병렬, 자기장과 전동기','sci2_elec22',['중2과학','전기와자기','옴의법칙','자기장']),
   ('Ⅷ 별과 우주',['S81','S82','S83'],'연주 시차, 별의 등급과 색, 우리은하와 우주 팽창','sci2_star22',['중2과학','별과우주','연주시차','별의등급'])]
C='①②③④⑤'
out=[]
for name,us,hook,camp,tags in G:
    ms=[load(u) for u in us]
    h=f'<p>안녕하세요, 노래로 외우는 암기과목 <b>암기쌤</b>입니다 😊<br>중2 과학 2학기 기말(2회고사) <b>{name}</b> 단원(2022 개정)을 시험에 나오는 것만 골라 정리했어요. {hook}까지 한 번에!</p>'
    h+='<h3>📚 소단원</h3><ul>'+''.join(f'<li>{m.U[1]} {m.U[2]}</li>' for m in ms)+'</ul><h3>✏️ 핵심 요점정리</h3>'
    for m in ms:
        h+=f'<h4>{m.U[1]} {m.U[2]}</h4><p>흐름: {html.escape(m.U[3])}</p><ul>'
        for l in m.NOTE:
            l=re.sub(r'\{\{(.+?)\}\}',r'\1',l)
            if l.startswith('▶'): continue
            h+=f'<li>{html.escape(l)}</li>'
        h+='</ul>'
    # 3 sample questions: one b from first three units, no box
    qs=[];pos=[1,3,0]
    for i,m in enumerate(ms[:3]):
        q=next(q for q in m.Q if q['t']=='b' and 'box' not in q and not q.get('fix'))
        o=q['o'][1:];p=pos[i];o.insert(p,q['o'][0]);qs.append((q,o,p))
    h+='<h3>📝 예상기출문제 맛보기</h3>'
    for i,(q,o,p) in enumerate(qs):
        h+=f'<p><b>{i+1}.</b> {html.escape(q["q"])}</p><p>'+'<br>'.join(f'{C[j]} {html.escape(x)}' for j,x in enumerate(o))+'</p>'
    h+='<details><summary><b>👉 정답과 해설 보기 (눌러서 펼치기)</b></summary>'
    for i,(q,o,p) in enumerate(qs):
        h+=f'<p><b>{i+1}번</b><br>[정답 {C[p]}] {html.escape(q["ex"][0].replace("개념 요약: ",""))}</p>'
    h+='</details>'
    h+=f'<h3>👉 단원별 40문제(기본·예상기출·심화) · 빈칸 채우기 · 오답노트는 홈페이지에서 무료로!</h3><p><a href="https://www.amgissam.com/?utm_source=tistory&utm_medium=post&utm_campaign={camp}"><b>www.amgissam.com</b></a><br>(중2 → 2학기 2회고사 → 과학)<br>문제마다 기출 빈출 별(★)이 표시되고, 틀린 문제는 오답노트에 자동 저장돼요.</p><h3>🎵 노래로 외우는 암기송은 유튜브 암기쌤에서</h3><p><a href="https://www.youtube.com/channel/UC4mAzED9DfkNf0IiysvZK6A">https://www.youtube.com/channel/UC4mAzED9DfkNf0IiysvZK6A</a></p><p>시험 잘 보세요! 친구들에게도 공유해 주세요 🙌</p>'
    out.append({'title':f'중2 과학 {name} 요약정리 + 예상기출문제 (2022 개정, 2학기 기말·2회고사)','html':h,'tags':tags+['2학기기말','암기쌤']})
json.dump(out,open('/home/user/amgissam-data/posts/batch3.json','w'),ensure_ascii=False,indent=1)
for x in out: print(x['title'],len(x['html']))

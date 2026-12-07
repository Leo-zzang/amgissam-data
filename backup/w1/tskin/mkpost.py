import json,random,html,sys
t=open('sdx3.js').read();i=t.index('window.LYX=')
SDX=json.loads(t[11:i].strip().rstrip(';'))
YT='https://www.youtube.com/channel/UC4mAzED9DfkNf0IiysvZK6A'
def post(key,grade,subj,exam,path,tags,extra=''):
    d=SDX[key];notes=d['notes'];qs=d['qs']
    rnd=random.Random(key)
    title=f"{grade} {subj} 2학기 {exam} 요점정리 + 단원별 예상문제 {len(qs)}문제 (무료)"
    E=html.escape
    h=[f"<p>안녕하세요, 노래로 외우는 암기과목 <b>암기쌤</b>입니다 😊<br>{E(grade)} {E(subj)} 2학기 {E(exam)} 준비, 핵심만 빠르게 정리해 드릴게요.</p>"]
    h.append("<h3>📚 시험 범위 (단원)</h3><ul>"+''.join(f"<li>{E(n[1])}</li>" for n in notes)+"</ul><p>※ 학교마다 시험 범위가 다를 수 있으니 꼭 학교 공지를 확인하세요.</p>")
    h.append("<h3>✏️ 꼭 외워야 할 핵심</h3><ul>"+''.join(f"<li>{E(n[3][0])}</li>" for n in notes[:6])+"</ul>")
    picks=[]
    for n in notes:
        q=[x for x in qs if x[0]==n[0]]
        if q: picks.append(q[0])
        if len(picks)==3:break
    qh=[];ans=[]
    for k,q in enumerate(picks,1):
        opts=q[2][:4] if len(q[2])>=4 else q[2]
        o=opts[:];rnd.shuffle(o);ans.append('①②③④⑤'[o.index(q[2][0])])
        qh.append(f"{k}. {E(q[1])} "+' '.join(f"{'①②③④⑤'[j]} {E(x)}" for j,x in enumerate(o)))
    h.append("<h3>📝 맛보기 문제</h3><p>"+'<br>'.join(qh)+f"</p><p>(정답: {' '.join(ans)})</p>")
    h.append(f"<h3>👉 단원별 20문제 · 빈칸 채우기 · 전체 요점정리는 홈페이지에서 무료로!</h3><p><a href=\"https://www.amgissam.com\">https://www.amgissam.com</a><br>({E(path)})</p>")
    h.append(extra)
    h.append(f"<h3>🎵 노래로 외우는 암기송은 유튜브 암기쌤에서</h3><p><a href=\"{YT}\">{YT}</a></p><p>시험 잘 보세요! 친구들에게도 공유해 주세요 🙌</p>")
    return {'title':title,'html':'\n'.join(h),'tags':tags}
P=[
 post('s','중2','과학','2회고사(기말)','중2 → 2학기 2회고사 → 과학',['중2과학','2학기기말','과학요점정리','중2기말','암기쌤']),
 post('v','중2','도덕','2회고사(기말)','중2 → 2학기 2회고사 → 도덕',['중2도덕','2학기기말','도덕요점정리','중2기말','암기쌤']),
 post('x','중2','기술·가정','2회고사(기말)','중2 → 2학기 2회고사 → 기술·가정',['중2기술가정','2학기기말','기술가정요점정리','중2기말','암기쌤']),
]
json.dump(P,open('posts/batch1.json','w'),ensure_ascii=False)
for p in P: print(p['title'])
open('posts/preview1.html','w').write('<meta charset=utf-8><style>body{font-family:sans-serif;max-width:760px;margin:20px auto;line-height:1.6}</style>'+''.join(f"<h1 style='border-top:3px solid #333;padding-top:16px'>{p['title']}</h1>{p['html']}<p>태그: {' '.join('#'+t for t in p['tags'])}</p>" for p in P))

def kpost():
    d=json.load(open('k1_data.json'))
    E=html.escape
    h=["<p>안녕하세요, 노래로 외우는 암기과목 <b>암기쌤</b>입니다 😊<br>중1 국어는 출판사(교과서 저자)마다 단원이 달라요. 내 교과서를 찾아 2학기 2회고사(기말) 범위를 확인하세요!</p>","<h3>📚 출판사별 시험 범위 (3·4단원)</h3><table border=\"1\" style=\"border-collapse:collapse;width:100%\"><tbody><tr><th>교과서</th><th>3단원</th><th>4단원</th></tr>"]
    for k,eps in d['EPS'].items():
        u3=' / '.join(e['t'] for e in eps if e['lab'][0]=='3');u4=' / '.join(e['t'] for e in eps if e['lab'][0]=='4')
        h.append(f"<tr><td>{E(d['NAMES'][k][3:])}</td><td>{E(eps[0]['u'][3:])}: {E(u3)}</td><td>{E(eps[2]['u'][3:])}: {E(u4)}</td></tr>")
    h.append("</tbody></table><p>※ 학교마다 시험 범위가 다를 수 있으니 꼭 학교 공지를 확인하세요. 동아(남궁민)는 준비 중입니다.</p>")
    h.append("<h3>✏️ 꼭 외워야 할 핵심</h3><ul><li><b>품사</b>: 체언(명사·대명사·수사), 용언(동사·형용사), 수식언(관형사·부사), 관계언(조사), 독립언(감탄사)</li><li><b>단어의 짜임</b>: 파생어 = 어근 + 접사 / 합성어 = 어근 + 어근</li><li><b>어휘의 양상</b>: 고유어·한자어·외래어 / 지역 방언·사회 방언 / 은어·유행어·전문어</li><li><b>추론하며 읽기</b>: 글 속 단서 + 배경지식으로 드러나지 않은 내용 짐작</li><li><b>주장하는 글</b>: 서론(문제·주장) → 본론(근거) → 결론(강조), 타당한 근거</li><li><b>토의</b>: 협력해 해결책 찾기 (토론 = 찬반으로 설득)</li></ul>")
    h.append("<h3>📝 맛보기 문제</h3><p>1. 다음 중 합성어는? ① 맨발 ② 밤낮 ③ 지우개 ④ 헛웃음<br>2. 특정 집단이 자기들끼리만 알도록 쓰는 말은? ① 전문어 ② 표준어 ③ 은어 ④ 유행어<br>3. 공동의 문제를 협력하여 해결하는 말하기는? ① 토론 ② 연설 ③ 면담 ④ 토의</p><p>(정답: ② ③ ④)</p>")
    h.append("<h3>👉 출판사별 단원 20문제 · 빈칸 채우기 · 요점정리는 홈페이지에서 무료로!</h3><p><a href=\"https://www.amgissam.com\">https://www.amgissam.com</a><br>(중1 → 2학기 2회고사 → 국어 → 내 출판사 선택)</p>")
    h.append(f"<h3>🎵 노래로 외우는 암기송은 유튜브 암기쌤에서</h3><p><a href=\"{YT}\">{YT}</a></p><p>시험 잘 보세요! 친구들에게도 공유해 주세요 🙌</p>")
    return {'title':'중1 국어 2학기 2회고사(기말) 출판사별 범위·요점정리 + 무료 예상문제 (천재·미래엔·비상·지학사·창비·해냄)','html':'\n'.join(h),'tags':['중1국어','2학기기말','국어요점정리','중1기말','암기쌤']}
EX='2회고사(기말)'
ALL=P+[
 post('n','중2','한문',EX,'중2 → 2학기 2회고사 → 한문',['중2한문','2학기기말','한문요점정리','중2기말','암기쌤']),
 post('y','중1','과학',EX,'중1 → 2학기 2회고사 → 과학',['중1과학','2학기기말','과학요점정리','중1기말','암기쌤']),
 post('z','중1','사회',EX,'중1 → 2학기 2회고사 → 사회',['중1사회','2학기기말','사회요점정리','중1기말','암기쌤']),
 post('u','중1','도덕',EX,'중1 → 2학기 2회고사 → 도덕',['중1도덕','2학기기말','도덕요점정리','중1기말','암기쌤']),
 kpost(),
 post('c','고1','통합과학',EX,'고1 → 2학기 2회고사 → 통합과학',['고1통합과학','2학기기말','통합과학요점정리','고1기말','암기쌤']),
 post('o','고1','통합사회',EX,'고1 → 2학기 2회고사 → 통합사회',['고1통합사회','2학기기말','통합사회요점정리','고1기말','암기쌤']),
 post('j','고1','한국사 일제강점기',EX,'고1 → 2학기 2회고사 → 한국사 일제강점기',['고1한국사','일제강점기','한국사요점정리','고1기말','암기쌤']),
 post('p','고2','사회와 문화',EX,'고2 → 2학기 2회고사 → 사회와 문화',['고2사회문화','사회와문화','2학기기말','사회문화요점정리','암기쌤']),
 post('r','고2','현대사회와 윤리',EX,'고2 → 2학기 2회고사 → 현대사회와 윤리',['고2윤리','현대사회와윤리','2학기기말','윤리요점정리','암기쌤']),
 post('b','고2','생명과학',EX,'고2 → 2학기 2회고사 → 생명과학',['고2생명과학','생명과학','2학기기말','생명과학요점정리','암기쌤']),
]
json.dump(ALL,open('posts/all.json','w'),ensure_ascii=False)
print(len(ALL));[print(i,p['title']) for i,p in enumerate(ALL)]

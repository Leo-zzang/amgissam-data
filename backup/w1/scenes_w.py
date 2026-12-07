STY = (", 3D animated movie style render, cute stylized chibi characters with bright happy pretty faces, "
       "background people show varied cheerful expressions and one is making a finger heart, a cute smiling cat or puppy somewhere in the scene, "
       "soft global illumination, rich detailed period-accurate environment, only 3 to 5 main characters, no crowd, "
       "no modern objects except the funny detail, no flags, no text, no letters --ar 16:9 --v 7")
STY_S = (", 3D animated movie style render, stylized chibi characters, gentle calm respectful mood, soft cinematic lighting, "
         "detailed period-accurate environment, no gore, no violence shown, no flags, no text, no letters --ar 16:9 --v 7")
FACE = "one background extra is making a hilariously exaggerated funny face"

# (subject, funny_detail|None, fun_label, gag, card_title, card_lines)
W = {
'01': [
 ("17th century English king on a golden throne declaring divine right, worried parliament members in a wood-panelled hall", "a parliament member is secretly playing a handheld game console", "게임기 하는 의원", "왕권신수설? 왕 권 신 수 없어!", "왕권신수설", ["17세기 영국 · 찰스 1세"]),
 ("parliament members presenting a big scroll petition to a frowning king in 1628", "the king wears heart-shaped sunglasses", "하트 선글라스 쓴 왕", "청원했는데 왕이 청~ 원 안 들어줘", "권리 청원 (1628)", ["의회 동의 없이 세금 X"]),
 ("royalist soldiers with feathered hats facing puritan parliament soldiers in plain clothes on a green English field", "a soldier rides a zebra instead of a horse", "얼룩말 탄 병사", "왕당파 vs 의회파, 편 먹기 시작!", "청교도 혁명", ["왕당파 vs 의회파"]),
 ("stern puritan leader in plain dark clothes and armor leading parliament army to victory, cheering soldiers", "a soldier is paragliding over the battlefield", "패러글라이딩 병사", "크롬웰이 크게 이겼다!", "크롬웰", ["의회파 승리"]),
 ("an empty royal throne with a fallen crown on a velvet cushion in a quiet hall, people look surprised", None, "", "왕이 사라졌다…", "찰스 1세 처형", ["공화정 수립 (1649)"]),
 ("strict puritan lord protector ruling, closed theaters with boarded doors, bored citizens", "a citizen secretly dances with a smartphone selfie stick", "몰래 셀카 찍는 시민", "호국경 너무 엄격해! 숨 막혀~", "크롬웰 독재", ["호국경 · 청교도 엄격"]),
 ("joyful parade welcoming a new king returning to London, people cheering in 1660 costume", "a dog wears a tiny crown too", "왕관 쓴 강아지", "왕정 복고! 왕이 돌아왔다~", "왕정 복고", ["찰스 2세"]),
 ("a royal couple, a dutch prince and an english princess, arriving by ship and accepting crowns peacefully", "a sailor is surfing beside the ship", "서핑하는 선원", "피 한 방울 안 흘린 명예혁명!", "명예혁명 (1688)", ["윌리엄과 메리 공동 왕"]),
 ("new king and queen signing a large Bill of Rights scroll with parliament members smiling", "a parliament member gives a thumbs up with a giant foam finger", "응원 손가락 든 의원", "권리 장전, 권리 짱짱!", "권리 장전 (1689)", ["의회 동의 없이 법·세금 X"]),
 ("a smiling king sitting quietly while parliament ministers debate and run the government in a grand hall", "the king is relaxing on a massage chair", "안마의자 앉은 왕", "왕은 군림만, 통치는 의회가!", "입헌 군주제", ["내각 책임제"]),
 ("three enlightenment philosophers in 18th century wigs discussing ideas in a cozy salon with books", "one philosopher wears VR goggles", "VR 고글 쓴 철학자", "생각이 번쩍! 계몽사상!", "계몽사상", ["로크 · 몽테스키외 · 루소"]),
 ("colonists in 1760s America angrily reading tax notices pinned to a wooden post in a colonial town", "a colonist is skateboarding past", "스케이트보드 타는 주민", "대표 없이 과세 없다!", "인지세법 반대", ["13개 식민지"]),
 ("colonists dressed in disguise throwing wooden tea chests from a ship into Boston harbor at night", "a seagull drinks tea from a cup", "차 마시는 갈매기", "차가 바다로 가서 차갑다!", "보스턴 차 사건 (1773)", ["영국 차 상자 폐기"]),
 ("minutemen farmers with muskets at a village green at dawn, tense but brave", "a farmer brings a dinosaur as a sidekick", "공룡 데리고 온 농부", "탕! 독립 전쟁 시작!", "렉싱턴·콩코드 전투", ["독립 전쟁 시작 (1775)"]),
 ("colonial leaders signing the Declaration of Independence in a sunny hall on July 4", "a delegate takes a selfie with the quill pen", "깃펜으로 셀카", "7월 4일, 미국 생일 축하해!", "독립 선언 (1776)", ["7월 4일 · 제퍼슨"]),
 ("a tall general in blue uniform leading continental army, french allies arriving with ships", "a soldier swings on a vine like a jungle hero", "넝쿨 타는 병사", "프랑스가 도와줬어, 메르시!", "독립 전쟁 승리", ["워싱턴 · 프랑스 지원"]),
 ("british redcoats surrendering peacefully at Yorktown, colonists celebrating", "a cat waves a tiny celebration ribbon", "리본 흔드는 고양이", "요크타운 승리! 영국 OK!", "파리 조약 (1783)", ["영국, 미국 독립 승인"]),
 ("delegates drafting the constitution, a big diagram of three branches as balanced scales on a wall without text", "a delegate is juggling three apples labeled nothing", "사과 저글링 대표", "셋으로 나눠 서로 견제!", "연방 헌법 (1787)", ["삼권 분립 · 연방제"]),
 ("first president taking the oath of office on a balcony in 1789, cheerful crowd of a few people", "a dog wears a tiny tricorn hat", "삼각모 쓴 강아지", "초대 대통령 취임 축하!", "조지 워싱턴", ["대통령제 공화정"]),
 ("english parliament on one side and american capitol style hall on the other, happy citizens holding hands across", "a citizen rides a pterosaur in the sky", "익룡 탄 시민", "시민이 주인 되는 세상!", "시민 혁명", ["영국 입헌 군주제 · 미국 민주 공화정"]),
],
'02': [
 ("three estates of old regime France as a pyramid: clergy and nobles sitting on top of a struggling commoner carrying them", "the commoner wears wireless earbuds", "이어폰 낀 평민", "제3신분, 어깨가 너무 무거워!", "구제도 (앙시앵 레짐)", ["제1·2신분 면세 · 제3신분 98%"]),
 ("french king louis in powdered wig counting an empty treasury chest, worried ministers", "a minister uses a calculator app on a phone", "계산기 앱 쓰는 장관", "나라 금고가 텅텅!", "재정 위기", ["미국 독립 지원 · 빚"]),
 ("estates general meeting in Versailles hall, commoners arguing for vote by head", "a deputy holds a giant foam hand", "거대 손 든 대표", "신분별 말고 머릿수로!", "삼부회 소집 (1789)", ["표결 방식 갈등"]),
 ("third estate deputies raising hands taking an oath in an indoor tennis court", "a deputy is spinning a tennis racket on a finger", "라켓 돌리는 대표", "테니스장에서 서약! 서~브!", "테니스코트 서약", ["국민 의회 · 헌법 제정까지"]),
 ("parisians storming a medieval fortress prison with towers, energetic but not violent, smoke and banners without text", "a citizen surfs on a wooden barrel", "나무통 서핑하는 시민", "바스타! 다 부숴!", "바스티유 습격", ["7월 14일 · 혁명 시작"]),
 ("assembly members proudly holding a scroll of rights of man, sunlight beams", "a deputy wears a sparkly party hat", "파티 모자 쓴 의원", "자유! 평등! 인권 선언!", "인권 선언", ["자유 · 평등 · 국민 주권"]),
 ("legislative assembly hall, a king with a smaller crown accepting a constitution book", "a dog chews a royal slipper", "왕 슬리퍼 무는 강아지", "왕도 헌법 지켜야 해~", "1791 헌법", ["입헌 군주제 · 입법 의회"]),
 ("french revolutionary volunteers marching to defend the border against austrian and prussian armies", "a soldier rides a T-rex", "티라노 탄 병사", "혁명 지키러 출동!", "혁명 전쟁", ["오스트리아 · 프로이센 간섭"]),
 ("national convention declaring a republic, people throwing confetti, an empty throne in the corner", None, "", "왕 없는 나라, 공화정!", "국민 공회 (1792)", ["공화정 선포 · 루이 16세 처형"]),
 ("a stern revolutionary leader giving a fiery speech, nervous people in a dark hall, tense but non-violent", "a listener secretly eats popcorn", "팝콘 먹는 청중", "무서운 공포 정치…", "로베스피에르", ["자코뱅 · 공포 정치"]),
 ("five directors arguing at a long table, papers flying, unstable mood", "one director is napping with a sleep mask", "수면 안대 쓴 총재", "총재가 다섯? 시끄러워~", "총재 정부", ["테르미도르 반동 후"]),
 ("young short general in a bicorne hat confidently stepping into government hall in 1799", "the general rides a hoverboard", "호버보드 탄 장군", "나폴레옹 등장! 나 폴래?", "통령 정부 (1799)", ["나폴레옹 쿠데타"]),
 ("coronation of an emperor in a grand cathedral, the emperor crowning himself", "a cat sits on the train of the robe", "망토 위 고양이", "내가 내 머리에 왕관 쏙!", "황제 즉위 (1804)", ["나폴레옹 황제"]),
 ("emperor presenting a thick law book to happy citizens in a courtroom", "a clerk stamps papers with a rubber duck", "고무 오리 도장", "법 앞에 모두 평등!", "나폴레옹 법전", ["민법전"]),
 ("french soldiers blocking british ships at european ports, traders shrugging", "a sailor fishes with a selfie stick", "셀카봉 낚시 선원", "영국이랑 장사 금지!", "대륙 봉쇄령", ["영국 경제 고립"]),
 ("french army struggling through deep snow in russia, cold but cute, warm scarves", "a soldier rides a polar bear", "북극곰 탄 병사", "러시아 겨울 너무 추워!", "러시아 원정 실패 (1812)", ["라이프치히 패배 (1813)"]),
 ("battlefield at Waterloo after the battle, the emperor walking away sadly into sunset", None, "", "워털루에서 끝…", "워털루 전투 (1815)", ["세인트헬레나 유배"]),
 ("european diplomats dancing at a grand ballroom congress in Vienna, a host chancellor directing", "a diplomat does a breakdance spin", "브레이크댄스 외교관", "회의는 춤춘다, 혁명 전으로!", "빈 체제", ["메테르니히 · 정통주의"]),
 ("parisians cheering in july sunshine then in a february snowy street, two scenes side by side, barricades with flowers", "a kid flies a drone overhead", "드론 날리는 아이", "7월에도 2월에도 혁명!", "7월 혁명 · 2월 혁명", ["1830 · 1848 · 남성 보통 선거"]),
 ("british workers peacefully marching with a long petition scroll to parliament in London", "a worker plays a guitar while marching", "기타 치며 행진", "노동자도 투표하자!", "차티스트 운동", ["선거법 개정 · 곡물법 폐지"]),
],
'03': [
 ("english countryside with coal mines, iron works and ships to colonies, sunny morning", "a miner rides a scooter", "킥보드 탄 광부", "준비 완료! 산업 혁명 출발!", "산업 혁명의 배경", ["석탄·철 · 식민지 시장"]),
 ("farmers leaving fenced sheep pastures and walking toward a smoky town with bundles", "a sheep wears sunglasses", "선글라스 낀 양", "울타리 치니 일손이 도시로!", "인클로저 운동", ["노동력 공급"]),
 ("weavers at home with hand looms contrasted with a big new factory with machines", "a weaver is livestreaming on a phone", "라이브 방송하는 직공", "손에서 기계로!", "공장제 기계 공업", ["가내 수공업 → 공장"]),
 ("inventor with a spinning jenny machine spinning many threads at once in a cottage", "a cat plays with yarn balls", "털실 갖고 노는 고양이", "제니가 니트 짜니?", "방적기", ["하그리브스 · 아크라이트"]),
 ("power loom weaving cloth fast in a bright factory, amazed workers", "a worker wears roller skates", "롤러스케이트 직공", "천이 쑥쑥! 역직기!", "방직기 (역직기)", ["카트라이트"]),
 ("inventor improving a big steam engine with gears and pistons, steam puffing", "the inventor wears VR goggles", "VR 고글 발명가", "와! 트였다!", "와트 증기 기관", ["석탄 → 기계 동력"]),
 ("early steam locomotive pulling cars on rails across a green countryside, people waving in 1825", "a passenger is paragliding beside the train", "기차 옆 패러글라이딩", "칙칙폭폭 철도 시대!", "스티븐슨 기관차 (1825)", ["철도 개통"]),
 ("paddle steamboat on a river and a telegraph operator tapping a key", "a duck rides on the steamboat roof", "증기선 지붕 위 오리", "따따따! 소식이 번개처럼!", "교통·통신 혁명", ["풀턴 증기선 · 모스 전신"]),
 ("map-like diorama of factories spreading from britain to belgium, france, germany, america, russia and japan as little towns", "a pterosaur carries a tiny factory", "공장 나르는 익룡", "산업 혁명 해외 진출!", "산업 혁명의 확산", ["벨기에 · 프랑스 · 독일 · 미국"]),
 ("factory owner in top hat counting profits and workers in caps operating machines", "the owner rides a zebra", "얼룩말 탄 공장주", "공장 주인 vs 노동자", "자본주의 확립", ["산업 자본가 · 노동자"]),
 ("crowded industrial city with smokestacks, narrow alleys, laundry lines", "a pigeon wears a tiny gas mask", "방독면 쓴 비둘기", "도시가 꽉꽉!", "도시화", ["런던 · 맨체스터"]),
 ("tired workers and child workers in a factory late evening, gentle sad mood, not harsh", None, "", "너무 오래 일해요…", "노동 문제", ["장시간 · 저임금 · 아동 노동"]),
 ("angry weavers breaking a loom with a hammer in a workshop, cartoonish not violent", "a weaver wears boxing gloves", "권투 장갑 낀 직공", "기계 때문에 일자리 잃었어!", "러다이트 운동", ["기계 파괴 운동"]),
 ("workers gathering in a hall forming a union, shaking hands, hopeful", "a worker gives a finger heart with oven mitts", "주방장갑 손하트", "뭉치면 강하다!", "노동조합", ["공장법 · 노동 시간 단축"]),
 ("idealistic reformer showing a model community village with school and gardens to workers", "a kid rides a skateboard through the village", "보드 타는 아이", "다 같이 잘 살자!", "초기 사회주의", ["오언 · 이상적 공동체"]),
 ("two bearded thinkers writing a manifesto by candlelight in a study full of books", "one thinker uses a laptop", "노트북 쓰는 사상가", "노동자여 단결하라!", "마르크스 · 엥겔스", ["공산당 선언"]),
 ("a busy department store and mass-produced goods, middle class family shopping", "a shopper rides a dinosaur", "공룡 타고 쇼핑", "대량 생산, 대량 소비!", "생활의 변화", ["중간 계급 성장"]),
 ("people checking a big station clock and train timetable board without text", "a man runs with a smartwatch", "스마트워치 보며 달리기", "기차 시간 지켜! 늦으면 놓쳐!", "시간 관념 변화", ["철도 시간표"]),
 ("workers building sewers, parks and clean water pumps in a city, smiling", "a worker surfs in the clean water fountain", "분수에서 서핑", "깨끗한 도시 만들기!", "도시 환경 개선", ["상하수도 · 공원"]),
 ("children leaving a factory and entering a bright school with books, happy", "a puppy carries a school bag", "책가방 멘 강아지", "일 대신 공부하러 가자!", "공장법 · 교육 확대", ["아동 노동 제한"]),
],
}
def prompt(k, i):
    s, g = W[k][i][0], W[k][i][1]
    if g:
        return f"{s}, funny detail: {g}, {FACE}{STY}"
    return s + STY_S
if __name__ == '__main__':
    for k in W:
        print(k, len(W[k]))
    print(prompt('01', 0)); print(len(prompt('01', 0)))

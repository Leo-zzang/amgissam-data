import asyncio,subprocess,sys,json
from playwright.async_api import async_playwright
CAST={
 't12':[['빨간 갑옷 소녀','노트 정리 3회 완료'],['녹색 갑옷 소년','졸다가 2번 깨어남'],['페트병 로켓 할아버지','무사히 착지 성공'],['휴지 감은 아이','휴지 두 롤 협찬']],
 't11':[['빨간 갑옷 소녀','노트 정리 3회 완료'],['녹색 갑옷 소년','졸다가 2번 깨어남'],['페트병 로켓 할아버지','세계 일주 중'],['시장 상인들','보성 녹차 한 잔 대접']],
 't13':[['빨간 갑옷 소녀','노트 정리 3회 완료'],['녹색 갑옷 소년','졸다가 2번 깨어남'],['선글라스 막춤 아저씨','출연료 대신 떡 한 접시'],['기차역 사람들','이산가족 상봉 응원']],

 'hs1_04':[['빨간머리 소녀','수중세라믹관리사 체험 1일'],['갈색머리 소년','발판 위에서 접시 탑 사수'],['아기 염소','남쪽 산길 동행 엑스트라'],['오리 가족','대농장 논길 행진']],
 'hs1_03':[['빨간머리 소녀','주판 속도 신기록 달성'],['갈색머리 소년','동전탑 와르르 3회'],['흰 강아지','만월대 일출 엑스트라'],['주황 고양이','쌀가마 위에서 낮잠']],
 'hs1_02':[['빨간머리 소녀','대왕암 파도에 흠뻑 2회'],['갈색머리 소년','나무 사자탈에 30분 갇힘'],['나무 사자','우산국 사람들 깜짝 놀래킴'],['갈매기 떼','대왕암 일출 엑스트라']],
 'hs1_01':[['빨간머리 소녀','빗살무늬 토기에 조개 가득'],['갈색머리 소년','고인돌 끌기 응원단장'],['지각한 호랑이','감독님께 혼나고 반성 중'],['함박눈','촬영 하루 쉬게 해 줌']],
 't14':[['빨간머리 소녀','논에서 꽈당 1회'],['녹색 갑옷 소년','시소 타고 하늘 여행'],['줄 맞춘 오리 가족','행진 연습 100번'],['스케이트보드 할머니','묘기 성공률 100%']],
 't15':[['빨간머리 소녀','기름에 미끄러짐 2회'],['녹색 갑옷 소년','풍차 날개에서 빙글빙글'],['LNG선 펭귄','집 같은 배 찾음'],['태양광 그늘 양','낮잠 8시간']],
 't16':[['빨간머리 소녀','물범에게 간식 뺏김'],['녹색 갑옷 소년','세발자전거 낙엽 다이빙'],['땀 흘리는 지구','선풍기 3대 사용 중'],['로봇청소기 고양이','공짜 택시 이용 중']],
}
# 마지막 '오늘의 교훈' 20개 (형님 2026-12-05): 시험마다 곡 순서대로 1번부터 돌려 씀. 출연진은 '이름 — 한 일' 한 줄씩
LESSONS=[
 '천 리 길도<br>한 걸음부터',
 '반복은<br>기억의 어머니',
 '오늘 외운 한 줄이<br>시험장에서 나를 구한다',
 '티끌 모아<br>태산',
 '아는 만큼 보이고<br>외운 만큼 맞힌다',
 '늦었다고 생각할 때가<br>가장 빠를 때',
 '공부는 엉덩이로 한다<br>딱 10분만 더',
 '틀린 문제는<br>보물 지도다',
 '오늘 할 공부를<br>내일로 미루지 말자',
 '꾸준함이<br>재능을 이긴다',
 '자기 전 5분 복습이<br>내일의 1점',
 '헷갈리면 짝꿍으로<br>외우면 안 헷갈린다',
 '시작이<br>반이다',
 '소리 내어 부르면<br>두 배로 기억난다',
 '작은 성공이 모여<br>큰 자신감이 된다',
 '쉬는 것도<br>공부의 일부',
 '모르는 건 부끄러운 게 아니라<br>그냥 두는 게 아쉬운 것',
 '오답 노트는<br>나만의 족보',
 '어제의 나보다<br>한 줄만 더',
 '포기하지 않으면<br>실패가 아니다',
]
# 12-11 형님: 한국사1부터 '요즘 신세대식' 교훈. 곡마다 다르게, 순서대로 씀.
LESSONS_NEW=[
 '갓생은<br>오늘 한 줄부터',
 '미루면<br>시험이 날 미룬다',
 '오늘의 폰은<br>내일의 재시험',
 '외운 건<br>배신 안 한다',
 '벼락치기는<br>벼락 맞는다',
 '1회독은 국룰,<br>3회독은 찐',
 '킹받으면<br>한 문제 더',
 '시험은 템빨 아니고<br>복습빨',
 '오답노트는<br>내 공략집',
 '틀린 문제는<br>레벨업 경험치',
 '잠은 최고의<br>암기 버프',
 '끝까지 버틴 자가<br>최종 보스',
 '알림 끄고<br>집중 켜고',
]
NEW_OF={f'hs1_{i:02d}':i-1 for i in range(1,14)}  # 한국사1 01~13곡
# 곡 키 → 교훈 번호(0부터). 시험마다 첫 곡이 0번.
LESSON_OF={'hs1_01':0}
LESSON_OF.update({k:i for i,k in enumerate(['t09','t10','t11','t12','t13','t14','t15','t16','t17','t18','t19'])})  # 통합사회2 2회고사 곡 순서
# 12-11 형님: 한국사1부터 끝 문구는 구독 대신 홈페이지 예상 기출문제 안내
ENDTXT={'hs1_01':'예상 기출문제<br>풀어 보세요!','hs1_02':'예상 기출문제<br>풀어 보세요!','hs1_03':'예상 기출문제<br>풀어 보세요!','hs1_04':'예상 기출문제<br>풀어 보세요!'}
def lesson(k):
    if k in NEW_OF: return LESSONS_NEW[NEW_OF[k]%len(LESSONS_NEW)]
    return LESSONS[LESSON_OF.get(k,0)%len(LESSONS)]
async def m(k,V,out,img1,img2,dur=10,snap=None):
    W,H=(1080,1920) if V else (1920,1080)
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':W,'height':H})
        await pg.add_init_script('window.CFG='+json.dumps({'V':V,'img1':img1,'img2':img2,'cast':CAST[k],'motto':lesson(k),'dur':dur,'endText':ENDTXT.get(k,'')},ensure_ascii=False))
        await pg.goto('file:///home/claude/w1/endcred.html');await pg.wait_for_timeout(1500)
        if snap:
            for t in snap:
                await pg.evaluate(f'render({t})');await pg.screenshot(path=f'/tmp/cred_{k}_{int(V)}_{t}.jpg',type='jpeg',quality=75)
        else:
            ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
            for f in range(dur*30):
                await pg.evaluate(f'render({f/30})');ff.stdin.write(await pg.screenshot(type='jpeg',quality=88))
            ff.stdin.close();ff.wait()
        await b.close()
if __name__=='__main__':
    k,V,out,i1,i2=sys.argv[1],int(sys.argv[2]),sys.argv[3],sys.argv[4],sys.argv[5]
    snap=[float(x) for x in sys.argv[6].split(',')] if len(sys.argv)>6 else None
    asyncio.run(m(k,V,out,i1,i2,snap=snap))

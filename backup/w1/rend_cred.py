import asyncio,subprocess,sys,json
from playwright.async_api import async_playwright
CAST={
 't09':[['빨간머리 소녀','돼지 저금통에 머리 낌 1회'],['녹색 갑옷 소년','달걀 바구니 와르르'],['금고 위 햄스터','낮잠 3시간 연장'],['눈 가린 강아지','신용 점수 차마 못 봄']],
 't10':[['빨간머리 소녀','바나나 범벅 탈출'],['녹색 갑옷 소년','날아온 생선에 뺨 한 대'],['상자 위 고양이','제일 높은 곳 독차지'],['컨테이너 크레인','오늘도 무사고']],
 't12':[['빨간 갑옷 소녀','노트 정리 3회 완료'],['녹색 갑옷 소년','졸다가 2번 깨어남'],['페트병 로켓 할아버지','무사히 착지 성공'],['휴지 감은 아이','휴지 두 롤 협찬']],
 't11':[['빨간 갑옷 소녀','노트 정리 3회 완료'],['녹색 갑옷 소년','졸다가 2번 깨어남'],['페트병 로켓 할아버지','세계 일주 중'],['시장 상인들','보성 녹차 한 잔 대접']],
 't13':[['빨간 갑옷 소녀','노트 정리 3회 완료'],['녹색 갑옷 소년','졸다가 2번 깨어남'],['선글라스 막춤 아저씨','출연료 대신 떡 한 접시'],['기차역 사람들','이산가족 상봉 응원']],

 't14':[['빨간머리 소녀','논에서 꽈당 1회'],['녹색 갑옷 소년','시소 타고 하늘 여행'],['줄 맞춘 오리 가족','행진 연습 100번'],['스케이트보드 할머니','묘기 성공률 100%']],
 't15':[['빨간머리 소녀','기름에 미끄러짐 2회'],['녹색 갑옷 소년','풍차 날개에서 빙글빙글'],['LNG선 펭귄','집 같은 배 찾음'],['태양광 그늘 양','낮잠 8시간']],
 't16':[['빨간머리 소녀','물범에게 간식 뺏김'],['녹색 갑옷 소년','세발자전거 낙엽 다이빙'],['땀 흘리는 지구','선풍기 3대 사용 중'],['로봇청소기 고양이','공짜 택시 이용 중']],
 't17':[['빨간머리 소녀','짝꿍 대사 바꿔 말하기 1회'],['녹색 갑옷 소년','시소에서 하늘로 발사'],['시소 위 도넛','끝까지 살아남음'],['눈 가린 다람쥐','차마 못 봄']],
 't18':[['빨간머리 소녀','부저 꽃가루 얼굴 정통'],['녹색 갑옷 소년','녹차밭 미끄럼틀 1회'],['녹차 바구니','찻잎 우수수 대방출'],['촬영 스태프','웃음 참기 실패']],
 't19':[['빨간머리 소녀','사탕 유리병 앞에서 군침'],['녹색 갑옷 소년','펭귄 걸음 완벽 복사'],['펭귄 군단','줄 맞춰 행진 100점'],['메가폰 감독','웃느라 컷 못 외침']],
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
# 곡 키 → 교훈 번호(0부터). 시험마다 첫 곡이 0번.
LESSON_OF={k:i for i,k in enumerate(['t09','t10','t11','t12','t13','t14','t15','t16','t17','t18','t19'])}  # 통합사회2 2회고사 곡 순서
def lesson(k): return LESSONS[LESSON_OF.get(k,0)%len(LESSONS)]
CAP=['','']
async def m(k,V,out,img1,img2,dur=10,snap=None):
    W,H=(1080,1920) if V else (1920,1080)
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':W,'height':H})
        await pg.add_init_script('window.CFG='+json.dumps({'V':V,'img1':img1,'img2':img2,'cast':CAST[k],'cap1':CAP[0],'cap2':CAP[1],'motto':lesson(k),'dur':dur},ensure_ascii=False))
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
    snap=[float(x) for x in sys.argv[6].split(',')] if len(sys.argv)>6 and sys.argv[6] else None
    if len(sys.argv)>8: CAP[0],CAP[1]=sys.argv[7],sys.argv[8]
    asyncio.run(m(k,V,out,i1,i2,snap=snap))

"""통합사회1 암기송 가사(lyrics_a/b.txt) → suno_ts1.json · lyrics_ts1.md, 기출 개념 대조와 형식 검사."""
import json, re, sys
from pathlib import Path
D = Path(__file__).resolve().parent
T = ', 1-bar intro under 3 seconds, vocals louder than the beat, clear Korean diction, decisive ending, no fade out, full length song over 3 minutes 30 seconds'
# 형님 참고곡 스타일(music_reuse.md) 요약
STYLE = {
 'obv': ('Obviously', 'Electroclash with a pinch of UK bass and a dash of bass house, shaken groove, catchy repetitive chant hook, rhythmic talk-sung vocals, punchy bass'),
 'kkt': ('끝났어요', 'up-tempo electropop with industrial and dark trap fusion, synth-wave pads, dubstep/post-trap drops, strong drum-machine beats, simple catchy verse-chorus hooks, smooth clear female vocals'),
 'sil': ('SILK', '134 BPM, F# minor, dark vogue house with UK garage swing, punchy bass and crisp drums, bright clear high male tenor lead with solid chest voice, precise rhythmic rap verses, long legato chorus, natural harmonies'),
 'kpg': ('Smoooth', 'K-pop with glitch electronic production, stuttering glitchy synth chops, punchy dance beat, bright catchy idol-style group vocals with rap parts'),
 'afr': ('Come Closer', 'K-pop with Afro-dancehall and Korean hip-hop/R&B, syncopated 103 BPM groove in B minor, heavy bouncing bass, crisp punchy drums, plucky Caribbean-inspired melodies, rich male crooning vocals trading with a gritty commanding rap'),
 'blk': ('Black Box', 'EDM electronic rock with gothic dark atmosphere, driving distorted synth bass and live rock drums, dramatic build-ups and big drops, powerful clear lead vocal'),
 'dia': ('Diamonus', 'deep melodic house, 124 BPM, dark atmospheric club groove, driving sub-bass, four-on-the-floor kick, sidechained pads, evolving synth arpeggios, clear upfront airy female vocals with light reverb'),
 'smo': ('카케구루이', 'alternative pop with trap beat, deep 808 bass and crisp hi-hat rolls, moody catchy melody, confident clear lead vocal mixing singing and rap'),
 'rus': ("I'm alive", 'fast A minor late-90s Eurodance with gospel choir lift, electropop and Japanese disco touches, floating space-ambient synth pads, cello line, rhythm-driven house beat, clear bright female vocals'),
 'fre': ('I Am the Fire', '1980s Latin freestyle and electro funk, retrowave synth pads, syncopated Latin percussion with cowbell, congas and timbales, electro kick and sharp clap, acid 303 bassline, bright vintage synth stabs, clear vocals with short rap parts'),
 'funk': ('고구려와 백제 후보 3번', 'lively funk hip-hop, 112 bpm, bouncy slap bass, bright punchy brass section, crisp live drums, funky guitar, playful rap verses with a catchy group chorus, clear Korean vocals'),
 'orch': ('고구려와 백제 후보 1번', 'orchestral hip-hop, 96 bpm, majestic brass and sweeping strings, heavy drums, confident clear male rap verses, powerful soaring female chorus, inspiring and bright'),
 'quiz': ('통합사회2 문답송', 'K-pop girl group quiz show style pop with game buzzer sounds, punchy drums and synth stabs, one member asks questions and the group shouts answers, energetic call and response, 124 bpm'),
}
# 기출에 나온 개념: (단원, 개념, 출제 학교, 곡, 가사에 꼭 있어야 할 말)
BY, SH, CA, GG, CD, GR = '백영', '세화여', '천안중앙', '경기여', '창덕여', '가락'
H24, H25, GD, YS = '24년 9월 학평', '25년 10월 학평', '경기도 자료집', '수능 예시'
JD, SL, WJ = '중대부고', '송림고', '완자 기출PICK'
EXAM = [
 ('Ⅰ', '네 관점 구분과 질문 예시', [BY, SH, CA, GG], '01', '역사적 배경|시대적 맥락|네트워크|사회 구조|사회 제도|가치 판단|규범'),
 ('Ⅰ', '통합적 관점의 필요성·탐구 순서', [BY, SH, CA, GG], '01', '통합적 관점|개별 관점|다각적|주제와 목적'),
 ('Ⅱ', '행복 기준의 상대성(시대·지역)', [SH, GG], '02', '상대성|헬레니즘|중세|자율|화목'),
 ('Ⅱ', '유교·불교·도가', [BY, SH], '02', '예로 돌아가라|연기|불성|팔정도|자비|무위|무욕'),
 ('Ⅱ', '정약용 열복·청복, 물질적·정신적 가치', [GG], '02', '열복|청복|물질적 가치|정신적 가치'),
 ('Ⅱ', '소크라테스·아리스토텔레스', [BY, SH, CA], '03', '검토하지 않는 삶|이성|중용|습관'),
 ('Ⅱ', '에피쿠로스(아타락시아·죽음관)·스토아', [BY, SH, CA], '03', '아타락시아|아파테이아|죽음|정념'),
 ('Ⅱ', '벤담·밀·칸트, 쾌락의 역설', [BY, SH], '03', '최대 다수|일곱 가지|밀은 질적|정언 명령|동기|쾌락의 역설'),
 ('Ⅱ', '민주주의·국민 주권·시민 참여', [BY, SH], '05', '국민 주권|투표|시민 단체|직접 민주주의'),
 ('Ⅱ', '도덕적 삶의 구성 요소, 로제토, 헬퍼스 하이', [BY, SH, GR], '05', '도덕적 사고|도덕적 감정|실천 의지|로제토|헬퍼스 하이'),
 ('Ⅲ', '자연재해 구분, 태풍 위험·가항 반원', [BY, SH, CA], '09', '위험 반원|가항 반원|환태평양|기상 재해|지형 재해'),
 ('Ⅲ', '태풍의 이점 세 가지(서술형)', [CA], '09', '무더위|가뭄 풀고|적조'),
 ('Ⅲ', '안전권', [BY], '09', '안전권|삼십사 조'),
 ('Ⅲ', '인간 중심주의·생태 중심주의', [BY, CA, GR], '10', '도구적 가치|내재적 가치|베이컨|데카르트|레오폴드'),
 ('Ⅲ', '싱어·칸트의 동물관', [BY], '10', '쾌고 감수|간접 의무'),
 ('Ⅲ', '동양의 자연관, 슬로시티·역간척·생태 도시', [BY, CA], '10', '천인합일|연기|무위자연|슬로시티|역간척|생태 도시'),
 ('Ⅲ', '환경 협약(람사르·몬트리올·바젤·파리 등)', [BY, CD, GR], '11', '람사르|몬트리올|바젤|런던|교토|파리|사막화 방지 협약|생물 다양성'),
 ('Ⅲ', '환경 문제의 원인과 특징', [BY, GR], '11', '자정 능력|국경|방목|프레온|온실가스'),
 ('Ⅲ', '정부·기업·시민 단체의 역할, 환경 영향 평가', [CD, GR], '12', '환경 영향 평가|배출권 거래제|그린피스|정화 시설|환경 마크'),
 ('Ⅲ', '쿠리치바·예테보리', [CD, GR], '12', '쿠리치바|예테보리|녹색 교환'),
 ('인구', '부양비·노령화 지수 계산, 고령 사회 구분', [BY], '13', '유소년 부양비|노년 부양비|총부양비|노령화 지수|초고령'),
 ('Ⅳ', '문화권과 점이 지대', [CA], '14', '점이 지대|문화권'),
 ('Ⅳ', '종교별 특징과 신자 수, 종교와 동물', [CA, GG], '14', '메카|히잡|갠지스|윤회|카스트|흰 코끼리|탁발|신자 수'),
 ('Ⅳ', '지역별 문화권 지도', [CA, GG], '15', '한자|아랍어|힌두교|방글라데시|게르만|라틴족|애버리지니|마오리'),
 ('Ⅳ', '리오그란데강 경계와 언어·종교(서술형)', [CA, GG], '15', '리오그란데강|영어와 개신교|에스파냐어와 가톨릭|포르투갈어'),
 ('Ⅳ', '문화 변동 요인(발명·발견·전파)', [SH], '16', '발명|발견|직접 전파|간접 전파|자극 전파|체로키|이두'),
 ('Ⅳ', '문화 동화·병존·융합', [SH], '17', '문화 동화|문화 병존|문화 융합|과달루페|정체성'),
 ('Ⅳ', '강제적·자발적 문화 접변(서술형)', [SH], '16', '강제적 접변|자발적 접변'),
 ('Ⅳ', '전통문화의 의의와 창조적 계승', [SH], '17', '유대감|자긍심|창조적 계승'),
 ('Ⅴ', '녹지 감소·홍수, 열섬 현상(서술형)', [CD, GR], '21', '불투수|도시 홍수|열섬|인공 열|바람길'),
 # 2026-12-25 문항별 대조에서 채운 것
 ('Ⅰ', '정보화와 사회 구조, 욕구·양심의 윤리', [GG], '01', '정보화|욕구에 바탕|양심에 바탕'),
 ('Ⅱ', '실천적 지혜, 지적인 덕과 품성의 덕', [BY, H25], '03', '실천적 지혜|지적인 덕|품성의 덕'),
 ('Ⅱ', '인간의 존엄성과 민주주의', [H25], '05', '존엄성'),
 ('Ⅲ', '태풍의 이동과 시기, 폭설', [BY, H24], '09', '중위도|초가을|폭설'),
 ('Ⅲ', '멸종 위기 생물 협약, 미세 먼지', [BY, H24, H25], '11', '멸종 위기|워싱턴 협약|호흡기'),
 ('Ⅱ', '에피쿠로스의 이성과 덕', [YS], '03', '이성과 덕으로'),
 ('Ⅲ', '열대림 파괴와 온실가스, 쓰레기 섬', [GD, YS], '11', '쓰레기 섬|해류|온실가스는 늘어'),
 ('Ⅳ', '자문화 중심주의·사대주의·상대주의·보편 윤리', [H25], '18', '자문화 중심주의|문화 사대주의|문화 상대주의|보편 윤리'),
 ('Ⅳ', '동화주의와 다문화주의', [H25], '19', '동화주의|다문화주의|용광로|샐러드 볼'),
 ('Ⅱ', '정주 환경과 택리지', [BY, SH, GR], '04', '정주 환경|지리|생리|인심|산수'),
 ('Ⅱ', '소득과 행복(디턴), 복지 제도', [BY, GR], '04', '디턴|상대적 박탈감|복지'),
 ('Ⅱ', '행복 지수(인간 개발 지수·부탄 등)', [GG, GR], '04', '인간 개발 지수|세계 행복 보고서|국민 총행복|더 나은 삶 지수'),
 ('Ⅲ', '열대·건조의 기후와 의식주', [BY, SH, CA, GG], '06', '십팔 도|고상 가옥|흙벽돌집|깐두라|게르|사바나'),
 ('Ⅲ', '플랜테이션·화전·오아시스 농업', [SH, CA, GG], '06', '플랜테이션|화전|오아시스|외래 하천|싱가포르|다윈'),
 ('Ⅲ', '서안 해양성·지중해성·고산 기후', [BY, SH, CA, GG], '07', '편서풍|낙농업|수목 농업|안데스|알파카|백야'),
 ('Ⅲ', '냉대·한대, 낮 길이, 유목 공통점', [BY, SH, GG], '07', '이즈바|북반구|순록|여름 낮|연교차|유목이 공통점'),
 ('Ⅲ', '사막여우와 순록', [SH], '06', '사막여우'),
 ('Ⅲ', '카르스트·피오르·화산 지형, 지형별 발전', [BY, SH, CA, GG], '08', '파묵칼레|할롱 베이|피오르|지열 발전|수력 발전|조력 발전'),
 ('Ⅲ', '알프스 목축, 라인강, 갯벌과 모래 해안', [SH], '08', '여름에 산으로|라인강|조류|파랑'),
 ('Ⅴ', '산업 구조 변화와 도시화 곡선', [CD, GR, JD], '20', '일차 산업|삼차|이촌 향도|종착'),
 ('Ⅴ', '도시 생활 양식과 인간 소외', [CD, GR, JD], '20', '익명성|인간 소외|전문화|핵가족|일인 가구'),
 ('Ⅴ', '도시 내부 분화, 인구 공동화(서술형), 대도시권', [CD, GR, JD], '21', '도심|접근성|인구 공동화|부도심|위성 도시|대도시권|교외화'),
 ('Ⅴ', '중간 지역, 개발 제한 구역, 주간 인구 지수', [CD, GR], '21', '중간 지역|개발 제한 구역|안산|주간 인구 지수|상주인구'),
 ('Ⅴ', '도시 문제 대책', [CD, GR], '21', '공공 주택|대중교통|도시 재생'),
 ('Ⅴ', '시간 거리 단축의 영향', [CD, GR, JD], '22', '시간 거리 단축|생활 공간|무역|지역 격차'),
 ('Ⅴ', '산업 사회와 정보 사회, 정보 격차', [JD, H24], '23', '대량 생산|다품종|정보 격차|쌍방향'),
 ('Ⅴ', '인터넷 중독·사생활 침해의 개인적 노력', [JD], '23', '인터넷 중독|사용 시간|비밀번호|사이버 범죄'),
 ('Ⅴ', '지역 조사 단계, 실내·야외 조사', [SH, H24, H25], '24', '실내 조사|야외 조사|수집|분석|설문'),
 ('Ⅴ', '근교 촌락과 원격 촌락의 변화', [JD], '25', '상업적 농업|겸업농가|일손 부족|유휴 경작지|성비'),
 ('Ⅴ', '지리적 표시제(서술형)', [JD], '25', '지리적 표시제'),
 ('Ⅳ', '산업에 따른 문화권, 중국의 음식 문화', [SL], '14', '농경|유목|출근길|만두와 면|야크'),
 ('Ⅳ', '문화 이해 태도 구분과 보편 윤리로 성찰', [SL], '18', '국수주의|정체성|문화 성찰|침 뱉는 인사'),
 ('Ⅳ', '다문화 사회의 긍정적 영향과 이민자 정책', [SL], '19', '노동력|용광로|샐러드 볼|히잡'),
 ('Ⅳ', '문화 융합·병존 사례', [SL, WJ], '17', '산신각|재즈|이태원|차이나타운|라이스버거'),
 ('Ⅳ', '문익점의 목화와 한류', [SL, WJ], '16', '문익점|드라마|목화씨'),
 ('Ⅱ', '맹자의 항산과 항심, 객관적·주관적 조건', [WJ], '04', '항산|항심|객관적 조건|주관적 조건'),
 ('Ⅱ', '권위주의와 민주적 제도, 정치적 무관심', [WJ], '05', '권위주의|복수 정당제|의회 제도|무관심|역지사지'),
 ('Ⅱ', '근대의 행복, 만족할 줄 아는 삶', [WJ], '02', '자유와 평등|만족할 줄|물처럼|배우고 익히며'),
 ('Ⅲ', '세계 지형의 형성 원인', [WJ], '08', '간헐천|판의 충돌|북섬은 화산|하천'),
 ('Ⅲ', '지진 해일, 재난 지원금, 환경권', [WJ], '09', '불의 고리|느려지지만|재난 지원금|환경권'),
 ('Ⅲ', '온난화와 우리나라, 아랄해, 미세 플라스틱', [WJ], '11', '열대야|봄꽃|첫서리|아랄해|팜유'),
 ('Ⅲ', '에코 지능, 개인과 정부의 노력 구분', [WJ], '12', '에코 지능|고기를 덜|녹색 성장'),
 ('Ⅴ', '평형수, 검역, 연륙교', [WJ], '22', '평형수 처리 장치|검역|섬과 육지'),
]
def load():
    S = []
    for f in ('lyrics_a.txt', 'lyrics_b.txt'):
        for b in re.split(r'^=== ', (D / f).read_text('utf-8'), flags=re.M)[1:]:
            h, body = b.split('\n', 1); n, t, u, s = [x.strip() for x in h.split('|')]
            S.append(dict(no=n, name=t, unit=u, ref=STYLE[s][0], title=f'{t} (고1 통합사회1 {n})', style=STYLE[s][1] + T, lyrics=body.strip()))
    return S
def check(S):
    bad = []; L = {s['no']: s['lyrics'] for s in S}
    if [s['no'] for s in S] != [f'{i:02d}' for i in range(1, 27)]: bad.append('곡 번호')
    for s in S:
        if re.search(r'[0-9A-Za-z]', re.sub(r'\[[^\]]*\]', '', s['lyrics'])): bad.append(f"{s['no']} 숫자·영문")
        if '암기쌤' in s['lyrics'] or not s['lyrics'].endswith('시험 전에 한 번 더\n구독하고 같이 외워요'): bad.append(f"{s['no']} 끝맺음")
        if s['lyrics'].count('[Chorus]') != 2: bad.append(f"{s['no']} 후렴")
    for u, c, sch, n, ks in EXAM:
        m = [k for k in ks.split('|') if k not in L[n]]
        if m: bad.append(f'{n} {c}: 빠짐 {m}')
    return bad
if __name__ == '__main__':
    S = load(); bad = check(S)
    for s in S: print(s['no'], s['name'], len(s['lyrics']), '자 · 한글', len(re.findall('[가-힣]', s['lyrics'])))
    print('기출 개념', len(EXAM), '항목 /', '문제 없음' if not bad else '\n'.join(bad))
    if bad: sys.exit(1)
    (D / 'suno_ts1.json').write_text(json.dumps(S, ensure_ascii=False, indent=1), 'utf-8')
    (D / 'lyrics_ts1.md').write_text('# 고1 통합사회1 암기송 가사 초안 (26곡)\n\n' + '\n'.join(f"## {s['no']} {s['name']}\n\n- 단원: {s['unit']}\n- 스타일 참고곡: {s['ref']}\n- Style: {s['style']}\n\n```\n{s['lyrics']}\n```\n" for s in S), 'utf-8')

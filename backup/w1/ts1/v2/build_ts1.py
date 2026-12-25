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
 'quiz': ('통합사회2 문답송', 'K-pop girl group quiz show style pop with game buzzer sounds, punchy drums and synth stabs, one member asks questions and the group shouts answers, energetic call and response, 124 bpm'),
}
# 기출에 나온 개념: (단원, 개념, 출제 학교, 곡, 가사에 꼭 있어야 할 말)
BY, SH, CA, GG, CD, GR = '백영', '세화여', '천안중앙', '경기여', '창덕여', '가락'
H24, H25, GD, YS = '24년 9월 학평', '25년 10월 학평', '경기도 자료집', '수능 예시'
EXAM = [
 ('Ⅰ', '네 관점 구분과 질문 예시', [BY, SH, CA, GG], '01', '역사적 배경|시대적 맥락|네트워크|사회 구조|사회 제도|가치 판단|규범'),
 ('Ⅰ', '통합적 관점의 필요성·탐구 순서', [BY, SH, CA, GG], '01', '통합적 관점|개별 관점|다각적|주제와 목적'),
 ('Ⅱ', '행복 기준의 상대성(시대·지역)', [SH, GG], '02', '상대성|헬레니즘|중세|자율|화목'),
 ('Ⅱ', '유교·불교·도가', [BY, SH], '02', '예로 돌아가라|연기|불성|팔정도|자비|무위|무욕'),
 ('Ⅱ', '정약용 열복·청복, 물질적·정신적 가치', [GG], '02', '열복|청복|물질적 가치|정신적 가치'),
 ('Ⅱ', '소크라테스·아리스토텔레스', [BY, SH, CA], '03', '검토하지 않는 삶|이성|중용|습관'),
 ('Ⅱ', '에피쿠로스(아타락시아·죽음관)·스토아', [BY, SH, CA], '03', '아타락시아|아파테이아|죽음|정념'),
 ('Ⅱ', '벤담·밀·칸트, 쾌락의 역설', [BY, SH], '03', '최대 다수|일곱 가지|밀은 질적|정언 명령|동기|쾌락의 역설'),
 ('Ⅱ', '정주 환경과 택리지', [BY, SH, GR], '04', '정주 환경|지리|생리|인심|산수'),
 ('Ⅱ', '소득과 행복(디턴), 복지 제도', [BY, GR], '04', '디턴|상대적 박탈감|복지'),
 ('Ⅱ', '민주주의·국민 주권·시민 참여', [BY, SH], '04', '국민 주권|투표|시민 단체|직접 민주주의'),
 ('Ⅱ', '도덕적 삶의 구성 요소, 로제토, 헬퍼스 하이', [BY, SH, GR], '04', '도덕적 사고|도덕적 감정|실천 의지|로제토|헬퍼스 하이'),
 ('Ⅱ', '행복 지수(인간 개발 지수·부탄 등)', [GG, GR], '04', '인간 개발 지수|세계 행복 보고서|국민 총행복|더 나은 삶 지수'),
 ('Ⅲ', '기후 구분과 의식주', [BY, SH, CA, GG], '05', '십팔 도|고상 가옥|흙벽돌집|이즈바|깐두라|게르'),
 ('Ⅲ', '서안 해양성·지중해성·사바나·고산 기후', [BY, SH, CA, GG], '05', '편서풍|낙농업|수목 농업|사바나|안데스|백야'),
 ('Ⅲ', '플랜테이션·화전·관개 농업, 유목 공통점', [SH, CA, GG], '05', '플랜테이션|화전|오아시스|외래 하천|유목이 공통점'),
 ('Ⅲ', '동물의 환경 적응(사막여우·순록)', [SH], '05', '사막여우|순록'),
 ('Ⅲ', '카르스트·피오르·화산 지형, 지형별 발전', [BY, SH, CA, GG], '06', '파묵칼레|할롱 베이|피오르|지열 발전|수력 발전|조력 발전'),
 ('Ⅲ', '자연재해 구분, 태풍 위험·가항 반원', [BY, SH, CA], '06', '위험 반원|가항 반원|환태평양|기상 재해|지형 재해'),
 ('Ⅲ', '태풍의 이점 세 가지(서술형)', [CA], '06', '무더위|가뭄 풀고|적조'),
 ('Ⅲ', '안전권', [BY], '06', '안전권|삼십사 조'),
 ('Ⅲ', '인간 중심주의·생태 중심주의', [BY, CA, GR], '07', '도구적 가치|내재적 가치|베이컨|데카르트|레오폴드'),
 ('Ⅲ', '싱어·칸트의 동물관', [BY], '07', '쾌고 감수|간접 의무'),
 ('Ⅲ', '동양의 자연관, 슬로시티·역간척·생태 도시', [BY, CA], '07', '천인합일|연기|무위자연|슬로시티|역간척|생태 도시'),
 ('Ⅲ', '환경 협약(람사르·몬트리올·바젤·파리 등)', [BY, CD, GR], '08', '람사르|몬트리올|바젤|런던|교토|파리|사막화 방지 협약|생물 다양성'),
 ('Ⅲ', '환경 문제의 원인과 특징', [BY, GR], '08', '자정 능력|국경|방목|프레온|온실가스'),
 ('Ⅲ', '정부·기업·시민 단체의 역할, 환경 영향 평가', [CD, GR], '08', '환경 영향 평가|배출권 거래제|그린피스|정화 시설|환경 마크'),
 ('Ⅲ', '쿠리치바·예테보리', [CD, GR], '08', '쿠리치바|예테보리|녹색 교환'),
 ('인구', '부양비·노령화 지수 계산, 고령 사회 구분', [BY], '09', '유소년 부양비|노년 부양비|총부양비|노령화 지수|초고령'),
 ('Ⅳ', '문화권과 점이 지대', [CA], '10', '점이 지대|문화권'),
 ('Ⅳ', '종교별 특징과 신자 수, 종교와 동물', [CA, GG], '10', '메카|히잡|갠지스|윤회|카스트|흰 코끼리|탁발|신자 수'),
 ('Ⅳ', '지역별 문화권 지도', [CA, GG], '11', '한자|아랍어|힌두교|방글라데시|게르만|라틴족|애버리지니|마오리'),
 ('Ⅳ', '리오그란데강 경계와 언어·종교(서술형)', [CA, GG], '11', '리오그란데강|영어와 개신교|에스파냐어와 가톨릭|포르투갈어'),
 ('Ⅳ', '문화 변동 요인(발명·발견·전파)', [SH], '12', '발명|발견|직접 전파|간접 전파|자극 전파|체로키|이두'),
 ('Ⅳ', '문화 동화·병존·융합', [SH], '12', '문화 동화|문화 병존|문화 융합|과달루페|정체성'),
 ('Ⅳ', '강제적·자발적 문화 접변(서술형)', [SH], '12', '강제적 접변|자발적 접변'),
 ('Ⅳ', '전통문화의 의의와 창조적 계승', [SH], '12', '유대감|자긍심|창조적 계승'),
 ('Ⅴ', '산업 구조 변화와 도시화 곡선', [CD, GR], '15', '일차 산업|삼차|이촌 향도|종착'),
 ('Ⅴ', '도시 내부 분화, 인구 공동화(서술형), 대도시권', [CD, GR], '15', '도심|접근성|인구 공동화|부도심|위성 도시|대도시권'),
 ('Ⅴ', '녹지 감소·홍수, 열섬 현상(서술형)', [CD, GR], '15', '불투수|도시 홍수|열섬|인공 열|바람길'),
 ('Ⅴ', '도시 생활 양식과 도시 문제 대책', [CD, GR], '15', '익명성|인간 소외|전문화|공공 주택|대중교통'),
 ('Ⅴ', '시간 거리 단축의 영향', [CD, GR], '16', '시간 거리 단축|생활 공간|무역|지역 격차'),
 ('Ⅴ', '지역 조사 단계, 실내·야외 조사', [SH], '17', '실내 조사|야외 조사|수집|분석|설문'),
 # 2026-12-25 문항별 대조에서 채운 것
 ('Ⅰ', '정보화와 사회 구조, 욕구·양심의 윤리', [GG], '01', '정보화|욕구에 바탕|양심에 바탕'),
 ('Ⅱ', '실천적 지혜, 지적인 덕과 품성의 덕', [BY, H25], '03', '실천적 지혜|지적인 덕|품성의 덕'),
 ('Ⅱ', '인간의 존엄성과 민주주의', [H25], '04', '존엄성'),
 ('Ⅲ', '냉대 분포, 낮 길이, 열대의 연교차, 알파카', [BY, SH, GG], '05', '북반구|여름 낮|연교차|알파카|다윈|싱가포르'),
 ('Ⅲ', '알프스 목축, 라인강, 갯벌과 모래 해안', [SH], '06', '여름에 산으로|라인강|조류|파랑'),
 ('Ⅲ', '태풍의 이동과 시기, 폭설', [BY, H24], '06', '중위도|초가을|폭설'),
 ('Ⅲ', '멸종 위기 생물 협약, 미세 먼지', [BY, H24, H25], '08', '멸종 위기|워싱턴 협약|호흡기'),
 ('Ⅱ', '에피쿠로스의 이성과 덕', [YS], '03', '이성과 덕으로'),
 ('Ⅲ', '열대림 파괴와 온실가스, 쓰레기 섬', [GD, YS], '08', '쓰레기 섬|해류|온실가스는 늘어'),
 ('Ⅳ', '자문화 중심주의·사대주의·상대주의·보편 윤리', [H25], '13', '자문화 중심주의|문화 사대주의|문화 상대주의|보편 윤리'),
 ('Ⅳ', '동화주의와 다문화주의', [H25], '14', '동화주의|다문화주의|용광로|샐러드 볼'),
 ('Ⅴ', '중간 지역, 개발 제한 구역, 위성 도시, 주간 인구 지수', [CD, GR], '15', '중간 지역|개발 제한 구역|안산|주간 인구 지수'),
 ('Ⅴ', '산업 사회와 정보 사회, 정보 격차', [H24], '16', '대량 생산|다품종|정보 격차'),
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
    if [s['no'] for s in S] != [f'{i:02d}' for i in range(1, 19)]: bad.append('곡 번호')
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
    (D / 'lyrics_ts1.md').write_text('# 고1 통합사회1 암기송 가사 초안 (18곡)\n\n' + '\n'.join(f"## {s['no']} {s['name']}\n\n- 단원: {s['unit']}\n- 스타일 참고곡: {s['ref']}\n- Style: {s['style']}\n\n```\n{s['lyrics']}\n```\n" for s in S), 'utf-8')

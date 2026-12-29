# 12-29 형님 "노래 목소리가 거의 똑같은 것 같아" → 곡마다 성별·나이·음색·창법을 다르게. 목소리를 문장 맨 앞에 쓴다.
import json,re,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
E=', every Korean word clearly pronounced, vocals start within the first 3 seconds, super catchy chorus, rhythm changes between sections, vocals much louder than the backing, no long breaks, no instrumental outro, clean modern mix'
X='trot, gugak, ballad, slow tempo, long intro, mumbled vocals, lo-fi, autotune, '
V={
'13':('사화와 붕당의 시작','M','gravelly raspy male baritone in his fifties','Gravelly, raspy, weathered male baritone in his fifties, rough whisky voice, growls and half-spoken storytelling verses, shouted chorus. Swaggering blues rock hip hop, 126 bpm, dirty slide guitar riff, stomping drums, honky tonk piano, harmonica stabs','young voice, smooth voice, female vocals, falsetto','3:40'),
'15':('광해군과 호란','F','low smoky female contralto in her forties','Very low, smoky, velvety female contralto in her forties, calm jazz club diva, cool restrained phrasing, close to the microphone, no belting. Dark spy film funk pop, 128 bpm, twangy surf guitar, walking bass, muted trumpets, tense strings, tight drums','male vocals, high pitched voice, girlish voice, belting','3:40'),
'16':('예송 환국과 탕평','M','very deep bass male voice','Extremely deep, booming bass male voice, super low rumbling tone, relaxed and funny, slow swagger on a quick beat, low call and response backing men. Sunny reggae dancehall pop, 116 bpm, offbeat guitar skanks, bubbling organ, fat dub bass, bright horns','female vocals, high tenor, falsetto, shouting','3:40'),
'17':('세도 정치와 농민 봉기','M','classically trained operatic tenor','Classically trained male opera tenor, rich wide vibrato, soaring operatic high notes, dramatic musical theatre acting, big male choir answers. Epic rock opera, 128 bpm, galloping drums, pipe organ, orchestral strings, heavy guitars','female vocals, rap, breathy voice, whisper','3:40'),
'18':('세금과 경제의 변화','F','bright high playful young woman in her twenties','Very high, bright, bubbly voice of a playful woman in her twenties, cute and cheeky, quick talk-singing, giggles and squeaky ad libs. Bouncy hyper funk pop, 138 bpm, chiptune synths, slap bass, claps, whistles, busy market energy','male vocals, deep voice, husky voice, soulful belting','3:40'),
'19':('흥선 대원군','F','husky raspy female rock shouter in her thirties','Husky, raspy, scratchy female rock singer in her thirties, gritty screams and punk attitude, raw torn edges on high notes, gang shouts. Fast symphonic punk metal pop, 150 bpm, distorted guitars, double kick drums, brass fanfare','male vocals, soft voice, clean pop voice, soul, r&b','3:40'),
'20':('1회고사 연대표송','D','airy boyish falsetto man and crisp fast female rapper duet','Duet of two contrasting singers trading lines: an airy, breathy, boyish male falsetto singer and a crisp, dry, rapid fire female rapper, both together in the chorus. Dreamy synthwave drum and bass, 170 bpm, shimmering arpeggios, rolling drums, warm sub bass','raspy voice, deep male voice, belting','4:00'),
}
# 12-29 형님 "16번은 다시": 두 가지 목소리로 새로 (a, b)
V['16a']=('예송 환국과 탕평','M','bright ringing male tenor in his thirties','Bright, clear, ringing male tenor in his thirties, joyful Latin crooner with a smile in his voice, warm round vibrato on long notes, heartfelt pleading lines. Hot salsa pop, 120 bpm, piano montuno, congas and timbales, punchy trumpets, trombone riffs, crowd coro answers','female vocals, bass voice, raspy voice, whisper, reggae','3:40')
V['16b']=('예송 환국과 탕평','F','sassy theatrical cabaret woman','Sassy, theatrical, nasal vintage cabaret woman, quick vibrato, witty storytelling, sly spoken asides, big show finish. Electro swing, 128 bpm, hot jazz clarinet and muted trumpet, stride piano, upright bass, four on the floor kick, scat backing trio','male lead vocals, raspy rock voice, smoky low voice, breathy voice, reggae','3:40')
# 12-29 형님 "17번 다시"
V['17a']=('세도 정치와 농민 봉기','F','mighty gospel mother in her fifties','Mighty, thick, warm gospel mother voice in her fifties, huge chest belting, moaning blue notes, sorrow turning into courage. Stomp and clap gospel pop anthem, 124 bpm, Hammond organ, tambourine, handclaps, marching drums, big gospel choir answers every chorus line','male lead vocals, opera, girlish voice, whisper, electro swing','3:40')
V['17b']=('세도 정치와 농민 봉기','M','nimble young male rapper in his early twenties','Nimble, dry, crisp young male rapper in his early twenties, cheeky street storyteller, rapid playful flow, rapped verses, crowd shouted chant chorus with a simple sung hook. Marching band hip hop, 132 bpm, drumline snares, tuba bass, bright brass hits, whistles, stomps','opera, vibrato, female vocals, old voice, deep bass voice','3:40')
# 12-29 형님 "18번 2번으로 다시 만들어줘 호소력깊은 목소리로" (2번 = 93144206, 하이퍼 펑크 팝)
S18='Bouncy hyper funk pop, 138 bpm, chiptune synths, slap bass, claps, whistles, busy market energy'
V['18a']=('세금과 경제의 변화','M','deep soulful pleading male baritone','Deep, rich, soulful male baritone in his forties, intensely heartfelt and pleading, tears in the voice, full chest power, gospel-like runs on the last words, tender low verses. '+S18,'high pitched voice, cute voice, girlish voice, opera, growling, female lead vocals','3:40')
V['18b']=('세금과 경제의 변화','F','deep powerful emotional mezzo woman','Deep, powerful, emotional female mezzo in her late thirties, wide open chest voice, aching heartfelt delivery that grips the listener, long sustained notes, sincere storytelling verses. '+S18,'high pitched voice, cute voice, girlish voice, giggles, squeaky ad libs, smoky jazz voice, male lead vocals','3:40')
# 12-29 형님 "19번 다시"
V['19a']=('흥선 대원군','M','silky smooth young male r&b singer','Silky, smooth, warm young male r&b singer in his mid twenties, agile runs, velvety mid range, layered harmonies, charming and confident. New jack swing, 116 bpm, swinging snare, slap bass, bright synth stabs, vinyl scratches, funky guitar, group shout answers','female vocals, raspy voice, rock voice, opera, deep bass voice, metal guitars','3:40')
V['19b']=('흥선 대원군','F','crystal clear soaring young woman','Crystal clear, pure, soaring female voice in her mid twenties, clean straight tone, powerful ringing high notes, bright and noble, sincere storytelling. Orchestral disco house, 124 bpm, sweeping strings, four on the floor kick, funky bass, bright piano, triumphant brass hits','male vocals, raspy voice, husky voice, smoky low voice, punk, metal, distorted guitars','3:40')
# 12-29 형님 "20번곡 다시"
V['20a']=('1회고사 연대표송','M','bright powerful male stadium singer','Bright, powerful, wide open male stadium singer in his late twenties, clear strong high chest voice, thrilling big notes, sincere and hopeful, huge crowd chants the years back. Stadium pop rock, 144 bpm, driving live drums, shining electric guitars, piano, claps, hey hey shouts','female lead vocals, falsetto, raspy voice, deep bass voice, breathy voice, drum and bass','4:10')
V['20b']=('1회고사 연대표송','F','lively girl group with five different voices','Lively girl group of five clearly different female voices trading lines, one sweet, one husky, one sharp rapper, one powerful high singer, one deep, all together in the chorus. Bright disco dance pop, 140 bpm, snappy drums, funky guitar, slap bass, handclaps, sparkling synth brass','male vocals, falsetto man, solo singer only, breathy voice, drum and bass','4:10')
o={}
for n,(t,g,v,s,x,ln) in V.items():
    L=open(f'../{n[:2]}/lyrics_{n[:2]}.txt').read().strip()
    a=re.sub(r'\[(Verse|Rap|Chorus|Bridge|Final Chorus|Outro)( ?\d*)\]',lambda m:f'[{m[1]}{m[2]}: {v}]' if n!='20' else m[0],L)
    if n=='20':
        k=[0]
        def f(m):
            k[0]+=1;w='both voices together' if 'Chorus' in m[1] or m[1]=='Outro' else ('crisp dry female rapper' if m[1]=='Rap' or k[0]%2==0 else 'airy boyish male falsetto');return f'[{m[1]}{m[2]}: {w}]'
        a=re.sub(r'\[(Verse|Rap|Chorus|Bridge|Final Chorus|Outro)( ?\d*)\]',f,L)
    o[n]=dict(T=f'{t} (고1 한국사1 {n} 새 목소리)',G=g,S=s+E,X=X+x,L=a,D=ln);print(n,g,len(o[n]['S']),len(a))
json.dump(o,open('v.json','w'),ensure_ascii=False,indent=1)

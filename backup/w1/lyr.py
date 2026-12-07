import re
D={'일':1,'이':2,'삼':3,'사':4,'오':5,'육':6,'칠':7,'팔':8,'구':9}
def kyear(s):
    m=re.match(r'천(구|팔)백((?:[이삼사오육칠팔구])?십)?([일이삼사오육칠팔구])?',s)
def conv(l):
    def yr(m):
        c=9 if m.group(1)=='구' else 8;t=0
        if m.group(2): t=(D.get(m.group(2)[0],1) if m.group(2)!='십' else 1)*10
        o=D[m.group(3)] if m.group(3) else 0
        return f'1{c}{t//10 if t else 0}{o}' if True else ''
    l=re.sub(r'천(구|팔)백((?:[이삼사오육칠팔구])?십)?([일이삼사오육칠팔구])?(?=[\s,]|$|년)',yr,l)
    for a,b in [('제일 차','제1차'),('제이 차','제2차'),('십사 개조','14개조'),('오 개년','5개년'),('삼일 운동','3·1 운동'),('오사 운동','5·4 운동'),('발트 삼국','발트 3국'),('니콜라이 이세','니콜라이 2세'),('십일월 혁명','11월 혁명'),('삼월 혁명','3월 혁명'),('사월 테제','4월 테제'),('십일월','11월'),('오월','5월'),('팔월','8월')]: l=l.replace(a,b)
    return l
def load(k):
    t=open(f'suno{k}.md').read().split('**Lyrics**:\n')[1]
    sung=[l.strip() for l in t.split('\n') if l.strip() and not l.startswith('[')]
    return sung,[conv(l) for l in sung]
if __name__=='__main__':
    for k in ['09','10','11']:
        s,d=load(k)
        for a,b in zip(s,d):
            if a!=b: print(k,b)

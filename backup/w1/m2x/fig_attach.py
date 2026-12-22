# 기존 문항에 그림 붙이기 (문제 앞부분으로 찾음) — 2026-12-10
import sys; sys.path.insert(0,'/home/claude/w1/m2x')
import pfig as pf
R6=range(1,7)
def cells(fn): return [(a,b) for a in R6 for b in R6 if fn(a,b)]
FIG2={
 '서로 다른 두 개의 주사위를 동시에 던질 때, 나오는 두 눈의 수의 합이 7인':lambda s:pf.dice_tab(s,cells(lambda a,b:a+b==7)),
 '서로 다른 두 개의 주사위를 동시에 던질 때, 두 눈의 수의 차가 3인':lambda s:pf.dice_tab(s,cells(lambda a,b:abs(a-b)==3)),
 '서로 다른 두 개의 주사위를 동시에 던질 때, 두 눈의 수의 합이 4의 배수':lambda s:pf.dice_tab(s,cells(lambda a,b:(a+b)%4==0)),
 '원 위에 서로 다른 6개의 점이 있다. 이 중 두 점':lambda s:pf.circ_pts(s,6,'ABCDEF',chords=[(0,i) for i in range(1,6)]),
 '원 위에 서로 다른 6개의 점이 있다. 이 중 세 점':lambda s:pf.circ_pts(s,6,'ABCDEF',chords=[(0,2),(2,4),(4,0)]),
 'A, B, C, D 네 부분으로 나뉜 그림에':lambda s:pf.regions(s,names=('B','C','D','A')),
 'A 지점에서 B 지점까지 가는 길이 3가지':lambda s:pf.graph(s,{'A':(40,100),'B':(170,100),'C':(300,100)},[('A','B',30,'#222'),('A','B',0,'#222'),('A','B',-30,'#222'),('B','C',22,'#222'),('B','C',-22,'#222'),('A','C',-80,'#222'),('A','C',-110,'#222')],h=200),
 '서로 다른 두 개의 주사위를 동시에 던질 때, 두 눈의 수의 합이 5일':lambda s:pf.dice_tab(s,cells(lambda a,b:a+b==5)),
 '서로 다른 두 개의 주사위를 동시에 던질 때, 두 눈의 수의 합이 4 이하':lambda s:pf.dice_tab(s,cells(lambda a,b:a+b<=4)),
 '두 주사위 A, B를 동시에 던질 때, A의 눈의 수가 B의 눈의 수보다 클':lambda s:pf.dice_tab(s,cells(lambda a,b:a>b),title='A＼B'),
 '서로 다른 두 개의 주사위를 동시에 던질 때, 두 눈의 수의 곱이 짝수':lambda s:pf.dice_tab(s,cells(lambda a,b:a*b%2==0)),
 '주사위 한 개를 연속하여 두 번 던질 때, 나오는 두 눈의 수가 같을':lambda s:pf.dice_tab(s,cells(lambda a,b:a==b)),
}

import sys; sys.path.insert(0,'/home/claude/w1/m2')
from figlib import *
from figs import ladder, squares, mirror, triDE, ext, par3, trap, midT, midTri, midQuad, cen, rt, rect, cuboid, cone_cut, shadow, grid, v
from figs2 import poles, trapO, trapMid, inter, cevian
import math
def bis(sol,AB,AC,BD,DC,r):
    """각 A의 이등분선 AD. r=BD/BC"""
    f=F(330,225,sol);A,Bp,C=P(120,25),P(30,195),P(300,195);f.center(A,Bp,C);D=lerp(Bp,C,r)
    if sol: f.shade([A,Bp,D],R,.13);f.shade([A,D,C],B,.11)
    f.poly([A,Bp,C]);f.L(A,D,c=R if sol else K)
    for p,n in((A,'A'),(Bp,'B'),(C,'C')):f.pt(p,n)
    f.pt(D,'D',(0,16));f.T(lerp(A,lerp(Bp,D,.5),.22),'●',size=7);f.T(lerp(A,lerp(D,C,.5),.2),'●',size=7)
    f.lab(A,Bp,v(AB,sol));f.lab(A,C,v(AC,sol));f.lab(Bp,D,v(BD,sol),ref=A);f.lab(D,C,v(DC,sol),ref=A)
    return f.out()
def exbis(sol,AB,AC,BC,CD,k):
    """각 A의 외각의 이등분선이 BC의 연장선과 D에서 만남. k=BC/BD"""
    f=F(340,210,sol);Bp=P(20,185);D=P(325,185);C=lerp(Bp,D,k);A=P(Bp[0]+ (C[0]-Bp[0])*.62,45)
    E=lerp(Bp,A,1.35)
    if sol: f.shade([A,C,D],R,.12)
    f.poly([A,Bp,C]);f.L(C,D,dash=True);f.L(A,D,c=R if sol else K);f.L(A,E,dash=True)
    for p,n in((A,'A'),(Bp,'B'),(C,'C'),(D,'D'),(E,'E')):f.pt(p,n)
    f.lab(A,Bp,v(AB,sol));f.lab(A,C,v(AC,sol),ref=Bp);f.lab(Bp,C,v(BC,sol),ref=A);f.lab(C,D,v(CD,sol),ref=A)
    return f.out()
def sq_ae(sol):
    f=F(260,240,sol);A,Bp,C,D=P(40,30),P(40,220),P(230,220),P(230,30);f.center(A,Bp,C,D);E=mid(A,D);Fp=inter(Bp,E,A,C)
    if sol: f.shade([A,Fp,E],R,.25);f.shade([Fp,Bp,C],B,.12)
    f.poly([A,Bp,C,D]);f.L(A,C);f.L(Bp,E)
    for p,n in((A,'A'),(Bp,'B'),(C,'C'),(D,'D')):f.pt(p,n)
    f.pt(E,'E',(0,-12));f.pt(Fp,'F',(-12,0));f.lab(Bp,C,'6 cm',ref=A);f.tick(A,E);f.tick(E,D)
    return f.out()

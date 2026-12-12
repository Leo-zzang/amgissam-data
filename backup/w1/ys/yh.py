# 윤리와 사상 문제 작성 도우미
from qh import *
from ethfig import *
from ysfig import *


def _k(kinds, n):
    if kinds is None: return None
    if isinstance(kinds, str): return [kinds] * n
    return kinds


def g(*x, kinds=None):
    """대화 그림(학생). kinds='e'면 동양 사상가, 'w' 서양 사상가."""
    return fig(dialog(list(x), kinds=_k(kinds, len(x))))


def p2(*x, kinds='e', fs=13.5):
    """사상가 두(세) 명이 나란히 말하는 그림."""
    return fig(panel2(list(x), kinds=_k(kinds, len(x)), fs=fs))


def lec(s, label='사상가', kind='e', board=None):
    return fig(lecture(s, label=label, kind=kind, board=board))


def tb(cols, rows, title=None):
    return fig(compare(cols, rows, title=title))


def qt(rows, cols, marks=None, head='질문'):
    return fig(qtable(rows, cols, marks, head=head))


def nt(title, lines, who='수업 노트'):
    return fig(note(title, lines, who=who))


def sh(q, a, name='학생 답안'):
    return fig(sheet(q, a, name=name))


def iv(qas, guest='사상가', gk='e'):
    return fig(interview(qas, guest=guest, gk=gk))

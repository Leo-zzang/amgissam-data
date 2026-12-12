# 고1 한국사1 (자이스토리 보강) 그림 도우미: 한국사2 그림 함수(hs2fig) + 유물 그림(relic) + 한국사 지도(hist/maps)
import os, sys
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H + '/../hs2'); sys.path.insert(0, H + '/../hist'); sys.path.insert(0, H)
from hs2fig import *
from hs2fig import _sv
from relic import *
import maps


def fixmap(s):
    return (s.replace('font-family:sans-serif', 'font-family:' + MJ.replace("'", '&quot;'))
            .replace('font-size="10.5"', 'font-size="14"').replace('stroke-width="2.2" paint-order', 'stroke-width="3" paint-order'))


def M(name, title=''):
    s = fixmap(getattr(maps, name)())
    return hw(cap(title) + s, 320) if title else s


def relicbox(*items):
    """유물 그림 여러 개 나란히: (그림html, 이름)"""
    return '<div style="display:flex;flex-wrap:wrap;justify-content:center;gap:6px">' + ''.join(f'<div style="width:{w}px">{h}</div>' for h, w in items) + '</div>'

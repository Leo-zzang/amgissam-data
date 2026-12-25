# 고1 한국사1 2회고사 보강(2026-12-25) 그림: 서울시 미디어허브·한국민족문화대백과 사진 구도를 보고 새로 그림(원본 이미지 붙이지 않음)
import os, sys, math
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/../hs2'); sys.path.insert(0, H)
from hs2fig import _sv, E
from relic import _lab
from relic2 import _bg


def hwangungu(t=''):
    """환구단 황궁우(1899): 화강암 기단 위 3층 팔각 건물(지붕 3겹, 맨 위 뾰족한 절병통), 오른쪽 앞에 용 무늬 석고(돌북) 3개"""
    b = _bg(300, 260, '#e8f0f6') + '<rect y="226" width="300" height="34" fill="#c9b99a"/>'
    b += '<rect x="70" y="206" width="140" height="20" fill="#d9d3c4" stroke="#555" stroke-width="2"/><rect x="80" y="196" width="120" height="12" fill="#e2ddcd" stroke="#555" stroke-width="1.6"/>'
    # 1층 몸체·지붕, 2층, 3층 (위로 갈수록 좁아짐)
    lv = [(96, 150, 196, 88, 52), (106, 106, 146, 68, 40), (116, 66, 102, 48, 30)]
    for i, (x, y0, y1, w, rw) in enumerate(lv):
        cx = 140
        b += f'<rect x="{cx-w/2+6}" y="{y0+14}" width="{w-12}" height="{y1-y0-14}" fill="#b5413a" stroke="#4a2418" stroke-width="2"/>'
        for k in range(1, 4): b += f'<line x1="{cx-w/2+6+k*(w-12)/4}" y1="{y0+18}" x2="{cx-w/2+6+k*(w-12)/4}" y2="{y1}" stroke="#7a2a24" stroke-width="1.4"/>'
        b += f'<rect x="{cx-w/2+6}" y="{y0+14}" width="{w-12}" height="8" fill="#3d7a5e"/>'
        b += f'<path d="M{cx-w/2-rw/2},{y0+18} Q{cx-w/2},{y0+8} {cx-w/4},{y0} L{cx+w/4},{y0} Q{cx+w/2},{y0+8} {cx+w/2+rw/2},{y0+18} L{cx+w/2},{y0+14} L{cx-w/2},{y0+14}Z" fill="#4a4a4a" stroke="#222" stroke-width="2"/>'
    b += '<path d="M130,66 L140,40 L150,66Z" fill="#4a4a4a" stroke="#222" stroke-width="2"/><circle cx="140" cy="34" r="6" fill="#c9a640" stroke="#6a5418" stroke-width="1.5"/><line x1="140" y1="18" x2="140" y2="28" stroke="#6a5418" stroke-width="2"/>'
    for x in (232, 256, 280):
        b += f'<ellipse cx="{x}" cy="202" rx="10" ry="18" fill="#cfc8b6" stroke="#555" stroke-width="1.6"/><path d="M{x-8},196 q8,6 16,0 M{x-8},208 q8,-6 16,0" stroke="#7a705c" fill="none"/><rect x="{x-11}" y="218" width="22" height="8" fill="#bdb6a3" stroke="#555"/>'
    b += '<text x="256" y="176" font-size="12" text-anchor="middle" fill="#444">석고(돌북)</text>'
    return _sv(300, 250 + (24 if t else 0), b + _lab(300, 272, t), 300)


def streetcar(t=''):
    """1899년 서대문~청량리 전차: 지붕 위 집전봉, 창문 줄, 앞뒤 계단(사진 구도)"""
    b = _bg(320, 170, '#e8f0f6') + '<rect y="140" width="320" height="30" fill="#c9b99a"/><line x1="0" y1="150" x2="320" y2="150" stroke="#555" stroke-width="3"/>'
    b += '<line x1="0" y1="14" x2="320" y2="14" stroke="#333" stroke-width="1.5"/><line x1="200" y1="44" x2="250" y2="14" stroke="#333" stroke-width="2.5"/>'
    b += '<rect x="50" y="36" width="220" height="12" rx="4" fill="#6b4a2e" stroke="#333" stroke-width="2"/><rect x="40" y="48" width="240" height="86" rx="6" fill="#d9c58a" stroke="#4a3a1e" stroke-width="2.4"/>'
    for i in range(7): b += f'<rect x="{58+i*31}" y="58" width="22" height="30" fill="#bfd3e6" stroke="#4a3a1e" stroke-width="1.4"/>'
    b += '<rect x="40" y="96" width="240" height="10" fill="#8a2f2a"/><text x="160" y="125" font-size="13" font-weight="700" text-anchor="middle" fill="#3a2a10">漢城電氣會社</text>'
    for x in (90, 230): b += f'<circle cx="{x}" cy="140" r="11" fill="#444" stroke="#222" stroke-width="2"/>'
    return _sv(320, 170 + (24 if t else 0), b + _lab(320, 192, t), 320)

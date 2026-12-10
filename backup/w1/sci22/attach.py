# 단원별 그림 붙이기: ATT[unit][문항번호] = (그림 html, 모드) 모드: 'pre' 앞에 붙임, 'rbx' 첫 bx 상자 교체
import re, sys
sys.path.insert(0, '/home/claude/w1/sci22')
from fig2 import *

def F(s, cap=''):
    return fig(s) + (f'<div class="bx">{cap}</div>' if cap else '')

T30 = None
ATT = {
 'S61': {13: (F(tubes([('A', '녹말 용액/+ 침'), ('B', '녹말 용액/+ 증류수')])), 'pre'),
         16: (F(enzyme_abc()), 'rbx'),
         17: (F(villus_ab()), 'rbx'),
         26: (F(villus_ab()), 'pre'),
         24: (F(digestive()), 'pre'), 25: (F(digestive()), 'pre'), 5: (F(digestive(), 'A 간, B 쓸개, D 위, E 이자, F 작은창자'), 'pre')},
 'S62': {13: (F(vessels_abc()), 'pre'), 32: (F(bp_graph()), 'pre'), 19: (F(cells()), 'pre'), 27: (F(cells()), 'pre'),
         7: (F(heart(), '그림의 왼쪽 = 몸의 오른쪽'), 'pre'), 25: (F(heart(), '그림의 왼쪽 = 몸의 오른쪽'), 'pre'), 28: (F(heart(), '위: 심방, 아래: 심실'), 'pre'),
         22: (F(circulation()), 'pre'), 31: (F(circulation()), 'pre'), 37: (F(circulation()), 'pre')},
 'S63': {0: (F(resp_abc()), 'pre'), 8: (F(resp_abc()), 'pre'), 17: (F(resp_abc()), 'pre'),
         14: (F(gas_gl('폐')), 'rbx'), 15: (F(gas_gl('조직'), '㉠, ㉡은 산소와 이산화 탄소 중 하나이다.'), 'pre'),
         19: (F(limewater()), 'pre'), 20: (F(lung_pressure()), 'pre'),
         22: (F(belljar()), 'pre'), 37: (F(belljar()), 'pre'), 25: (F(belljar(), 'D: 고무 막'), 'pre')},
 'S64': {2: (F(urinary_abcd()), 'pre'), 28: (F(urinary_abcd()), 'pre'), 4: (F(nephron()), 'pre'), 14: (F(nephron()), 'pre'),
         23: (F(nephron()), 'pre'), 18: (F(nephron()), 'pre'), 21: (F(organs_gana()), 'pre'), 3: (F(nephron()), 'pre')},
 'S71': {14: (F(hanging()), 'pre'), 31: (F(es_steps()), 'pre'), 36: (F(rod_pq()), 'rbx'),
         37: (F(hanging((('A', 'B', 'att'), ('B', 'C', 'rep'), ('A', 'C', 'att')))), 'pre'),
         19: (F(es_q()), 'pre'), 24: (F(es_ab()), 'pre'), 25: (F(water_bend()), 'pre'), 12: (F(friction_ab()), 'pre')},
 'S72': {14: (F(water_analogy()), 'rbx'), 15: (F(wire_atoms()), 'rbx'), 17: (F(bulbs_sp()), 'pre'), 34: (F(bulbs_abc()), 'rbx'),
         36: (F(nichrome_sp()), 'pre'), 38: (F(bulb12()), 'pre'), 18: (F(series('5 Ω', '10 Ω', '9 V')), 'pre'),
         30: (F(parallel(('6 Ω', '12 Ω'), '12 V')), 'pre'), 31: (F(series('4 Ω', 'R', '18 V')), 'pre'), 35: (F(wires_len()), 'pre')},
 'S73': {12: (F(wire_over_compass()), 'pre'), 30: (F(two_wires_compass()), 'pre'), 35: (F(two_em()), 'pre'), 19: (F(xy_field()), 'pre'),
         33: (F(angles()), 'pre'), 23: (F(em_magnet('N')), 'pre'), 29: (F(em_magnet('S')), 'pre')},
 'S81': {14: (F(star_photos()), 'rbx'), 30: (F(photo_abc()), 'pre'), 38: (F(two_star_parallax()), 'pre'),
         13: (F(parallax('', '별')), 'pre'), 19: (F(parallax('', '별')), 'pre'), 26: (F(two_star_parallax()), 'pre')},
 'S82': {10: (F(mag_line(((0.1, '리겔'), (2.1, '북극성')))), 'pre'), 24: (F(mag_line(((3, 'A'), (-2, 'B')))), 'pre'), 29: (F(lamp_screens()), 'pre'), 18: (F(dist_d()), 'pre'), 33: (F(orion()), 'pre'), 39: (F(orion()), 'pre')},
 'S83': {22: (F(nebulae()), 'pre'), 12: (F(clusters(), '(가)와 (나)는 두 종류의 성단 사진을 나타낸 것이다.'), 'pre'), 32: (F(clusters()), 'pre'),
         24: (F(galaxy_types()), 'pre'), 31: (F(line_abc()), 'pre'), 25: (F(expand()), 'pre'), 16: (F(expand()), 'pre')},
}


def apply(u, Q):
    for i, (h, mode) in ATT.get(u, {}).items():
        q = Q[i]; b = q.get('box', '')
        if mode == 'rbx' and '<div class="bx">' in b:
            q['box'] = re.sub(r'<div class="bx">.*?</div>', lambda m: h, b, count=1)
        else:
            q['box'] = h + b

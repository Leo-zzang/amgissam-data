import sys, os
sys.path.insert(0, '/home/claude/w1/hx')
from hxlib import build
C = {'CA1': ['ca01', 'ca02', 'ca03', 'ca04'], 'CA2': ['ca05', 'ca06', 'ca07', 'ca08', 'ca09'],
     'PS1': ['ps01', 'ps02', 'ps03', 'ps04'], 'PS2': ['ps05', 'ps06', 'ps07', 'ps08', 'ps09'],
     'CM1': ['cm01', 'cm02', 'cm03', 'cm04', 'cm05'], 'CM2': ['cm06', 'cm07', 'cm08', 'cm09', 'cm10', 'cm11'],
     'CN1': ['cn01', 'cn02', 'cn03', 'cn04'], 'CN2': ['cn05', 'cn06', 'cn07', 'cn08', 'cn09', 'cn10']}
k = sys.argv[1]; D = os.path.dirname(os.path.abspath(__file__))
mods = [m for m in C[k] if os.path.exists(f'{D}/{m}.py')]
build(k, mods, D)

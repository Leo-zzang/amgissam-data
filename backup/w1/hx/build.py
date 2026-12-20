import sys, os
sys.path.insert(0, '/home/claude/w1/hx')
from hxlib import build
C = {'CA1': ['ca01', 'ca02', 'ca03', 'ca04'], 'CA2': ['ca05', 'ca06', 'ca07', 'ca08', 'ca09'],
     'PS1': ['ps01', 'ps02', 'ps03', 'ps04'], 'PS2': ['ps05', 'ps06', 'ps07', 'ps08', 'ps09']}
k = sys.argv[1]; D = os.path.dirname(os.path.abspath(__file__))
mods = [m for m in C[k] if os.path.exists(f'{D}/{m}.py')]
build(k, mods, D)

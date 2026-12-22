"""python3 build.py CB1 | CB2 → tqd_·sdx_·efig_ (이 폴더). 정답은 ck(따로 구한 수치)로 모두 검산한다."""
import sys, os
E = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, E)
from cblib import build
C = {'CB1': ['cb01', 'cb02', 'cb03', 'cb04', 'cb05'], 'CB2': ['cb06', 'cb07', 'cb08', 'cb09']}
k = sys.argv[1]; mods = sys.argv[2:] or C[k]
out = '/tmp/cbt' if sys.argv[2:] else E
os.makedirs(out, exist_ok=True)
sys.exit(1 if build(k, [m for m in mods if os.path.exists(f'{E}/{m}.py')], out) else 0)

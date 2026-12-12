import sys;sys.path.insert(0,'/home/claude/w1/mx')
from mxlib import build
C={'MF1':['mf01','mf02','mf03'],'MF2':['mf04','mf05','mf06'],'ME1':['me01','me02','me03'],'ME2':['me04','me05'],'MC1':['mc01','mc02','mc03'],'MC2':['mc04','mc05','mc06'],'MB2':['mb07','mb08','mb09','mb10','mb11'],'MB1':['mb01','mb02','mb03','mb04','mb05','mb06'],'MA2':['ma05','ma06','ma07','ma08','ma09'],'MA1':['ma01','ma02','ma03','ma04'],'MD1':['md01','md02','md03','md04']}
k=sys.argv[1];mods=[m for m in C[k] if __import__('os').path.exists(f'/home/claude/w1/mx/{m}.py')]
build(k,mods,'/home/claude/w1/mx')

"""Consensus 18: the text tests of the correction round on PLAN.md (section 4C). Each fails on the first repairs
and passes on the repair commit. Exits 1 if any test fails.
Usage: python3 -I -B plan_text_tests_correction.py REPO"""
import re, sys, os
P = open(os.path.join(sys.argv[1], 'PLAN.md')).read(); fails = 0
def chk(ok, name):
    global fails; print(('PASS' if ok else 'FAIL'), name); fails += not ok
chk('1.51 frequency-weighted' not in P, 'R1 no 1.51 for the 29% matrix')
chk('ternary comparator is registered' not in P and 'ternary only as' not in P and 'D4 comparator' not in P, 'R4 no ternary registration clause beyond D4')
chk('rotation-in-loop ternary run (S20) is reproduced' not in P, 'R4 no S20 ternary reproduction')
chk(P.count('a ternary file is scored only as a labelled comparator where row C55 needs it') >= 4, 'R4 D4 wording used')
chk('keeping depthwise convolution kernels and normalization weights in FP16 is enough' not in P, 'R5 H5 head')
chk('equation 27 holds at the zero vector' not in P, 'R6')
chk('training (C87, C96) are done' not in P, 'R7')
chk('section 9; formerly left open in' in P and 'form fixed by D3, D5 and D6' in P, 'R8')
chk('28.4% of its weights' not in P, 'R9')
chk('held on 24 November 2026 is kept' not in P, 'r5 F14')
chk('tests training only' not in P, 'r2 F9 CH5')
print('FAILS', fails)
sys.exit(1 if fails else 0)

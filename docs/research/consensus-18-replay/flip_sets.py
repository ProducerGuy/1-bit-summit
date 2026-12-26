"""Consensus 18, FR-114: count the scored sign-flip settings in results/smollm2/{signs,signs2,freesigns}.txt and the
distinct flip sets among them. A flip set is identified by (script, ranking rule, number of signs actually flipped);
the scales used to score it are not part of it.
Usage: python3 -I -B flip_sets.py REPO"""
import re, sys, os
d = os.path.join(sys.argv[1], "results", "smollm2")
scored = []
for line in open(os.path.join(d, 'signs.txt')):
    m = re.search(r'top\s+(\d+) by first-order gain,\s+(.+?), scales (\w): KL ([\d.]+)', line)
    if m: scored.append(('signs', 'first-order gain, ' + m.group(2), int(m.group(1)), m.group(3), float(m.group(4)), 'start'))
for line in open(os.path.join(d, 'signs2.txt')):
    m = re.search(r'flip the\s+(\d+) most favorable, scales (\w): KL ([\d.]+)', line)
    if m: scored.append(('signs2', 'curvature', int(m.group(1)), m.group(2), float(m.group(3)), 'start'))
for line in open(os.path.join(d, 'freesigns.txt')):
    m = re.search(r'one pass, flip\s+(\d+) favored free signs, ranked by\s+(\w+): KL ([\d.]+)', line)
    if m: scored.append(('freesigns', m.group(2), int(m.group(1)), '-', float(m.group(3)), 'start'))
    m = re.search(r'second pass flip (\d+): changed from start (\d+); KL ([\d.]+)', line)
    if m: scored.append(('freesigns', 'second pass', int(m.group(2)), '-', float(m.group(3)), 'after first pass'))
start = [s for s in scored if s[5] == 'start']
sets_all = {(s[0], s[1], s[2]) for s in scored}
sets_start = {(s[0], s[1], s[2]) for s in start}
print('scored settings:', len(scored), '(from the start model:', len(start), ')')
print('distinct flip sets:', len(sets_all), '(chosen at the start model:', len(sets_start), ')')
print('KL range, all scored: %.3f to %.3f' % (min(s[4] for s in scored), max(s[4] for s in scored)))
for f in ('signs', 'signs2', 'freesigns'):
    ks = [s[4] for s in start if s[0] == f]; print('  %s start-model KL %.3f to %.3f over %d scored' % (f, min(ks), max(ks), len(ks)))

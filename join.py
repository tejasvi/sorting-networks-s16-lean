#!/usr/bin/env python3
"""join.py PARTS.tsv FOLDER [FILE.tar ...]: puts the large files of this archive together again.
FOLDER holds the parts (FILE.tar.part001, FILE.tar.part002, ...). Every part is checked against the sha256 in PARTS.tsv while it is read, and the whole file at the end.
FILE.tar is written into the same folder; it gets its name only when its sha256 is right. A FILE.tar that is there already is only checked, never written over. Parts are not removed. Without FILE.tar: all files whose parts are complete in FOLDER.
By hand it is the same as: cat FILE.tar.part* > FILE.tar; sha256sum FILE.tar"""
import sys, os, hashlib
if len(sys.argv) < 3: sys.exit(__doc__)
T, D, F = sys.argv[1], sys.argv[2], sys.argv[3:]; L = {}
for l in list(open(T))[1:]:
    f, p, k, n, s, w = l.rstrip('\n').split('\t'); L.setdefault(f, []).append((int(k), p, int(n), s, w))
for f, P in L.items():
    if sorted(x[0] for x in P) != list(range(1, len(P) + 1)): sys.exit(f'{T}: the parts of {f} are not numbered 1 to {len(P)}, each once')
bad = [f for f in F if f not in L]
if bad: sys.exit(f'not in {T}: {bad}')
err = 0
for f in F or sorted(L):
    P = sorted(L[f]); miss = [p for _, p, _, _, _ in P if not os.path.exists(os.path.join(D, p))]; o = os.path.join(D, f)
    if len(P) == 1 or os.path.exists(o):                       # never cut, or put together before: only checked
        if not os.path.exists(o):
            if F: print(f, 'MISSING'); err = 1
            continue
        h = hashlib.sha256()
        with open(o, 'rb') as i:
            while b := i.read(1 << 22): h.update(b)
        ok = h.hexdigest() == P[0][4]; err |= not ok; print(f, 'right' if ok else 'WRONG sha256'); continue
    more = [x for x in os.listdir(D) if x.startswith(f + '.part') and x not in {p[1] for p in P}]
    if more: print(f, 'files that are no part of it, not used:', *more)
    if miss:
        if F or len(miss) < len(P): print(f, 'parts missing:', *miss); err = 1
        continue
    w = hashlib.sha256(); ok = True
    with open(o + '.joining', 'wb') as t:
        for k, p, n, s, _ in P:
            h = hashlib.sha256(); m = 0
            with open(os.path.join(D, p), 'rb') as i:
                while b := i.read(1 << 22): h.update(b); w.update(b); t.write(b); m += len(b)
            if (m, h.hexdigest()) != (n, s): print(p, 'WRONG: load it again'); ok = False; break
    if ok and w.hexdigest() == P[0][4]: os.replace(o + '.joining', o); print(f, 'joined, sha256 right')
    else: os.remove(o + '.joining'); print(f, 'NOT joined'); err = 1
sys.exit(err)

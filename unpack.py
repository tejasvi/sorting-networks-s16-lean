#!/usr/bin/env python3
"""unpack.py TARGET JOBS PART.tar...: unpacks the parts of this archive into the folder TARGET. Each part is a plain tar of packs (*.tar.zst, zstd --long=27); every pack holds files under src/, h/, data/, bfsk/, k4/ or dataF/. Needs python3 and zstd. A file that is there already is an error, because no path occurs twice in the archive.
Space: about 0.9 TB and 2.9 million files for all parts."""
import sys, os, tarfile, subprocess, collections
from multiprocessing import get_context
T = sys.argv[1]; OK = ('src/', 'h/', 'data/', 'bfsk/', 'k4/', 'dataF/')
def one(a):
    part, name, off, size = a; z = subprocess.Popen(['zstd', '-dcq', '--long=27'], stdin=subprocess.PIPE, stdout=subprocess.PIPE); pid = os.fork()
    if pid == 0:
        z.stdout.close()
        with open(part, 'rb') as f:
            f.seek(off); left = size
            while left: b = f.read(min(left, 1 << 22)); z.stdin.write(b); left -= len(b)
        z.stdin.close(); os._exit(0)
    z.stdin.close(); n = s = 0; made = set()
    for m in (t := tarfile.open(fileobj=z.stdout, mode='r|', bufsize=1 << 20)):
        if m.isdir(): continue
        if not m.isreg() or not m.name.startswith(OK) or '..' in m.name.split('/'): return name, n, s, 'unexpected member ' + m.name
        p = os.path.join(T, m.name); d = os.path.dirname(p)
        if d not in made: os.makedirs(d, exist_ok=True); made.add(d)
        f = t.extractfile(m)
        try: o = os.open(p, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o644)
        except FileExistsError: return name, n, s, 'file is there already: ' + m.name
        with os.fdopen(o, 'wb') as g:
            while (b := f.read(1 << 22)): g.write(b)
        n += 1; s += m.size
    os.waitpid(pid, 0); return name, n, s, '' if z.wait() == 0 else 'zstd failed'
if __name__ == '__main__':
    L = []
    for p in sys.argv[3:]:
        for m in tarfile.open(p):
            if m.isfile() and m.name.endswith('.tar.zst'): L.append((p, m.name, m.offset_data, m.size))
            elif m.isfile(): os.makedirs(T, exist_ok=True); tarfile.open(p).extract(m, T, filter='data')
    N = S = 0; bad = 0
    with get_context('fork').Pool(int(sys.argv[2])) as P:
        for name, n, s, e in P.imap_unordered(one, sorted(L, key=lambda a: -a[3])):
            N += n; S += s
            if e: bad += 1; print('PROBLEM', name, e, flush=True)
    print('UNPACK', 'FAIL' if bad else 'OK', 'packs', len(L), 'files', N, 'GB %.1f' % (S / 1e9)); sys.exit(bool(bad))

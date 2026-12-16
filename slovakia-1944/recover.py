"""Reproduce four recoveries and two transfers. This script never reads keys.json
or any stored solution text. It uses the four trial texts and first ciphertext
transcriptions, and reports the permutations it finds. Python 3.9+.
"""
import argparse
from itertools import product
import os
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parent
# Search hyperparameters, followed at runtime by the alignment and step.
# repeats, passes, extra key hints, beta, error, damping, reinforcement, noise,
# inner rounds, verbose, seed.
SETTINGS = {
    289: (1,20,0,1,.084,.65,.22,0,4,0,57),
    411: (1,10,0,1,.18,.76,.25,0,3,0,71),
    414: (1,17,0,1,.156,.62,.25,0,4,0,57),
    415: (1,18,0,1,.12,.65,.25,0,4,0,159),
}
ALIGNMENT = {289:2,411:4,414:4,415:5}
GROUP = {289:7,393:8,410:9,411:9,414:9,415:9}

def read(i, kind):
    return ''.join((ROOT / f'data/{i}-{kind}.txt').read_text().split()).lower()

def ciphertext(i):
    full = read(i, 'first')
    start = (GROUP[i]-1)*5
    return full[:start]+full[start+5:]

def rotate(orders, rank):
    rotated = []
    for order in orders:
        offset = ord(order[rank-1])
        rotated.append(''.join(chr(65+(ord(ch)-offset)%len(order)) for ch in order))
    return rotated

def decipher(text, orders):
    for order in reversed(orders):
        width = len(order)
        assert sorted(order)==[chr(65+j) for j in range(width)]
        out = ['']*len(text)
        offset = 0
        for ch in order:
            col = ord(ch)-65
            stop = offset + len(out[col::width])
            out[col::width] = text[offset:stop]
            offset = stop
        assert offset == len(text)
        text = ''.join(out)
    return text

def search(i, wide):
    c = ciphertext(i)
    g = read(i, 'guess')
    assert len(g)==len(c)
    jobs = ''.join(f'm{i} {g} {c} {a} {b} {d} ? ? ?\n'
                   for a,b,d in product(range(16,23), repeat=3))
    results = []
    for n in range(1,10) if wide else [ALIGNMENT[i]]:
        args = [ROOT/'solver',*SETTINGS[i],n,0]
        proc = subprocess.run(list(map(str,args)),input=jobs,text=True,check=True,
                              capture_output=True,env={**os.environ,'OMP_NUM_THREADS':'1'})
        rows = [s.split() for s in proc.stdout.splitlines()]
        assert len(rows)==343
        results.extend((int(row[4]),n,row) for row in rows)
    results.sort(reverse=True)
    print(f'HCP {i}   {len(results)} trials')
    for score,n,row in results[:3]:
        print(f'{score}/{len(c)} matches   rank {n}   widths',*row[1:4],'  order',*row[8:11])
    best = results[0][2][8:11]
    recovered = decipher(c,best)
    assert sum(a==b for a,b in zip(g,recovered)) == results[0][0]
    print('First transcription decrypted',recovered)
    return best

def run(i, wide):
    orders = search(i,wide)
    if i in (289,411):
        target,rank = (410,3) if i==289 else (393,2)
        shifted = rotate(orders,rank)
        print(f'Transfer from HCP {i} to HCP {target}   rank {rank}   order',*shifted)
        print('First transcription decrypted',decipher(ciphertext(target),shifted))
    print(flush=True)

if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--wide',action='store_true',help='try all nine shared single-digit alignments')
    parser.add_argument('--case',type=int,choices=list(SETTINGS),help='run a single search')
    args = parser.parse_args()
    for i in [args.case] if args.case else [289,411,414,415]:
        run(i,args.wide)

"""Repeat the chain from the July 1943 draft, published Madrid text and
first-pass ciphertexts. No stored guesses, keys, edited readings, literal
solutions, or search logs are opened by this program.

The fixed common ranks are the settings identified in the wider searches.
Spacing, punctuation, offsets and deletion ranges are retrospective choices.
"""
from recover import ROOT, SETTINGS, ALIGNMENT, ciphertext, read, decipher, rotate
from collections import Counter
from itertools import product
import re, subprocess, os, argparse

def clean(t):
    from unicodedata import normalize
    return re.sub('[^a-z]','',normalize('NFD',t.lower()))

def materials():
    archive=(ROOT/'data/289-draft.txt').read_text().strip()
    mad=(ROOT/'data/409-editorial.txt').read_text().strip()
    mad=mad.split(' Oznám Slovákom v USA.')[0].replace('čsl.', 'čsl').replace('slov.', 'slov')
    return archive,mad

def trial289(draft):
    n=len(ciphertext(289))
    for tel in ['tel.', 'tel']:
        for day in ['týždne','týžne']:
            t=draft[:-1].replace('tel.',tel).replace('týždne',day)
            yield (clean(t.replace('.','x'))+'stop').ljust(n,'x')[:n]

def trial411(mad):
    s=clean(mad)
    n=len(ciphertext(411))
    delta=len(s)-n
    for j in [*range(0,n,20),n]:
        yield s[:j]+s[j+delta:]

def trial415(mad):
    yield clean(mad.replace('. ','x ')).ljust(len(ciphertext(415)),'x')

def trial414(bern):
    delta=len(ciphertext(414))-len(bern)
    for k in range(delta+1):
        yield 'u'*k+bern+'e'*(delta-k)

def search(i,trials):
    c=ciphertext(i)
    g=list(dict.fromkeys(trials))
    assert all(len(t)==len(c) for t in g)
    inp=''.join(f't{j} {t} {c} {a} {b} {d} ? ? ?\n'
                for j,t in enumerate(g) for a,b,d in product(range(16,23),repeat=3))
    args=[ROOT/'solver',*SETTINGS[i],ALIGNMENT[i],0]
    p=subprocess.run(list(map(str,args)),input=inp,text=True,capture_output=True,
                     check=True,env={**os.environ,'OMP_NUM_THREADS':'1'})
    rows=[s.split()for s in p.stdout.splitlines()]
    assert len(rows)==343*len(g)
    result=max(rows,key=lambda r:int(r[4]))
    orders=result[8:11]
    literal=decipher(c,orders)
    assert sum(x==y for x,y in zip(literal,g[int(result[0][1:])]))==int(result[4])
    n=sum(r[8:11]==orders for r in rows)
    print(f'HCP {i}   {len(g)} text trials x 343 widths   rank {ALIGNMENT[i]}   top score {result[4]}/{len(c)}')
    print('Top order',*orders,'  recovered in',n,'rows')
    print('First pass',literal,flush=True)
    return orders

def transfer(i,keys,n):
    orders=rotate(keys,n)
    text=decipher(ciphertext(i),orders)
    print('Transfer to HCP',i,'at rank',n,'  order',*orders)
    print('First pass',text,flush=True)
    return text

def run(which):
    draft,mad=materials()
    if which in ('all','long'):
        k1=search(289,trial289(draft))
        bern=transfer(410,k1,3)
        search(414,trial414(bern))
    if which in ('all','short'):
        k3=search(411,trial411(mad))
        transfer(393,k3,2)
        search(415,trial415(mad))

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('which',nargs='?',choices=('all','long','short'),default='all')
    run(parser.parse_args().which)

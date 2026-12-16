"""Retrospective score for every column rotation of the recovered Bern keys.

Only the unciphered HCP 409 Madrid reading supplies letter-pair counts. All
comparisons use first-pass transcriptions. Scores are exploratory, not p-values.
The key search in recover.py does not use this language score.
"""
from collections import Counter
from itertools import product
from math import log
from trials import clean
from recover import ROOT, ciphertext, rotate, decipher

def score_reference():
    t=clean((ROOT/'data/409-editorial.txt').read_text())
    pairs=Counter(zip(t,t[1:]))
    return {pair:log(1+n) for pair,n in pairs.items()}

def check(origin,target,expected):
    score=score_reference()
    message=ciphertext(target)
    row=(ROOT/f'logs/search-{origin}.txt').read_text().splitlines()[1]
    codes=row.split()[-3:]
    options=[[rotate([key],t)[0] for t in range(1,len(key)+1)] for key in codes]
    res=[]
    for triple in product(*options):
        text=decipher(message,triple)
        ranks=tuple(k.index('A')+1 for k in triple)
        val=sum(score.get(bg,0) for bg in zip(text,text[1:]))/(len(text)-1)
        res.append((val,ranks))
    res.sort(reverse=True)
    same=[x for x in res if len(set(x[1]))==1]
    for mode,v in [('all',res),('common',same)]:
        r=next(j for j,x in enumerate(v,1) if x[1]==(expected,)*3)
        print('Source',origin,'target',target,mode,'placement',r,'of',len(v))
        for val,ranks in v[:4]:
            print(' ',*ranks, f'{val:.5f}')
if __name__=='__main__':
    check(289,410,3)
    check(411,393,2)

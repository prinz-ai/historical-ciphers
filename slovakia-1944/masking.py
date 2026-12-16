"""Retrospective ten-fold prediction test.

Original trial strings, starting ranks and widths are fixed. These choices
were made with the benefit of the full data. The solver can see only 90% of
the transcribed letters in each run. The selection step uses visible matches.
"""
from recover import ROOT, ALIGNMENT, read, ciphertext
import subprocess, os
WIDTHS = {289:(21,20,19),411:(17,19,20),414:(19,18,20),415:(18,19,20)}

def transpose(text,orders):
    for key in orders:
        text=''.join(text[ord(c)-65::len(key)]for c in key)
    return text

def experiment(i):
    s=read(i,'guess')
    c=ciphertext(i)
    jobs=[]
    for t in range(10):
        observed=''.join('?' if j%10==t else b for j,b in enumerate(c))
        jobs.append(' '.join([f'mask{t}',s,observed,*map(str,WIDTHS[i]),'? ? ?']))
    lines='\n'.join(jobs)+'\n'
    results=[]
    for err in (.04,.09,.14,.20,.27,.34):
        for beta,boost,dmp in [(1,.25,.68),(1.2,.5,.8),(.85,.1,.5)]:
            args=[ROOT/'solver',1,22,0,beta,err,dmp,boost,0,4,0,159,ALIGNMENT[i],0]
            p=subprocess.run(list(map(str,args)),input=lines,capture_output=True,
                             env={**os.environ,'OMP_NUM_THREADS':'1'},text=True,check=True)
            results.append([v.split()for v in p.stdout.splitlines()])
    correct=0
    print('HCP fold visible_hits hidden_hits hidden_size orders')
    for t,trials in enumerate(zip(*results)):
        top=max(trials,key=lambda r:int(r[4]))
        g=transpose(s,top[8:11])
        seen=sum(a==b for j,(a,b)in enumerate(zip(g,c)) if j%10!=t)
        assert seen==int(top[4])
        hidden=sum(a==b for a,b in zip(g[t::10],c[t::10]))
        print(i,t,seen,hidden,len(c[t::10]),*top[8:11])
        correct+=hidden
    print('Total',i,correct,len(c),flush=True)
if __name__=='__main__':
    for i in [289,411,414,415]:
        experiment(i)

"""Moscow to Berlin, M316 roll 47 frame 161. Python 3, no dependencies.
Print direct readings, then list every change the editorial text would require.
Cell numbers 07..36 are a reproducible description. The original way of
deriving the mask, row labels and unused position is unknown."""
SOURCE="""6717 0700 0916 9512 9603 1814 0612 1000 0225 6717 1302 1000 0702 1811
0400 9316 9422 0998 0100 0216 0614 0117 1707 9497 0414 2517 2708 1111
1219 9203 9412 9203 9412 9203 0998 2?15 1225 0916 1811 1025 1302 1098
9311 0302 2811 9317 0800 6717 4533 9933"""
ROWS=SOURCE.splitlines()
S=SOURCE.split()
assert S[0]==S[9]==S[-3]=='6717' and S[-2:]==['4533','9933']
G=S[1:9]+S[10:-3]
assert len(G)==45 and G[33]=='2?15'
PAIRS=[g[j:j+2] for g in G for j in (0,2)]
ABC='АБВГДЕЖЗИКЛМНОПРСТУФХЦЧШЩЫЬЮЯ'
STEM='ИСОЦАЛЬНЫХ'
A=''.join(dict.fromkeys(STEM+ABC))
GRID=A[:10]+A[10:20][::-1]+A[20:22]+'·'+A[22:]
assert GRID=='ИСОЦАЛЬНЫХПМКЗЖЕДГВБРТ·УФЧШЩЮЯ'
MASK=(95,99)
READING='НАНРОДИНДВАДВАПЯТЬВАЛЬДЕКАСРОЧНОНАПРАВИТЕМОСКВУТЧКБЕРЗИНОДИНОДИННОЯБРЯНРДЕВЯТЬВОСЕМЬШЕСТЬ'
def add(x,y):return 10*((x//10+y//10)%10)+(x+y)%10
def sub(x,y):return 10*((x//10-y//10)%10)+(x-y)%10
def decrypt(q=PAIRS):
    t=''
    for j,u in enumerate(q):
        if not u.isdigit():t+='?';continue
        v=sub(int(u),MASK[j%2])
        t+=GRID[v-7] if 7<=v<=36 else '·'
    return t
def enc(c,j):return '%02d'%add(GRID.index(c)+7,MASK[j%2])
def check():
    t=decrypt()
    assert len(t)==90 and len(READING)==89
    assert t=='ЛАНР·Д·НДВАДВАПЯТЬВАЛЬДЕКАСРОШНОХАПРАВХТЕМОСКВУТЧКБЕРЗИНОДИНОДИННО?БРЯНРДЕВЯТЬВОСЕМЬШЕСТЬА'
    assert t[18:26]=='ВАЛЬДЕКА' and t[50:64]=='БЕРЗИНОДИНОДИН'
    assert t[70:89]=='НРДЕВЯТЬВОСЕМЬШЕСТЬ'
    direct=[j for j,c in enumerate(t) if c in ABC]
    assert all(enc(t[j],j)==PAIRS[j] for j in direct)
    print('Direct',t)
    print('Reading',READING)
    print('Matches',sum(c==d for c,d in zip(t,READING)),'of 88 legible pairs before the final 00')
    mismatches=[]
    for j,(c,d)in enumerate(zip(t,READING)):
        if c!=d:
            mismatches.append(j+1)
            print(j+1,PAIRS[j],c,'proposal',enc(d,j),d)
    assert mismatches==[1,5,7,30,33,39,67]
    for q in ['20','21','23']:
        now=decrypt(PAIRS[:66]+[q]+PAIRS[67:])
        print(q,now[64:70])
    print('Trailing 00 gives',t[-1])
if __name__=='__main__':check()

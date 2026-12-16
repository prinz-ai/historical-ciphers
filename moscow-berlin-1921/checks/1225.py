"""Berlin to Moscow, no. 1225. Python 3.9 or later, no packages required.
The three strips of microfilm preserve the same group sequence. The literal
reading below uses the line-level mark that looks like a 6 below the raised 5.
"""
from itertools import product
from collections import Counter
LINES = [
    "3930 6379 5349 4262 7631 4072 7736 4166 6256 3930 6376 6445 4576 5830",
    "6561 6445 6669 5744 5161 5858 5266 5846 4068 5531 5467 5746 6278 5335",
    "6073 5457 4977 5354 5361 7500 3930 3399 33",
]
MASK = (44, 66, 57, 35)
GRID = "ЕИЖ??ВОТН?" "ЛМПРЧ?БА?К" "ЩЫЬ???Х?УС"
OPEN = "СРОЧНОСООБЩИТЕ"
SEND = "ВЫСЛАЛИЛИВЫ"
END = "МОЖНОЛИЕМУПОЕХАТЬВМОСКВУ"
MID = "ВАЛЬ?ЕКАВИ??ЕИ"
ABC = "АБВГДЕЖЗИКЛМНОПРСТУФХЦЧШЩЫЬЮЯ"
FULL = (40, 62, 53, 31)
def route(stem="ОТНОШЕНИЕ"):
    a="".join(dict.fromkeys(stem+ABC+"·"))
    assert len(a)==30
    return "".join(a[j:j+6][::-1] if j%12 else a[j:j+6] for j in range(0,30,6))
SNAKE = route()
def sub(x,y):
    return 10*((x//10-y//10)%10)+(x-y)%10
def add(x,y):
    return 10*((x//10+y//10)%10)+(x+y)%10
def array(raised):
    g=" ".join(LINES).split()
    assert g[0]==g[9]==g[-3]=="3930" and g[-2:]==["3399","33"]
    q=g[1:9]+g[10:-3]
    assert len(q)==32 and q[7]=="6256"
    if raised:q[7]="5256"
    return [int(a[i:i+2]) for a in q for i in (0,2)]
def reduce(x,k):
    return [sub(s,k[i%4]) for i,s in enumerate(x)]
def assign(z,clues):
    m={}
    for pos,text in clues:
        for j,c in enumerate(text,pos-1):
            if z[j] in m and m[z[j]]!=c:return None
            m[z[j]]=c
    if len(set(m.values()))!=len(m):return None
    return "".join(m.get(j,"?") for j in range(30))
def render(z,grid):
    return "".join(grid[q] if q<30 else "·" for q in z)
def candidates(x):
    opts=[]
    for i in range(4):
        opts.append([h for h in range(10)
                     if all((s//10-h)%10<3 for s in x[i::4])])
    assert opts==[[4],[5,6],[5],[3]]
    # Fix the common rotation of the units by making the first modifier 44.
    for h in product(*opts):
        for u in product(range(10),repeat=3):
            key=(44,*(10*a+b for a,b in zip(h[1:],u)))
            yield key,reduce(x,key)
def repeats(seq):
    return sum(i*(i-1)//2 for i in Counter(seq).values())
def test():
    x=array(True)
    assert x[-1]==0
    z=reduce(x,MASK)
    assert z[-1]==75 and max(z[:-1])<30
    print("Three lines with indicators and end groups removed")
    for i,j in [(0,24),(24,52),(52,64)]:
        print(" ".join("%02d%02d"%(x[t],x[t+1]) for t in range(i,j,2)))
        print(render(reduce(x,FULL)[i:j],SNAKE))
    assert render(z,GRID)==OPEN+SEND+MID+END+"·"
    assert render(reduce(array(False),MASK),GRID)[14]=="?"
    assert len(GRID)==30 and len(set(GRID)-{"?"})==21
    assert [i+1 for i,q in enumerate(z[:-1]) if GRID[q]=="?"]==[30,36,37]
    assert len(set(z[:-1]))==24
    assert [z[i-1] for i in (30,36,37)]==[3,23,18]
    # Recover the raised figure using the same letter in a different phase.
    assert z[23]==5 and GRID[z[23]]=="В" and add(z[23],MASK[2])==52
    assert all(add(q,MASK[i%4])==x[i] for i,q in enumerate(z))
    for i,q in enumerate(z[:-1]):
        if GRID[q]!="?":assert add(GRID.index(GRID[q]),MASK[i%4])==x[i]
    # The three separate pieces each fix the relative shifts on their own.
    parts=[(1,OPEN),(15,SEND),(40,END)]
    table=list(candidates(x[:-1]))
    assert len(table)==2000
    for clues in [[a]for a in parts]+[parts]:
        good=[]
        for key,v in table:
            g=assign(v,clues)
            if g is not None:good.append((key,g))
        assert len(good)==1 and good[0][0]==MASK
        print("Using",clues,good[0][0],render(z,good[0][1]))
    assert good[0][1]==GRID
    assert not any(assign(v,parts) is not None for k,v in candidates(array(False)[:-1]))
    print("Before the route test, 21 cells assigned, 60 letters read.")
    assert tuple(add(k,6) for k in MASK)==FULL
    assert SNAKE==route("ОТНОШЕНИИ")=="ОТНШЕИЖДГВБАЗКЛМПРЧЦХФУСЩЫЬЮЯ·"
    zz=reduce(x,FULL)
    assert all(SNAKE[sub(j,6)]==s for j,s in enumerate(GRID) if s!="?")
    assert zz[-1]==79 and max(zz[:-1])<=28
    txt=render(zz,SNAKE)
    assert txt==OPEN+SEND+"ВАЛЬДЕКАВИЮЗЕИ"+END+"·"
    assert [zz[i-1] for i in (30,36,37)]==[7,27,12]
    assert all(add(SNAKE.index(c),FULL[i%4])==x[i] for i,c in enumerate(txt[:-1]))
    assert "".join(c for c in ABC if c not in txt)=="ГФЦШЯ"
    assert render(reduce(array(False),FULL),SNAKE)[14]=="Ц"
    assert zz[56]==9 and add(9,FULL[2])==52
    print("All 63 letters re-encipher, 24 distinct letter cells.")
    for c,p in [("З",52),("Н",42),("Л",54)]:
        assert add(SNAKE.index(c),FULL[0])==p
        alt=x.copy();alt[36]=p
        u=render(reduce(alt,FULL),SNAKE)
        assert u[:36]+u[37:]==txt[:36]+txt[37:]
        print(p,u[33:38])
    print("Only 52 is on the sheet.")
    # After-the-fact comparison with October 8399/S. The common step
    # pattern was noticed only after finding the November reading.
    for k in [(37,59,13,91),MASK]:
        assert (sub(k[1],k[0]),sub(k[3],k[2]))==(22,88)
    for patch in [False,True]:
        rows=[]
        for k,v in candidates(array(patch)[:-1]):
            if (sub(k[1],k[0]),sub(k[3],k[2]))!=(22,88):continue
            rows.append((k,repeats(v),repeats(zip(v,v[1:]))))
        assert len(rows)==10
        assert [r[0]for r in rows if r[1]==max(z[1]for z in rows)]==[MASK]
        assert [r[0]for r in rows if r[2]==max(z[2]for z in rows)]==[MASK]
        print("Raised 5" if patch else "Line 6",rows)
if __name__=="__main__":test()

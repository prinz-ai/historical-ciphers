"""Read BNE RES/261/58 from the ink index and the credited numerical transcription."""
from pathlib import Path
import csv
from collections import Counter, defaultdict
from typing import NamedTuple

BASE = Path(__file__).resolve().parents[1]
class Group(NamedTuple):
    i: int
    row: int
    pos: int
    num: int
    uncertain: int
    stroke: str
    x: int
    y: int

    def address(self):
        return f"{self.row}.{self.pos}"

def data(n):
    return [line.split() for line in (BASE/'original'/n).read_text().splitlines() if line[:1].isdigit()]

def read():
    trans = data('transcription.txt')
    marks = data('marks.txt')
    original = {int(i[:-1]): l for i,*l in data('strokes.txt')}
    assert len(trans)==len(marks)==20
    out=[]
    for row, (values, style) in enumerate(zip(trans,marks), 1):
        a,*nums=values
        b,y0,y1,ink,*xx=style
        assert row==int(a[:-1])==int(b)
        assert len(nums)==len(ink)==len(xx), (row,nums,ink,xx)
        for j,(ns,st,x) in enumerate(zip(nums,ink,xx),1):
            y = round(float(y0)+(float(y1)-int(y0))*(j-1)/(len(nums)-1))
            if row in original and original[row][j-1]!='?':
                assert original[row][j-1]==st.replace('=','x'),(row,j,st)
            out.append(Group(len(out)+1,row,j,int(ns.rstrip('?')),int(ns.endswith('?')),st,int(x),y))
    assert len(out)==250
    return out

def export(g):
    with (BASE/'results'/'folio.tsv').open("w",newline="") as f:
        w=csv.writer(f,delimiter="\t",lineterminator="\n")
        w.writerow(Group._fields)
        w.writerows(g)

if __name__=='__main__':
    g=read()
    export(g)
    print(Counter(z.stroke for z in g))
    for z in g:
        if z.stroke!='x' or z.uncertain:
            print(z.i,z.address(),f"{z.num}{'?'*z.uncertain}",z.stroke)
    for cls in ["x=", ".", "x"]:
        a=[z.num for z in g if z.stroke in cls]
        print(cls,len(a),len(set(a)), "  ".join(f"{n}:{m}" for n,m in sorted(Counter(a).items())))
    print('Pairs')
    for k in range(len(g)-1):
        if (g[k].num,g[k+1].num)==(62,39):
            print(g[k].i,g[k].address(),g[k].stroke+g[k+1].stroke,' '.join([str(z.num) for z in g[k-3:k+5]]))

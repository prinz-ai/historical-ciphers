"""Offline consistency checks. Python 3.8 or later with the standard library."""
from pathlib import Path
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import groupby
import csv, json, re, unicodedata

def read(root,fn):
    with (root/fn).open('r',encoding='utf-8',newline='') as f:
        return list(csv.DictReader(f,delimiter='\t'))

def folded(text):
    text=unicodedata.normalize("NFKD",text.casefold().replace('œ','oe'))
    return re.sub('[^a-z0-9]','',text)

def edit_distance(a,b):
    """Ordinary Levenshtein distance with unit costs and no word boundaries."""
    before=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        after=[i]
        for j,y in enumerate(b,1):
            after.append(min(before[j]+1,after[-1]+1,before[j-1]+(x!=y)))
        before=after
    return before[-1]

def trial_check(root,d,witness,parallels):
    """Check a contiguous passage outside the examples used to reconstruct the key."""
    t=read(root,'trial.tsv')
    assert len(t)==9
    assert not any(p['volume']=='54CP/224' and p['scan']=='139' for p in parallels)
    wider={}
    for g,u in witness:
        if not witness[g,u]:
            continue
        assert g not in wider or wider[g]==u
        wider[g]=u
    wider.update(d)
    total=Counter()
    review=[]
    for i,r in enumerate(t,1):
        assert int(r['line'])==i
        for k in ('first','reviewed'):
            nums=r[k+'_figures'].split()
            for name,table in (('key',d),('wider',wider)):
                col=k+'_'+name
                assert r[col].split()==[table.get(n,'?') for n in nums]
                total[col]+=sum(n in table for n in nums)
        f=r['first_figures'].split()
        z=r['reviewed_figures'].split()
        assert len(f)==len(z)>0 and bool(r['review_note'])==(f!=z)
        total['positions']+=len(f)
        review.extend([i,j,a,b] for j,(a,b) in enumerate(zip(f,z),1) if a!=b)
    return dict(lines=len(t),**total,changed_readings=review)

def check_vocabulary(root,d,witness):
    vs=read(root,'vocabulary.tsv')
    codes={g for (g,u),v in witness.items() if v}
    assert len(vs)==len(set(d)|codes)
    assert [r['figure'] for r in vs]==sorted(set(d)|codes,key=int)
    for r in vs:
        g=r['figure']
        target=r['target_value']
        gloss=r['comparison_value']
        assert target==d.get(g,'')
        assert bool(gloss)==(g in codes)
        assert set(r['comparison_ids'].split())==witness.get((g,gloss),set())
        assert r['basis']==('both' if gloss==target else 'different use' if target and gloss else 'intercept only' if target else 'comparisons only')
    return dict(total=len(vs),comparisons=len(codes),comparison_only=len(codes-set(d)),
                target_only=len(set(d)-codes),different_use=[int(r['figure']) for r in vs if r['basis']=='different use'])

def calculation(root):
    occur=read(root,'occurrences.tsv')
    key=read(root,'key.tsv')
    spans=read(root,'spans.tsv')
    parallels=read(root,'parallels.tsv')
    memo=read(root,'notes.tsv')
    text=(root/'figures.txt').read_text(encoding='utf-8')
    figures=[]
    for line in text.splitlines():
        if not line.strip():
            continue
        if line.startswith('#'):
            fol=line[1:].strip()
            row=0
            continue
        row+=1
        for spot,g in enumerate(line.split(),1):
            figures.append((fol,str(row),str(spot),g))
    assert [(r['folio'],r['line'],r['slot'],r['figure']) for r in occur]==figures
    ids=[r['figure'] for r in occur]
    assert len(occur)==690 and len(set(ids))==len(key)==285
    assert all(int(r['position'])==i for i,r in enumerate(occur,1))
    assert set(ids)=={r['figure'] for r in key}
    cnt=Counter(ids)
    witness=defaultdict(set)
    assert len({r['id'] for r in parallels})==len(parallels)
    for r in parallels:
        gs=r['figures'].split()
        us=r['editorial_split'].split()
        assert len(gs)==len(us)>0 and '?' not in us
        for g,u in zip(gs,us):
            witness[g,u].add(r['id'])
    known={}
    d={}
    for r in key:
        g=r['figure']
        u=r['fixed_value']
        d[g]=u
        assert cnt[g]==int(r['count'])
        assert [int(p) for p in r['positions'].split()]==[i for i,x in enumerate(ids,1) if x==g]
        a=witness[g,u]
        assert a==set(r['parallel_ids'].split())
        if a:
            known[g]=u
    j=0
    for r in spans:
        i=int(r['first'])
        assert i==j+1
        j=int(r['last'])
        assert j>=i
        assert ids[i-1:j]==r['figures'].split()
        assert all(r['id']==o['span'] and r['section']==o['section'] for o in occur[i-1:j])
        assert ' '.join(d[g] for g in ids[i-1:j])==r['split']
    assert j==len(ids)
    for r in occur:
        assert r['fixed_value']==d[r['figure']]
        assert set(r['parallel_ids'].split())==witness[r['figure'],r['fixed_value']]
        assert r['reading']==spans[int(r['span'][1:])-1]['reading']
    for r in memo:
        n=int(r['first']);m=int(r['last'])
        assert 1<=n<=m<=len(occur)
        assert all(r['id'] in o['notes'].split() for o in occur[n-1:m])
    groups=read(root,'sections.tsv')
    assert len(groups)==6
    assert [u['english'] for u in groups]==(root/'english.txt').read_text(encoding='utf-8').split('\n\n')[3:9]
    assert [u['french'] for u in groups]==(root/'french.txt').read_text(encoding='utf-8').split('\n\n')[3:9]
    for n,g in enumerate(groups,1):
        subset=[r for r in occur if int(r['section'])==n]
        assert subset==occur[int(g['first'])-1:int(g['last'])]
    assert (root/'french.txt').read_text(encoding='utf-8').split('\n\n')[3:9]==[
        ' '.join(r['reading'] for r in seg) for _,seg in groupby(spans,lambda r:r['section'])]
    minute=(root/'minute.txt').read_text(encoding='utf-8')
    plain=folded(' '.join(x for x in minute.splitlines() if not x.startswith('#')))
    marker='jevoussupplie'
    assert marker in plain and plain.count(marker)==1
    plain=plain.partition(marker)[0]
    raw=''.join(d[g] for g in ids).replace('-','')
    external=''.join(known.get(g,'?') for g in ids).replace('-','')
    # A question mark is one literal mismatch in this comparison. It is never a wildcard.
    assert raw== (root/'fixed.txt').read_text(encoding='utf-8').strip()
    assert external== (root/'parallels-only.txt').read_text(encoding='utf-8').strip()
    assert raw.isalnum()
    fixed_diff=edit_distance(raw,plain)
    parallel_diff=edit_distance(external,plain)
    n=sum(cnt[g] for g in known)
    flagged=[int(r['position']) for r in occur if r['alternative']]
    review=read(root,'review.tsv')
    assert [int(r['position']) for r in review if r['category']=='conflict']==flagged
    for r in review:
        i=int(r['position'])
        o=occur[i-1]
        assert all(o[col]==r[col] for col in ('folio','figure','position','slot'))
        assert o['line']==r['cipher_line'] and o['alternative']==r['possible_change']
        assert r['context'].split()[4]=='['+o['figure']+']'
        assert r['context'].replace('[','').replace(']','').split()==ids[i-5:i+4]
    return dict(positions=len(occur),distinct=len(key),spans=len(spans),
                figures_sha256=sha256(' '.join(ids).encode('ascii')).hexdigest(),
                comparisons=len(parallels),comparison_groups=sum(len(r['figures'].split()) for r in parallels),
                comparison_scans=len(set(r['scan_link'] for r in parallels)),
                supported_values=len(known),supported_positions=n,
                supported_pct=round(n*100/len(occur),2),
                further_values=sorted(int(k) for k in set(ids).difference(known)),
                further_positions=len(occur)-n,
                fillers=[i for i,g in enumerate(ids,1) if d[g]=='-'],
                alternative_positions=flagged,
                nonconflict_parallel_positions=sum(1 for i,g in enumerate(ids,1) if g in known and i not in flagged and d[g]!='-'),
                conflict_notes=sum(r['category']=='conflict' for r in memo),
                minute_length=len(plain),fixed_length=len(raw),fixed_edits=fixed_diff,
                fixed_similarity_pct=round(100*(1-fixed_diff/max(len(raw),len(plain))),2),
                parallels_length=len(external),parallels_edits=parallel_diff,
                parallels_similarity_pct=round(100*(1-parallel_diff/max(len(external),len(plain))),2),
                trial=trial_check(root,d,witness,parallels),vocabulary=check_vocabulary(root,d,witness))

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Run without -O so that checks are enabled.")
    here=Path(__file__).resolve().parent
    stats=calculation(here)
    expected=json.loads((here/'checks.json').read_text(encoding='utf-8'))
    assert stats==expected,'Results differ from the saved checks'
    print(json.dumps(stats,ensure_ascii=False,indent=2))
    print("All consistency checks passed. These checks cannot authenticate the source readings.")

"""Check the proposed key and typeset a lossless position-by-position reading.
Requires Python 3.9+ with the standard library only. Run from anywhere.
python3 scripts/decipher.py          compare against the included files
python3 scripts/decipher.py --write  regenerate them following an edit
"""
from pathlib import Path
from collections import Counter, defaultdict
import argparse, csv, hashlib, io, json, re, sys
from folio import BASE, read

def check(ok,msg):
    if not ok:
        raise ValueError(msg)

def make_tsv(rows):
    with io.StringIO(newline='') as buf:
        tab=csv.DictWriter(buf,list(rows[0]),delimiter='\t',lineterminator='\n')
        tab.writeheader()
        tab.writerows(rows)
        return buf.getvalue()

def keytable():
    with (BASE/'edition/key.tsv').open(encoding='utf-8') as f:
        table=list(csv.DictReader(f,delimiter='\t'))
    key={(k['series'],int(k['number'])):k for k in table}
    check(len(table)==len(key),'Duplicate key row')
    return key

def align():
    g=read()
    check(len(g)==250 and len({x.num for x in g})==85,'Transcription changed')
    check([x.i for x in g if x.uncertain]==[59,135,168,179,233],'Changed original doubts')
    check([x.i for x in g if x.stroke=='=']==[59,179,241],'Check doubled strokes')
    check([x.i for x in g if x.stroke=='?']==[233],'Check damaged stroke')
    check([x.i for x in g if x.num==224]==[1,26,105,244],'Check 224')
    check(g[213].num==13 and g[213].address()=='17.11','Review #214 before correction')
    key=keytable()
    counts=Counter()
    rows=[]
    names={'x':'single','.':'bare','=':'double','?':'blotted'}
    for t in g:
        group=t.num
        series={'.':'bare','=':'cancel'}.get(t.stroke,'bar')
        idx=(series,group)
        raw=key[(series,group)]['unit'] if series!='cancel' else ''
        if t.i==214:
            group=43
            idx=('bar',43)
        if series=='cancel':
            k=dict(unit='',basis='cancel',reason={
                59:'Likely discarded group after efetiva, before aplicacion. The underlying number is uncertain.',
                179:'An active 104 would add to before te in semeiante. Compare the next te.',
                241:'An active 14 would add si inside intento. Compare intentarse at positions 95–100.'}[t.i])
        else:
            k=key[idx]
            counts[idx]+=1
        rule=k['basis']
        val=k['unit']
        why=k['reason']
        if t.i==214:
            rule='amended'
            why='The transcript has 13 (pu), as at 153 and 210. Read 43 (r) here only, giving yr de for ir de. The extra stroke may belong to a 4. A copying slip is possible.'
        silent=rule in ('cancel','silent')
        if silent:
            literal=''
            display='×' if rule=='cancel' else '∅'
            safe=''
        elif series=='bare':
            literal=safe='['+str(group)+']'
            display='['+val+'?]' if val else literal
        else:
            literal=raw
            display=val
            if rule in ('amended','open','proposed','damaged'):
                display='{'+val+'?}'
                safe='{'+str(t.num)+('?' if t.uncertain else '')+'}'
            else:
                safe=val
        rows.append(dict(i=t.i,line=t.row,slot=t.pos,original=str(t.num)+'?'*t.uncertain,
            stroke=names[t.stroke],x=t.x,y=t.y,series=series,
            key_number=group if series!='cancel' else '',basis=rule,
            output=val,reading=display,unamended=literal,guarded=safe,
            word_index='',word='',note=why))
    check(set(counts)==set(key),'Mismatch between signs and key')
    check([r['i'] for r in rows if r['basis']=='amended']==[214],'Unexpected substitution')
    check(len([r for r in rows if r['series']=='bar'])==234,'Wrong active sign count')
    uses=defaultdict(list)
    for r in rows:
        uses[(r['series'],r['key_number'])].append(r['i'])
    for r in rows:
        r['uses']=' '.join(map(str,uses[(r['series'],r['key_number'])])) if r['series']!='cancel' else ''
    # Word boundaries are editorial. The file is consulted only after translating every group.
    parts=(BASE/'edition/words.txt').read_text(encoding='utf-8').strip().splitlines()
    ptr=0
    words=[]
    for phrase,line in enumerate(parts,1):
        for token in line.split():
            goal=token.replace('{','').replace('}','').lower()
            out=''
            match=[]
            while out!=goal:
                check(ptr<len(rows),'Ran out of positions at '+token)
                r=rows[ptr]
                ptr+=1
                if r['basis'] in ('cancel','silent'):
                    continue
                out+=r['output'] if r['series']=='bar' else '['+str(r['key_number'])+']'
                check(goal.startswith(out),'At #'+str(ptr)+', '+out+' disagrees with '+token)
                match.append(r)
            for r in match:
                r['word_index']=len(words)+1
                r['word']=token
            safe=''.join(r['guarded'] for r in match)
            display=''.join(r['reading'] for r in match)
            for k in ['Italia','Estimare','Venecia','Guarde']:
                if safe==k.lower():safe=k
                if display==k.lower():display=k
            words.append(dict(i=len(words)+1,clause=phrase,start=match[0]['i'],end=match[-1]['i'],
                active=' '.join(str(r['i']) for r in match),editorial=token,guarded=safe,supplied=display))
    check(ptr==250,'Unaccounted tail')
    return rows,words,key,counts

def audit(rows,words,key,counts):
    def at(lo,hi):
        return rows[lo-1:hi]
    def val(lo,hi,field='output'):
        return ''.join(r[field] for r in at(lo,hi))
    tests=[(9,25,'conqueacudealascosasdeitalia'),(30,47,'pareciendoserdemaneraquenecesitande'),
        (73,87,'aprestosyprevencionesde'),(89,104,'queserecelanintentarseparaalla'),
        (122,146,'enveneciadedarpartealmioqueresideenlamismavilla'),
        (147,161,'deloquesedispusiereynegocia'),(182,193,'decomunicarconelenesto'),
        (213,215,'yrde'),(216,231,'conciertoyconmasaciertocon'),
        (230,245,'concuriraunmismointento'),(246,249,'guarde')]
    for a,b,t in tests:check(val(a,b)==t,f'Unexpected {a}–{b} = {val(a,b)}')
    check(val(213,215,'unamended')=='ypude','Unexpected unaltered spelling at 214')
    check(val(213,215,'guarded')=='y{13}de','Amendment hidden')
    pairs=[r['i'] for r,s in zip(rows,rows[1:]) if (r['original'],s['original'])==('62','39')]
    check(pairs==[9,188,197,216,222,230],'Wrong pairs')
    for i in pairs:check(val(i,i+1)=='con','Unexpected use of 62 39')
    checked=[]
    for a,b in [(9,25),(73,87),(95,100),(122,126),(127,146),(182,193),(216,231),(240,245),(246,249)]:
        elsewhere={r['key_number'] for r in rows if r['series']=='bar' and
                   r['basis'] not in ('amended','proposed','open','damaged') and not a<=r['i']<=b}
        active=[r for r in at(a,b) if r['series']=='bar']
        mask=''.join(r['output'].upper() if r['key_number'] in elsewhere else '['+r['original']+']' for r in active)
        checked.append(dict(start=a,end=b,from_elsewhere=sum(r['key_number'] in elsewhere for r in active),
           marked=len(active),outside_only=mask,reading=val(a,b).upper()))
    check(checked[6]['outside_only']=='CONCI[129]TOYCONMASACI[129]TOCON','Bad 129 diagnostic')
    check(checked[7]['outside_only']=='INTENTO','Bad ending')
    check(checked[8]['outside_only']=='[37]U[126]DE','Bad visible-crib diagnostic')
    nbar={n:m for (s,n),m in counts.items() if s=='bar'}
    info=dict(groups=len(rows),unique_raw_numbers=len(set(r['original'].rstrip('?') for r in rows)),
       source_doubts=[r['i'] for r in rows if '?' in r['original']],
       stroke_counts=dict(Counter(r['stroke'] for r in rows)),barred_including_blot=sum(nbar.values()),
       barred_types_including_blot=len(nbar),reused_barred_types=sum(m>1 for m in nbar.values()),
       groups_with_reused_barred_key=sum(m for m in nbar.values() if m>1),
       barred_singletons=sum(m==1 for m in nbar.values()),barred_length_distribution=dict(Counter(
           len(r['output']) for r in rows if r['series']=='bar')),
       number_changes=[dict(i=r['i'],original=r['original'],use=r['key_number']) for r in rows if
           r['series']=='bar' and str(r['key_number'])!=r['original'].rstrip('?')],
       unbarred_words=[int(r['original']) for r in rows if r['series']=='bare' and r['basis']!='silent'],
       possible_nulls=[r['i'] for r in rows if r['basis']=='silent'],
       deletions=[r['i'] for r in rows if r['basis']=='cancel'],pair_62_39=pairs,
       repeated_key_warning='Counts include the proposed correction at 214. Repetition measures coverage, not accuracy.',
       method_warning='The cross-checks are retrospective. A number seen elsewhere is not a blind prediction.')
    return info,checked

def files():
    rows,words,key,counts=align()
    info,tests=audit(rows,words,key,counts)
    body=''
    for col,title in [('guarded','Reading with codes retained'),('supplied','Possible expansions')]:
        body+=title+'\n'+'─'*len(title)+'\n'
        for c in sorted(set(w['clause'] for w in words)):
            body+=' '.join(w[col] for w in words if w['clause']==c)+'\n'
        body+='\n'
    body+='Square brackets mark unbarred signs. Braces mark four disputed readings.\n'
    body+='The letters of the closing Guarde are inferred in part from the visible formula.\n'
    body+='These line breaks indicate phrases, not manuscript rows. See reading.tsv for every position.\n'
    segmented=''
    for line in range(1,21):
        segmented+=f'{line:02d}  '+' '.join(r['reading'] for r in rows if r['line']==line)+'\n'
    return {'reading.tsv':make_tsv(rows),'words.tsv':make_tsv(words),'checks.tsv':make_tsv(tests),
            'reading.txt':body,'lines.txt':segmented,'audit.json':json.dumps(info,indent=2,ensure_ascii=False)+'\n'}

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',action='store_true')
    opt=parser.parse_args()
    output=files()
    for name,t in output.items():
        f=BASE/'results'/name
        if opt.write:
            f.parent.mkdir(exist_ok=True)
            f.write_bytes(t.encode('utf-8'))
        check(f.read_bytes()==t.encode('utf-8'),'Output does not match '+name)
    print(output['reading.txt'])
    print(output['checks.tsv'])
    print('Verified all 250 positions and',len(output),'outputs. Comparison checks consistency only.')

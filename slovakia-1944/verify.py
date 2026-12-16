"""Validate the five readings and the archival calibration case, without a solver.

Run with Python 3.9+ and assertions enabled. All indices written to the audit
log count from one. Header digits are kept outside the five-letter groups.
"""
import json
from pathlib import Path
import re, sys

ROOT = Path(__file__).resolve().parent
KEYS = json.loads((ROOT/'keys.json').read_text())
MAIN = (410,411,414,415)
IDs = (*MAIN,393,289)
EXPECTED = {410:440,411:270,414:460,415:285,393:100,289:175}

def read(i,suffix=''):
    return ''.join((ROOT/f'data/{i}{suffix}.txt').read_text().split()).lower()

def read_rows(i):
    item = KEYS[str(i)]
    rows = item['rows']
    assert len(rows)==3
    for row,order in zip(rows,item['orders']):
        assert len(row)==len(order)
        assert sorted(row)==list(range(1,len(row)+1))
        assert row[0]==item['rank']
        assert [row.index(t) for t in range(1,len(row)+1)]==[ord(c)-65 for c in order]
    return rows

def grid(text,ranks):
    # Write text into a ragged rectangle, then visit columns by ascending rank.
    w=len(ranks)
    rows = [text[j:j+w] for j in range(0,len(text),w)]
    return ''.join(row[col] for col in sorted(range(w),key=ranks.__getitem__)
                   for row in rows if col<len(row))

def rebuild(i,literal):
    item = KEYS[str(i)]
    for ranks in read_rows(i):
        literal = grid(literal,ranks)
    sep = (item['group']-1)*5
    return literal[:sep] + item['indicator'].lower() + literal[sep:]

def original_positions(i):
    # Independently derive a map from plaintext positions to typed positions.
    # It uses the letter-coded orders, not the row grid in rebuild().
    item=KEYS[str(i)]
    k=(item['group']-1)*5
    length=EXPECTED[i]
    indices=list(range(k))+list(range(k+5,length))
    for key in item['orders'][::-1]:
        out=[None]*len(indices)
        cursor=0
        for symbol in key:
            for z in range(ord(symbol)-65,len(indices),len(key)):
                out[z]=indices[cursor]
                cursor+=1
        assert cursor==len(indices) and None not in out
        indices=out
    return indices

def test(i,detail=False):
    k=KEYS[str(i)]
    start=(k['group']-1)*5
    observed=read(i)
    earlier=read(i,'-first')
    literal=read(i,'-literal')
    changes={str(j):c for j,(b,c) in enumerate(zip(earlier,observed),1)if b!=c}
    assert changes==k['changes']
    for suffix in ('','-first'):
        groups=(ROOT/f'data/{i}{suffix}.txt').read_text().split()
        assert all(re.fullmatch('[a-z]{5}',q)for q in groups)
    assert len(observed)==len(earlier)==EXPECTED[i]==len(literal)+5
    assert observed[start:start+5].upper()==k['indicator']
    assert rebuild(i,literal)==observed
    loc=original_positions(i)
    assert ''.join(observed[j]for j in loc)==literal
    tested=''.join(earlier[j]for j in loc)
    assert rebuild(i,tested)==earlier
    diffs=[]
    if i!=289:
        edited=read(i,'-edited')
        assert len(edited)==len(literal)
        diffs=[[j,b,c]for j,(b,c) in enumerate(zip(literal,edited),1) if b!=c]
        assert diffs==k['anomalies']
        alternate=rebuild(i,edited)
        assert sorted(loc[j-1]+1 for j,_,_ in diffs)==[
            j for j,(a,b) in enumerate(zip(observed,alternate),1) if a!=b]
    print(f'{i}   {k["document"]}   {len(literal)} transposed letters + '
          f'{k["indicator"]} in group {k["group"]}   {len(observed)//5} groups matched')
    if detail:
        for pos,symbol in k['changes'].items():
            print('  transcription review, sheet',pos,earlier[int(pos)-1],'=>',symbol)
        for j,u,v in diffs:
            print('  editorial change, plain',j,'sheet',loc[j-1]+1,u,'=>',v)
    return len(literal),len(observed)//5,len(diffs)

def verify_transfer(initial,target):
    origin=read_rows(initial)
    received=read_rows(target)
    rank=KEYS[str(target)]['rank']
    for row,final in zip(origin,received):
        n=row.index(rank)
        assert row[n:]+row[:n]==final
    print(f'Rotation verified from {initial} to {target} at rank {rank}')

def check_logs():
    # Compare the separately recorded search runs, including the runner-up.
    for i in [289,411,414,415]:
        file=ROOT/f'logs/search-{i}.txt'
        if not file.exists():continue
        lines=file.read_text().splitlines()
        assert lines[1].split()[-3:]==KEYS[str(i)]['orders']
        g=read(i,'-guess')
        ct=read(i,'-first')
        loc=original_positions(i)
        predicted=''.join(ct[j]for j in loc)
        assert len(g)==len(predicted)
        assert lines[4].endswith(predicted)
        assert int(lines[1].split('/')[0])==sum(a==b for a,b in zip(predicted,g))
        if i in [289,411]:
            target=410 if i==289 else 393
            assert lines[5].split()[-3:]==KEYS[str(target)]['orders']
            raw=read(target,'-first')
            assert lines[6].endswith(''.join(raw[j]for j in original_positions(target)))
    assert read(414,'-guess')=='u'*17+read(410,'-edited')+'e'*3
    print('Recorded search orders and trial scores verified')


def check_maps():
    import csv
    for i in (*MAIN,393):
        current,first,text=read(i),read(i,'-first'),read(i,'-edited')
        order=original_positions(i)
        with (ROOT/f'checks/map-{i}.tsv').open() as f:
            rows=list(csv.reader(f,delimiter='\t'))[1:]
        assert len(order)==len(rows)
        for j,q in enumerate(order):
            a,b,h=first[q],current[q],text[j]
            assert rows[j]==list(map(str,[j+1,q+1,q//5+1,q%5+1,a,b,h,
                                              'yes' if a!=b else '', 'yes' if b!=h else '']))
    print('Every letter map verified')

def check_chain():
    for run,ids in [('long',[289,410,414]),('short',[411,393,415])]:
        lines=(ROOT/f'logs/chain-{run}.txt').read_text().splitlines()
        hits=[q for q in lines if q.startswith('Top order')or q.startswith('Transfer to HCP')]
        texts=[q.removeprefix('First pass ')for q in lines if q.startswith('First pass ')]
        assert len(hits)==len(texts)==len(ids)
        for i,row,out in zip(ids,hits,texts):
            assert ' '.join(KEYS[str(i)]['orders']) in row
            src=read(i,'-first')
            assert out==''.join(src[j]for j in original_positions(i))
    print('Alternative search chain agreed on all key rows and first-pass readings')


def check_edited_readings():
    """Audit the marked Slovak text against the unedited letter stream."""
    import unicodedata

    totals = {410: (68, 82), 411: (40, 45), 414: (81, 84),
              415: (45, 47), 393: (19, 20)}
    summary = (ROOT / 'README.md').read_text(encoding='utf-8')
    for i in (*MAIN, 393):
        article = (ROOT / 'readings' / f'{i}.md').read_text(encoding='utf-8')
        body = article.split('## Reading in Slovak\n\n')[1].split('\n\n## English')[0]
        english = article.split('## English translation\n\n')[1].split('\n\n## What')[0]
        literal = read(i, '-literal')
        assert ''.join(article.split('```text\n')[1].split('\n```')[0].split()).lower() == literal
        input_positions = iter((j, c) for j, c in enumerate(literal, 1) if c != 'x')
        changes, supplied, edited = [], [], []
        for m in re.finditer(r'\[([^\W\d_])\]|([^\W\d_])', body):
            letter = unicodedata.normalize('NFD', (m[1] or m[2]).lower())[0]
            # The August M is an insertion and has no ciphertext coordinate.
            if i == 393 and m[1]:
                assert letter == 'm' and position == 74
                supplied.append(letter)
                continue
            position, actual = next(input_positions)
            if m[1]:
                assert letter != actual
                changes.append([position, actual, letter])
            else:
                assert letter == actual
            edited.append(letter)
        assert next(input_positions, None) is None
        assert ''.join(edited) == read(i, '-edited').replace('x', '')
        assert changes == KEYS[str(i)]['anomalies']
        assert supplied == (['m'] if i == 393 else [])
        assert body.count('[') == body.count(']') == len(changes) + len(supplied)
        words = [w for w in body.split() if any(c.isalpha() for c in w)]
        sure = sum('[' not in w for w in words)
        assert (sure, len(words)) == totals[i]
        assert english.count('[') == english.count(']') == len(words) - sure
        case = 5488 if i == 393 else 5489
        edition = (ROOT / f'{case}.md').read_text(encoding='utf-8')
        assert body in edition and english in edition
        count = f'{sure}/{len(words)} words ({sure / len(words):.1%})'
        assert count in article and count in edition
        assert KEYS[str(i)]['scan'] in article
        if i in (410, 414):
            places = [j + 1 for j in original_positions(i)[-10:]]
            assert '| ' + ' | '.join(map(str, places)) + ' |' in summary
            assert ''.join(read(i)[j-1] for j in places) == 'pokracujem'
        print(f'{i}   {count} without supplied or changed letters')

if __name__=='__main__':
    if not __debug__:raise SystemExit('Run without -O to enable verification')
    details='--details'in sys.argv
    metrics={i:test(i,details)for i in IDs}
    verify_transfer(289,410)
    verify_transfer(411,393)
    check_logs()
    check_maps()
    check_chain()
    check_edited_readings()
    counts=tuple(sum(metrics[i][j]for i in MAIN)for j in range(3))
    assert counts==(1435,291,25)
    print('September total   1435 transposed letters   291 groups   25 editorial letter changes')
    print('Additional August telegram   95 transposed letters   20 groups')

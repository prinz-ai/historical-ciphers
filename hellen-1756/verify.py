"""Rebuild the literal Hellen readings from the transcriptions and proposed alignments.

Python 3.9+, standard library, no network. By default, compare every generated
file to the edition. --write regenerates those files. --shuffle also repeats
the exploratory comparison of adjacent groups across the dispatches.
"""
import argparse
import csv
import hashlib
import io
import random
import re
from collections import Counter, defaultdict
from itertools import groupby
from pathlib import Path

BASE = Path(__file__).resolve().parent
AUDIT_SHA = '8a16b9628ce0140fcc8d5fe742bd467038892a04'


def read(path):
    return (BASE / path).read_text(encoding='utf-8')


def table(path):
    return list(csv.DictReader(io.StringIO(read(path)), delimiter='\t'))


def tsv(header, rows):
    output = io.StringIO()
    writer = csv.writer(output, delimiter='\t', lineterminator='\n')
    writer.writerow(header.split())
    writer.writerows(rows)
    return output.getvalue()


def emit(path, text, write):
    if write:
        (BASE / path).write_bytes(text.encode('utf-8'))
    elif read(path) != text:
        raise ValueError(f'{path} differs from the evidence. Check changes before using --write.')


def numeric(token):
    digits = re.sub(r'[_*^]', '', token)
    return digits if digits.isdigit() else ''


def register(prefix, faces, rows):
    """Read in manuscript order. Index each group by side, line and column."""
    n = 0
    for face in faces:
        for line, text in enumerate(read(f'source/Fagel-{face}.txt').splitlines(), 1):
            for col, token in enumerate(text.split(), 1):
                assert re.fullmatch(r'[0-9]{1,4}(\?|\*+)?', token)
                n += 1
                row = rows[n-1]
                assert row['position'] == prefix + str(n)
                assert row['location'] == f'{face}.{line}.{col}'
                assert row['ink'] == token, row['location']
    assert n == len(rows)


def trim(word, count):
    if count == 0:
        return word
    assert len(word) > count, (word, count)
    return word[:-count]


def transfer(sept, octo):
    """Recompute just the October-to-September layer, without filling gaps."""
    index = defaultdict(list)
    for q in octo:
        if numeric(q['ink']):
            index[numeric(q['ink'])].append(q)
    candidates = {}
    for token, rows in index.items():
        counts = Counter(r['fragment'] for r in rows if r['ink'].isdigit())
        if token == '144' or not counts:
            continue
        word, freq = counts.most_common(1)[0]
        if word != '?' and 2 * freq > sum(counts.values()):
            candidates[token] = 'i' if token == '680' else word
    support = Counter()
    values = {}
    for row in sept:
        token = row['ink']
        n = numeric(token)
        matched = index[n]
        assert row['october_examples'] == ','.join(q['position'] for q in matched)
        code = row['position']
        evidence = row['basis']
        if n in candidates:
            word = candidates[n]
            values[code] = trim(word, token.count('*'))
            assert row['basis'] == 'transfer' and row['fragment'] == values[code], code
            tags = Counter(q['basis'] for q in matched if q['ink'].isdigit()
                           and (q['fragment'] == word or (n == '680' and q['fragment'] == 'j')))
            evidence = ('repeated' if tags['aligned'] >= 2 else
                        next(t for t in ('aligned', 'local', 'weak', 'conflict') if tags[t]))
        else:
            assert row['basis'] != 'transfer'
            values[code] = '?'
        assert row['support'] == evidence, code
        support[evidence] += 1
        status = {'transfer': 'working', 'proposal': 'working'}.get(row['basis'], row['basis'])
        if code == 'S357':
            assert status == 'open' and token == '1401?'
            status = 'restored'
        assert status == row['status'], code
    assert support == Counter(repeated=220, aligned=77, local=21, weak=10,
                              proposal=137, tentative=31, open=18)
    assert len({r['ink'].rstrip('*') for r in sept if r['basis']=='transfer'}) == 147
    assert Counter(r['status'] for r in sept) == Counter(working=465, restored=1, tentative=31, open=17)
    assert sum(w != '?' for w in values.values()) == 328
    return values


def make_key(rows):
    """Retain marks. Use a single literal value at every occurrence of a form."""
    by_token = defaultdict(list)
    for q in rows:
        by_token[q['ink']].append(q)
    key, entries = {}, []
    for token in sorted(by_token, key=lambda t: (int(t.rstrip('?*')), t)):
        occurrences = by_token[token]
        candidates = sorted({q['fragment'] for q in occurrences if q['fragment'] != '?'})
        evidence = {q['basis'] for q in occurrences}
        if '?' in token or not candidates or (len(candidates) > 1 and token != '680'):
            value, grade = '?', '?'
        else:
            value = 'i' if token == '680' else candidates[0]
            if 'aligned' in evidence:
                grade = 'C'
            elif 'proposal' in evidence or any(q['support'] in ('aligned', 'repeated') for q in occurrences):
                grade = 'I'
            else:
                grade = 'M'
        key[token] = (value, grade)
        def places(prefix):
            return ','.join(q['position'] for q in occurrences if q['position'].startswith(prefix)) or '—'
        entries.append((token, value, grade, '/'.join(candidates) or '—', places('S'), places('O')))
    assert len(key) == 493
    assert Counter(g for word, g in key.values()) == Counter({'C':275, 'I':100, 'M':97, '?':21})
    assert len({numeric(q['ink']) for q in rows} - {''}) == 478
    assert key['144'][0] == key['1394'][0] == key['1401?'][0] == '?'
    assert key['2034'] == ('leduc', 'M') and key['935'] == ('guerre', 'I')
    return key, tsv('form value grade proposed_fragments September October', entries)


def rotations(s, audit):
    """LCS by bit sets. Only legible, identical digits can increase the score."""
    masks = defaultdict(int)
    for n, q in enumerate(s):
        num = numeric(q['ink'])
        if num:
            masks[num] |= 1 << n
    a = [masks[numeric(token)] for token in audit]
    for start in range(len(a)):
        bits = 0
        for mask in a[start:] + a[:start]:
            merged = bits | mask
            bits = merged & ~(merged - ((bits << 1) | 1))
        yield bin(bits).count('1')


def normal_audit(token):
    """An n+1 underscore run in this projection denotes n strokes."""
    if not numeric(token):
        return ''
    width = max([len(u) for u in re.findall('_+', token)] + [1])
    return numeric(token) + '*' * (width - 1)


def collate(sept, key):
    blob = (BASE / 'source/audit-R1049.txt').read_bytes()
    assert hashlib.sha1(b'blob ' + str(len(blob)).encode() + b'\0' + blob).hexdigest() == AUDIT_SHA
    audit = blob.decode().split()
    assert len(audit) == 516 and audit[141] == ')'
    scores = list(rotations(sept, audit))
    assert scores[0] == 344 and max(scores) == 472
    assert [i+1 for i, x in enumerate(scores) if x == 472] == [142, 143]
    a = table('data/alignment.tsv')
    assert [int(row['Fagel_n']) for row in a if row['Fagel_n']] == list(range(1, 515))
    assert [int(row['audit_n']) for row in a if row['audit_n']] == list(range(143, 517)) + list(range(1, 143))
    rows = []
    for row in a:
        i, j = row['Fagel_n'], row['audit_n']
        fa, au = row['Fagel_reading'], row['audit_reading']
        if i:
            q = sept[int(i) - 1]
            assert q['ink'] == fa
            assert q['location'] == '.'.join(row[v] for v in ('scan_side','line','column'))
        if j:
            assert au == audit[int(j)-1]
        if not i:
            cmp = 'closing mark' if au == ')' else 'audit only'
        elif not j:
            cmp = 'Fagel only'
        elif not numeric(au) or not numeric(fa):
            cmp = 'uncertain'
        else:
            cmp = 'same digits' if numeric(fa) == numeric(au) else 'different digits'
        assert cmp == row['comparison']
        normalized = normal_audit(au)
        literal, grade = key.get(normalized, ('?', '?'))
        if not j or au == ')':
            literal = grade = '—'
        rows.append((j or '—', au or '—', normalized or '—', literal, grade,
                     'S'+i if i else '—', fa or '—', key[fa][0] if i else '—', cmp))
    assert Counter(r[-1] for r in rows) == {'same digits':472, 'different digits':29,
                  'uncertain':8, 'audit only':6, 'Fagel only':5, 'closing mark':1}
    return tsv('audit_n audit_ink normalized audit_output grade position register_ink register_output comparison', rows)


def passage_ranges(month, prefix, total):
    headings = re.findall(r'^### ([SO])(\d+) to \1(\d+)$', read(month+'.md'), re.M)
    cursor = 1
    for tag, first, last in headings:
        assert tag == prefix and int(first) == cursor and int(last) >= cursor
        cursor = int(last)+1
        yield int(first), int(last)
    assert cursor == total+1


def manuscript_line(span, key, transfer_layer):
    """Keep physical line breaks. Long rows wrap between whole groups."""
    first, last = span[0]['position'], span[-1]['position']
    side, line, col = span[0]['location'].split('.')
    out = [f'{side} · line {line} · column {col}   /   {first}–{last}']
    matrix = [('Ink', [q['ink'] for q in span])]
    if first.startswith('S'):
        matrix.append(('Oct', [transfer_layer[q['position']] for q in span]))
    matrix.extend([('Key', [key[q['ink']][0] for q in span]),
                   ('Grade', [key[q['ink']][1] for q in span])])
    widths = [max(len(row[i]) for label, row in matrix) for i in range(len(span))]
    start = 0
    while start < len(widths):
        end = start+1
        while end < len(widths) and sum(widths[start:end+1])+2*(end-start) <= 78:
            end += 1
        if start:
            out.append('')
        for name, values in matrix:
            cells = [values[n].ljust(widths[n]) for n in range(start, end)]
            out.append((name.ljust(7)+'  '.join(cells)).rstrip())
        start = end
    return '\n'.join(out)


def lines(s, o, key, transfer_layer):
    out = ['# The two dispatches in numbers',
           '[September](#september) · [October](#october) · [Key](key.tsv) · [Evidence for each position](data/positions.tsv) · [Comparison with R1049](data/R1049.tsv)',
           '**Ink** transcribes Fagel 5184. The asterisks count strokes. A trailing question mark flags doubtful figures. **Oct** uses only the October alignment, with the shortening rule explained in the [notes](NOTES.md#the-transfer). **Key** applies the same [working table](key.tsv) everywhere, without editing the output. A question mark leaves a value open.',
           '**Grades** refer to the proposed value of a form. C has a main October alignment, I is inferred, M is uncertain and ? is unassigned. A value can fit one occurrence better than another. The [positions](data/positions.tsv) preserve the local judgments, even where the key withholds a value. There is no surviving 1756 key in the material used here.',
           'Each block begins at the stated column of the manuscript. A line may continue under the next heading. Line numbers restart on each page. Click the range at the top of each block for the French reading and English translation.']
    for tag, month, rows, sources in [('S', 'September', s, ('94R', '95L')), ('O', 'October', o, ('159L','159R'))]:
        out.extend(['## '+month, f'[Edited text]({month}.md) · ' +
                    ' · '.join(f'[{face}](source/Fagel-{face}.txt)' for face in sources)])
        for a, b in passage_ranges(month, tag, len(rows)):
            out.extend([f'### {tag}{a}', f'[{tag}{a}–{b} in French and English]({month}.md#{tag.lower()}{a}-to-{tag.lower()}{b})'])
            content = []
            for _, line in groupby(rows[a-1:b], key=lambda r: r['location'].rsplit('.',1)[0]):
                content.append(manuscript_line(list(line), key, transfer_layer))
            out.append('~~~text\n'+'\n\n'.join(content)+'\n~~~')
    return '\n\n'.join(out)+'\n'


def verify_variants(s, o):
    idx = {q['location']: q for q in s+o}
    for t in table('data/numerals.tsv'):
        assert idx[t['location']]['ink'] == t['baseline'], t['location']
    variants = table('data/second-copy.tsv')
    passes = [q['column'] for q in table('data/benchmark-sources.tsv')]
    assert len(set(passes)) == 12
    assert [int(r['S']) for r in variants if r['S'].isdigit()] == list(range(1,515))
    for r in variants:
        if r['S'].isdigit():
            assert s[int(r['S'])-1]['ink'] == r['Fagel']
        counts = Counter(r[name] for name in passes)
        assert counts[r['mode']] == int(r['mode_count']) == max(counts.values())
    by_id = {t['S']:t for t in variants}
    for i, code, n in [('24+', '306', 12), ('69','1064',10), ('74','517',12),
                       ('189','',12), ('357','1040',12), ('512','935',12),
                       ('513','1085',12), ('514','60',11)]:
        assert sum(by_id[i][name] == code for name in passes) == n, i
    assert o[47]['ink'] == '1040' and o[47]['fragment'] == 'oit'
    assert all(t['S'] in by_id for t in table('data/variants.tsv'))
    assert [i for r in table('data/words.tsv') for i in range(int(r['first']),int(r['last'])+1)] == list(range(1, 515))
    for vol in ('5181','5183'):
        f = read('source/October-'+vol+'-lines.txt').lower().replace('-\n','').replace('\n',' ')
        assert '12. octobre 1756' in f and 'ayant prié le duc' in f
        assert f.index('congé en forme') < f.index('lentulus passa ici hier')


def pairs(s, o, shuffle):
    def sequence(rows):
        return [numeric(r['ink']) for r in rows]

    def adjacent(nums):
        return {(a,b) for a,b in zip(nums,nums[1:]) if a and b}

    sept, octo = sequence(s), sequence(o)
    p = adjacent(sept)
    common = p & adjacent(octo)
    assert len(common) == 13 and len((set(sept) & set(octo)) - {''}) == 150
    assert ('434', '1501') in common and ('1457','315') in common
    def triples(seq):
        return {t for t in zip(seq, seq[1:], seq[2:]) if all(t)}
    assert not triples(sept) & triples(octo)
    if shuffle:
        gen = random.Random(17561012)
        scores = []
        for _ in range(10000):
            trial = octo.copy()
            gen.shuffle(trial)
            scores.append(len(p & adjacent(trial)))
        print(f'Exploratory shuffles, mean {sum(scores)/len(scores):.3f}, maximum {max(scores)}, '
              f'at least 13 in {sum(n >= 13 for n in scores)} of 10,000.')


def compare_texts():
    """Check the four plain-text files against the bilingual editions."""
    for month, count in (('September', 19), ('October', 21)):
        blocks = read(month+'.md').split('\n\n')
        pairs = [(a[2:].replace('\n> ', ' '), b) for a, b in zip(blocks, blocks[1:])
                 if a.startswith('> ')]
        assert len(pairs) == count
        for col, lang in enumerate(('fr', 'en')):
            edition = ' '.join(' '.join(pair[col] for pair in pairs).split())
            if month == 'September':
                assert edition.count(' … … ') == 1
                edition = edition.replace(' … … ', ' ')
            plain = read(f'texts/{month}-{lang}.txt')
            body = ' '.join(' '.join(line for line in plain.splitlines()
                                     if not line.startswith('#')).split())
            assert edition == body, (month, lang)


def word_evidence(s, key):
    """Flag supplied and inferred words, even if the proposed French reads smoothly."""
    words = table('data/words.tsv')
    rows, blocks = [], []
    covered = Counter()
    for first, last in passage_ranges('September', 'S', len(s)):
        units = []
        for word in words:
            a, b = int(word['first']), int(word['last'])
            if not first <= a <= last:
                continue
            assert a <= b <= last
            span = s[a-1:b]
            digits = [q['ink'] for q in span]
            fragments = [key[n][0] for n in digits]
            grades = ''.join(key[n][1] for n in digits)
            edited = word['edited_unit']
            safe = (set(grades) == {'C'} and word['presentation'] == 'working'
                    and all(q['status'] == 'working' for q in span))
            base = edited
            if a in (31, 74):
                base = base.split(' [')[0]
            if a == 25:
                units.append('[?des]')
            # Neither a possible stop nor a possible false start is silently discarded.
            if a in (70, 189, 197, 204, 242, 315):
                display = '['+digits[0]+']'
            elif a == 513:
                display = '[?heureu][?se] …'
            elif '…' in base and a != 1:
                display = base
            elif safe:
                display = base
            else:
                unmarked = re.sub(r'[\[\]]| *\?', '', base)
                item = unmarked.rstrip('.,')
                display = '[?'+item+']'+unmarked[len(item):]
            if not safe:
                assert '[' in display, a
            units.append(display)
            rows.append((a, b, ' '.join(digits), ' '.join(fragments), grades, edited, display))
            covered[safe] += 1
        blocks.append(f'# S{first}–S{last}\n'+' '.join(units))
    assert len(rows) == len(words) == 339
    assert covered == {True:165, False:174}
    print(f'September • {covered[True]} units with only C values and no editorial warning, '
          f'{covered[False]} flagged units. Units can span several words or none.')
    return (tsv('first last ink literal grades edited_unit marked_unit', rows),
            '\n\n'.join(blocks)+'\n')



def main():
    if not __debug__:
        raise SystemExit('Run without -O so the checks are active.')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true', help='regenerate the key, comparison and literal readings')
    parser.add_argument('--shuffle', action='store_true', help='also repeat the exploratory ordering check')
    args = parser.parse_args()
    rows = table('data/positions.tsv')
    assert len(rows) == 1173
    s, o = rows[:514], rows[514:]
    register('S', ('94R','95L'), s)
    register('O', ('159L','159R'), o)
    assert Counter(q['basis'] for q in o) == Counter(aligned=507, local=75, weak=62, conflict=13, open=2)
    layer = transfer(s, o)
    key, content = make_key(rows)
    compare_texts()
    audit_words, marked = word_evidence(s, key)
    emit('data/word-evidence.tsv', audit_words, args.write)
    emit('texts/September-marked.txt', marked, args.write)
    aligned = collate(s, key)
    verify_variants(s, o)
    pairs(s, o, args.shuffle)
    emit('key.tsv', content, args.write)
    emit('data/R1049.tsv', aligned, args.write)
    emit('lines.md', lines(s, o, key, layer), args.write)
    print('Hellen 1756 • 514 September groups, 659 October groups, 493 written forms.')
    print('R1049 • 472 exact digit matches after reordering the two sections.')
    print('September • 328 transfers + 137 proposals + 1 restoration = 466 working positions.')
    print('31 tentative and 17 open. These figures measure coverage only.')


if __name__ == '__main__':
    main()

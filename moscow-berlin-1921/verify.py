"""Reproduce the unedited readings with Python 3.9+. No network access."""
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
COPIES = {
    '1281': ['1281h'], '1321': ['1321a'], 'r885b': ['R885b'], 'm156': ['M156'],
    '215': ['215'], 'm951': ['M951'], '257': ['257h'], '579': ['579h', '579t'],
    '589': ['589h', '589t'], '314': ['314h'], '613': ['613h', '613k'],
    '6015': ['6015h'], '322': ['4190h'], '325': ['325h', '325t'], '620': ['620h']
}


def read_tables():
    lines = (ROOT / 'method.md').read_text(encoding='utf8').splitlines()
    tables = {}
    for name in ('C1', 'C2', 'C3', 'C4'):
        start = lines.index('TABLE ' + name) + 1
        cols = lines[start].split()
        assert ''.join(cols) == '1234567890'
        table = {}
        for digit, row in zip(cols, lines[start + 1:start + 11]):
            label, *values = row.split()
            assert digit == label and len(values) == 10
            table.update({digit + c: x for c, x in zip(cols, values)})
        assert len(table) == 100
        tables[name] = table
    assert [(k, p) for k, t in tables.items() for p, v in t.items() if v == '·'] == [('C1', '34')]
    return tables


def check_page(page, tables):
    lines = (ROOT / (page + '.md')).read_text(encoding='utf8').splitlines()
    witnesses = []
    total = 0
    for i, line in enumerate(lines):
        match = re.fullmatch(r'BEGIN (\w+) (C[1-4]) (\d+) ([0-9a-f]{64})', line)
        if not match:
            continue
        witness, key, active, digest = match.groups()
        table = tables[key]
        witnesses.append(witness)
        groups, letters = [], []
        n, row, i = int(active), 0, i + 1
        while lines[i] != 'END ' + witness:
            if not lines[i] or lines[i].startswith('PDF '):
                i += 1
                continue
            row += 1
            c, *g = lines[i].split()
            p, *v = lines[i + 1].split()
            assert (c, p) == (f'C{row:02}', f'P{row:02}')
            assert len(g) == len(v) and all(re.fullmatch(r'[0-9?]+', t) for t in g)
            groups.extend(g)
            letters.extend(v)
            i += 2
        assert 0 < n <= len(groups)
        assert sha256(' '.join(groups).encode('ascii')).hexdigest() == digest, witness
        decoded = [table.get(g[2:], '·') if len(g) == 4 else '·' for g in groups[:n]]
        assert decoded + ['–'] * (len(groups) - n) == letters, witness
        if witness == '4190h':
            greeting = ''.join(table[g[:2]] for g in groups[5:104:7])
            assert greeting == 'СПРИВЕТОМБЕРЗИН'
            assert sum(groups[j-1][:2] == groups[j+4][-2:] for j in range(14, 99, 7)) == 10
            print('First pairs, groups 6 to 104 by sevens:', greeting)
        total += n
    assert witnesses == COPIES[page], page
    return total


def main():
    if not __debug__:
        raise SystemExit('Run without -O so that the checks are active.')
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    tables = read_tables()
    positions = sum(check_page(page, tables) for page in COPIES)
    print(f'SOLNZE: {positions:,} active positions across 19 copies of 15 telegrams.')
    for name in ('43', '8399-s', '1225', '9305-s'):
        subprocess.run([sys.executable, '-B', '-X', 'utf8', str(ROOT / 'checks' / (name + '.py'))],
                       check=True, stdout=subprocess.PIPE)
        print(f'{name}: direct reading checked.')
    print('All 19 dispatches passed. Editorial repairs remain proposals.')


if __name__ == '__main__':
    main()

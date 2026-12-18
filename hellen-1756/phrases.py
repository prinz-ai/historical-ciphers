"""Optional independent recount of the parallels in ending.md. No network access.

Pass the directory containing all 33 OCR files listed in source/ocr.tsv, using
the filenames from that table. Each source digest must match before it is used.
"""
import argparse
import hashlib
import re
import unicodedata
from pathlib import Path

from verify import table


def normalize(text):
    text = re.sub(r'(\w)-\s*\n\s*([a-z])', r'\1\2', text)
    text = text.translate(str.maketrans({'ſ':'s', 'œ':'oe', 'Œ':'OE', 'ß':'ss', 'æ':'ae',
                                        '’':"'", '‘':"'", '–':'-', '—':'-', '|':' '}))
    text = ''.join(ch for ch in unicodedata.normalize('NFKD', text)
                   if not 0x300 <= ord(ch) < 0x370).lower()
    text = re.sub(r"(?<![a-z])[i1!][ ]*'", "l'", text)
    text = re.sub(r"(?<![a-z])1(?=[aeiou])", "l", text)
    text = re.sub(r'(?<![a-z])([lvsm]) *[.] *([ma]) *[.]', r'\1\2', text)
    text = re.sub(r'([a-z])\s*-\s*([a-z])', r'\1 \2', text)
    text = re.sub(r"([a-z]+)\s*'\s*([a-z]+)", r'\1 \2', text)
    return ' '.join(re.sub('[^a-z]+', ' ', text).split())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory', type=Path)
    args = parser.parse_args()
    sources = table('source/ocr.tsv')
    if len(sources) != 33:
        raise ValueError('Expected 33 sources.')
    rows = []
    for src in sorted(sources, key=lambda item: float(item['id'])):
        path = args.directory / src['file']
        if hashlib.sha256(path.read_bytes()).hexdigest() != src['sha256']:
            raise ValueError(f'Unexpected source digest for {path}')
        text = normalize(path.read_text(encoding='utf-8'))
        for name, pattern in [('S196', r'\bdans la derniere (guerre|campagne)\b'),
                              ('S512–514', r'\bune (guerre|campagne) heureuse\b')]:
            for match in re.finditer(pattern, text):
                i, j = match.span()
                rows.append([name, src['id'], str(i), match[1], match[0],
                             text[max(0, i-125):i].strip(), text[j:j+125].strip(), src['url']])
    if rows != [list(row.values()) for row in table('data/phrases.tsv')]:
        raise ValueError('The OCR concordance differs from the edition.')
    print(f'{len(sources)} OCR files verified. All {len(rows)} matches reproduced.')


if __name__ == '__main__':
    main()

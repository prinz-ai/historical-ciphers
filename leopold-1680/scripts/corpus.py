"""Rebuild work/madrid.txt from four local OCR files. No network calls.
Place the files named in edition/corpus.json in one folder, then run
python3 scripts/corpus.py /path/to/folder
The script checks against work/madrid.txt without overwriting it.
"""
import json,re,unicodedata,sys,hashlib
from pathlib import Path
from folio import BASE

def simplify(s):
    s=unicodedata.normalize('NFD',s.lower()).translate(str.maketrans("jkvw","icuu"))
    return re.sub('[^a-z]','',s)
def spaced(s):
    s=unicodedata.normalize('NFD',s.lower()).translate(str.maketrans("jkvw","icuu"))
    s=''.join(c for c in s if not unicodedata.combining(c))
    return ' '.join(re.findall('[a-z]+',s))
def norm(s,abbrev=True):
    t=re.sub(r'(\w)[-¬][ \t]*\n\s*([a-z])',r'\1\2',s)
    t='\n'.join(x for x in t.splitlines() if len(x)>18 and len(simplify(x))/len(x)>.63 and not x.isupper())
    if abbrev:
        t=re.sub(r'\b(?:vuestra|vra\.?)\s+ma[gj][eo]stad\b','VM',t,flags=re.I)
        t=re.sub(r'\bsu\s+ma[gj][eo]stad\b','SM',t,flags=re.I)
        t=re.sub(r'\b([VS])\.\s*M\.','\\1M',t)
    return spaced(t)
def rebuild(folder):
    docs=[]
    for j,item in enumerate(json.loads((BASE/'edition/corpus.json').read_text())):
        p=folder/item['file']
        if hashlib.sha256(p.read_bytes()).hexdigest()!=item['sha256']:
            raise ValueError('Source version mismatch for '+str(p))
        if j<2:
            s=p.read_text(encoding='utf-8')
        else:
            s=re.sub(r'(\w)[-¬]\s+([a-z])',r'\1\2',p.read_text(encoding='utf-8-sig')[4000:])
            s='\n'.join(x for x in s.splitlines() if len(x)>22 and len(simplify(x))/len(x)>.661)
        docs.append(norm(s,True))
    return '\n'.join(docs)+'\n'
if __name__=='__main__':
    text=rebuild(Path(sys.argv[1]) if len(sys.argv)>1 else BASE/'sources')
    if text.encode()!=(BASE/'work/madrid.txt').read_bytes():
        raise SystemExit('The training sample differs')
    print('Reconstructed the archived correspondence sample exactly.')

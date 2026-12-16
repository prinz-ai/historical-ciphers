"""Explain and reconstruct the four fixed trial texts from earlier material.

These are successful exploratory guesses. This check is separate from the
unconstrained permutation search. The 414 guess uses the earlier 410 reading.
"""
import re, unicodedata
from recover import ROOT,read,decipher

def clean(s):
    return re.sub('[^a-z]', '', unicodedata.normalize('NFD',s.lower()))

def check():
    draft=(ROOT/'data/289-draft.txt').read_text().strip()
    g=clean(draft[:-1].replace('tel.', 'tel').replace('.', 'x').replace('týždne','týžne'))+'stop'
    assert g==read(289,'guess')
    madrid=(ROOT/'data/409-editorial.txt').read_text().strip()
    base=madrid.split(' Oznám Slovákom v USA.')[0]
    base=base.replace('čsl.', 'čsl').replace('slov.', 'slov')
    b=clean(base)
    assert b[:176]+b[187:]==read(411,'guess')
    s=clean(base.replace('pomstu','odvetu').replace('. ', 'x '))+'x'
    assert s==read(415,'guess')
    earlier=read(410,'edited')
    assert 'u'*17+earlier+'e'*3==read(414,'guess')
    print('All four trial texts reconstructed')

def transfer_control():
    # Already catalogued with an archival plaintext. This document played
    # no role in the probability scores of the 411 or 289 key search.
    from verify import KEYS,grid,read_rows,read as read_ct
    c=read_ct(311)
    assert c[40:45]=='otgsb'
    recovered=decipher(c[:40]+c[45:],KEYS['393']['orders'])
    expected='Mach pošle auto do Viedne X Kirschbaum doneste kurierskou poštou bicyklové pneumatiky pre Machovho syna X'
    assert recovered==clean(expected)
    print('HCP 311, rank 2 on the 411 rows, reviewed transcription')
    print(expected)
    for r in read_rows(393):
        recovered=grid(recovered,r)
    assert recovered[:40]+'otgsb'+recovered[40:]==c
    print('All 19 groups match after reinserting OTGSB')

if __name__=='__main__':
    check()
    transfer_control()

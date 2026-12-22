"""Recompute the paired LIBERO-10 aggregate from Smoke Before Fire v2 Table 16.
Python 3, no dependencies. Table rows are supplied as the versioned arXiv HTML.
This checks internal arithmetic only and does not replay trajectories.
"""
import math
import re
import sys
from html import unescape
from pathlib import Path

def audit(html):
    names = ('Hide-and-Seek', 'SAFE-MLP', 'ReSET-RUA')
    totals = {name:[0,0,0,0] for name in names}
    rows = re.findall(r'<tr\b[^>]*id="A7\.T16\.7\.(?:[2-9]|1[01])"[^>]*>(.*?)</tr>', html, flags=re.S)
    if len(rows)!=10:
        raise ValueError(f"Expected the ten task rows in v2 Table 16, found {len(rows)}")
    nbase = 0
    for i,row in enumerate(rows):
        cells = [unescape(re.sub(r'<[^>]+>','',s)).strip() for s in re.findall(r'<t[hd]\b[^>]*>(.*?)</t[hd]>',row,re.S)]
        if len(cells)!=5 or not cells[0].startswith(f'T{i}:'):
            raise ValueError(cells)
        base,den = [int(k) for k in re.findall(r'\d+',cells[1])]
        if den!=20:
            raise ValueError(cells[1])
        nbase+=base
        for name,cell in zip(names,cells[2:]):
            success,saved,lost,calls = [int(k) for k in re.findall(r'\d+',cell)]
            if success!=base+saved-lost or calls<saved+lost:
                raise ValueError((name,cells[0],cell))
            totals[name] = [a+b for a,b in zip(totals[name],[success,saved,lost,calls])]
    print('Native',nbase,'of 200')
    for name,(success,saved,lost,calls) in totals.items():
        pairs=saved+lost
        p=min(1.0,2*sum(math.comb(pairs,k) for k in range(min(saved,lost)+1))/2**pairs)
        print(name,'success',success,'saved',saved,'lost',lost,'calls',calls,'two-sided McNemar p vs native',round(p,6))

if __name__=='__main__':
    audit(Path(sys.argv[1]).read_text())

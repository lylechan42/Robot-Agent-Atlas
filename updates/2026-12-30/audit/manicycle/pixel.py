"""Recount task-level margins. Per-start pairs are unavailable."""
from pathlib import Path
from lxml import html
import sys
import re
doc=html.parse(str(Path(sys.argv[1])/'2611.40331v1.html'))
def rows(key):
    for tr in doc.xpath('//*[@id=$id]//tr',id=key):
        yield [' '.join(c.text_content().split()) for c in tr.xpath('./td|./th')]
hw=list(rows('S4.T2'))
for indices in [(1,4),(2,5)]:
    cells=[int(t.split('/')[0]) for i in indices for t in hw[i] if t.endswith('/20')]
    assert len(cells)==15
    print(hw[indices[0]][0], sum(cells), 'of', 20 * len(cells))
sim=[]
for row in rows('S2.T3'):
    if len(row)!=12 or not row[-1].endswith('%'):continue
    for i in (0,6):
        sim.append((row[i],int(row[i+4].rstrip('%')),int(row[i+5].rstrip('%'))))
assert len(sim)==len(set(k for k,_,_ in sim))==50
print('RoboTwin official co-trained comparator and selected programs',sum(a for _,a,b in sim),sum(b for _,a,b in sim),'of',len(sim)*100)
print('better/tied/worse on tasks',*(sum((b>a)-(b<a)==v for _,a,b in sim) for v in (1,0,-1)))
print('largest positive and negative margins',max((b-a,k) for k,a,b in sim),min((b-a,k) for k,a,b in sim))

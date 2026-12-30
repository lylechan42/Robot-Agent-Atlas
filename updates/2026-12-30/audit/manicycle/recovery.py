"""Recompute recovery contrasts from published aggregate rows and text."""
from pathlib import Path
import sys
from lxml import html

folder = Path(sys.argv[1])


def load(name):
    doc = html.fromstring((folder / name).read_bytes())
    for ann in doc.xpath('//annotation'):
        ann.drop_tree()
    return doc


def row(doc, key):
    target, = doc.xpath('//*[@id=$v]', v=key)
    return ' '.join(target.text_content().split())


d = load('2604.16683v2.html')
table = row(d, 'S4.SS4.p7.1.1').split('Average')[0]
pairs = [list(map(int, text.split()[:6])) for text in table.split('✓')[1:]]
assert len(pairs) == 6
for name, rates in zip(['ACT','Rewind','FAIL-Detect','TIDE+Sig','FM','FM+Rewind'], zip(*pairs)):
    assert all(rate % 5 == 0 for rate in rates)
    print('Single disturbance',name,sum(rates)//5,'of',len(rates)*20)

d = load('2610.25376v2.html')
for index in [3,4,5,6,7]:
    print('TILDE, relative timing',row(d,'S4.T8.6.'+str(index)))

d = load('2611.19081v1.html')
for index in [3,4,5]:
    benchmark, _, _, _, _, reused, revised = row(d,'S4.T3.10.'+str(index)).split()
    print('RoboCoEvo',benchmark,'gain in restored subtask recovery, points',round(100*(float(revised)-float(reused))))

for text in (folder / 'SimDAgger.md').read_text().splitlines():
    if text.startswith('| `stack_blocks_two` (round'):
        cells = [c.strip() for c in text.split('|')]
        trials, failures, saved = map(int,cells[3:6])
        print('SimDAgger',cells[1],'saved per failure (%)',round(100*saved/failures,1),'saved per attempt (%)',round(100*saved/trials,1))

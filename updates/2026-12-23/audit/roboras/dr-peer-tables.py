"""Check three papers' published tables only. Use Python 3.10+ and lxml.
Optional argument: local directory containing <arXiv id>v<version>.html files.
"""
from hashlib import sha256
from pathlib import Path
import re
from statistics import mean
import sys
from urllib.request import urlopen

from lxml import html


def document(version, expected):
    if len(sys.argv) == 2:
        raw = (Path(sys.argv[1]) / (version + '.html')).read_bytes()
    else:
        raw = urlopen('https://arxiv.org/html/' + version, timeout=90).read()
    if sha256(raw).hexdigest() != expected:
        raise ValueError(f'Changed arXiv HTML for {version}. Check the table before comparing.')
    return html.fromstring(raw, parser=html.HTMLParser(encoding='utf-8'))


def table(doc, anchor):
    return [[cell.text_content().strip() for cell in tr.xpath('./td|./th')]
            for tr in doc.get_element_by_id(anchor).xpath('.//tr')]


def rf_dropo():
    doc = document('2612.34831v1', '0049b44f41a52fc4ced1e31b634107a160d82a8d56c79b7b58569221fcdd09ec')
    data = table(doc, 'A8.T7.4.1')
    n = 5 * 5  # Section 5.4.1: five separately trained policies, five rollouts per policy.
    print('RF-DROPO table 7. Inferred counts /', n, 'at tolerances in mm:', *data[0][1:])
    for label, *values in data[1:]:
        counts = [round(n * float(p) / 100) for p in values]
        assert all(100 * count / n == float(p) for count, p in zip(counts, values, strict=True))
        print(label, *counts)


def swim2real():
    doc = document('2603.20827v2', 'a0e886c0bc45559dda5d636155747ed07a3971b411ca472d71046ebab431f5ee')
    data = table(doc, 'S5.T2.4')
    baseline, candidate = data[2:4]
    assert baseline[0] == 'Vid2Sid' and candidate[0].startswith('Swim2Real')
    print('Swim2Real v2 table II. Relative to Vid2Sid, 15 starts, 40 simulator evaluations each.')
    print('Fewer proposals based on rounded means: %.1f%%' % (100*(1-float(candidate[4])/float(baseline[4]))))
    delta = float(candidate[2].split('±')[0]) - float(baseline[2].split('±')[0])
    print('Final error difference: %+.1f mm' % delta)


def genie_sim():
    doc = document('2611.15020v1', '161e8a04200fc3434ef42b6cb40984128c58a86e1057b58e136820d57e5524ee')
    text = ' '.join(doc.get_element_by_id('A2.p2.1').text_content().split())
    text = text.replace('→\\rightarrow', 'to')
    triplets = re.findall(r'(\d\.\d\d) (\d\.\d\d) to (\d\.\d\d) ([+-]\d\.\d\d) to ([+-]\d\.\d\d) ([+-]\d\.\d\d)', text)
    assert len(triplets) == 14
    rows = [[round(float(n)*100) for n in row] for row in triplets]
    print('Genie Sim table B2. All 14 G2/Arx pairs. Score differences, not task success.')
    print('MAE from displayed two-decimal scores only: %.4f -> %.4f' %
          tuple(mean(abs(r[i] - r[0]) for r in rows)/100 for i in [1, 2]))
    print('Author MAEs from full precision in II-E: 0.0554 -> 0.0443')
    print('Smaller / tied / larger from the reported change column:',
          sum(r[-1] < 0 for r in rows), sum(r[-1] == 0 for r in rows), sum(r[-1] > 0 for r in rows))


if __name__ == '__main__':
    rf_dropo()
    swim2real()
    genie_sim()

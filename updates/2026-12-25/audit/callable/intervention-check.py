"""Read the downloaded release documents and experiment manifest. No robot software is needed."""
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
import sys
import hashlib
import json
import re

class RowCollector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.rows = {}
        self.key = ''
    def handle_starttag(self,tag,attrs):
        if tag=='tr':
            self.key = dict(attrs).get('id','')
            self.rows[self.key]=[]
    def handle_data(self,data):
        if self.key:
            self.rows[self.key].append(data)
    def handle_endtag(self,tag):
        if tag=='tr':
            self.key=''

def check_tables(directory):
    parser = RowCollector()
    data=directory.joinpath("2611.28803.html").read_bytes()
    parser.feed(data.decode())
    arm = [re.findall(r'(\d+)/20',' '.join(v)) for k,v in parser.rows.items() if k.startswith('S4.T3.')]
    pairs=[list(map(int,v)) for v in arm if v]
    assert pairs==[[7,7],[13,15],[2,6],[10,14]]
    print('DeRail Table 3 paired cells', pairs)
    print('Base vs steering successes out of 80 each',sum(map(sum,pairs[::2])),sum(map(sum,pairs[1::2])))
    print('DeRail SHA-256',hashlib.sha256(data).hexdigest())
    data=directory.joinpath('harp_eval_sets_eval_v3_sampled_manifest.jsonl').read_bytes()
    rows=[json.loads(line) for line in data.splitlines()]
    assert len(rows)==len({(r['task'],r['seed']) for r in rows})==len({r['id'] for r in rows})==3403
    print('HARP-Bench task variants, starts',len({r['task'] for r in rows}),len(rows))
    print('HARP-Bench by category',dict(Counter(r['category'] for r in rows)))
    print('HARP-Bench dump_bin_interruption',sum(r['task']=='dump_bin_interruption' for r in rows))
    print('HARP-Bench manifest SHA-256',hashlib.sha256(data).hexdigest())
    lines=directory.joinpath('resteer_docs_replication.md').read_text().splitlines()
    ks=[int(k.strip()) for k in lines[90].split('|')[2:-1]]
    assert ks==list(range(0,100,5))
    n=10
    repeats=10
    unchanged=n*len(ks)*repeats
    per_time=n*(n-1)*repeats
    positive=per_time*sum(k>0 for k in ks)
    print('ReSteer protocol counts only. Same task, different task at 0, switches after prefix',unchanged,per_time,positive)
    assert unchanged+per_time+positive==20000 and positive==17100
    for row in (lines[92],lines[95]):
        _,policy,*scores,_=row.split('|')
        print('ReSteer published step 0 and step 25',policy.strip(),scores[0].strip(),scores[ks.index(25)].strip())
if __name__=='__main__':
    check_tables(Path(sys.argv[1]))

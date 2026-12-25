"""Read published SVGs. No inference or robot trials are run."""
from pathlib import Path
import re
import sys
from xml.etree import ElementTree as ET


def swift(path):
    fig = ET.parse(path)
    labels = ''.join(el.get('data-text', '') for el in fig.iter())
    rates = [float(p) for p in re.findall(r'(\d+\.\d+)%', labels)]
    assert len(rates) == 3
    for mode, rate in zip(('naive async', 'inference-time RTC', 'SwiftRTC'), rates):
        # Figure 7 gives the denominator per method and percentages to one decimal.
        wins, = [n for n in range(16) if round(n * 100 / 15, 1) == rate]
        print(f'{mode} | {rate}% | implied {wins}/15')


def everett(path):
    # Figure 12 legend. The flat blue Everett curve marks the zero of the linear LPIPS axis.
    fig = ET.parse(path)
    colors = {'#009e73': 're-encode', '#c55a11': 'ReelCache', '#000000': 'different action', '#1f5fa8': 'zero'}
    panels = []
    for item in fig.findall('.//{*}path'):
        d = item.get('d', '')
        color = item.get('stroke')
        if color not in colors or len(d) < 100:
            continue
        values = [float(v) for v in re.findall(r'[0-9]+(?:\.[0-9]+)?', d)]
        if color == '#009e73':
            panels.append({})
        if color == '#1f5fa8':
            assert 'H' in d and 'V' not in d
            y = values[1]
        else:
            y = values[-1]
        panels[-1][colors[color]] = y
    assert len(panels) == 3
    for name, ys in zip(('Montezuma', 'AST', 'Jacta'), panels):
        for method in ('ReelCache', 're-encode'):
            ratio = (ys[method] - ys['zero']) / (ys['different action'] - ys['zero'])
            print(f'{name} | {method} | final LPIPS relative to a different action {ratio:.3f}')


if __name__ == '__main__':
    swift(Path(sys.argv[1]))
    everett(Path(sys.argv[2]))

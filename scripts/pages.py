"""Prepare the public Pages artifact without changing either offline edition."""
import argparse
import re
import shutil
from pathlib import Path

from catalog import ROOT, UPDATES

REPO = 'https://github.com/lylechan42/Robot-Agent-Atlas'
SITE = 'https://lylechan42.github.io/Robot-Agent-Atlas/'
EN = 'research-graph.html'
ZH = 'research-graph-zh.html'


def online_page(filename, revision):
    if not re.fullmatch(r'main|[0-9a-f]{40}', revision):
        raise ValueError('Expected main or a full commit ID')
    text = (ROOT / filename).read_text(encoding='utf-8')
    url = SITE if filename == EN else SITE + ZH
    title = re.search(r'<title>([^<]+)</title>', text)[1]
    description = re.search(r'<meta name="description" content="([^"]+)">', text)[1]
    head = f'''<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{SITE}">
<link rel="alternate" hreflang="zh-CN" href="{SITE}{ZH}">
<link rel="alternate" hreflang="x-default" href="{SITE}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}social.png">
<meta property="og:image:width" content="1280">
<meta property="og:image:height" content="640">
<meta property="og:image:alt" content="Robot Agent Atlas with a drawing of a robot arm holding a box">
<meta name="twitter:card" content="summary_large_image">'''
    text = text.replace('</title>', '</title>\n' + head, 1)

    def evidence(match):
        path = match[1]
        target = (ROOT / path).resolve()
        if not re.fullmatch(r'updates/[\w./-]+', path) or not target.is_relative_to(UPDATES) or not target.is_file():
            raise ValueError(f'Invalid evidence link in {filename}: {path}')
        return f'class="local-file" href="{REPO}/blob/{revision}/{path}"'

    # Serve only the reader. GitHub displays the audit inputs at the exact revision used to build it.
    return re.sub(r'class="local-file" href="([^"]+)"', evidence, text)


def stage(folder, revision):
    folder.mkdir(parents=True, exist_ok=True)
    if any(folder.iterdir()):
        raise ValueError('Choose an empty directory for the Pages artifact')
    for name in (EN, ZH):
        (folder / name).write_text(online_page(name, revision), encoding='utf-8')
    shutil.copyfile(folder / EN, folder / 'index.html')
    shutil.copyfile(ROOT / 'docs/social.png', folder / 'social.png')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path)
    parser.add_argument('--revision', default='main')
    args = parser.parse_args()
    stage(args.folder, args.revision)
    print(f'Prepared both editions and the share image in {args.folder}')

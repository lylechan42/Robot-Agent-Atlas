"""Embed the Atlas's dated Markdown notes as offline articles.

Only the small set of Markdown constructs used in the notes is supported.
Treat source text, including raw HTML, as text. Resolve links at build time.
"""
import json
import re
from html import escape
from pathlib import Path
from urllib.parse import urlsplit

from catalog import ROOT, UPDATES

INDEX = Path(__file__).with_name('journal.json')
TOKEN = re.compile(r"\x60([^\x60]+)\x60|\*\*(.+?)\*\*|\[([^\]]+)\]\(([^)\s]+)\)")


def link(label, target, path, articles):
    url = urlsplit(target)
    text = escape(label)
    if url.scheme == 'https' and url.hostname and url.username is None:
        return f'<a href="{escape(target)}" target="_blank" rel="noopener noreferrer">{text}</a>'
    if url.scheme or url.netloc or url.query or url.fragment:
        raise ValueError(f'Unsupported link in {path.name}: {target}')
    dest = (path.parent / url.path).resolve()
    if not dest.is_relative_to(ROOT) or not dest.exists():
        raise ValueError(f'Invalid local reference in {path.name}: {target}')
    if dest in articles:
        key = articles[dest]
        if key == articles.get(path):
            other = 'research-graph-zh.html' if dest.name.endswith('-zh.md') else 'research-graph.html'
            return f'<a href="{other}#journal/{key}" data-switch-language>{text}</a>'
        return f'<a href="#journal/{key}" data-note="{key}">{text}</a>'
    if dest in (ROOT / 'README.md', UPDATES / 'README.md'):
        return f'<a href="#journal" data-go="journal">{text}</a>'
    if dest.name in ('research-graph.html', 'research-graph-zh.html'):
        return f'<a href="#map" data-go="map">{text}</a>'
    if dest.is_dir() and (dest / 'README.md').exists():
        dest = dest / 'README.md'
    href = escape(dest.relative_to(ROOT).as_posix())
    return f'<a class="local-file" href="{href}" target="_blank" rel="noopener noreferrer">{text}</a>'


def inline(line, path, articles):
    out = []
    start = 0
    for token in TOKEN.finditer(line):
        out.append(escape(line[start:token.start()]))
        code, bold, label, target = token.groups()
        if code:
            out.append(f'<code>{escape(code)}</code>')
        elif bold:
            out.append(f'<strong>{inline(bold, path, articles)}</strong>')
        else:
            out.append(link(label, target, path, articles))
        start = token.end()
    out.append(escape(line[start:]))
    return ''.join(out)


def render_body(lines, path, articles):
    def fmt(text):
        return inline(text, path, articles)

    out = []
    pos = 0
    while pos < len(lines):
        line = lines[pos].strip()
        pos += 1
        if not line:
            continue
        if line.startswith('```'):
            start = pos
            while pos < len(lines) and lines[pos].strip() != '```':
                pos += 1
            if pos == len(lines):
                raise ValueError(f'Unclosed code block in {path}')
            code = escape('\n'.join(lines[start:pos]))
            out.append(f'<pre><code>{code}</code></pre>')
            pos += 1
        elif line.startswith('|'):
            table = [line]
            while pos < len(lines) and lines[pos].strip().startswith('|'):
                table.append(lines[pos].strip())
                pos += 1
            out.append('<div class="article-table"><table>')
            for index, raw in enumerate(table):
                cells = [v.strip() for v in raw.strip('|').split('|')]
                if index == 1 and all(re.fullmatch(':?-+:?', v) for v in cells):
                    continue
                tag = 'th' if index == 0 else 'td'
                fields = ''.join(f'<{tag}>{fmt(v)}</{tag}>' for v in cells)
                out.append(f'<tr>{fields}</tr>')
            out.append('</table></div>')
        elif line.startswith('- '):
            out.append('<ul><li>' + fmt(line[2:]) + '</li>')
            while pos < len(lines) and lines[pos].startswith('- '):
                out.append('<li>' + fmt(lines[pos][2:]) + '</li>')
                pos += 1
            out.append('</ul>')
        elif heading := re.match(r'^(#{2,4})\s+(.+)', line):
            level = min(len(heading[1]) + 1, 6)
            out.append(f'<h{level}>{fmt(heading[2])}</h{level}>')
        else:
            out.append('<p>' + fmt(line) + '</p>')
    return '\n'.join(out)


def journal(day, lang):
    articles = {}
    entries = json.loads(INDEX.read_text(encoding='utf-8'))
    for item in entries:
        key = item['path']
        if not re.fullmatch(r'\d{4}-\d{2}-\d{2}/(?:[a-z0-9-]+/)*[a-z0-9-]+', key):
            raise ValueError(f'Invalid journal key: {key}')
        for suffix in ('.md', '-zh.md'):
            path = UPDATES / (key + suffix)
            if path in articles or not path.is_file() or not path.resolve().is_relative_to(UPDATES):
                raise ValueError(f'Duplicate or missing local article: {path}')
            articles[path] = key

    index = []
    templates = []
    for item in entries:
        key = item['path']
        if key[:10] > day:
            continue
        path = UPDATES / (key + ('-zh.md' if lang == 'zh' else '.md'))
        title, *lines = path.read_text(encoding='utf-8').splitlines()
        if not title.startswith('# '):
            raise ValueError(f'Expected a heading in {path}')
        title = title[2:]
        heading, *intro = item.get(lang, [title])
        index.append(dict(key=key, node=item['node'], section=item['section'], title=title,
                          heading=heading, intro=intro[0] if intro else '', date=key[:10]))
        if 'comparison' in item:
            chart = item['comparison']
            values = chart['values']
            if (not values or len(values) != len(chart[lang]['labels']) or chart['scale'] <= 0
                    or not all(0 <= value <= chart['scale'] for value in values)):
                raise ValueError(f'Invalid comparison in {key}')
            index[-1]['comparison'] = dict(chart[lang], values=values, unit=chart['unit'], scale=chart['scale'],
                                            lowerIsBetter=chart.get('lowerIsBetter', False))
        body = render_body(lines, path, articles)
        templates.append(f'<template id="note-{key}">{body}</template>')
    return index, '\n'.join(templates)

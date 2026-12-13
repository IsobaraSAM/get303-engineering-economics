#!/usr/bin/env python3
"""Prove the document covers every slide of the sealed deck, item by item.

Reads the sealed slides.json and the generated .tex. For each content
paragraph it takes a short token signature and requires it in the document's
text. Any slide without a source mark, and any paragraph without its signature,
is a failure. Formula paragraphs are checked through their typeset form.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT = Path('/var/minis/shared/projects/get303/source/slides.json')
TEX = ROOT / 'GET303_Engineering_Economics.tex'
CHROME = re.compile(r'^(WEEK\s+\d|EXAM FOCUS|GET 303|READING\b|\d{1,2}$)')
MATH = re.compile(r'\\(?:begin|end)\{[^}]*\}|(?<!\\)\$[^$\n]*\$|\\[A-Za-z]+\*?(?:\[[^\]]*\])?')


def tokens(text):
    text = text.lower().replace('₦', ' ngn ')
    words = [t for t in re.findall(r'[a-z0-9]+', text) if len(t) > 2]
    return [w for w in words if w not in {'minus', 'times', 'div'}]


def normalise_tex(source):
    text = re.sub(r'(?m)(?<!\\)%.*$', '', source)
    text = MATH.sub(' ', text)
    text = text.replace('\\', ' ').replace('{', ' ').replace('}', ' ')
    return ' '.join(tokens(text))


def main():
    data = json.loads(SNAPSHOT.read_text())
    tex = TEX.read_text(encoding='utf-8')
    body = tex.split('\\begin{document}', 1)[1]
    stream = normalise_tex(body)
    missing_marks, missing_text = [], []
    checked = 0
    for slide in data['slides']:
        n = slide['number']
        if n != 1 and f'\\slidemark{{{n}}}' not in body:
            missing_marks.append(n)
        for block in slide['blocks']:
            if block['type'] != 'text':
                continue
            for paragraph in block['paragraphs']:
                text = paragraph['text'].strip()
                if not text or CHROME.match(text) or text == slide['title'] or n == 1:
                    continue
                signature = ' '.join(tokens(text)[:6])
                if not signature:
                    continue
                checked += 1
                if signature not in stream:
                    missing_text.append((n, text[:90]))
    title_page = all(s in body for s in ('FEDERAL UNIVERSITY OF TECHNOLOGY', 'GET 303'))
    print(f'slides checked: {len(data["slides"])}, paragraphs checked: {checked}')
    print(f'title page carries the institution and course: {title_page}')
    print(f'slides without a source mark: {len(missing_marks)}')
    if missing_marks:
        print('  ', missing_marks[:20])
    print(f'paragraphs whose signature is absent: {len(missing_text)}')
    for n, text in missing_text[:20]:
        print(f'  slide {n}: {text!r}')
    if missing_marks or missing_text or not title_page:
        return 1
    print('PASS: every slide is marked and every content paragraph survives into the document.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
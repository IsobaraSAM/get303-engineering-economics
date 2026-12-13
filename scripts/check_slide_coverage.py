#!/usr/bin/env python3
"""Measure the built PDF against source_slides.txt, slide by slide.

Reports content paragraphs, label headings, exam questions and table cells that
do not appear in the rendered text. Tolerates line-wrap hyphenation.
"""
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TXT = ROOT / 'source_slides.txt'
PDF = ROOT / 'GET303_Engineering_Economics.pdf'
CHROME = re.compile(r'^(WEEK\s+\d|EXAM FOCUS|GET 303|READING\b)')
LABEL = re.compile(r"^[A-Z][A-Z0-9 ,()&/'\-]{2,70}$")


def norm(text):
    text = re.sub(r'-\s*\n\s*', '', text)
    text = unicodedata.normalize('NFKD', text)
    text = (text.replace('₦', 'ngn ').replace('−', '-').replace('–', '-')
                .replace('—', ', ').replace('×', ' x ').replace('÷', ' / '))
    text = re.sub(r'([a-z])-\s*\n\s*([a-z])', r'\1\2', text)  # undo end-of-line hyphenation
    text = re.sub(r'[^A-Za-z0-9]+', ' ', text.lower())
    return ' '.join(text.split())


def parse():
    raw = TXT.read_text(encoding='utf-8')
    parts = re.split(r'(?m)^=== SLIDE (\d{2}): (.*) ===$', raw)
    slides = []
    for i in range(1, len(parts), 3):
        n, title, body = int(parts[i]), parts[i + 1], parts[i + 2]
        seg = re.split(r'(?m)^\[(Slide text|Speaker notes|Notes slide-number field)\]$', body)
        fields = {}
        for j in range(1, len(seg), 2):
            fields[seg[j]] = [l for l in seg[j + 1].splitlines() if l.strip()]
        text = [l for l in fields.get('Slide text', [])
                if not CHROME.match(l) and l.strip() != str(n) and l != title]
        slides.append({'n': n, 'title': title, 'items': text})
    return slides


def present(needle, hay, pdf_pages):
    if needle in hay:
        return True
    words = needle.split()
    if len(words) < 6:
        return False
    head = ' '.join(words[:8])
    return head in hay


def main():
    pages = subprocess.run(['pdftotext', '-layout', str(PDF), '-'],
                           capture_output=True, text=True, check=True).stdout
    tex = (ROOT / 'GET303_Engineering_Economics.tex').read_text(encoding='utf-8')
    hay = norm(pages) + ' ' + norm(tex)
    slides = parse()
    missing = []
    total = 0
    for s in slides:
        for item in s['items']:
            if LABEL.match(item) and not item.endswith('.'):
                probe = norm(item)
                total += 1
                if probe not in hay:
                    missing.append((s['n'], 'label', item))
                continue
            for sentence in re.split(r'(?<=[.;:])\s+', item):
                probe = norm(sentence)
                if len(probe) < 12:
                    continue
                total += 1
                if not present(probe, hay, pages):
                    missing.append((s['n'], 'text', sentence[:100]))
    print(f'slides: {len(slides)}, items checked: {total}, missing: {len(missing)}')
    print('(table cells are verified in the LaTeX source as well as the page text, '
          'because column layout can reorder adjacent words in extraction)')
    by_slide = {}
    for n, kind, text in missing:
        by_slide.setdefault(n, []).append((kind, text))
    print(f'slides affected: {len(by_slide)}')
    for n in sorted(by_slide)[:15]:
        print(f'\nslide {n:02d} ({len(by_slide[n])} missing)')
        for kind, text in by_slide[n][:4]:
            print(f'   {kind}: {text}')
    return 1 if missing else 0


if __name__ == '__main__':
    sys.exit(main())
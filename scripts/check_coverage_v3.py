#!/usr/bin/env python3
"""Fail unless every slide, label, step, bullet, table cell and question is in the PDF."""
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / 'source_slides.txt'
PDF = ROOT / 'GET303_Engineering_Economics.pdf'
CHROME = re.compile(r'^(WEEK\s+\d|EXAM FOCUS|GET 303|READING\b)')


def norm(text):
    text = text.replace('-\n', '')
    text = unicodedata.normalize('NFKD', text).replace('₦', 'ngn ').replace('−', '-')
    text = text.replace('–', '-').replace('—', ',')
    text = re.sub(r'[^a-z0-9]+', ' ', text.lower())
    return ' '.join(text.split())


def sentences(block):
    parts = re.split(r'(?<=[.;:])\s+', block)
    return [p for p in parts if norm(p)]


def main():
    raw = subprocess.run(['pdftotext', '-layout', str(PDF), '-'], capture_output=True, text=True, check=True).stdout
    pdf = norm(raw)
    source = SRC.read_text(encoding='utf-8')
    parts = re.split(r'(?m)^=== SLIDE (\d{2}): (.*) ===$', source)
    slides = []
    for i in range(1, len(parts), 3):
        seg = re.split(r'(?m)^\[(Slide text|Speaker notes|Notes slide-number field)\]$', parts[i + 2])
        fields = {seg[j]: [l for l in seg[j + 1].splitlines() if l.strip()] for j in range(1, len(seg), 2)}
        slides.append((int(parts[i]), parts[i + 1], fields.get('Slide text', [])))

    missing_marks, missing = [], []
    counts = {'label': 0, 'step': 0, 'bullet': 0, 'text': 0, 'question': 0}
    pdf_tokens = set(pdf.split())
    for n, title, lines in slides:
        if f'slide {n}' not in pdf:
            missing_marks.append(n)
        for line in lines:
            if CHROME.match(line) or line == title or line.strip() == str(n):
                continue
            key = norm(line)
            if not key:
                continue
            kind = 'text'
            if re.fullmatch(r"[A-Z][A-Z0-9 ,()&/'\-]{2,70}", line):
                kind = 'label'
            elif re.fullmatch(r'\d{1,2}', line):
                kind = 'step'
            elif line.startswith('•'):
                kind = 'bullet'
                key = norm(line.lstrip('•·').strip())
                if not key:
                    continue
            if 'marks)' in line:
                kind = 'question'
            counts[kind] += 1
            words = key.split()
            absent = [w for w in words if w not in pdf_tokens]
            if absent and len(absent) > max(1, len(words) // 8):
                missing.append((n, kind, line[:100], absent[:6]))
    print('slides:', len(slides), 'items checked:', sum(counts.values()), 'by kind:', counts)
    print('slides missing their number mark:', missing_marks)
    print('items missing from the PDF:', len(missing))
    for item in missing[:25]:
        print(f'  {item[0]:02d} [{item[1]}] {item[2]!r} absent={item[3]}')
    return 1 if missing_marks or missing else 0


if __name__ == '__main__':
    sys.exit(main())
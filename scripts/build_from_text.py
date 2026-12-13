#!/usr/bin/env python3
"""Build the GET303 edition from source_slides.txt.

One section per slide, the deck's own title and label headings, steps as steps,
bullets as items, tables as tables, charts as the original images. Plain-English
notes are optional, labelled and secondary. Length is whatever the material needs.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'source_slides.txt'
OUT = ROOT / 'GET303_Engineering_Economics.tex'
OLD = Path('/tmp/v2-preamble.tex')
sys.path.insert(0, str(ROOT / 'scripts'))
try:
    from build_source_faithful import NOTES as PLAIN
except Exception:  # pragma: no cover
    PLAIN = {}

CHROME = re.compile(r'^(WEEK\s+\d|EXAM FOCUS|GET 303|READING\b)')
LABEL = re.compile(r"^[A-Z][A-Z0-9 ,()&/'\-]{2,70}$")
NUM = re.compile(r'^\d{1,2}$')
BULLET = re.compile(r'^[•·]\s*')

# slide: (headers, rows)
TABLES = {
    3: (['Engineering stage', 'Economic consideration', 'Indicative cost or value'], 4),
    14: (['Basis', 'Types', 'Meaning / example'], 5),
    17: (['Characteristic', 'Capital expenditure (CAPEX)', 'Operating expenditure (OPEX)'], 5),
    21: (['End of year', 'Cash inflows (NGN)', 'Cash outflows (NGN)', 'Net flow (NGN)'], 4),
    45: (['Cost item', 'Option A: repair', 'Option B: replace'], 5),
    60: (['Method', 'Main question answered', 'Important limitation'], 4),
    75: (['Question', 'Engineering evidence', 'Economic evidence'], 5),
    78: (['Method', 'Core relationship', 'Typical use'], 6),
}
CHARTS = {8, 10, 15, 22, 29, 35, 41, 47, 53, 58, 65, 69, 72}
WIDTHS = {
    3: (0.16, 0.50, 0.28),
    14: (0.13, 0.25, 0.56),
    17: (0.19, 0.39, 0.36),
    21: (0.13, 0.26, 0.28, 0.27),
    45: (0.15, 0.42, 0.37),
    60: (0.17, 0.40, 0.37),
    75: (0.30, 0.34, 0.30),
    78: (0.21, 0.35, 0.38),
}


# Week bridges, written once. Each states what the week covers, how it follows
# the previous one, and what it asks of the reader.
WEEKS = {
    1: ("The subject, its vocabulary and the shape of a decision.",
        "Nothing precedes this week. It establishes why an engineering choice is an economic choice, what scarcity and opportunity cost mean here, and the five stages every later week fills in.",
        "Define engineering economics, explain scarcity and opportunity cost, and lay out the decision stages."),
    2: ("Fundamental economic principles.",
        "Week 1 established that options must be compared. This week explains what is being compared: scarce resources, forgone alternatives, and the market prices that sit behind cost figures.",
        "Explain scarcity and opportunity cost with an engineering example, and read a demand and supply diagram."),
    3: ("Costs and how they behave.",
        "Week 2 worked with prices and profit. This week takes a cost figure apart: what is fixed, what varies, what is capital, what recurs, and what a preliminary estimate actually contains.",
        "Classify costs on four bases, sketch cost behaviour, and distinguish capital from operating spending."),
    4: ("Cash flow, and why its dates matter.",
        "Week 3 produced cost amounts. This week gives each amount a date and a sign, because a payment now and a payment in three years are not the same money.",
        "Prepare a cash-flow table and diagram, and compute a cumulative balance."),
    5: ("Interest: the price of time.",
        "Week 4 showed that timing matters. This week puts a price on it, with simple and compound accumulation and the rate conventions that make an answer correct or wrong.",
        "Apply I = Pin and F = P(1+i)^n, and state the rate per period correctly."),
    6: ("Time value of money and equivalence.",
        "Week 5 built the growth factors forward. This week turns them around: discounting a future amount, and equivalent values at a chosen date.",
        "Move money forward and back, and value a series of receipts."),
    7: ("Investment appraisal.",
        "Week 6 can value a dated flow. This week judges an investment against a required rate using net present value.",
        "Compute NPV and apply the accept rule for an independent project."),
    8: ("Comparing alternatives.",
        "Week 7 judged one project. This week judges projects against each other, which needs equal service, equal periods and a consistent cost basis.",
        "Differentiate mutually exclusive and independent alternatives, and compare present costs."),
    9: ("Break-even.",
        "Week 8 compared whole life cycles. This week takes the short-run operating question: how much must be sold before the operation stops losing money.",
        "Derive Q* = FC/(p-v) and interpret a break-even chart."),
    10: ("Payback and profitability.",
        "Week 9 asked about a period's output. This week asks about the money coming back: how quickly, and at what annual return.",
        "Compute payback with the timing convention stated, and compute simple ROI."),
    11: ("Depreciation and replacement.",
        "Weeks 9 and 10 used capital as if it did not wear out. This week accounts for wear, book value and the replacement decision.",
        "Compute straight-line depreciation and book value, and separate sunk from relevant replacement costs."),
    12: ("Inflation and risk.",
        "Week 11 valued money in constant terms. This week adds changing prices, exchange rates and uncertainty, and the rate consistency they demand.",
        "Convert nominal to real, cost an imported item, and explain risk, uncertainty and scenarios."),
    13: ("Bringing the toolkit together.",
        "The previous twelve weeks supply the methods. This week assembles them into an appraisal, a checklist and a written recommendation.",
        "Outline an appraisal, compare two supply options on stated criteria, and write a recommendation."),
}


def smart_title(text: str) -> str:
    small = {'to', 'of', 'and', 'the', 'in', 'for', 'on', 'a', 'an'}
    words = [w.capitalize() if i == 0 or w.lower() not in small else w.lower()
             for i, w in enumerate(text.lower().split())]
    return ' '.join(words)


def esc(text: str) -> str:
    t = (text.replace('₦', 'NGN ').replace('−', '-').replace('–', '-')
         .replace('—', ', ').replace('…', r'\ldots{}'))
    t = (t.replace('&', r'\&').replace('%', r'\%').replace('$', r'\$')
         .replace('#', r'\#').replace('_', r'\_').replace('{', r'\{')
         .replace('}', r'\}').replace('~', r'\textasciitilde{}')
         .replace('^', r'\textasciicircum{}'))
    t = t.replace('×', r'\ensuremath{\times}').replace('÷', r'\ensuremath{\div}')
    subs = {'ₜ': 't', 'ᵣ': 'r', 'ₙ': 'n', '₁': '1', '₂': '2', '₃': '3', '₀': '0'}
    for char, letter in subs.items():
        t = t.replace(char, r'\textsubscript{' + letter + '}')
    t = t.replace('ᵗ', r'\textsuperscript{t}')
    t = re.sub(r'([0-9.]+)\)([⁰¹²³⁴⁵⁶⁷⁸⁹]+)',
               lambda m: r'\ensuremath{(' + m.group(1) + ')^{' + m.group(2).translate(
                   str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹', '0123456789')) + '}}', t)
    t = re.sub(r'([A-Za-z])ⁿ', lambda m: r'\ensuremath{' + m.group(1) + '^{n}}', t)
    t = t.replace(' - ', r' \ensuremath{-} ')
    return t


def parse():
    raw = SOURCE.read_text(encoding='utf-8')
    parts = re.split(r'(?m)^=== SLIDE (\d{2}): (.*) ===$', raw)
    slides = []
    for i in range(1, len(parts), 3):
        n, title, body = int(parts[i]), parts[i + 1], parts[i + 2]
        seg = re.split(r'(?m)^\[(Slide text|Speaker notes|Notes slide-number field)\]$', body)
        fields = {}
        for j in range(1, len(seg), 2):
            fields[seg[j]] = [line for line in seg[j + 1].splitlines() if line.strip()]
        slides.append({'n': n, 'title': title, 'text': fields.get('Slide text', []),
                       'notes': fields.get('Speaker notes', [])})
    return slides


def week_of(slide):
    for line in slide['text']:
        m = re.match(r'WEEK\s+(\d{1,2})\s*/\s*(.+)$', line)
        if m:
            rest = re.split(r'\s{2,}', m.group(2).strip())
            return int(m.group(1)), (rest[-1] if rest else '')
    return None, None


def content(slide):
    lines = slide['text']
    drop = None
    for i, line in enumerate(lines[:9]):
        bare = line.strip()
        if bare.isdigit() and int(bare) == slide['n']:
            drop = i
            break
    out = []
    for i, line in enumerate(lines):
        if i == drop or CHROME.match(line) or line == slide['title']:
            continue
        out.append(line)
    return out


def emit_slide(slide, out):
    n = slide['n']
    out.append(r'\section{' + esc(slide['title']) + '}')
    out.append(r'\slidemark{%d}' % n)
    items = content(slide)
    # table reconstruction
    if n in TABLES:
        headers, rows = TABLES[n]
        need = len(headers) * rows
        if headers[0] not in items:
            raise SystemExit(f'slide {n}: table header missing')
        start = items.index(headers[0])
        cells = items[start:start + len(headers) + need]
        if len(cells) < len(headers) + need:
            raise SystemExit(f'slide {n}: table short of cells')
        widths = WIDTHS[n]
        col = ''.join(r'>{\raggedright\arraybackslash}p{%.2f\linewidth}' % w for w in widths)
        out += [r'\par\medskip', r'{\small\setlength{\tabcolsep}{4pt}',
                r'\begin{center}',
                r'\begin{tabular}{@{}' + col + r'@{}}', r'\toprule',
                ' & '.join(r'\textbf{' + esc(h) + '}' for h in headers) + r' \\', r'\midrule']
        for i in range(rows):
            row = cells[len(headers) + i * len(headers):len(headers) + (i + 1) * len(headers)]
            out.append(' & '.join(esc(c) for c in row) + r' \\')
        out += [r'\bottomrule', r'\end{tabular}', r'\end{center}}', r'\medskip']
        items = items[:start] + items[start + len(headers) + need:]

    i = 0
    while i < len(items):
        line = items[i]
        if BULLET.match(line):
            out.append(r'\begin{itemize}[leftmargin=1.4em,itemsep=1pt,topsep=2pt]')
            while i < len(items) and BULLET.match(items[i]):
                text = BULLET.sub('', items[i]).strip()
                if text:
                    out.append(r'\item ' + esc(text))
                    i += 1
                elif i + 1 < len(items):
                    out.append(r'\item ' + esc(items[i + 1]))
                    i += 2
                else:
                    i += 1
            out.append(r'\end{itemize}')
            continue
        if NUM.match(line):
            out.append(r'\begin{enumerate}[leftmargin=1.5em,itemsep=2pt,topsep=2pt]')
            while i < len(items) and NUM.match(items[i]):
                head = items[i + 1] if i + 1 < len(items) else ''
                gloss = ''
                j = i + 2
                if j < len(items) and not (NUM.match(items[j]) or LABEL.match(items[j])
                                           or BULLET.match(items[j])):
                    gloss = items[j]
                    j += 1
                entry = r'\item \textbf{' + esc(head) + '}'
                if gloss:
                    entry += r'\\ ' + esc(gloss)
                out.append(entry)
                i = j
            out.append(r'\end{enumerate}')
            continue
        if LABEL.match(line):
            out.append(r'\srclabel{' + esc(line) + '}')
            i += 1
            continue
        out.append(esc(line) + r'\par')
        i += 1

    if n in CHARTS:
        out += [r'\begin{center}',
                r'\includegraphics[width=0.92\linewidth]{figures/source/slide-%02d.png}' % n,
                r'\end{center}']
    note = PLAIN.get(n)
    if note:
        out.append(r'\plainterms{' + esc(note) + '}')
    lecture = [t for t in slide['notes']
               if not re.match(r'^(This slide is supported by|Week \d+:|Values in class examples)', t, re.I)
               and t != 'LECTURER NOTES']
    if lecture:
        out.append(r'\begin{lecturernote}\textbf{Lecture note.}\par\smallskip')
        for t in lecture:
            if LABEL.match(t):
                out.append(r'\textbf{' + esc(t) + '}\par')
            else:
                out.append(esc(t) + r'\par')
        out.append(r'\end{lecturernote}')


def main():
    slides = parse()
    old = OLD.read_text(encoding='utf-8')
    preamble = old.split(r'\begin{document}', 1)[0]

    preamble += r'''
\newcommand{\slidemark}[1]{\par\vspace{-4pt}{\raggedleft\small Slide #1\par}\vspace{2pt}}
\newcommand{\srclabel}[1]{\par\medskip\noindent\textbf{#1}\par\nopagebreak\smallskip}
\newcommand{\plainterms}[1]{\par\smallskip\noindent\rule{1.2em}{0.4pt}\;\textit{In plain terms.} #1\par\medskip}
\newenvironment{lecturernote}{\par\smallskip\small\begin{quote}}{\end{quote}\normalsize}
\newcommand{\weekfocus}[1]{\par\medskip\noindent\textbf{Exam focus.} \textit{#1}\par}
\raggedbottom
\begin{document}
'''
    out = [preamble, r'''\hypersetup{pageanchor=false}
\begin{titlepage}
  \centering
  \vspace*{2.6cm}
  {\small FEDERAL UNIVERSITY OF TECHNOLOGY, IKOT ABASI}\par
  \vspace{1.8cm}
  {\color{accent}\rule{\linewidth}{0.9pt}}\par
  \vspace{0.55cm}
  {\Large\bfseries GET 303}\par
  \vspace{0.3cm}
  {\Huge\bfseries Engineering Economics}\par
  \vspace{0.6cm}
  {\color{accent}\rule{\linewidth}{0.9pt}}\par
  \vspace{1.2cm}
  {\large Lecture notes and worked examples}\par
  \vspace{0.4cm}
  {\small The economic evaluation of engineering alternatives, investments and operating decisions}\par
  \vspace{0.9cm}
  {\small 300-level undergraduate \quad $\cdot$ \quad 2 credit units \quad $\cdot$ \quad 30 lecture hours}\par
  \vspace{0.2cm}
  {\small SESSION: First semester 2026/2027 \quad $\cdot$ \quad 13 weeks: concepts, calculations, applications}\par
  \vfill
  {\normalsize First semester, 2026/2027}\par
\end{titlepage}
\hypersetup{pageanchor=true}
\tableofcontents
\clearpage
\chapter*{How to use these notes}
\addcontentsline{toc}{chapter}{How to use these notes}
The notes follow the thirteen weeks of the course in the order the lectures take
them. Each week opens with what it covers and how it follows the week before.
Every lecture slide then becomes one numbered section, under its own title, with
the headings and wording of the lecture kept in place.

A short italic note under a section, marked In plain terms, explains the idea in
simpler language. It is a reading aid, never a replacement for the lecture text
above it.

The questions at the end of each week are the course's model questions, with their
marks and the marking guidance.
''']
    chapters = {}
    back = []
    for s in slides:
        n = s['n']
        week, theme = week_of(s)
        if n == 1:
            continue
        if week is None:
            back.append(s)
            continue
        chapters.setdefault(week, {'theme': theme, 'slides': []})['slides'].append(s)

    for week in sorted(chapters):
        data = chapters[week]
        title = smart_title(data['theme'])
        out.append(r'\chapter{Week %d: %s}' % (week, esc(title)))
        covers, builds, expects = WEEKS[week]
        out.append(r'\noindent\textbf{This week.} ' + esc(covers) + r'\par')
        out.append(r'\noindent\textbf{How it follows the last week.} ' + esc(builds) + r'\par')
        out.append(r'\weekfocus{' + esc(expects) + '}')
        out.append(r'\medskip')
        for slide in data['slides']:
            emit_slide(slide, out)
        # week's exam focus lines gathered as targets
        focus = [l.split('EXAM FOCUS', 1)[1].strip() for s in data['slides'] for l in s['text']
                 if l.startswith('EXAM FOCUS')]
        if focus:
            out.append(r'\section*{Week %d targets}' % week)
            out.append(r'\begin{itemize}[leftmargin=1.4em,itemsep=2pt]')
            for f in focus:
                out.append(r'\item ' + esc(f))
            out.append(r'\end{itemize}')
        out.append(r'\section*{What you must be able to do}')
        out.append(esc(expects) + r'\par')

    out.append(r'\chapter*{Reference material}')
    out.append(r'\addcontentsline{toc}{chapter}{Reference material}')
    for slide in back:
        emit_slide(slide, out)
    out.append(r'\end{document}')
    OUT.write_text('\n'.join(out) + '\n', encoding='utf-8')
    print(f'wrote {OUT} ({OUT.stat().st_size} bytes), {len(chapters)} weeks, {len(back)} reference slides')


if __name__ == '__main__':
    main()
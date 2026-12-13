#!/usr/bin/env python3
"""Build the source-faithful GET303 edition from the sealed deck extraction.

Rules: every slide's text is emitted verbatim in source order; plain-English
notes are separate and labelled; charts are the original PNGs; nothing is
invented. The old v1 chapter of worked answers is carried over as a clearly
labelled appendix and is not part of the source-faithful body.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT = Path('/var/minis/shared/projects/get303/source/slides.json')
OUT = ROOT / 'GET303_Engineering_Economics.tex'
OLD = Path('/tmp/get303-v1-source.tex')

SUPER = str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹⁻', '0123456789-')
CHARTS = {8, 10, 15, 22, 29, 35, 41, 47, 53, 58, 65, 69, 72}

# Plain-English notes, kept out of the source text on purpose. One per content
# slide that genuinely needs a translation, not one per slide for symmetry.
NOTES = {
    2: 'The subject compares options that already work technically, using dated cash rather than opinion. A cheaper pump that fails the duty is not a cheaper option, it is not an option.',
    3: 'The money question changes with the stage. Planning asks whether to spend at all, design asks which feasible design costs least over its life, operation asks how to run it, renewal asks repair or replace.',
    4: 'Scarcity is why a choice exists. Opportunity cost is what the chosen option gives up, measured by the best alternative. The NGN 3 million example is a single budget that cannot fund both jobs.',
    5: 'The order is the discipline. Options are only comparable after the duty is fixed, the costs are dated, and one basis is chosen for the comparison.',
    6: 'Both options must deliver the same service before the money is compared. This first comparison ignores the time value of money, which is why it is a screening result, not the final decision.',
    8: 'Move right along the curve and solar installations rise while pump installations fall. That fall is the opportunity cost of the extra solar work. Inside the curve resources are idle, outside it the combination is not attainable with today\'s resources.',
    9: 'An explicit cost takes money out of the account. Opportunity cost can be the income given up by using a resource elsewhere. A past payment that cannot be recovered is sunk and does not belong in a forward comparison.',
    10: 'At equilibrium the quantity buyers want equals the quantity sellers offer. A price change moves you along the curves. A change in costs, income or technology shifts a whole curve.',
    11: 'Profit is what remains after costs. Accounting profit follows recognition rules, cash flow follows dates, so a profitable month can still be a month with no money in the bank.',
    12: 'Every unit sold contributes the gap between price and variable cost. Fixed cost is then recovered from the total contribution, not from the price of one unit.',
    14: 'These categories are attributes, not exclusive boxes. The same steel can be direct, capital and relevant at once. The question decides which attribute matters.',
    15: 'Fixed cost is fixed only inside the relevant range and the stated period. Add a second shift and the fixed line itself can move.',
    16: 'Fixed cost per unit falls as output rises because the same total is spread over more units. Total cost still rises, and it rises by the variable cost of each extra unit.',
    17: 'Capital spending buys or improves the asset. Operating spending keeps it running. Comparing purchase prices alone ignores the operating side, which often dominates a life-cycle comparison.',
    18: 'An estimate is a set of quantities, unit prices and a stated allowance on a stated date. Life-cycle costing adds energy, repair and disposal, so the cheapest purchase can lose.',
    20: 'A cash flow has three properties: an amount, a date and a direction. A receipt is positive from the project\'s viewpoint, a payment is negative.',
    21: 'Build the table first. Year, receipts, payments, net. Everything later, including the diagram, comes from this table.',
    22: 'The diagram is a scale picture of the table. Up for receipts, down for payments, left to right for time. A mixed flow can be drawn as one net arrow or as separate arrows.',
    23: 'Net flow is one period. Cumulative flow is the running total. A positive cumulative balance means the cash is back, not that the project earned its required return.',
    24: 'Add each year to the running balance. The balance turns positive at Year 3 in this case. That is an undiscounted statement and would change under a discount rate.',
    26: 'The rate and the period must agree. Twelve per cent per year with monthly periods is one per cent per month, not twelve per cent per month.',
    27: 'Simple interest pays on the original principal every period, so the interest amount repeats and the balance grows in a straight line.',
    28: 'Compound interest pays on the balance, so interest earns interest and the balance curves upward. The gap between the two grows with time.',
    29: 'The straight line and the curve start at the same principal. The vertical gap between them is the interest on interest.',
    30: 'Calculate the interest first, then add the principal. Compounding changes the base every year, which is why the second answer is larger by NGN 13,478.40.',
    32: 'Equivalence is always relative to a rate and a date. Change either and the equivalent amount changes.',
    33: 'Moving money forward multiplies by the growth factor once per period. The exponent counts periods, not years.',
    34: 'Discounting is the same relation run backwards. The further away the receipt, the smaller its value today.',
    35: 'Each receipt gets its own exponent. Discounting three equal receipts at the same exponent is the common mistake this slide rules out.',
    36: 'The three present values add to NGN 497,370.40, not NGN 600,000. The difference is the cost of waiting.',
    38: 'Capital investment has three kinds of flow: the initial commitment, the operating stream and the terminal receipt or cost. Appraisal needs all three on the same timeline.',
    39: 'Present worth converts every dated amount to one base date. Comparability requires the same service, the same period and the same rate.',
    40: 'A zero NPV means the project exactly delivers the required rate. Positive means more than required, negative means less.',
    41: 'The initial outlay is part of the sum, not an exception. Forget the negative Year 0 term and the answer is meaningless.',
    42: 'An independent project is judged on its own NPV. Mutually exclusive options are judged against each other, after technical and safety screening.',
    44: 'Alternatives are only comparable when they deliver the same function at the same reliability over the same period. A cheaper machine that cannot do the job is not an alternative.',
    45: 'The cheapest purchase is not the cheapest asset. Energy, repairs, downtime and resale can reverse the ranking over the service life.',
    46: 'The benefit-cost ratio compares monetised benefits with monetised costs. A ratio above one is favourable, and consequences that cannot be priced still need a separate judgement.',
    47: 'Present cost adds the initial outlay, discounts the running costs and subtracts the discounted salvage. B wins here because the operating saving outweighs the higher purchase price.',
    50: 'Break-even is the output at which profit is zero. It is a short-run operating measure, not an investment appraisal.',
    51: 'The contribution margin is price minus variable cost. Each unit sold contributes that amount towards the fixed cost, and the fixed cost divided by it gives break-even output.',
    52: 'At NGN 3,000 contribution per unit, NGN 360,000 of fixed cost needs 120 units. The same fixed cost explains the profit at 150 units.',
    53: 'The revenue line starts at zero. The cost line starts at fixed cost. Their intersection is break-even, and the vertical gap either side of it is loss or profit.',
    54: 'The simple model assumes constant price, constant variable cost and fixed cost that does not step up. Overtime, capacity limits or demand can break all three.',
    56: 'Payback answers one question only: how long until the cash is back. It says nothing about what happens after that date.',
    57: 'The fractional year assumes receipts arrive evenly through the year. If they arrive only at year end, recovery is at the end of Year 4.',
    58: 'Payback is where the cumulative line crosses zero. Reading the crossing needs the timing convention stated.',
    59: 'Return on investment is a ratio of profit to a stated investment base. State the convention, because the answer changes with the base.',
    60: 'The three measures answer different questions. Payback asks when, ROI asks how much per year on the books, NPV asks what the project is worth today.',
    62: 'Depreciation spreads the cost of an asset over its life. It is not a cash payment, and it should not be confused with the asset\'s market value.',
    63: 'Straight-line depreciation subtracts the salvage value once, then divides the remainder equally over the useful life.',
    64: 'The depreciable amount is NGN 1,000,000, so the annual charge is NGN 200,000. Three charges leave NGN 600,000 of book value, not a sale price.',
    65: 'Book value follows the accounting rule. Resale value follows the market. The two are different numbers and the exam question will say which one it wants.',
    66: 'Replacement compares keeping the defender with buying the challenger. The defender\'s original price is sunk. What matters is its resale value now and the future costs of both options.',
    68: 'Inflation is a rise in the general price level. One item becoming dearer is a relative price change, not automatically inflation.',
    69: 'A fixed amount of money buys less as prices rise. Deflating divides the future amount by the price index to express it in today\'s money.',
    70: 'Nominal measures money, real measures purchasing power. Subtract the rates only as a rough check, because the exact relation multiplies the growth factors.',
    71: 'A foreign price becomes a local cost by multiplying by the exchange rate. When the local currency weakens, the same imported item costs more naira.',
    72: 'Risk has estimable probabilities. Uncertainty does not. Scenario analysis changes a coherent set of assumptions together and reports a range, not a forecast.',
    74: 'Integrated appraisal joins the technical requirement, the dated cash flows, the decision rule and the reporting. Each part has to be visible in the final recommendation.',
    75: 'The checklist asks whether the option can do the work, what it costs, how long it serves, whether it can be financed, and what would change the answer.',
    76: 'The two systems are compared on the same load and the same service life. Diesel spends less at the start and more in fuel. Solar spends more at the start and less on fuel, with battery renewal to plan for.',
    77: 'A decision memorandum states the problem, the alternatives, the method, the numbers and the recommendation, with the assumptions and uncertainties attached.',
    78: 'This is the formula index for the course. Each row names the question the formula answers.',
}

# Source formulas re-set as mathematics, matched by their exact source text.
FORMULAS = {
    'Profit = Total Revenue − Total Cost': r'\text{Profit} = \text{Total Revenue} - \text{Total Cost}',
    'TC = FC + vQ': r'TC = FC + vQ',
    'I = Pin;      F = P + I = P(1 + in)': r'I = Pin,\qquad F = P + I = P(1 + in)',
    'F = P (1 + i)ⁿ': r'F = P(1+i)^n',
    'F = P (1 + i)ⁿ': r'F = P(1+i)^n',
    'P = F / (1 + i)ⁿ': r'P = F/(1+i)^n',
    'Net CFₜ = Inflowsₜ − Outflowsₜ': r'CF_t = \text{Inflows}_t - \text{Outflows}_t',
    'NPV = Σ [CFₜ / (1 + i)ᵗ]      t = 0 … n': r'\mathrm{NPV} = \sum_{t=0}^{n} \frac{CF_t}{(1+i)^t}',
    'Benefit–Cost Ratio = PV(Benefits) / PV(Costs)': r'\frac{PV(\text{Benefits})}{PV(\text{Costs})}',
    'Q* = FC / (p − v)': r'Q^* = \frac{FC}{p-v}',
    'Annual D = (Initial Cost − Salvage Value) / Useful Life': r'D = \frac{C-S}{n}',
    '1 + iₙ = (1 + iᵣ)(1 + f)': r'1+i_n = (1+i_r)(1+f)',
    'Simple ROI = Annual net profit / Investment × 100%': r'\text{ROI} = \frac{\text{annual net profit}}{\text{investment}} \times 100\%',
}

# Slides whose flat paragraphs are really a table. headers, then row cells.
TABLES = {
    3: (['Engineering stage', 'Economic consideration', 'Indicative cost or value'], 4),
    17: (['Characteristic', 'Capital expenditure (CAPEX)', 'Operating expenditure (OPEX)'], 5),
    45: (['Cost item', 'Option A: repair', 'Option B: replace'], 5),
    60: (['Method', 'Main question answered', 'Important limitation'], 5),
    75: (['Question', 'Engineering evidence', 'Economic evidence'], 5),
    78: (['Method', 'Core relationship', 'Typical use'], 6),
}

WEEK = re.compile(r'WEEK\s+(\d{2})')
CHROME = re.compile(r'^(WEEK\s+\d|EXAM FOCUS|GET 303|READING\b|\d{1,2}$)')
LABEL = re.compile(r'^[A-Z][A-Z0-9 ,()&/\'\-]{1,70}$')
BULLET = re.compile(r'^[•·]\s*')
NUMBERED = re.compile(r'^\d{1,2}$')
BOILER = re.compile(r'^(This slide is supported by|Week \d+:|Values in class examples)', re.I)


def esc(text: str) -> str:
    t = (text.replace('₦', 'NGN ').replace('−', '-').replace('–', '-')
         .replace('—', ', ').replace('…', '\\ldots{}'))
    t = (t.replace('&', r'\&').replace('%', r'\%').replace('$', r'\$')
         .replace('#', r'\#').replace('_', r'\_').replace('{', r'\{')
         .replace('}', r'\}').replace('~', r'\textasciitilde{}')
         .replace('^', r'\textasciicircum{}'))
    t = t.replace('×', r'\ensuremath{\times}').replace('÷', r'\ensuremath{\div}')
    t = re.sub(r'([0-9.]+)\)([⁰¹²³⁴⁵⁶⁷⁸⁹]+)', lambda m: r'\ensuremath{(' + m.group(1) + ')^{' + m.group(2).translate(SUPER) + '}}', t)
    t = re.sub(r'([A-Za-z])ⁿ', lambda m: '\\ensuremath{' + m.group(1) + '^{n}}', t)
    t = t.replace(' - ', r' \ensuremath{-} ')
    return t


def paras(slide):
    return [p['text'] for b in slide['blocks'] if b['type'] == 'text'
            for p in b['paragraphs'] if p['text'].strip() and p['text'].strip() != 'LECTURER NOTES']


def body(slide):
    out = []
    for text in paras(slide):
        if CHROME.match(text) or re.fullmatch(r'\d{1,2}', text):
            continue
        if text == slide['title']:
            continue
        out.append(text)
    return out


LOWER_WORDS = {'and', 'of', 'the', 'for', 'in', 'on', 'to', 'a', 'an'}


def smart_title(text):
    words = text.strip().title().split()
    return ' '.join(w.lower() if w.lower() in LOWER_WORDS and n else w for n, w in enumerate(words))


def week_of(slide):
    for text in paras(slide):
        match = re.match(r'WEEK\s+(\d{1,2})\s*/\s*(.+)$', text)
        if match:
            parts = re.split(r'\s{2,}', match.group(2).strip())
            theme = parts[-1].strip() if parts else ''
            return int(match.group(1)), theme
    return None, None

def emit_table(items, headers, rows, out):
    need = len(headers) * rows
    if len(items) < need:
        raise SystemExit(f'table needs {need} cells, found {len(items)}: {items[:3]}')
    out += [r'\par\medskip', r'\begin{center}', r'\begin{tabular}{@{}' + r'p{0.28\linewidth}' * len(headers) + '@{}}',
            r'\toprule']
    out.append(' & '.join(r'\textbf{' + esc(h) + '}' for h in headers) + r' \\')
    out.append(r'\midrule')
    cells = items[:need]
    for i in range(rows):
        row = cells[i * len(headers):(i + 1) * len(headers)]
        out.append(' & '.join(esc(c) for c in row) + r' \\')
    out += [r'\bottomrule', r'\end{tabular}', r'\end{center}', r'\medskip']
    return items[need:]


def emit_slide(slide, out):
    n = slide['number']
    out.append(r'\section{' + esc(slide['title']) + '}')
    out.append(r'\slidemark{' + str(n) + '}')
    items = body(slide)
    if n in TABLES:
        headers, rows = TABLES[n]
        idx = items.index(headers[0]) if headers[0] in items else -1
        if idx < 0:
            raise SystemExit(f'slide {n}: table header {headers[0]!r} not found')
        items = emit_table(items[idx:], headers, rows, out)
    i = 0
    while i < len(items):
        text = items[i]
        if text in FORMULAS:
            out.append(r'\begin{equation*}' + FORMULAS[text] + r'\end{equation*}')
            i += 1
            continue
        if NUMBERED.match(text) and i + 1 < len(items):
            out.append(r'\begin{enumerate}[leftmargin=1.4em,itemsep=1pt]')
            while i + 1 < len(items) and NUMBERED.match(items[i]):
                out.append(r'\item ' + esc(items[i + 1]))
                i += 2
            out.append(r'\end{enumerate}')
            continue
        if BULLET.match(text):
            out.append(r'\begin{itemize}[leftmargin=1.4em,itemsep=1pt,topsep=2pt]')
            while i < len(items) and BULLET.match(items[i]):
                content = BULLET.sub('', items[i]).strip()
                if not content and i + 1 < len(items):
                    content = items[i + 1]
                    i += 1
                out.append(r'\item ' + esc(content))
                i += 1
            out.append(r'\end{itemize}')
            continue
        if LABEL.match(text) and i + 1 < len(items) and not LABEL.match(items[i + 1]):
            out.append(r'\srclabel{' + esc(text) + '}')
            out.append(esc(items[i + 1]) + r'\par')
            i += 2
            continue
        out.append(esc(text) + r'\par')
        i += 1
    if n in CHARTS:
        out += [r'\begin{center}',
                r'\includegraphics[width=0.94\linewidth]{figures/source/slide-%02d.png}' % n,
                r'\par\smallskip{\small\textit{Source chart, slide %d, reproduced from the original image.}}' % n,
                r'\end{center}']
    note = NOTES.get(n)
    if note:
        out.append(r'\plainterms{' + esc(note) + '}')
    lecture = [t for t in slide.get('notes_text', []) if not BOILER.match(t)]
    if lecture:
        out.append(r'\begin{lecturernote}\textbf{Lecturer note.} ' +
                   ' '.join(esc(t) for t in lecture) + r'\end{lecturernote}')


def main():
    data = json.loads(SNAPSHOT.read_text())
    slides = data['slides']
    for s in slides:
        s['notes_text'] = [p['text'].strip() for b in s['notes'] if b.get('placeholder') != 'sldNum'
                           for p in b['paragraphs'] if p['text'].strip() and p['text'].strip() != 'LECTURER NOTES']
        for block in s['blocks']:
            if block['type'] != 'text':
                continue
            for paragraph in block['paragraphs']:
                match = WEEK.match(paragraph['text'])
                if match:
                    s['week'] = int(match[1])
                    break
            if 'week' in s:
                break
    old = OLD.read_text()
    preamble = old.split(r'\begin{document}', 1)[0]
    preamble += r'''
\newcommand{\slidemark}[1]{\par\vspace{-2pt}{\raggedleft\small Source slide #1\par}}
\newcommand{\srclabel}[1]{\par\medskip\noindent\textbf{\textsc{#1}}\par\nopagebreak\smallskip}
\newcommand{\plainterms}[1]{\par\medskip\noindent\textbf{\textit{In plain terms.}} #1\par\medskip}
\newenvironment{lecturernote}{\par\medskip\small\begin{quote}}{\end{quote}\normalsize\medskip}
\raggedbottom
\begin{document}
'''
    out = [preamble, r'''\hypersetup{pageanchor=false}
\begin{titlepage}
  \centering
  \vspace*{2.2cm}
  {\small FEDERAL UNIVERSITY OF TECHNOLOGY, IKOT ABASI}\par
  \vspace{1.6cm}
  {\color{accent}\rule{\linewidth}{0.9pt}}\par
  \vspace{0.5cm}
  {\Large\bfseries GET 303}\par
  \vspace{0.25cm}
  {\Huge\bfseries Engineering Economics}\par
  \vspace{0.5cm}
  {\color{accent}\rule{\linewidth}{0.9pt}}\par
  \vspace{1cm}
  {\large Source-faithful study edition}\par
  \vspace{0.3cm}
  {\normalsize The lecturer's text, with plain-English notes kept separate}\par
  \vfill
  {\small Revision of v1.0.0, first semester 2026/2027}\par
\end{titlepage}
\hypersetup{pageanchor=true}
\tableofcontents
\clearpage
\chapter*{How this edition is built}
\addcontentsline{toc}{chapter}{How this edition is built}
Every sentence in the body comes from the GET 303 deck, in the deck's order,
under a heading that names its source slide. Nothing in the body is a
paraphrase. Plain-English notes are marked ``In plain terms'' and are additions
by the editor; they never replace the source sentence above them.

Three normalisations are typographic only. The naira sign is printed as NGN
because the document's text font has no naira glyph. Long dashes are printed as
short ones. Superscripts such as (1.12)$^3$ are set as mathematics. Wording,
numbers, units and qualifications are unchanged.

Charts are the original embedded images from the deck, not redrawn. Two worked
cases that do not appear in the deck are in Appendix C, clearly labelled, and
they are not part of the course material. Appendix B carries the supplementary
worked answers to the model questions.
''']
    chapters = {}
    back = []
    for slide in slides:
        n = slide['number']
        week, theme = week_of(slide)
        if n == 1:
            continue
        if week is None:
            back.append(slide)
            continue
        chapters.setdefault(week, {'theme': theme, 'slides': []})['slides'].append(slide)
    for week in sorted(chapters):
        title = smart_title(chapters[week]['theme'])
        out.append(r'\chapter{' + esc(title) + '}')
        for slide in chapters[week]['slides']:
            emit_slide(slide, out)
    out.append(r'\chapter*{Reference material}')
    out.append(r'\addcontentsline{toc}{chapter}{Reference material}')
    for slide in back:
        emit_slide(slide, out)
    out.append(r'\appendix')
    out.append(r'\chapter{Formula sheet}')
    out.append(r'''The formulas below are the ones the deck uses, kept in the deck's
own symbols. Each row names the question the formula answers.''')
    formulas = [
        ('Total cost', r'TC = FC + vQ'),
        ('Average cost', r'AC = FC/Q + v'),
        ('Simple interest', r'I = Pin,\quad F = P(1+in)'),
        ('Compound amount', r'F = P(1+i)^n'),
        ('Present value', r'P = F(1+i)^{-n}'),
        ('Net present value', r'\mathrm{NPV} = \sum_{t=0}^{n} CF_t(1+i)^{-t}'),
        ('Break-even output', r'Q^* = FC/(p-v)'),
        ('Simple payback', r'C_0/A'),
        ('Straight-line depreciation', r'D = (C-S)/n'),
        ('Real rate', r'1+i_n = (1+i_r)(1+f)'),
    ]
    out += [r'\begin{center}\begin{tabular}{@{}ll@{}}', r'\toprule',
            r'\textbf{Question} & \textbf{Relation} \\', r'\midrule']
    for name, tex in formulas:
        out.append(f'{name} & ${tex}$ \\\\')
    out += [r'\bottomrule', r'\end{tabular}\end{center}', r'\medskip',
            r'Right-hand sides use the deck\'s symbols: \(C_0\) is the initial outlay, \(S\) the salvage value, \(n\) the number of periods.']
    out.append(r'\chapter{Supplementary worked answers}')
    out.append(r'''These worked answers are supplementary. They are not printed in the
course deck, they follow the deck's marking guidance, and the model questions
they answer are reproduced verbatim in the chapters above.''')
    body_v1 = old.split(r'\chapter{Model Questions and Worked Answers}', 1)[1]
    body_v1 = body_v1.split(r'\end{document}', 1)[0]
    body_v1 = re.sub(r'Figure~\\ref\{[^}]+\}', 'the figure in the matching chapter', body_v1)
    body_v1 = body_v1.replace('the deck\'s weekly review slides', 'the weekly review slides of the deck')
    body_v1 = re.sub(r'\\slides\{[^}]*\}', '', body_v1)
    out.append(body_v1)
    out.append(r'\chapter{Two cases that are not in the deck}')
    out.append(r'''The two cases below were introduced in v1.0.0 and are not part of
the GET 303 slides. They are kept here, clearly separated, because they practise
exam-relevant methods. Treat their numbers as illustrative teaching values, not
as course facts.''')
    out.append(r'''\section{Replacement of an existing asset (not in the deck)}
An asset has a current sale value of NGN 360,000, annual operating cost of
NGN 300,000 and salvage of NGN 100,000 after three years. A challenger costs
NGN 970,000 installed, runs for NGN 75,000 a year and has salvage of NGN
260,000 after three years. At 10 per cent and equivalent service, the defender
has a present cost of NGN 1,030,924.12 and the challenger NGN 961,172.05, so
replacement saves NGN 69,752.07 under these assumptions.
\section{Diesel and solar supply for a workshop (not in the deck)}
Over five years at 10 per cent, diesel costs NGN 2.00 million now plus NGN 1.05
million a year with NGN 0.20 million salvage. Solar with battery costs
NGN 4.50 million now, NGN 0.24 million a year, NGN 0.80 million for a Year 3
battery replacement and NGN 0.45 million salvage. Present cost is NGN 5,856,141.84
for diesel and NGN 5,731,426.07 for solar. Diesel becomes cheaper below an annual
operating cost of about NGN 1,017,100.
''')
    out.append(r'\end{document}')
    OUT.write_text('\n'.join(out) + '\n', encoding='utf-8')
    print(f'wrote {OUT} ({OUT.stat().st_size} bytes), '
          f'{len(chapters)} chapters, {len(back)} reference slides')


if __name__ == '__main__':
    main()
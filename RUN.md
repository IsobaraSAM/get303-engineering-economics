# GET 303 house rules

Permanent brief. Read this before any edit to the notes. It exists because earlier
editions lost course material while looking tidy.

## The rule that overrode everything else, and caused the mess

In v2 the document was cut to 41 pages. That decision made the editing choices: to
keep the length, slides were merged, label headings dropped, tables turned into
prose, numbered steps dissolved and exam questions shortened. A comparison of the
deck text against the PDF found **586 source items missing across all 81 slides**.
Length is never an argument for deletion. The page count is whatever the content
needs.

## Source of truth

- `source_slides.txt` in this repository: the deck, slide by slide, in order, with
  speaker notes. SHA-256 of the deck: `2243b2b98cdafacf64dd5ec0c63fb5380045229641c2bb8e300b16d5409b25dd`.
  This file is the authority for wording, order, labels and questions.
- `CHART_LABELS.md`, kept with the source snapshot, for the 13 slides whose words
  sit inside an image.
- The original PDF divided into page files exists only to show what v1 said. It is
  never used as source material.

## How the deck's text is shaped, as the parser sees it

Every slide repeats the same machinery: a week band, the slide title, an EXAM
FOCUS line, a course and reading line, and the slide number. The teaching content
after that uses three kinds of paragraph, and they must be kept as they are:

1. **Label headings**, all capitals, two to six words: DEFINITION, AREAS OF
   APPLICATION, BASIS OF ECONOMIC COMPARISON, PRINCIPLE OF SELECTION, ECONOMIC
   BASIS, SCARCITY, OPPORTUNITY COST, EFFICIENCY, CORE RELATIONSHIP, CASE STUDY,
   EVIDENCE / DATA, COMPARATIVE COST RESULT, INTERPRETATION AND USE, DATA AND
   ASSUMPTIONS, GRAPH INTERPRETATION, WHAT THE CURVES SHOW, COST BEHAVIOUR, and the
   rest. They are subheadings in the document, verbatim.
2. **Numbered steps**, a bare number then a short imperative then a short gloss, as
   on the five-stage and five-step slides. They stay an ordered list, number and
   text together.
3. **Bullets**, stored as a separate bullet paragraph and then the sentence. The
   bullet paragraph is furniture: it becomes an item marker, the sentence is the
   item. It never prints as a lone dot.
4. **Tables**, stored as a flat run of cells in row order. Known tables: slide 3
   (stage, consideration, indicative cost or value), 14 (basis, types, meaning),
   17 (characteristic, capital, operating), 21 (year, inflow, outflow, net),
   45 (cost item, repair, replace), 60 (method, question, limitation), 75
   (question, engineering evidence, economic evidence), 78 (method, relationship,
   use). Cell counts are fixed, so a row may be reconstructed without guessing.

## What must survive, item for item

Every slide becomes its own numbered section titled with the deck's own title. Lists
of what the document must contain, checked by script and not by eye:

- all 81 slides as sections, slide numbers visible
- every label heading as a subheading
- every lettered and numbered list as a list
- every table with the same cells, same order
- every exam question with its marks, and every marking-focus line
- every formula, in the deck's symbols
- every chart as the original image, hash checked
- each week's EXAM FOCUS lines, gathered at its end as targets

## Plain English, kept separate

A short note per slide is allowed only after the source text, indented, smaller and
labelled `In plain terms`. It explains the slide, it never replaces a sentence,
and it introduces no numbers, examples or claims that the slide does not contain.

## Shape of each week

Week opener with three parts: what the week covers, how it follows the previous
week, and what its exam focus demands. Then the slides in deck order. Then the
week's questions with worked answers. Then a summary of what the reader must be
able to do, drawn only from that week's exam foci.

## Typography

Naira sign prints as NGN because the text font has no naira glyph. Long dashes print
as short. Exponents are set as mathematics. Nothing else is normalised, and no
commentary about these choices appears in the document.

## The v2 record this edition replaces

- Comments named `slides`, `deck`, `hypothetical`, `supplement`, `adapted`,
  `editor`, `generated`, `omitted` and `placeholder`: zero occurrences required in
  the rendered text.
- The definition in v2 now reads, verbatim from the deck, under Definition 1.1.1:
  Engineering economics is the application of economic principles and quantitative analysis to the evaluation of costs and benefits associated with feasible engineering alternatives.
- The v2 PDF had 0 pages against 81 slides.

## Build and check

```sh
python3 scripts/build_source_faithful.py
futia check GET303_Engineering_Economics.tex
python3 scripts/check_source_coverage.py
python3 scripts/check_printed_values.py GET303_Engineering_Economics.pdf
python3 scripts/check_figures.py GET303_Engineering_Economics.pdf
```

The published artifact is `GET303_Engineering_Economics.pdf`, version 2.0.0, SHA-256
`f941a2407a608ce075ffef038e798688f372bb5e2065b5b47e0545e0b24eb552`.

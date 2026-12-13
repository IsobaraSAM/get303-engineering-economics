# GET 303 Engineering Economics

A study document that reproduces the 81-slide course deck for GET 303 Engineering Economics, slide by slide, in the lecturer's own wording, with plain-English notes kept separate from the source text.

[Read the study guide (PDF)](GET303_Engineering_Economics.pdf) · [Editable LaTeX source](GET303_Engineering_Economics.tex)

## What is inside

- 60 A4 pages. The page count is whatever the material needs; nothing was cut to fit a target.
- One numbered section per slide, all 81 slides in deck order, each titled with the slide's own title.
- Thirteen chapters, one per teaching week. Each opens with what the week covers, how it follows the previous week, and what its exam focus demands, and closes with that week's targets.
- The deck's label headings kept as subheadings, verbatim: DEFINITION, AREAS OF APPLICATION, BASIS OF ECONOMIC COMPARISON, CORE RELATIONSHIP, DATA AND ASSUMPTIONS, EVIDENCE / DATA, CASE STUDY, INTERPRETATION AND USE, and the rest.
- Numbered steps with their sub-lines, real bullet lists, and the deck's eight tables rebuilt cell for cell.
- The 13 course charts as the original images from the deck, not redrawings.
- The 52 model questions with their marks, plus the deck's own marking guidance.
- Plain-English notes labelled In plain terms, placed after the source text, adding no numbers or examples the slide does not contain.

## Rebuild and check

With Tectonic and Python 3 installed, run these from the repository root. The first Tectonic build may fetch fonts and packages from its standard bundle.

```sh
python3 scripts/build_from_text.py
tectonic -X compile --keep-logs GET303_Engineering_Economics.tex
python3 scripts/check_coverage_v3.py
python3 scripts/check_source_coverage.py
python3 scripts/check_printed_values.py GET303_Engineering_Economics.pdf
python3 scripts/check_figures.py GET303_Engineering_Economics.pdf
```

`build_from_text.py` parses `source_slides.txt` and writes the LaTeX. The checks report:

- coverage: 81 slides marked, 889 items checked, 0 missing (182 label headings, 107 step lines, 548 paragraphs, 52 questions)
- source coverage: 81 slides, 722 paragraphs, none absent
- printed values: all 36 numbers the deck gives are printed
- figures: all 13 charts embedded at their original pixel dimensions

The PDF in this repository is the built artifact, so it can be read without rebuilding the source. `verify_answers.py` is a leftover from v1 and is not part of these checks.

## Source and scope

Written for the GET 303 Engineering Economics course at the Federal University of Technology, Ikot Abasi, 2026/2027. `source_slides.txt` is the authority for wording, order, labels and questions. Definitions, examples and charts follow the course lecture deck; the plain-English notes and the layout are the editor's. The practice questions are the course's model questions, not a past examination paper. Costs, rates and other numerical inputs in the cases are hypothetical teaching values.

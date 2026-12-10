# GET 303 Engineering Economics

A study guide covering all 13 weeks of GET 303, with worked examples and answers to the 52 model questions in the course slides.

[Read the study guide (PDF)](GET303_Engineering_Economics.pdf) · [Editable LaTeX source](GET303_Engineering_Economics.tex)

## What is inside

- 41 A4 pages, with 16 diagrams and charts.
- Worked calculations on interest, present value, investment appraisal, break-even, payback, depreciation, and inflation.
- Formula and unit reference on printed page 30. Model questions and answers begin on printed page 32.

## Rebuild and check

With Tectonic and Python 3 installed, run these from the repository root. The first Tectonic build may fetch fonts and packages from its standard bundle.

```sh
tectonic -X compile --keep-logs GET303_Engineering_Economics.tex
python3 verify_answers.py
```

The arithmetic audit checks that all 52 model questions are represented and recalculates 56 numerical results. The v1.0.0 PDF passed the FUTIA build check, and its 16 figures were inspected in the rendered pages. The PDF is ready to read without building the source.

## Source and scope

Based on the GET 303 Engineering Economics lecture deck for the Federal University of Technology, Ikot Abasi, 2026/2027. The deck is not included. These are unofficial study notes. The practice questions are model questions from the slides, not a past examination paper. Costs, rates and other numerical inputs in the cases are hypothetical.

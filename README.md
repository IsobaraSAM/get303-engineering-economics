# GET 303 Engineering Economics

A study guide covering all 13 weeks of GET 303, with worked examples and answers to the 52 model questions.

[Read the study guide (PDF)](GET303_Engineering_Economics.pdf) · [Editable LaTeX source](GET303_Engineering_Economics.tex)

## What is inside

- 41 A4 pages, with 16 figures and charts.
- The lecturer's definitions and application lists in their own wording, with plain-English explanations kept separate.
- Worked calculations on interest, present value, investment appraisal, break-even, payback, depreciation, and inflation.
- The original course charts, reproduced from the deck rather than redrawn.
- Formula and unit reference, then the 52 model questions with worked answers.

## Rebuild and check

With Tectonic and Python 3 installed, run these from the repository root. The first Tectonic build may fetch fonts and packages from its standard bundle.

```sh
tectonic -X compile --keep-logs GET303_Engineering_Economics.tex
python3 verify_answers.py
```

The arithmetic audit checks that all 52 model questions are represented and recalculates 56 numerical results. The PDF in this repository passed the build check, and its figures were inspected in the rendered pages. The PDF is ready to read without building the source.

## Source and scope

Written for the GET 303 Engineering Economics course at the Federal University of Technology, Ikot Abasi, 2026/2027. Definitions, examples and charts follow the course lecture deck; explanations and layout are the editor's. The practice questions are the course's model questions, not a past examination paper. Costs, rates and other numerical inputs in the cases are hypothetical teaching values.
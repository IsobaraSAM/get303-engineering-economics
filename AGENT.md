# AGENT.md — read this before touching GET 303

Written at the end of the session that rebuilt the document. Everything below is
evidence-backed; where something is unproven it says so.

## What this project is

A study document for GET 303 Engineering Economics, Federal University of
Technology Ikot Abasi, 2026/2027, 300 level. The course deck is 81 slides; the
document reproduces it in the deck's own order, wording and structure, with
plain-English notes kept separate and the course's model questions at the end of
each week.

Repository: `https://github.com/IsobaraSAM/get303-engineering-economics`
Working copy: `/var/minis/workspace/get303-public-v1`

## The single rule that caused every failure so far

Length must never decide content. v2 was cut to 41 pages; to fit, slides were
merged, label headings dropped, tables flattened into prose, numbered steps
dissolved and questions shortened. A text comparison found **586 source items
missing across all 81 slides**. The owner rejected it, correctly.

v3 therefore has no page target. It is 60 pages because the material needs 60.
If a future edit shortens anything to fit a page count, that edit is wrong.

## Current state (verified this session)

- Branch `revision/source-fidelity`, commit `e779e35`, not yet pushed.
- PDF: 60 pages, gate clean, 13 original charts embedded.
- `scripts/check_coverage_v3.py`: 81 slides marked, 889 items checked, **0
  missing** (182 label headings, 107 step lines, 548 text paragraphs, 52
  questions).
- `scripts/check_printed_values.py`: all 36 deck values printed.
- `scripts/check_figures.py`: all 13 charts embedded at source pixel dimensions.
- Published history: `v1.0.0` = `c0b4ede` (41 pages, rejected for fidelity),
  `v2.0.0` = `6b86f7e` (41 pages, rejected as incoherent). Neither is a model to
  copy.

## Sources of truth

- `source_slides.txt` in the repo: the deck, slide by slide, with speaker notes.
  Deck SHA-256 `2243b2b98cdafacf64dd5ec0c63fb5380045229641c2bb8e300b16d5409b25dd`.
- `/var/minis/shared/projects/get303/source/`: sealed snapshot, `slides.json`,
  `charts/` (13 original PNGs), `CHART_LABELS.md`, `manifest.json`.
- `/var/minis/shared/projects/get303/renders/`: 81 page renders plus
  `deck-render.pdf`, sealed, made on the Box with LibreOffice 24.2.7.2.
- The v1 PDF split into page files exists as evidence of what v1 said. Never a
  source for the document.

## How the build works

`scripts/build_from_text.py` parses `source_slides.txt` and emits the LaTeX:

- one `\section` per slide, titled with the deck's title, marked `Slide N`;
- capitalised paragraphs become `\srclabel` subheadings, verbatim;
- bare numbers plus following lines become an ordered list, with the gloss on a
  second line;
- a lone bullet plus the next sentence becomes one list item;
- eight known tables are rebuilt from their cells, row counts fixed (3, 14, 17,
  21, 45, 60, 75, 78);
- the 13 chart slides embed `figures/source/slide-NN.png`;
- week openers come from the `WEEKS` dict: what the week covers, how it follows
  the previous week, what its exam focus demands;
- week ends gather that week's exam-focus lines and the "what you must be able to
  do" line.

Commands, in this order:

```sh
cd /var/minis/workspace/get303-public-v1
python3 scripts/build_from_text.py
futia check GET303_Engineering_Economics.tex
python3 scripts/check_coverage_v3.py
python3 scripts/check_printed_values.py GET303_Engineering_Economics.pdf
python3 scripts/check_figures.py GET303_Engineering_Economics.pdf
```

Expected: `wrote ...`; `PASS` with 60 pages and 13 figures; `0 missing`; `all 36`
values; `PASS` charts.

## Traps that cost time, so they do not cost it again

- **Push rejection:** `GH_TOKEN` has Contents and Pull requests write only, no
  Workflows. Any push containing `.github/workflows/futia.yml` is refused by
  GitHub. Keep that file out of publish branches; it stays on the local revision
  branch. Adding it later needs a token with Workflows read/write or a web
  commit.
- **Slide-number filter:** a bare number equal to the slide's number is the page
  furniture, but slides 1–9 also use zero-padded step numbers (`01`–`05`). The
  first fix deleted step 05 on slide 5. The generator now drops only the first
  matching number within the first nine lines.
- **mktemp** fails with "Invalid argument" in this sandbox; use explicit
  `/tmp/name` paths.
- **Tectonic** needs `--outdir` to exist; `mkdir -p build` first. `futia check`
  handles this itself.
- **Shell wedging:** one serialised channel. Long jobs use `nohup` plus a log
  poll, never a foreground call that can hit the tool timeout.
- **Local LibreOffice cannot install** (two attempts failed writing large
  libraries under PRoot). Rendering needs the Box, which is hibernated.
- **Credentials:** never write a token, key or password to any file in this
  repo. The GitHub token lives only in the nanoMuse environment as `GH_TOKEN`;
  refer to the name, never the value. This file deliberately contains none.

## Content rules, non-negotiable

1. Source sentences are reproduced, not paraphrased. Definitions especially.
2. Label headings, numbered steps, bullets, tables and questions survive as
   themselves.
3. Plain-English notes come after the source text, labelled `In plain terms`,
   and add no numbers, examples or claims the slide does not contain.
4. Charts are the original images, never redrawn.
5. No commentary about the document's production anywhere in the PDF: no deck,
   slide, source, supplement, adapted, hypothetical, editor, generated, omitted
   or placeholder. The render scan must stay at zero.
6. Typographic normalisations only: naira as NGN, long dashes as short,
   exponents as mathematics.

## Open items

- Week targets repeat the week's exam-focus lines at the end of the chapter, by
  design. If the owner calls that duplication, remove the targets section rather
  than the exam focus.
- The 52 worked answers from v1 were not carried into v3. The deck supplies
  marking guidance, which is reproduced. Restoring long answers needs its own
  verification pass.
- `.github/workflows/futia.yml` is still uncommitted on the remote.
- The owner reads sample pages before any release. Do not merge without that.

## Session record

Chronology, condensed, with outcomes:

1. Audited the repo and the v1 PDF; proved the v1 checker passes a deliberately
   wrong answer.
2. Sealed deck and PDF snapshots, wrote extraction and manifest tools, 12 tests.
3. Installed actionlint; LibreOffice install failed twice.
4. Rendered 81 slide pages on the Box; sealed the render set; hibernated the Box.
5. Published v2.0.0 (41 pages). Owner rejected it as incoherent, not verbatim,
   wrongly headlined.
6. Compared deck text against the PDF: 586 items missing. Root cause: page-count
   driven summarising.
7. Wrote `docs/STRUCTURE.md`, `RUN.md`, imported `source_slides.txt`.
8. Wrote `scripts/build_from_text.py`; fixed step-loss, label breaks, heading
   case, note labels, table row counts; built 60 pages.
9. Coverage checker went from 35 apparent misses to 0 after fixing the
   slide-number filter and switching to token coverage.
10. Committed `e779e35`; not pushed.

## What the next agent should do first

Read `RUN.md` and `docs/STRUCTURE.md`, run the five commands above, confirm 60
pages and 0 missing, then open the PDF at week 1 and read pages 5 to 12. If the
owner approves those pages, publish the branch and open the PR. Nothing else is
authorised without the owner's word.
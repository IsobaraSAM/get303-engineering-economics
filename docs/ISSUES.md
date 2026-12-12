# Issue register

Severity: S1 breaks correctness, S2 weakens verification, S3 process risk.
Status: open, mitigated, closed. Every issue names the evidence and the stage
that closes it.

| ID | Sev | Issue | Evidence | Closes at |
|---|---|---|---|---|
| I-01 | S1 | v1 replaces the lecturer's definition with a new formulation | `GET303_Engineering_Economics.tex:166` against deck slide 2 | Stage 1 ledger, Stage 3 |
| I-02 | S1 | Application list flattened; the stage table loses its separate cost and value column | Slide 3; v1 page 3 table | Stage 1, Stage 3 |
| I-03 | S1 | The NGN 3 million resource-allocation example lost its amount | Slide 4; v1 page 3 | Stage 1, Stage 3 |
| I-04 | S1 | Slide 8 frontier redrawn: endpoints, shape and added C and D labels changed | `figures/frontier.png` vs `charts/slide-08.png` | Stage 3 figure replacement |
| I-05 | S1 | Two numeric cases never present in the deck (replacement, power supply) | tex lines 670 and 766 | Owner decision, then Stage 3 |
| I-06 | S1 | The answer checker recalculates its own hardcoded expectations and never reads the printed PDF | A wrong printed compound amount still reported 56 PASS | Stage 2 values registry |
| I-07 | S1 | The README still instructs the broken `verify_answers.py` as the repo's check | `README.md:19` | Stage 2 |
| I-08 | S1 | v1's redrawn charts are still the figures the document embeds | `figures/*.png` tracked; tex includes them | Stage 3 |
| I-09 | S2 | The sealed deck snapshot contains the extractor itself and my chart-label transcription | `source/manifest.json` lists `extract.py` and `CHART_LABELS.md` | Stage 1 reseal |
| I-10 | S2 | CI never ran on GitHub; it is proven only by local actionlint and a local build | no push, no run history | Stage 1 first push of the branch |
| I-11 | S2 | In CI, four of twelve tests skip because they need device-only paths | `tests/test_futia.py` skip conditions | Stage 1 fixtures |
| I-12 | S2 | No check exists yet for formula fidelity, question preservation or printed numerals | no such scripts | Stages 2 and 4 |
| I-13 | S2 | Reproducibility not proven: no pinned build manifest, no determinism test | no build manifest | Stage 4 |
| I-14 | S2 | Deck page renders unavailable, so reading order cannot be checked independently | LibreOffice install incomplete | Stage 1 render decision |
| I-15 | S3 | Verbatim lecturer text in a public repo is a licensing and consent question | public repo since v1.0.0 | Owner decision |
| I-16 | S3 | One long branch, no per-stage tags, so rollback is coarse | single branch, one tag | Stage 1 tagging |
| I-17 | S3 | "Plain English" has no rule preventing new claims or new numbers in explanations | no lint | Stage 2 |

## Owner decisions outstanding

D-1 Publication model for the faithful revision: public, private, or public
with permission and attribution. Blocks Stage 5 publication only.
D-2 Keep the two invented numeric cases as a clearly labelled appendix, or
remove them entirely.
D-3 Approve a short Box wake (small credit spend) if the local renderer retry
fails.
D-4 Approve the pull request to `main` at the end. Decided 2026-12-12: author
merged PR once every acceptance criterion in `docs/LEDGER.md` passes.

## Updates

2026-12-12. Owner decisions: publish the verbatim revision publicly, keep the
two invented cases as a labelled appendix, and use the Box for renders.
I-14 is mitigated: all 81 slide pages are rendered, sealed and checked against
extraction. The renders live in
`/var/minis/shared/projects/get303/renders/` with `deck-render.pdf` and
`pages/page-01.png` to `page-81.png`.

New issue I-18, S2: OCR token diff against extracted text varies with slide
design. Slide 8 scored 0.969, slide 2 scored 0.858 because white text on the
dark panel is harder for Tesseract. The oracle needs a per-slide threshold or a
panel-aware crop, otherwise it will report false omissions.

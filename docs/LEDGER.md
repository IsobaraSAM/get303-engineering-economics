# Completion ledger

Status vocabulary, applied per claim rather than per project:
verified (checked by a command or a person who did not write it),
reported (done, not independently checked), partial, not started.

## Current position

Branch `revision/source-fidelity` at `d0209cf`. `main` and `v1.0.0` remain at
`c0b4ede`, confirmed against the remote. Nothing has been pushed.

| Area | Status | Evidence |
|---|---|---|
| Branch isolation from main and the tag | verified | refs local and remote |
| v1 public repository and PDF | verified | `git ls-remote`, public PDF hash matched earlier |
| Deck text extraction, 81 slides | verified | extractor run, 1437 runs matched to the XML, 13 charts byte-matched |
| PDF extraction, 41 pages | verified | sealed snapshot, `check` passes, tamper tests fail |
| Extract and manifest tools | verified | 12 tests including six negative controls |
| CI workflow definition | verified as a definition | `actionlint` clean, local build 41 pages |
| CI workflow as a service | not started | never executed on GitHub |
| Sealed deck snapshot integrity | partial | seal includes the tool and my transcription, see I-09 |
| Renderer for slide pages | not started | LibreOffice retry in progress, Box hibernated |
| Revised document content | not started | no page written, by design |
| Values registry, coverage check, figure check, question check | not started | see I-06, I-12 |
| Independent review pass | not started | no reviewer model run yet |

## Acceptance criteria for the finished document

A green compile is not acceptance. All of these must hold, and each names the
command or person that proves it.

1. Coverage. Every item extracted from the 81 slides appears in
   `source-map.json` with a disposition of preserved, explained, or omitted
   with a reason. The coverage check exits non zero on any unaccounted item.
2. Definitions. Every defined term keeps the lecturer's sentence verbatim,
   with the plain-English layer in a separate environment. An independent
   reviewer, given the source slide and the document section but not the
   author's notes, records no loss of a defining condition.
3. Numbers. Every number printed in the PDF is either present in the source
   slides or produced by the values registry. Zero unregistered numerals. A
   seeded defect (changing a printed result) makes the check fail.
4. Figures. All 13 charts are embedded from the original PNGs and their
   embedded image hashes match the source hashes. No redrawn chart is
   presented as an original.
5. Questions. All 52 model questions appear with their marks and answers,
   wording unchanged apart from typographic normalisation, checked by the
   question ledger.
6. Formulas. Every formula in the deck appears in the formula registry and in
   the PDF with the same symbols, subscripts and units.
7. Build. A clean clone builds with the pinned toolchain, page count and
   extracted text are recorded, and the build manifest matches.
8. Review. Machine checks pass, then an independent reviewer pass, then the
   owner reads the full PDF. Approval is recorded in `gates/` with a name and
   a date before any pull request.

## Standing authorization

Allowed without asking: reading anything, running tests and builds, adding
checks, editing documents and scripts on the revision branch, local commits,
creating tags for approved stages, writing reports.

Requires the owner: pushing, opening a pull request, touching `main` or a
release, deleting source or v1 artifacts, spending Box credits, any decision
that changes what gets published, and any content question the slides leave
genuinely ambiguous.

## Stage log

Stage 1 is next. Entries are appended as stages close, with the commit, the
check that passed, and anything still open.

2026-12-12, Stage 0 closed. Owner decisions recorded in `docs/ISSUES.md`:
public verbatim revision, appendix for the two invented cases, Box renders,
merge on passing acceptance. Box `main` woke, converted the deck with
LibreOffice 24.2.7.2, and the 81-page PDF was rendered to 81 PNGs and sealed
as an 82-file snapshot with the deck's own SHA-256 as its source fingerprint.
Spot checks: slide 2 and slide 8 match the deck, including the frontier curve
ending near 4 pump installations with only A and B marked. This closes I-14
and gives the coverage checker a source of truth independent of the extractor.
Box hibernated after the render. Nothing pushed.

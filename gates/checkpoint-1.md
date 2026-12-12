# Checkpoint 1: source extraction

status: awaiting-approval
approved-by:
approved-at:
revision: revision/source-fidelity
base: v1.0.0 (c0b4ede)

## What was extracted

- Deck text reference: 81 slides, 1437 slide text runs, 79 slides with
  speaker notes, 13 original embedded charts. Sealed with a SHA-256 manifest.
- PDF extraction: the published v1 PDF, 41 pages, every page kept as a raw
  text file, three genuine page previews, review flags on 39 pages.

## What the owner is asked to check

- Open `SLIDES.txt`, pick any slide and confirm the wording matches the deck.
- Open a preview page and compare it with the source page.
- Confirm the flagged categories are the ones that should be looked at first.

## Known limits

- The deck could not be rendered to page images on this device: the local
  LibreOffice install is incomplete, so slide previews are limited to the 13
  original chart images. PDF page previews are real renders.
- Text extraction cannot recover a figure's contents, a scanned page or a
  formula's layout. Those are flagged, not silently dropped.

## Approval

Nothing past this checkpoint runs until the owner says GO. Add the approval
name and date above when it is given.

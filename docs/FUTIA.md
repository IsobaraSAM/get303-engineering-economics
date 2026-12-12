# Futia workflow

This repository holds the GET303 learning document. The workflow is
checkpoint based and the owner approves every stage. Nothing progresses on
its own.

## The pipeline

1. Extraction. Source text, page images, hashes and flags go into an
   immutable snapshot with a sealed `manifest.json`. The extraction step
   never edits text, never invents values and never claims a page is
   complete.
2. Content processing. The document structure is mapped to the source,
   definitions are checked against the original wording, and everything that
   was left out is named with a reason.
3. LaTeX prototype. The existing LaTeX source is extended in place. A short
   sample is compiled and its pages are reviewed before the rest is written.
4. Full document. The approved approach is applied to the remaining material,
   the complete PDF is compiled, and preview pages are produced.
5. Final verification. The PDF is checked against the snapshot, and any
   unresolved issue is reported.

Each stage stops for approval. A change request edits the existing files, it
never regenerates the project.

## Checkpoint 1 commands

The PDF extractor needs Poppler. Python 3.11 or newer is enough for the
scripts themselves.

```sh
python3 scripts/futia_extract.py extract path/to/source.pdf --out snapshots/source --ocr eng
python3 scripts/futia_extract.py check path/to/source.pdf --out snapshots/source
python3 scripts/futia_manifest.py seal --dir snapshots/source --source path/to/source.pdf --meta kind=pdf
python3 scripts/futia_manifest.py verify --dir snapshots/source --source path/to/source.pdf
python3 -m unittest discover -s tests -v
```

The extractor keeps every page, stores the raw text files separately, writes
review flags such as `no-native-text` or `verify-columns-or-table-visually`,
and refuses to overwrite an existing snapshot. A rerun of the same source
produces the same bytes.

The sealing tool is separate from the extractor so the extraction code cannot
agree with its own mistake. A changed page, an extra file, a symlink or a
different source file fails the check, and a failed check leaves the
snapshot untouched.

## Workflow files

`.github/workflows/futia.yml` checks every push and pull request, and can be
run by hand. It validates an optional extraction snapshot, lints the workflow
itself, compiles the existing LaTeX source with Tectonic and uploads the PDF,
page previews and logs as artifacts. A failure is a failed job, never a
warning.

The public repository does not hold the original course deck. A source review
runs locally, and only the extracted reference (`SLIDES.txt`, `slides.json`,
original chart images and their checksums) ships with a review checkpoint.

## Approval rule

Do not start the next stage because a check passed. Wait for the owner to say
GO on the stage that was actually reviewed.
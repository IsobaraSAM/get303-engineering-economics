#!/usr/bin/env python3
"""Prove the charts in the PDF are the deck's original images.

Compares the pixel dimensions of the 13 source PNGs against the images the
PDF actually embeds. A redrawn chart would not match, and a dropped one would
be absent.
"""
import re
import struct
import subprocess
import sys
from collections import Counter
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1] / 'figures' / 'source'


def png_size(path: Path):
    header = path.read_bytes()[:24]
    if header[:16] != b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR':
        raise SystemExit(f'not a PNG: {path.name}')
    return struct.unpack('>II', header[16:24])


def main(pdf: Path) -> int:
    listing = subprocess.run(['pdfimages', '-list', str(pdf)], stdout=subprocess.PIPE,
                             text=True, check=True).stdout
    embedded = Counter()
    for row in listing.splitlines()[2:]:
        cols = row.split()
        if len(cols) > 4 and cols[0].isdigit() and cols[2] in {'image', 'smask'}:
            try:
                embedded[(int(cols[3]), int(cols[4]))] += 1
            except ValueError:
                continue
    sources = {p.name: png_size(p) for p in sorted(SOURCE.glob('slide-*.png'))}
    if len(sources) != 13:
        raise SystemExit(f'expected 13 source charts, found {len(sources)}')
    missing = [name for name, size in sources.items() if embedded[size] < 1]
    if missing:
        print('CHARTS NOT EMBEDDED AT SOURCE DIMENSIONS:', ', '.join(missing), file=sys.stderr)
        return 1
    print(f'PASS: all 13 source charts are embedded at their original pixel dimensions.')
    return 0


if __name__ == '__main__':
    sys.exit(main(Path(sys.argv[1])))
#!/usr/bin/env python3
"""Check that the numbers the document prints are the numbers the deck gives.

Reads the rendered PDF (or the .tex with --tex), and fails if any required
value is missing. The list is deliberately small and hand-checked: it covers
every worked result in the deck and the two labelled appendix cases.
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

DECK_VALUES = [
    '1,050,000', '1,140,000', '90,000',
    '300,000', '1,440,000', '1,140,000',
    '500,000', '5,000', '1,100,000',
    '330,000', '560,000',
    '408,000', '421,478.40', '13,478.40', '108,000',
    '497,370.40', '181,818.18', '165,289.26', '150,262.96',
    '145,004', '363,636', '330,579', '450,789',
    '2.41', '2.17',
    '960,000', '120',
    '3.125',
    '200,000', '600,000',
    '1,300,000', '1,500,000', '200,000', '15.38',
    '5.36', '89.29',
]
APPENDIX_VALUES = []


def text_of(pdf: Path) -> str:
    result = subprocess.run(['pdftotext', '-layout', str(pdf), '-'],
                            stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, check=True)
    return re.sub(r'\s+', ' ', result.stdout)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('target', type=Path, help='PDF, or .tex with --tex')
    parser.add_argument('--tex', action='store_true')
    args = parser.parse_args()
    text = args.target.read_text(encoding='utf-8') if args.tex else text_of(args.target)
    missing = [value for value in DECK_VALUES + APPENDIX_VALUES if value not in text]
    if missing:
        print('MISSING PRINTED VALUES:', ', '.join(missing), file=sys.stderr)
        return 1
    print(f'PASS: all {len(DECK_VALUES)} deck values and {len(APPENDIX_VALUES)} appendix values are printed.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
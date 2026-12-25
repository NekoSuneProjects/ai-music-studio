#!/usr/bin/env python3
"""Extract searchable text from a Suno conversation PDF, TXT or Markdown export."""
from pathlib import Path
import argparse


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('source', type=Path)
    ap.add_argument('--output', type=Path, required=True)
    args = ap.parse_args()
    if not args.source.is_file():
        ap.error(f'Input not found: {args.source}')
    suffix = args.source.suffix.lower()
    if suffix == '.pdf':
        try:
            import fitz
        except ImportError:
            ap.error('Install PDF support with: pip install pymupdf')
        doc = fitz.open(args.source)
        content = '\n\n'.join(f'=== PDF PAGE {i+1} ===\n{page.get_text(sort=True)}' for i,page in enumerate(doc))
    elif suffix in ('.txt', '.md'):
        content = args.source.read_text(encoding='utf-8-sig', errors='replace')
    else:
        ap.error('Supported formats: .pdf, .txt, .md')
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(content, encoding='utf-8')
    print(f'Imported {args.source.name} -> {args.output} ({len(content):,} characters)')

if __name__ == '__main__':
    main()

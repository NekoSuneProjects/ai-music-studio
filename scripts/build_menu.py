#!/usr/bin/env python3
"""Copy UNIVERSAL-PROMPT.md into menu.html. Run this after editing the prompt."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
START, END = '<script type="text/plain" id="rules">', '</script>'

rules = (ROOT / 'UNIVERSAL-PROMPT.md').read_text(encoding='utf-8').strip()
if '</script' in rules.lower():
    raise SystemExit('UNIVERSAL-PROMPT.md must not contain </script')
page = ROOT / 'menu.html'
before, rest = page.read_text(encoding='utf-8').split(START, 1)
page.write_text(before + START + '\n' + rules + '\n' + rest[rest.index(END):], encoding='utf-8')
print(f'menu.html updated ({len(rules):,} characters of rules)')

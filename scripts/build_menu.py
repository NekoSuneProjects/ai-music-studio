#!/usr/bin/env python3
"""Put the version number in UNIVERSAL-PROMPT.md, then copy that prompt into menu.html.

Run this after editing the prompt or VERSION.
"""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
START, END = '<script type="text/plain" id="rules">', '</script>'

version = (ROOT / 'VERSION').read_text(encoding='utf-8').strip()
prompt = ROOT / 'UNIVERSAL-PROMPT.md'
rules, found = re.subn(r'\(this is version [\d.]+\)', f'(this is version {version})', prompt.read_text(encoding='utf-8'))
if found != 1:
    raise SystemExit('UNIVERSAL-PROMPT.md needs one "(this is version X.Y.Z)"')
prompt.write_text(rules, encoding='utf-8')
rules = rules.strip()
if '</script' in rules.lower():
    raise SystemExit('UNIVERSAL-PROMPT.md must not contain </script')
page = ROOT / 'menu.html'
before, rest = page.read_text(encoding='utf-8').split(START, 1)
page.write_text(before + START + '\n' + rules + '\n' + rest[rest.index(END):], encoding='utf-8')
print(f'menu.html updated ({len(rules):,} characters of rules)')

#!/usr/bin/env python3
"""Check GitHub for a newer version of this skill. Nothing changes without "apply".

  python scripts/update.py                    check, unless the user said later or never
  python scripts/update.py check --force      check now, whatever they said before
  python scripts/update.py apply              update (only after the user says yes)
  python scripts/update.py later --days 7     ask again in 7 days
  python scripts/update.py never              stay on this version until the user asks

Your my/ and songs/ folders are never touched.
"""
from datetime import date, timedelta
from pathlib import Path, PurePosixPath
import argparse
import io
import json
import re
import shutil
import subprocess
import sys
import urllib.request
import zipfile

ROOT = Path(__file__).resolve().parent.parent
REPO = 'https://github.com/NekoSuneProjects/suno-music-studio'
RAW = 'https://raw.githubusercontent.com/NekoSuneProjects/suno-music-studio/main/'
ZIP = REPO + '/archive/refs/heads/main.zip'
CHOICE = ROOT / 'my' / 'update.json'
PRIVATE = {'my', 'songs', '.git'}


def fetch(url, timeout=8):
    with urllib.request.urlopen(url, timeout=timeout) as reply:
        return reply.read()


def number(text):
    match = re.fullmatch(r'\s*(\d+)\.(\d+)\.(\d+)\s*', text)
    if not match:
        raise ValueError(f'not a version number: {text[:40]!r}')
    return tuple(map(int, match.groups()))


def local_version():
    path = ROOT / 'VERSION'
    return path.read_text(encoding='utf-8').strip() if path.is_file() else '0.0.0'


def changes_since(changelog, version):
    lines, show = [], False
    for line in changelog.splitlines():
        heading = re.match(r'## (\d+\.\d+\.\d+)', line)
        if heading:
            show = number(heading.group(1)) > number(version)
        if show and line.strip():
            lines.append(line)
    return '\n'.join(lines)


def save_choice(choice):
    CHOICE.parent.mkdir(exist_ok=True)
    CHOICE.write_text(json.dumps(choice) + '\n', encoding='utf-8')


def check(force):
    if not force and CHOICE.is_file():
        try:
            until = json.loads(CHOICE.read_text(encoding='utf-8')).get('ask_after')
            if until == 'never':
                return print('SKIP: the user chose never. Only update when they ask.')
            if until and date.today() < date.fromisoformat(until):
                return print(f'SKIP: ask again on {until}.')
        except (ValueError, AttributeError, TypeError):
            pass  # unreadable choice: just check
    here = local_version()
    try:
        latest = fetch(RAW + 'VERSION').decode('utf-8').strip()
        if number(latest) <= number(here):
            return print(f'UP TO DATE: {here}')
        print(f'UPDATE AVAILABLE: {here} -> {latest}\n')
        print(changes_since(fetch(RAW + 'CHANGELOG.md').decode('utf-8'), here))
        print('\nAsk the user first: yes, later or never.')
    except (OSError, ValueError) as error:
        print(f'COULD NOT CHECK ({error}). Carry on with version {here}.')


def apply():
    here = local_version()
    if (ROOT / '.git').exists() and shutil.which('git'):
        done = subprocess.run(['git', '-C', str(ROOT), 'pull', '--ff-only', REPO, 'main'],
                              capture_output=True, text=True, encoding='utf-8', errors='replace')
        if done.returncode:
            sys.exit('NOT UPDATED: git could not pull. Your own edits may be in the way, and nothing was '
                     f'overwritten.\n{done.stderr.strip()}')
    else:
        try:
            archive = zipfile.ZipFile(io.BytesIO(fetch(ZIP, 60)))
        except (OSError, zipfile.BadZipFile) as error:
            sys.exit(f'NOT UPDATED: download failed ({error}).')
        files = {}
        for item in archive.infolist():
            path = PurePosixPath(*PurePosixPath(item.filename).parts[1:])
            if item.is_dir() or not path.parts:
                continue
            if '..' in path.parts or path.is_absolute() or ':' in str(path) or '\\' in str(path):
                sys.exit(f'NOT UPDATED: unsafe file name in the download: {item.filename}')
            if path.parts[0].lower() not in PRIVATE:
                files[path] = archive.read(item)
        backup = ROOT / 'my' / 'backups' / f'{here}-{date.today()}'
        saved = False
        # VERSION goes last, so an interrupted update is offered again.
        for path, content in sorted(files.items(), key=lambda f: str(f[0]) == 'VERSION'):
            target = ROOT / path
            if target.is_file():
                if target.read_bytes() == content:
                    continue
                keep = backup / path
                if not keep.exists():
                    keep.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(target, keep)
                    saved = True
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(content)
        if saved:
            print(f'Old files were kept in {backup}')
    CHOICE.unlink(missing_ok=True)
    print(f'UPDATED: {here} -> {local_version()}. Read SKILL.md again before you continue.')


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding='utf-8', errors='replace')
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('action', nargs='?', default='check', choices=['check', 'apply', 'later', 'never'])
    ap.add_argument('--force', action='store_true', help='check even if the user said later or never')
    ap.add_argument('--days', type=int, default=7, help='days to wait with "later" (default 7)')
    args = ap.parse_args()
    if args.action == 'check':
        check(args.force)
    elif args.action == 'apply':
        apply()
    elif args.action == 'never':
        save_choice({'ask_after': 'never'})
        print(f'Staying on {local_version()} until the user asks to update.')
    else:
        if not 1 <= args.days <= 3650:
            ap.error('--days must be between 1 and 3650')
        until = date.today() + timedelta(days=args.days)
        save_choice({'ask_after': until.isoformat()})
        print(f'Will ask again on {until}.')


if __name__ == '__main__':
    main()

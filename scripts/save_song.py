#!/usr/bin/env python3
"""Save an AI song bundle as a folder of text files, or check a saved song.

  python scripts/save_song.py --clipboard          copy the AI's reply first
  python scripts/save_song.py reply.txt
  python scripts/save_song.py --check songs/my-song

Both also write music-prompt.txt, one combined prompt for any other music AI.
"""
from pathlib import Path
import argparse
import json
import re
import sys
import unicodedata

ROOT = Path(__file__).resolve().parent.parent
FILES = [
    'title.txt', 'style.txt', 'exclude.txt', 'settings.txt', 'lyrics.txt',
    'youtube-title.txt', 'youtube-description.txt', 'youtube-tags.txt',
    'thumbnail-prompt.txt', 'background-prompt.txt', 'cover-prompt.txt', 'song.json',
]
OPTIONAL = ['video-prompt.txt', 'pack.txt']
# A pack keeps every track in pack.txt, so it has no single style or lyrics file.
SONG_ONLY = ['style.txt', 'exclude.txt', 'settings.txt', 'lyrics.txt']
# Most a lyrics box accepts, where the maker says so.
LYRIC_LIMITS = {'suno': 5000, 'minimax': 3500, 'constants': 5000}
# These only make instrumentals, so a song for them has no lyrics.
NO_SINGING = ('stable audio', 'aiva', 'soundraw')
REQUIRED = ['title.txt', 'song.json'] + SONG_ONLY
SECTION = re.compile(r'\[(intro|verse|pre|post|chorus|hook|bridge|break|build|drop|fake|final|instrumental|solo|outro|end)', re.I)
MARKER = re.compile(r'^\s*=== (?:FILE: (.+?)|END) ===\s*$')


def parse(text):
    found, name = {}, None
    for line in text.splitlines():
        match = MARKER.match(line)
        if match:
            name = match.group(1)
            if name is not None:
                if name not in FILES + OPTIONAL:
                    sys.exit(f'Unexpected file name in bundle: {name}')
                if name in found:
                    sys.exit(f'{name} appears twice. Copy one song at a time.')
                found[name] = []
        elif name and not line.lstrip().startswith('```'):
            found[name].append(line.rstrip())
    return {key: '\n'.join(lines).strip() for key, lines in found.items()}


def slugify(title):
    text = unicodedata.normalize('NFKC', title).lower().replace("'", '').replace('’', '')
    return re.sub(r'[\W_]+', '-', text).strip('-')[:60].strip('-') or 'song'


def new_folder(base, slug):
    folder, version = base / slug, 2
    while folder.exists():
        folder, version = base / f'{slug}-v{version}', version + 1
    folder.mkdir(parents=True)
    return folder


def write_music_prompt(folder, data):
    lyrics = re.sub(r'\n*^\s*\[end\]\s*$', '', data['lyrics.txt'], flags=re.I | re.M)
    parts = [data['style.txt'], f"Avoid: {data['exclude.txt']}" if data['exclude.txt'] else '',
             f'Lyrics:\n{lyrics}' if lyrics else '']
    (folder / 'music-prompt.txt').write_text('\n\n'.join(filter(None, parts)) + '\n', encoding='utf-8')


def check(folder):
    data, problems = {}, []
    pack = (folder / 'pack.txt').is_file()
    for name in FILES:
        path = folder / name
        data[name] = path.read_text(encoding='utf-8-sig').strip() if path.is_file() else ''
    free = bool(re.search(r'"(?:suno_)?plan"\s*:\s*"free"', data['song.json'], re.I))
    platform = 'suno'
    if data['song.json']:
        try:
            details = json.loads(data['song.json'])
            platform = str(details.get('platform') or 'suno').lower()
        except (ValueError, AttributeError) as error:
            problems.append(f'song.json is not a valid JSON object: {error}')
    on_suno = 'suno' in platform
    for name in FILES:
        path = folder / name
        if name == 'lyrics.txt' and any(tool in platform for tool in NO_SINGING):
            continue
        # Suno Free and many other music AIs have no exclude box.
        if name == 'exclude.txt' and (free or not on_suno):
            continue
        if not data[name] and not (pack and name in SONG_ONLY):
            if name in REQUIRED or path.is_file():
                problems.append(f'{name} is missing or empty')
            else:
                print(f'NOTE: no {name}; fine if you chose to skip it')

    if not pack:
        write_music_prompt(folder, data)
    paid = re.findall(r'max mode|weirdness|style influence|personali[sz]e|persona\b|v6\.1', data['settings.txt'], re.I)
    if not on_suno and paid:
        problems.append(f"settings.txt lists {', '.join(sorted(set(map(str.lower, paid))))}, which only Suno has")
    if on_suno and free and paid:
        problems.append(f"settings.txt lists {', '.join(sorted(set(map(str.lower, paid))))}, which Suno Free doesn't have")
    if on_suno and free and data['exclude.txt']:
        problems.append('exclude.txt is filled in, but Suno Free has no Exclude box; describe what you do want in style.txt')

    lyrics = data['lyrics.txt']
    if lyrics:
        for tool, limit in LYRIC_LIMITS.items():
            if tool in platform and len(lyrics) > limit:
                problems.append(f'lyrics.txt has {len(lyrics)} characters; {platform} allows {limit}')
        ends = lyrics.splitlines()[-1].strip().lower() == '[end]'
        if on_suno and not ends:
            problems.append('lyrics.txt does not finish with [End]')
        if not on_suno and ends:
            problems.append('lyrics.txt finishes with [End]; remove it, because only Suno needs it')
        section = ''
        for number, line in enumerate(lyrics.splitlines(), 1):
            line = line.strip()
            if line.startswith('['):
                if not SECTION.match(line):
                    continue  # a production cue such as [half-time, heavy bass]
                section = line.strip('[]').split(':')[0].strip().lower()
            elif line:
                if re.search(r'\d', line):
                    problems.append(f'lyrics.txt line {number} has digits; write them as words')
                if section in ('intro', 'instrumental'):
                    problems.append(f'lyrics.txt line {number} has words under [{section.title()}]')
    if re.search(r'\bno \w+', data['style.txt'], re.I):
        problems.append('style.txt has a "no X" phrase; move it to exclude.txt')
    if len(data['youtube-title.txt']) > 100:
        problems.append('youtube-title.txt is over 100 characters')
    # YouTube also counts quotation marks around any tag that contains a space.
    tags = [t.strip() for t in data['youtube-tags.txt'].split(',') if t.strip()]
    size = sum(len(t) + (2 if ' ' in t else 0) for t in tags) + max(len(tags) - 1, 0)
    if size > 500:
        problems.append(f'youtube-tags.txt counts as {size} characters; the limit is 500')
    description = data['youtube-description.txt']
    if len(description.encode('utf-8')) > 5000:
        problems.append('youtube-description.txt is over 5000 bytes')
    if re.search(r'[<>]', description + data['youtube-title.txt']):
        problems.append('YouTube text contains < or >, which YouTube rejects')
    for problem in problems:
        print(f'FIX: {problem}')
    for stem in ('thumbnail', 'background', 'cover'):
        if data[f'{stem}-prompt.txt'] and not any((folder / f'{stem}{ext}').is_file() for ext in ('.jpg', '.jpeg', '.png', '.webp')):
            print(f'TO DO: no {stem} image yet; use {stem}-prompt.txt')
    if not problems:
        print('Text files OK')
    return not problems


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding='utf-8', errors='replace')
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('source', type=Path, nargs='?', help='text file with the AI reply')
    ap.add_argument('--clipboard', action='store_true', help='read the AI reply from the clipboard')
    ap.add_argument('--check', type=Path, metavar='FOLDER', help='check a saved song folder')
    ap.add_argument('--songs', type=Path, default=ROOT / 'songs', help='where song folders go')
    args = ap.parse_args()
    if sum(map(bool, (args.source, args.clipboard, args.check))) != 1:
        ap.error('Give one of: a text file, --clipboard, or --check FOLDER')

    if args.check:
        if not args.check.is_dir():
            ap.error(f'Folder not found: {args.check}')
        sys.exit(0 if check(args.check) else 1)

    if args.clipboard:
        import tkinter
        window = tkinter.Tk()
        window.withdraw()
        try:
            text = window.clipboard_get()
        except tkinter.TclError:
            ap.error('The clipboard has no text')
        finally:
            window.destroy()
    else:
        if not args.source.is_file():
            ap.error(f'File not found: {args.source}')
        text = args.source.read_text(encoding='utf-8-sig')

    files = parse(text)
    if not files.get('title.txt') or not any(files.get(name) for name in ('lyrics.txt', 'style.txt', 'pack.txt')):
        sys.exit('No song bundle found. It needs at least title.txt and lyrics.txt, style.txt or pack.txt sections.')
    folder = new_folder(args.songs, slugify(files['title.txt']))
    for name, content in files.items():
        (folder / name).write_text(content + '\n', encoding='utf-8')
    print(f'Saved {len(files)} files to {folder}')
    sys.exit(0 if check(folder) else 1)


if __name__ == '__main__':
    main()

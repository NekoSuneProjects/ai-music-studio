#!/usr/bin/env python3
"""Centre-crop an AI image to an exact size and save it as a JPG.

  python scripts/fit_image.py download.png songs/my-song/thumbnail.jpg
  python scripts/fit_image.py download.png songs/my-song/background.jpg --size 1920x1080
  python scripts/fit_image.py download.png songs/my-song/cover.jpg --size 3000x3000
"""
from pathlib import Path
import argparse
import sys


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding='utf-8', errors='replace')
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('source', type=Path)
    ap.add_argument('output', type=Path, help='a .jpg path')
    ap.add_argument('--size', default='1280x720', help='WIDTHxHEIGHT (default 1280x720)')
    args = ap.parse_args()
    try:
        from PIL import Image, ImageOps
    except ImportError:
        ap.error('Install image support with: pip install pillow')
    if not args.source.is_file():
        ap.error(f'Image not found: {args.source}')
    if args.output.suffix.lower() not in ('.jpg', '.jpeg'):
        ap.error('The output name must end in .jpg')
    if args.output.exists():
        ap.error(f'{args.output} already exists; choose another name')
    try:
        size = tuple(int(n) for n in args.size.lower().split('x'))
        if len(size) != 2 or min(size) < 1:
            raise ValueError
    except ValueError:
        ap.error('--size must look like 1280x720')

    # Keep YouTube thumbnails under 2 MB; larger artwork can use more.
    limit = 2_000_000 if size[0] <= 1280 else 10_000_000
    with Image.open(args.source) as image:
        if image.width < size[0] or image.height < size[1]:
            print(f'Note: enlarging from {image.width}x{image.height}, which adds no detail')
        image = ImageOps.fit(ImageOps.exif_transpose(image).convert('RGB'), size, Image.Resampling.LANCZOS)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    for quality in (95, 90, 85, 80, 70, 60):
        image.save(args.output, 'JPEG', quality=quality, optimize=True)
        if args.output.stat().st_size < limit:
            break
    print(f'Saved {args.output} ({size[0]}x{size[1]}, {args.output.stat().st_size // 1024} KB)')


if __name__ == '__main__':
    main()

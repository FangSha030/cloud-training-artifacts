#!/usr/bin/env python3
"""Validate tracked Git file sizes or release assets (read-only)."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys

MIB = 1024 ** 2
GIB = 1024 ** 3


def check_tracked():
    raw = subprocess.check_output(['git', 'ls-files', '-z']).split(b'\0')
    import os
    rejected = []
    total = 0
    count = 0
    for name in filter(None, raw):
        path = Path(os.fsdecode(name))
        if path.is_symlink() or not path.is_file():
            continue
        size = path.stat().st_size
        total += size
        count += 1
        if size > 10 * MIB:
            rejected.append((str(path), size))
    print(json.dumps({'tracked_files': count, 'tracked_bytes': total, 'over_10MiB': rejected}, ensure_ascii=False))
    return int(bool(rejected))


def check_assets(paths):
    rows = []
    names = set()
    bad = len(paths) > 1000
    for path in paths:
        if path.is_symlink() or not path.is_file():
            print(f'Not a regular file: {path}', file=sys.stderr)
            bad = True
            continue
        if path.name in names:
            print(f'Duplicate release filename: {path.name}', file=sys.stderr)
            bad = True
        names.add(path.name)
        size = path.stat().st_size
        if size >= 2 * GIB:
            print(f'Release file must be under 2 GiB: {path}', file=sys.stderr)
            bad = True
            continue
        h = hashlib.sha256()
        with path.open('rb') as handle:
            for block in iter(lambda: handle.read(1024 * 1024), b''):
                h.update(block)
        rows.append({'name': path.name, 'size_bytes': size, 'sha256': h.hexdigest(), 'over_recommended_1GiB': size > GIB})
    print(json.dumps({'files': rows, 'total_bytes': sum(r['size_bytes'] for r in rows)}, indent=2, ensure_ascii=False))
    return int(bad)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--release', nargs='+', type=Path, help='List only the release files to check; emits names/sizes/SHA-256')
    args = parser.parse_args()
    return check_assets(args.release) if args.release else check_tracked()


if __name__ == '__main__':
    raise SystemExit(main())

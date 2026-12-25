#!/usr/bin/env python3
"""Fetch and validate the PoirotBench media packs. Requires Python 3.10+."""
import argparse
import hashlib
import json
import os
import shutil
import sys
import tempfile
import time
from http.client import HTTPException
from pathlib import Path, PurePosixPath
from urllib.request import Request, urlopen
from zipfile import BadZipFile, ZipFile

ROOT = Path(__file__).resolve().parent
CHUNK = 2**20


def sha256(path):
    h = hashlib.sha256()
    with path.open('rb') as src:
        for block in iter(lambda: src.read(CHUNK), b''):
            h.update(block)
    return h.hexdigest()


def checked(path, expected):
    if path.is_symlink() or not path.is_file() or sha256(path) != expected:
        raise ValueError(f'Invalid or modified file {path}. Move it aside and retry.')


def fetch(url, dst, size):
    for attempt in range(4):
        start = dst.stat().st_size if dst.exists() else 0
        if start == size:
            return
        headers = {'User-Agent': 'PoirotBench-Downloader/1.0', 'Accept-Encoding': 'identity'}
        if 0 < start < size:
            headers['Range'] = f'bytes={start}-'
        try:
            with urlopen(Request(url, headers=headers), timeout=90) as response:
                append = response.status == 206
                if append and not response.headers.get('Content-Range', '').startswith(f'bytes {start}-'):
                    raise ValueError('Unexpected partial response. Please retry the download.')
                if not append:
                    start = 0
                with dst.open('ab' if append else 'wb') as f:
                    count = start
                    for block in iter(lambda: response.read(CHUNK), b''):
                        count += len(block)
                        if count > size:
                            raise ValueError('The server sent an unexpected archive size.')
                        f.write(block)
                        if sys.stderr.isatty():
                            print(f'\r{dst.name}   {count/size:6.1%}', file=sys.stderr, end='', flush=True)
                if count != size:
                    raise OSError('Incomplete transfer')
                if sys.stderr.isatty():
                    print(file=sys.stderr)
                return
        except (OSError, HTTPException) as exc:
            if attempt == 3:
                raise
            print(f'Interrupted ({exc}). Retrying…', file=sys.stderr)
            time.sleep(2**attempt)


def destination(name):
    rel = PurePosixPath(name)
    if (rel.is_absolute() or len(rel.parts) < 4 or rel.parts[0] not in ('inputs','ground_truth')
            or '..' in rel.parts or '\\' in name or ':' in name or str(rel) != name):
        raise ValueError(f'Unexpected path {name}')
    path = ROOT.joinpath(*rel.parts)
    if path.resolve() != path or ROOT not in path.resolve().parents:
        raise ValueError(f'Unsafe target {name}')
    return path


def install(src, spec):
    if src.stat().st_size != spec['bytes']:
        raise ValueError(f'Incorrect archive size for {src.name}')
    checked(src, spec['sha256'])
    with ZipFile(src) as z:
        if sorted(z.namelist()) != sorted(spec['files']):
            raise ValueError(f'Unexpected members of {src.name}')
        for name, expected in spec['files'].items():
            dst = destination(name)
            if dst.exists():
                checked(dst, expected)
                continue
            dst.parent.mkdir(parents=True, exist_ok=True)
            with tempfile.TemporaryDirectory(dir=dst.parent) as work:
                tmp = Path(work) / 'asset'
                with z.open(name) as source, tmp.open('xb') as f:
                    shutil.copyfileobj(source, f, CHUNK)
                checked(tmp, expected)
                if dst.exists() or dst.is_symlink():
                    raise ValueError(f'Path changed while installing {name}')
                os.replace(tmp, dst)


def main():
    catalogue = json.loads((ROOT/'assets.json').read_text(encoding='utf-8'))
    packs = catalogue['archives']
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--list', action='store_true', help='List archives without downloading')
    cli.add_argument('--from-dir', type=Path, help='Use local ZIP files instead of GitHub')
    cli.add_argument('--pack', action='append', choices=list(packs), help='Select a pack. Repeat to select more than one.')
    args = cli.parse_args()
    base = catalogue['repository'] + '/releases/download/' + catalogue['tag'] + '/'
    for name in dict.fromkeys(args.pack or packs):
        if Path(name).name != name or not name.endswith('.zip'):
            raise ValueError('Invalid archive name')
        info = packs[name]
        print(f"{name}  {info['bytes']/1e6:.1f} MB  {', '.join(info['tasks'])}", flush=True)
        if args.list:
            continue
        files = {destination(n): h for n,h in info['files'].items()}
        for path, h in files.items():
            if path.exists():
                checked(path, h)
        if all(p.is_file() for p in files):
            print('  Already verified.')
            continue
        if args.from_dir:
            install(args.from_dir.expanduser()/name, info)
        else:
            with tempfile.TemporaryDirectory() as tmp:
                archive = Path(tmp)/name
                fetch(base+name, archive, info['bytes'])
                install(archive, info)
        print(f'  Verified {len(files)} files.')


if __name__ == '__main__':
    try:
        main()
    except (OSError, ValueError, BadZipFile, HTTPException) as e:
        sys.exit(f'Error — {e}')

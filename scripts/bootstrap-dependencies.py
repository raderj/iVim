#!/usr/bin/env python3
"""Fetch official pinned release assets. Does not execute downloaded code."""
import hashlib
import pathlib
import subprocess
import tarfile
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
ASSETS = {
    'Frameworks': '9aca7e1c75a6212fa0391bbac24a7db5d10ab3f6d2fcf70c8ac76dd5c7dcff65',
    'Resources': '8eab7cc85177df59dc71da58d07d35125e360f09bf8d7cf150b84798fe9dbb1b',
}
MARKER = '.ivim-upstream-v1.0.sha256'

def main():
    cache = ROOT / '.cache' / 'upstream-v1.0'
    cache.mkdir(parents=True, exist_ok=True)
    for name, expected in ASSETS.items():
        archive = cache / (name + '.tar.gz')
        if not archive.exists():
            temporary = archive.with_suffix('.download')
            url = 'https://github.com/terrychou/iVim/releases/download/v1.0/' + archive.name
            subprocess.run(['curl', '--fail', '--location', '--silent', '--show-error',
                            '--retry', '2', '--max-time', '180', url, '-o', str(temporary)], check=True)
            temporary.replace(archive)
        actual = hashlib.sha256(archive.read_bytes()).hexdigest()
        if actual != expected:
            raise SystemExit(f'Checksum mismatch for {archive.name}; stop and investigate, do not update pins blindly.')
        destination = ROOT / name
        if destination.exists() or destination.is_symlink():
            marker = destination / MARKER
            if (not destination.is_symlink() and destination.is_dir()
                    and marker.is_file() and not marker.is_symlink()
                    and marker.read_text().strip() == expected):
                print(f'{name}: archive verified; completed extraction retained.')
                continue
            raise SystemExit(
                f'{destination} exists without the matching completion marker. '
                'It may be partial or manually supplied. Inspect it and move it '
                'aside to a separate backup location, then rerun. Nothing was overwritten.')
        with tarfile.open(archive) as tar, tempfile.TemporaryDirectory(
                prefix='ivim-extract-', dir=cache) as staging:
            # These pinned archives have no links or special files. Validate every
            # path before extracting, including on Python without extraction filters.
            for member in tar.getmembers():
                path = pathlib.PurePosixPath(member.name)
                if path.is_absolute() or '..' in path.parts or not path.parts or path.parts[0] != name:
                    raise SystemExit(f'Unexpected archive path: {member.name}')
                if not (member.isdir() or member.isfile()):
                    raise SystemExit(f'Unexpected archive member type: {member.name}')
            tar.extractall(staging)
            staged = pathlib.Path(staging) / name
            (staged / MARKER).write_text(expected + '\n')
            # Publish only a complete extraction; temporary output is cleaned up
            # on failure, leaving no half-populated destination to reuse.
            if destination.exists() or destination.is_symlink():
                raise SystemExit(f'{destination} appeared during extraction; stop and inspect it.')
            staged.rename(destination)
        print(f'{name}: verified and extracted {actual}')

if __name__ == '__main__':
    main()

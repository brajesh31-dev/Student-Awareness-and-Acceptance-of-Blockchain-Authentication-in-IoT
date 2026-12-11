"""Recreate the organized private source package without changing original bytes."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import zipfile

MANIFEST = Path(__file__).resolve().parents[1] / 'research/SOURCE_MANIFEST.json'


def organize(archive, destination):
    manifest = json.loads(MANIFEST.read_text(encoding='utf-8'))
    if hashlib.sha256(archive.read_bytes()).hexdigest() != manifest['archive_sha256']:
        raise ValueError('Archive does not match the verified source')
    payload = []
    with zipfile.ZipFile(archive) as z:
        entries = [x for x in z.infolist() if not x.is_dir()]
        if len(entries) != len(manifest['files']):
            raise ValueError('Unexpected archive inventory')
        for item in manifest['files']:
            matches = [x for x in entries if PurePosixPath(x.filename).name == item['original_name']]
            if len(matches) != 1:
                raise ValueError('Missing or ambiguous source file')
            data = z.read(matches[0])
            if len(data) != item['bytes'] or hashlib.sha256(data).hexdigest() != item['sha256']:
                raise ValueError('Source integrity verification failed')
            relative = PurePosixPath(item['organized_path'])
            if relative.is_absolute() or '..' in relative.parts:
                raise ValueError('Unsafe destination path')
            payload.append((relative, data))
    destination.mkdir(parents=True, exist_ok=False)
    for relative, data in payload:
        target = destination.joinpath(*relative.parts)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    (destination / 'SOURCE_MANIFEST.json').write_text(json.dumps(manifest, indent=2)+'\n', encoding='utf-8')
    print('Five verified original files organized locally. Keep this directory private.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', type=Path)
    parser.add_argument('destination', type=Path, help='New private directory outside the public repository')
    args = parser.parse_args()
    organize(args.archive, args.destination)

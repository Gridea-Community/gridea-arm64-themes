"""Build independent theme archives from a clean checkout (Python 3.9+)."""
import hashlib
import json
from pathlib import Path
import re
import sys
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
THEMES = ('fly', 'notes', 'paper', 'simple')


def package(slug, tag):
    folder = ROOT / 'themes' / slug
    config = json.loads((folder / 'config.json').read_text())
    version = config['version']
    expected = f'{slug}-v{version}'
    if not re.fullmatch(r'\d+\.\d+\.\d+-arm64(?:\.\d+)?', version) or tag and tag != expected:
        raise ValueError(f'Expected {expected}')
    if config['name'] != slug.title() or not isinstance(config['customConfig'], list):
        raise ValueError('Check theme name and configuration')
    if f'## {version}' not in (folder / 'CHANGELOG.md').read_text().splitlines():
        raise ValueError('Missing changelog entry')
    paths = [folder / 'config.json', folder / 'style-override.js']
    for sub in ('templates', 'assets'):
        paths.extend(sorted((folder / sub).rglob('*')))
    required = ['templates/' + n + '.ejs' for n in ('index', 'post', 'category', 'categories', 'tag', 'tags', 'archives')]
    required += ['assets/styles/main.less', 'assets/media/gridea-search.js']
    for name in required:
        if not (folder / name).is_file():
            raise ValueError(f'Missing {slug}/{name}')
    dest = ROOT / 'dist' / (expected + '.zip')
    dest.parent.mkdir(exist_ok=True)
    with ZipFile(dest, 'w', ZIP_DEFLATED) as archive:
        for path in paths:
            if path.is_symlink():
                raise ValueError(path)
            if not path.is_dir() and not any(x.startswith('.') for x in path.relative_to(folder).parts):
                archive.write(path, path.relative_to(folder.parent))
        for name in ('LICENSE', 'NOTICE.md'):
            archive.write(ROOT / name, f'{slug}/{name}')
    with ZipFile(dest) as archive:
        if archive.testzip() or json.loads(archive.read(f'{slug}/config.json')) != config:
            raise ValueError('Invalid archive')
    digest = hashlib.sha256(dest.read_bytes()).hexdigest()
    dest.with_suffix('.zip.sha256').write_text(f'{digest}  {dest.name}\n')
    print(expected)


if __name__ == '__main__':
    if len(sys.argv) == 1:
        for theme in THEMES:
            package(theme, None)
    else:
        tag = sys.argv[1]
        slug = tag.split('-')[0]
        if slug not in THEMES or len(sys.argv) != 2:
            raise SystemExit('Usage: python3 scripts/package.py [notes-v1.2.0-arm64]')
        package(slug, tag)

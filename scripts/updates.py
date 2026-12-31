"""Build the public index from published release assets only."""
import json
import re
import sys
from pathlib import Path

latest = {}
for page in json.load(sys.stdin):
    for release in page:
        tag = release['tag_name']
        if release['draft'] or release['prerelease']:
            continue
        bundle = re.fullmatch(r'themes-v\d{1,6}\.\d{1,6}\.\d{1,6}', tag)
        for asset in release['assets']:
            match = re.fullmatch(r'(fly|notes|paper|simple)-v(\d{1,6}\.\d{1,6}\.\d{1,6}-arm64(?:\.\d{1,6})?)\.zip', asset['name'])
            if not match or not bundle and asset['name'] != tag + '.zip':
                continue
            slug, version = match.groups()
            key = tuple(map(int, re.findall(r'\d+', version.replace('-arm64', ''))))
            if slug in latest and latest[slug][0] >= key:
                continue
            digest = asset['digest']
            if not re.fullmatch('sha256:[0-9a-f]{64}', digest):
                raise ValueError(tag)
            entry = dict(version=version, sha256=digest[7:], notes=(release['body'] or '')[:8000])
            if bundle:
                entry['release'] = tag
            latest[slug] = key, entry
if len(latest) != 4:
    raise ValueError('Incomplete theme index')
index = {slug: item for slug, (_, item) in latest.items()}
Path(__file__).resolve().parents[1].joinpath('updates.json').write_text(
    json.dumps(index, ensure_ascii=False, sort_keys=True, indent=2) + '\n', encoding='utf-8')

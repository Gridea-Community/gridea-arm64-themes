#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
tag=${1:?Specify a theme tag}
repo=Gridea-Community/gridea-arm64-themes
test -z "$(git status --porcelain)" || { echo 'Commit changes first' >&2; exit 1; }
python3 scripts/package.py "$tag"
slug=${tag%%-*}
commit=$(git rev-parse HEAD)
test "$commit" = "$(gh api "repos/$repo/commits/master" --jq .sha)" || { echo 'Check out the current master commit' >&2; exit 1; }
gh release create "$tag" --repo "$repo" --target "$commit" --title "$tag" --latest=false \
  --notes "仅适用于 Gridea for ARM64 · Exclusively for Gridea for ARM64. [更新日志](https://github.com/$repo/blob/$tag/themes/$slug/CHANGELOG.md)" \
  "dist/$tag.zip" "dist/$tag.zip.sha256"

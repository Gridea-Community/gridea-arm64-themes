#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
tag=${1:?Specify themes-vX.Y.Z}
repo=Gridea-Community/gridea-arm64-themes
test -z "$(git status --porcelain)" || { echo 'Commit changes first' >&2; exit 1; }
echo "$tag" | grep -Eq '^themes-v[0-9]{1,6}\.[0-9]{1,6}\.[0-9]{1,6}$'
notes=${2:?Specify a release notes file}
test -s "$notes"
packages=$(python3 scripts/package.py)
set --
for name in $packages; do
  set -- "$@" "dist/$name.zip" "dist/$name.zip.sha256"
done
test "$#" -eq 8
commit=$(git rev-parse HEAD)
test "$commit" = "$(gh api "repos/$repo/commits/master" --jq .sha)" || { echo 'Check out the current master commit' >&2; exit 1; }
gh release create "$tag" --repo "$repo" --target "$commit" --title "$tag" --latest \
  --notes-file "$notes" "$@"

gh api --paginate --slurp "repos/$repo/releases?per_page=100" | python3 scripts/updates.py
echo 'Review updates.json and commit it to master.'

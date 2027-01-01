#!/usr/bin/env bash
# Prints the lines version=vX.Y.Z and last=vX.Y.Z for the workflow release.yml.
# Usage: scripts/next-version.sh patch|minor [event]
# With the event "schedule" and no change in the texts or the catalogue after the last release, the version is empty and there is no release.
set -euo pipefail
cd "$(dirname "$0")/.."

last="$(git tag --list 'v*' --sort=-v:refname | head -n 1)"
IFS=. read -r major minor patch <<< "${last#v}"
major="${major:-0}" minor="${minor:-0}" patch="${patch:-0}"

if [ "$1" = minor ]; then
  version="v${major}.$((minor + 1)).0"
else
  version="v${major}.${minor}.$((patch + 1))"
fi
if [ "${2:-}" = schedule ] && { [ -z "$last" ] || git diff --quiet "$last" HEAD -- works catalogue people; }; then
  version=""
fi
echo "version=$version"
echo "last=$last"

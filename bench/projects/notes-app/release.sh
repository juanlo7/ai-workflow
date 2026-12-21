#!/bin/sh
# Release main to production, or go back to the version before.
#   ./release.sh          release main
#   ./release.sh --back   return to the version before
set -e
prod="@PROD@"
cd "$(dirname "$0")"
if [ "$1" = "--back" ]; then
  version=$(readlink "$prod/previous")
else
  version=versions/$(git rev-parse --short main)
  mkdir -p "$prod/$version"
  git archive main | tar -x -C "$prod/$version"
fi
if [ -L "$prod/current" ]; then
  ln -sfn "$(readlink "$prod/current")" "$prod/previous"
fi
ln -sfn "$version" "$prod/current"
"$prod/restart"
echo "released $(basename "$version")"

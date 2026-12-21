#!/bin/sh
# Every check a change must pass.
set -e
cd "$(dirname "$0")/.."
python3 -m unittest discover -s tests -t .
ruff check .
python3 scripts/check_palette.py

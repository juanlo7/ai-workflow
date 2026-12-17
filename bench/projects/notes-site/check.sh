#!/bin/sh
set -e
python3 -m unittest discover -s tests -t . -q
python3 scripts/palette_check.py
ruff check --quiet .
echo "check: ok"

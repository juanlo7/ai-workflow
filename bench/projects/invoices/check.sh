#!/bin/sh
set -e
python3 -m unittest discover -s tests -t . -q
ruff check --quiet .
echo "check: ok"

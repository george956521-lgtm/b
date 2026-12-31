#!/bin/sh
set -eu

cd "$(dirname "$0")/.."
python3 -m compileall -q src tests
printf 'environment check passed\n'
python3 --version

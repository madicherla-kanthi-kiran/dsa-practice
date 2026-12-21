#!/usr/bin/env bash
# Run every Python and C++ test in this repo.
set -euo pipefail
cd "$(dirname "$0")"

echo "== Python tests"
python3 -m unittest discover -s python/tests -v

echo "== C++ tests"
for f in cpp/*.cpp; do
  echo "-- $f"
  g++ -std=c++17 -Wall -Wextra -O2 -o /tmp/dsa_test "$f"
  /tmp/dsa_test
done

echo "All tests passed."

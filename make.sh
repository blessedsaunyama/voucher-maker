#!/bin/sh
cd "$(dirname "$0")" || exit 1
export VOUCHERS_NO_PAUSE=1
if command -v python3 >/dev/null 2>&1; then
    python3 tokens.py "$@"
elif command -v python >/dev/null 2>&1; then
    python tokens.py "$@"
else
    echo "Python 3 is not installed."
    echo "Install Python 3 from https://www.python.org/downloads/ then run this again."
    exit 1
fi

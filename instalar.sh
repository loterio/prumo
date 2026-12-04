#!/bin/sh
set -eu
pasta=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
if command -v python3 >/dev/null 2>&1 && python3 -V >/dev/null 2>&1; then
    exec python3 -X utf8 "$pasta/instalar.py" "$@"
fi
exec python -X utf8 "$pasta/instalar.py" "$@"

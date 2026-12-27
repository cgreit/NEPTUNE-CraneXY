#!/usr/bin/env bash
# FreeCAD mit isolierten Einstellungen und ohne sichtbares Fenster starten.
set -euo pipefail
cd "$(dirname "$0")/.."
builddir="$(mktemp -d)"
trap 'rm -rf -- "$builddir"' EXIT
export XDG_CONFIG_HOME="$builddir/config" XDG_CACHE_HOME="$builddir/cache" XDG_DATA_HOME="$builddir/data"
export QT_QPA_PLATFORM=offscreen
export PYTHONPATH="${FREECAD_LIB:-/usr/lib/freecad/lib}${PYTHONPATH:+:$PYTHONPATH}"
python3 -u -c 'from werkzeuge.flaeche import main; main()'

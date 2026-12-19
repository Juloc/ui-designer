#!/usr/bin/env bash
# Serves the stage locally for the comparison view: builds designer/site once, then serves it with python3 -m http.server where /compare/ is
# designer/src/compare itself. Edit designer/src/compare/variants.css and reload the browser: no build, no capture, no database, no dotnet.
# usage: scripts/compare-serve.sh [port]    (default 8765; stop with Ctrl-C). Open: http://127.0.0.1:8765/#finance/0?cmp=1,2
set -euo pipefail
root=$(cd "$(dirname "$0")/.." && pwd); port=${1:-8765}
python3 -I "$root/designer/src/build.py" >/dev/null
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
for f in "$root"/designer/site/*; do [ "$(basename "$f")" = compare ] || ln -s "$f" "$tmp/$(basename "$f")"; done
ln -s "$root/designer/src/compare" "$tmp/compare"
ln -s "$root/designer/site/live" "$tmp/live-image"   # the stage asks for "Alt" here (the server serves the image copy under /live-image/)
echo "stage: http://127.0.0.1:$port/#finance/0?cmp=1,2   (variants: designer/src/compare/variants.css, read live on every reload)"
python3 -m http.server "$port" --bind 127.0.0.1 --directory "$tmp"

#!/usr/bin/env bash
# fake Docker + the real filter + catalog (as dev/demo.sh), then capture.sh
set -uo pipefail
here=$(cd "$(dirname "$0")" && pwd); root=$here/src/docker-app; cd "$root"
dir="$(mktemp -d /tmp/uidd.XXXXXX)"; pids=()
trap 'for p in "${pids[@]}"; do kill "$p" 2>/dev/null; done; rm -rf "$dir"' EXIT
python3 filter/fake_docker.py "$dir/d.sock" >"$dir/fake.log" 2>&1 & pids+=($!)
for _ in $(seq 50); do [ -S "$dir/d.sock" ] && break; sleep 0.1; done; chmod 666 "$dir/d.sock"
FILTER_ALLOWED_UID="$(id -u)" FILTER_DOCKER_SOCKET="$dir/d.sock" FILTER_LISTEN="$dir/f.sock" python3 -I filter/filter.py >"$dir/filter.log" 2>&1 & pids+=($!)
for _ in $(seq 50); do [ -S "$dir/f.sock" ] && break; sleep 0.1; done
python3 - "$dir/catalog.json" <<'PY'
import json, sys
sys.path.insert(0, "filter")
import fake_docker as f
fp = lambda text: "sha256:" + __import__("hashlib").sha256(text.encode()).hexdigest()
json.dump({"apps": [
    {"id": "web", "versions": [{"version": "1.4.1", "fingerprint": f.digest(1)}, {"version": "1.5.0", "fingerprint": fp("web-1.5.0"), "may_run_from": "2030-01-01T00:00:00Z"}]},
    {"id": "todo", "versions": [{"version": "2.0.0", "fingerprint": f.digest(3)}]},
    {"id": "notes", "versions": [{"version": "0.3.0", "fingerprint": f.digest(9)}, {"version": "0.4.0", "fingerprint": fp("notes-0.4.0"), "allowed_now": True}]},
]}, open(sys.argv[1], "w"))
PY
export DOCKER_FILTER_SOCKET="$dir/f.sock" DOCKER_CATALOG="$dir/catalog.json"
"$here/capture.sh" "$@"

#!/usr/bin/env bash
# usage: docker-cap.sh <docker-app-root> <outdir> "name=path ..." [seed.sql]
# fake Docker + catalog + stand-in compose (as dev/demo.sh of docker-app), then capture.sh
set -uo pipefail
here=$(cd "$(dirname "$0")" && pwd); root=$(cd "$1" && pwd); shift; cd "$root"
dir="$(mktemp -d /tmp/uidd.XXXXXX)"; pids=()
trap 'for p in "${pids[@]}"; do kill "$p" 2>/dev/null; done; rm -rf "$dir"' EXIT
python3 dev/fake_docker.py "$dir/d.sock" >"$dir/fake.log" 2>&1 & pids+=($!)
for _ in $(seq 50); do [ -S "$dir/d.sock" ] && break; sleep 0.1; done; chmod 666 "$dir/d.sock"
python3 - "$dir/catalog.json" <<'PY'
import json, sys
sys.path.insert(0, "dev")
import fake_docker as f
fp = lambda text: "sha256:" + __import__("hashlib").sha256(text.encode()).hexdigest()
json.dump({"apps": [
    {"id": "web", "versions": [{"version": "1.4.1", "fingerprint": f.digest(1)}, {"version": "1.5.0", "fingerprint": fp("web-1.5.0"), "may_run_from": "2030-01-01T00:00:00Z"}]},
    {"id": "todo", "versions": [{"version": "2.0.0", "fingerprint": f.digest(3)}]},
    {"id": "notes", "versions": [{"version": "0.3.0", "fingerprint": f.digest(9)}, {"version": "0.4.0", "fingerprint": fp("notes-0.4.0"), "allowed_now": True}]},
]}, open(sys.argv[1], "w"))
PY
mkdir -p "$dir/import/shop" "$dir/cli" "$dir/backup"
printf 'services:\n  web:\n    image: registry.example.com/shop/web:1.0\n    ports:\n      - "127.0.0.1:8080:80"\n' >"$dir/import/shop/compose.yml"
printf '{"name":"shop","services":{"web":{"image":"registry.example.com/shop/web:1.0","ports":[{"mode":"ingress","host_ip":"127.0.0.1","target":80,"published":"8080","protocol":"tcp"}]}}}\n' >"$dir/cli/config-shop.json"
cp tests/DockerApp.Tests/fake-compose.sh "$dir/cli/docker"; chmod +x "$dir/cli/docker"
self="$(python3 -c 'import sys; sys.path.insert(0, "dev"); import fake_docker as f; print(f.cid(11)[:12])')"
export DOCKER_BACKUP_DIR="$dir/backup" DOCKER_BACKUP_HOST_DIR="$dir/backup"
export DOCKER_SOCKET="$dir/d.sock" DOCKER_SELF_ID="$self" DOCKER_CATALOG="$dir/catalog.json" DOCKER_CLI="$dir/cli/docker" DOCKER_IMPORT_ROOTS="/opt/stacks=$dir/import"
"$here/capture.sh" "$root" "$@"

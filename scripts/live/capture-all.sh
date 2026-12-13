#!/usr/bin/env bash
# usage: devq nice -n 10 scripts/live/capture-all.sh [stage-key ...]
# Captures the real, current pages (German, made-up data) of every app of the family into designer/src/live/<key>.
# Per row: the repo's origin/dev is exported (git archive, no worktree in the other repo), captured, made static (mk_live.py), the export removed.
# One app after the other; every dotnet build and run under nice -n 10. Prints one line per page and "ok <key>" / "failed <key>" per app.
set -uo pipefail
here=$(cd "$(dirname "$0")" && pwd); repo=$(cd "$here/../.." && pwd); projects=${PROJECTS:-$HOME/projects}

# stage key | repo folder | capture script | seed (optional, in scripts/live/seeds; else the repo's scripts/walkthrough-seed.sql) | project folder (optional) | "name=/path ..."
# The repo folder may carry a sub-folder ("julos:next" = repo julos, only next/ is exported, prefix stripped); every key's folder is made new.
# The name is the file name of the page (designer/src/live/<key>/<name>.html); the title on the stage is in designer/src/apps/<key>.json.
TABLE=(
  "ki|ai|capture.sh|||home=/ providers=/providers apps=/apps app=/apps/00000000-0000-7000-8000-0000000000b1 usage=/usage mcp=/mcp settings=/settings"
  "todo|todo|capture.sh|||home=/ items=/items item=/items/00000000-0000-7000-8000-000000000111 new=/items/new edit=/items/00000000-0000-7000-8000-000000000111/edit areas=/settings/areas reminders=/settings/reminders privacy=/privacy"
  "caddy|caddy|capture.sh|||overview=/overview routes=/routes domains=/domains providers=/providers apps=/apps protection=/protection statistics=/statistics apply=/apply settings=/settings"
  "docker|docker-app|docker-cap.sh|||stacks=/stacks stack=/stacks/demo containers=/containers container=/containers/demo-web-1 updates=/updates history=/history databases=/databases databases-new=/databases/new settings=/settings update-window=/updates?edit=window"
  "finance|finance|capture.sh|||start=/ accounts=/accounts bookings=/bookings contracts=/contracts budgets=/budgets forecast=/forecast wealth=/wealth analysis=/analysis settings=/settings"
  "pages|pages|capture.sh|||sites=/"
  "calendar|calendar|capture.sh|calendar.sql||day=/ week=/week plan=/plan changes=/changes settings=/settings fixed=/settings/fixed"
  "files|files|capture.sh|||files=/files history=/files/history files-settings=/files/settings settings=/settings"
  "remote|remote|capture.sh|||connections=/connections settings=/settings"
  "julos|julos:next|capture.sh|||src/JulOS|desk=/ apps=/apps store=/store hosts=/hosts approvals=/approvals centre=/centre settings=/settings store-settings=/store/settings"
)

keys=("$@"); failed=0
for row in "${TABLE[@]}"; do
  IFS='|' read -r key dir script seedname project pages <<<"$row"
  if [ ${#keys[@]} -gt 0 ]; then case " ${keys[*]} " in *" $key "*) ;; *) continue;; esac; fi
  tmp=$(mktemp -d /tmp/uidcap-src.XXXXXX); out=$(mktemp -d /tmp/uidcap-out.XXXXXX); ok=1
  echo "== $key ($dir)"
  while [ "$(awk '{print int($1)}' /proc/loadavg)" -gt 10 ]; do echo "load $(cut -d' ' -f1 /proc/loadavg), waiting"; sleep 120; done
  rdir=${dir%%:*}; sub=""; [ "$rdir" = "$dir" ] || sub=${dir#*:}
  if [ -z "$sub" ]; then
    { git -C "$projects/$rdir" fetch -q origin dev && git -C "$projects/$rdir" archive origin/dev | tar -x -C "$tmp"; } || ok=0
  else
    { git -C "$projects/$rdir" fetch -q origin dev && git -C "$projects/$rdir" archive origin/dev "$sub" | tar -x --strip-components=1 -C "$tmp"; } || ok=0
  fi
  seed=""; [ -z "$seedname" ] || seed="$here/seeds/$seedname"
  if [ $ok = 1 ]; then
    CAP_PROJECT="$project" "$here/$script" "$tmp" "$out" "$pages" ${seed:+"$seed"} >"$out.log" 2>&1 || ok=0
    # one line per page: name, address, status, size; a page that is not 200 fails the app
    grep -E '^[a-z0-9-]+ /[^ ]* [0-9]{3} [0-9]+$' "$out.log" | sed 's/^/   /'
    grep -qE '^[a-z0-9-]+ /[^ ]* [0-9]{3} ' "$out.log" || ok=0
    grep -E '^[a-z0-9-]+ /[^ ]* [0-9]{3} ' "$out.log" | grep -vqE ' 200 ' && ok=0
    grep -E 'FAIL|FAILED|^setup2?: [45]|^sign-in' "$out.log" | sed 's/^/   ! /' ; [ $ok = 1 ] || tail -5 "$out.log" | sed 's/^/   | /'
  fi
  if [ $ok = 1 ]; then
    rm -rf "$repo/designer/src/live/$key"; mkdir -p "$repo/designer/src/live/$key"
    python3 -I "$here/mk_live.py" "$out" "$repo/designer/src/live/$key" "$pages" >/dev/null || ok=0
  fi
  rm -rf "$tmp" "$out" "$out.log"
  if [ $ok = 1 ]; then echo "ok $key"; else echo "failed $key"; failed=1; fi
done
exit $failed

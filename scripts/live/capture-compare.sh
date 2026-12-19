#!/usr/bin/env bash
# usage: devq nice -n 10 scripts/live/capture-compare.sh <key> <repo-folder> <capture-script> <project-folder|-> "name=/path ..." [seed-file-in-scripts/live/seeds|-] [after-snippet-in-scripts/live/seeds]
# Captures pages of ONE app for the comparison view into designer/src/live/<key>/ (own assets, own provenance.json), from a clean export of the repo's origin/dev
# (git archive: the local checkout is never used or changed) with throwaway data. Temporary folders first; a failed capture leaves the existing folder alone.
# CAP_BRANCH=<branch> captures from origin/<branch> instead of origin/dev (the base's StartApp on a look branch: CAP_BRANCH=feat/look-3d CAP_SEED=samples/StartApp/walkthrough-seed.sql).
# CI (the workflow capture-base.yml, "Neu einlesen" in the app): CAP_SRC=<folder already checked out> CAP_COMMIT=<short commit> CAP_DEST=<folder for the result>: no git export, and the result goes to CAP_DEST
# instead of designer/src/live/<key>. Same checks, same provenance.json.
# Example (JulOS desk, window mode): capture-compare.sh julos-desk julos capture.sh src/JulOS "desk=/ windows=/?open=/hosts"
set -uo pipefail
here=$(cd "$(dirname "$0")" && pwd); repo=$(cd "$here/../.." && pwd); projects=${PROJECTS:-$HOME/projects}
branch=${CAP_BRANCH:-dev}; key=$1; dir=$2; script=$3; project=$4; pages=$5; seedname=${6:--}; aftername=${7:-}
while [ -z "${CAP_SRC:-}" ] && [ "$(awk '{print int($1)}' /proc/loadavg)" -gt 10 ]; do echo "load $(cut -d' ' -f1 /proc/loadavg), waiting"; sleep 120; done
src=$(mktemp -d /tmp/uidcmp-src.XXXXXX); out=$(mktemp -d /tmp/uidcmp-out.XXXXXX); dest=$(mktemp -d /tmp/uidcmp-dest.XXXXXX); ok=1
trap 'rm -rf "$src" "$out" "$out.log" "$dest"' EXIT
if [ -n "${CAP_SRC:-}" ]; then cp -a "$CAP_SRC/." "$src/"; commit=${CAP_COMMIT:-unknown}
else
  { git -C "$projects/$dir" fetch -q origin "$branch" && git -C "$projects/$dir" archive "origin/$branch" | tar -x -C "$src"; } || { echo "export failed"; exit 2; }
  commit=$(git -C "$projects/$dir" rev-parse --short "origin/$branch")
fi
seed=""; [ "$seedname" = - ] || seed="$here/seeds/$seedname"
[ -z "$aftername" ] || export CAP_AFTER="$here/seeds/$aftername"
export CAP_PROJECT=""; [ "$project" = - ] || CAP_PROJECT=$project
"$here/$script" "$src" "$out" "$pages" ${seed:+"$seed"} >"$out.log" 2>&1 || ok=0
grep -E '^[a-z0-9-]+ /[^ ]* [0-9]{3} [0-9]+$' "$out.log" | sed 's/^/   /'
grep -E '^[a-z0-9-]+ /[^ ]* [0-9]{3} ' "$out.log" | grep -vqE ' 200 ' && ok=0
grep -qE '^[a-z0-9-]+ /[^ ]* 200 ' "$out.log" || ok=0; grep -q 'SEED FAILED' "$out.log" && ok=0
[ $ok = 1 ] && { python3 -I "$here/mk_live.py" "$out" "$dest" "$pages" >/dev/null || ok=0; }
# the fake Docker's made-up bridge addresses become documentation addresses (192.0.2.x), nothing else in a page looks like an address of ours
sed -i -E 's/172\.18\.0\.([0-9]+)/192.0.2.\1/g' "$dest"/*.html 2>/dev/null
# completeness: every page exists and every relative asset it names is there
[ $ok = 1 ] && { python3 -I - "$dest" "$pages" <<'PY' || ok=0
import re,sys,os
d,pages=sys.argv[1:3]
for pp in pages.split():
    n=pp.split('=',1)[0]; f=os.path.join(d,n+'.html')
    if not os.path.exists(f): print('missing page',n); sys.exit(1)
    h=open(f,encoding='utf-8').read()
    miss=[u for u in re.findall(r'(?:href|src)="(assets/[^"#?]+)',h) if not os.path.exists(os.path.join(d,u))]
    if miss or len(h)<2000: print('incomplete:',n,miss); sys.exit(1)
PY
}
if [ $ok = 1 ]; then
  kit=""; [ -f "$src/VERSION" ] && kit=$(head -n1 "$src/VERSION")
  python3 -I - "$dest" "$key" "$commit" "$pages" "$kit" "$branch" <<'PY' || ok=0
import json,hashlib,sys,datetime,glob,os
d,key,commit,pages,kit,branch=sys.argv[1:7]
f={}
for p in sorted(glob.glob(d+'/assets/*.css')+glob.glob(d+'/assets/p/*.css')):
    f[os.path.relpath(p,d)]=hashlib.sha256(open(p,'rb').read()).hexdigest()
first=pages.split()[0]
json.dump({'app':key,'route':first.split('=',1)[1],'page':first.split('=',1)[0]+'.html','appCommit':commit,'branch':branch,'kitVersion':kit or None,'files':f,
 'dataCase':'Wegwerf-Beispieldaten des Walkthrough-Seeds der App','capturedAt':datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%MZ'),
 'note':"Captured with scripts/live/capture-compare.sh from a clean export of the app's origin/dev (commit above) with throwaway data. The capture does not record the kit VERSION; unknown stays null."},open(d+'/provenance.json','w'),indent=1,ensure_ascii=False)
PY
fi
if [ $ok = 1 ]; then target=${CAP_DEST:-$repo/designer/src/live/$key}; rm -rf "$target"; cp -r "$dest" "$target"; echo "ok $key ($commit)"
else echo "failed $key; existing folder left alone"; grep -E 'ERROR|FAIL' "$out.log" | head -5 | sed 's/^/   ! /'; tail -8 "$out.log" | sed 's/^/   | /'; exit 1; fi

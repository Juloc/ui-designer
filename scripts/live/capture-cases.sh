#!/usr/bin/env bash
# usage: devq nice -n 10 scripts/live/capture-cases.sh [case ...]     cases: empty noaccounts longlabel negative noforecast (default: all)
# Captures the Finanzen Start page once per data case into designer/src/live/finance-start-<case>/ (own assets, own provenance.json with the dataCase).
# One export of the finance repo's origin/dev, built once; per case: the app's walkthrough seed + scripts/live/seeds/finance-start-<case>.sql (noaccounts: no seed),
# captured and made static in temporary folders, checked for completeness there, and only then copied. A case that fails leaves the existing folder alone and is listed "failed".
set -uo pipefail
here=$(cd "$(dirname "$0")" && pwd); repo=$(cd "$here/../.." && pwd); projects=${PROJECTS:-$HOME/projects}
cases=("$@"); [ ${#cases[@]} -gt 0 ] || cases=(empty noaccounts longlabel negative noforecast)
while [ "$(awk '{print int($1)}' /proc/loadavg)" -gt 10 ]; do echo "load $(cut -d' ' -f1 /proc/loadavg), waiting"; sleep 120; done
src=$(mktemp -d /tmp/uidcase-src.XXXXXX); trap 'rm -rf "$src"' EXIT
git -C "$projects/finance" fetch -q origin dev && git -C "$projects/finance" archive origin/dev | tar -x -C "$src" || { echo "export failed"; exit 2; }
commit=$(git -C "$projects/finance" rev-parse --short origin/dev)
failed=0; first=1
for c in "${cases[@]}"; do
  out=$(mktemp -d /tmp/uidcase-out.XXXXXX); dest=$(mktemp -d /tmp/uidcase-dest.XXXXXX); ok=1
  seed="$here/seeds/finance-start-$c.sql"; [ -f "$seed" ] || { echo "no seed for $c"; failed=1; continue; }
  if [ "$c" = noaccounts ]; then use="$seed"; else use=$(mktemp /tmp/uidcase-seed.XXXXXX.sql); cat "$src/scripts/walkthrough-seed.sql" "$seed" > "$use"; fi
  echo "== $c"
  if [ $first = 1 ]; then CAP_BUILT=0; else CAP_BUILT=1; fi; export CAP_BUILT
  "$here/capture.sh" "$src" "$out" "start=/" "$use" >"$out.log" 2>&1 || ok=0; first=0
  grep -qE "^start / 200 " "$out.log" || ok=0; grep -q "SEED FAILED" "$out.log" && ok=0
  [ $ok = 1 ] && { python3 -I "$here/mk_live.py" "$out" "$dest" "start=/" >/dev/null || ok=0; }
  # completeness: the page exists and every relative asset it names is there
  [ $ok = 1 ] && python3 -I - "$dest" <<'PY' || ok=0
import re,sys,os
d=sys.argv[1];h=open(d+'/start.html',encoding='utf-8').read()
miss=[u for u in re.findall(r'(?:href|src)="(assets/[^"#?]+)',h) if not os.path.exists(os.path.join(d,u))]
if miss or len(h)<2000: print('incomplete:',miss); sys.exit(1)
PY
  if [ $ok = 1 ]; then
    python3 -I - "$dest" "$c" "$commit" <<'PY' || ok=0
import json,hashlib,sys,datetime
d,c,commit=sys.argv[1:4]
names={'empty':'Leerzustand: ein Konto, keine Buchungen, keine Stände','noaccounts':'Keine Konten: Person ohne Daten','longlabel':'Lange Bezeichnungen (Konto, Kategorie, Budget, Vertrag, Händler)','negative':'Hoher negativer Saldo (alle Konten im Minus)','noforecast':'Fehlende Prognose: keine Verträge, keine Vormerkungen, keine ältere Historie'}
f=['assets/tokens.css','assets/kit.css','assets/app.css','assets/p/StartPage.css']
h={}
for x in f:
    try: h[x]=hashlib.sha256(open(d+'/'+x,'rb').read()).hexdigest()
    except OSError: pass
json.dump({'app':'finance','route':'/','page':'start.html','appCommit':commit,'kitVersion':None,'files':h,'dataCase':names[c],'dataCaseKey':c,'capturedAt':datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%MZ'),
 'note':'Captured with scripts/live/capture-cases.sh from a clean export of the app\'s origin/dev with throwaway data and the case seed scripts/live/seeds/finance-start-'+c+'.sql. The capture does not record the kit VERSION; unknown stays null.'},open(d+'/provenance.json','w'),indent=1,ensure_ascii=False)
PY
  fi
  if [ $ok = 1 ]; then rm -rf "$repo/designer/src/live/finance-start-$c"; cp -r "$dest" "$repo/designer/src/live/finance-start-$c"; echo "ok $c"
  else echo "failed $c"; grep -E "ERROR|FAIL" "$out.log" | head -5 | sed "s/^/   ! /"; tail -8 "$out.log" | sed 's/^/   | /'; failed=1; fi
  rm -rf "$out" "$out.log" "$dest"; [ "$c" = noaccounts ] || rm -f "$use"
done
exit $failed

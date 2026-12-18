#!/usr/bin/env bash
# usage: capture.sh <app-root> <outdir> "name=path name=path ..." [seed.sql]
# throwaway pg + app + test account + seed (the repo's scripts/walkthrough-seed.sql, or the given file), German pages fetched with curl
set -uo pipefail
here=$(cd "$(dirname "$0")" && pwd); root=$1; out=$2; pages=$3; seed=${4:-}
mkdir -p "$out"; out=$(cd "$out" && pwd); [ -z "$seed" ] || seed=$(cd "$(dirname "$seed")" && pwd)/$(basename "$seed")
cd "$root"
project="${CAP_PROJECT:-}"   # the app project folder (default: the first under src/ that uses Base.Web)
[ -n "$project" ] || for p in src/*/; do grep -qs 'Base.Web' "$p"/*.csproj && { project="${p%/}"; break; }; done
csproj="$(ls "$project"/*.csproj | head -n1)"
work="$(mktemp -d)"; pg="uidcap-pg-$$"; app_pid=""
cleanup(){ [ -z "$app_pid" ] || { kill "$app_pid" 2>/dev/null; wait "$app_pid" 2>/dev/null; }; docker rm -f -v "$pg" >/dev/null 2>&1; rm -rf "$work"; }
trap cleanup EXIT
export DOTNET_NOLOGO=1 DOTNET_CLI_TELEMETRY_OPTOUT=1
[ "${CAP_BUILT:-}" = 1 ] || nice -n 10 dotnet build "$csproj" -clp:ErrorsOnly >"$work/build.log" 2>&1 || { tail -30 "$work/build.log"; exit 2; }
dll="$(dotnet msbuild "$csproj" -getProperty:TargetPath 2>/dev/null)"
image="${CAP_PG_IMAGE:-$(grep -ohE 'image: +postgres:[A-Za-z0-9._-]+' docker-compose.yml 2>/dev/null | head -n1 | sed 's/image: *//')}"
docker run -d --rm --label agent.chat=${CAP_LABEL:-ui-designer} --name "$pg" -e POSTGRES_PASSWORD=walk-throwaway -p 127.0.0.1::5432 "${image:-postgres}" >/dev/null || exit 2
port="$(docker port "$pg" 5432/tcp | head -n1 | sed 's/.*://')"
for _ in $(seq 1 120); do docker exec "$pg" pg_isready -U postgres >/dev/null 2>&1 && break; sleep 0.5; done
code="$(head -c 8 /dev/urandom | od -An -tx1 | tr -d ' \n')"
( cd "$project" && BASE_DB="Host=127.0.0.1;Port=$port;Database=postgres;Username=postgres;Password=walk-throwaway" BASE_DATA="$work/data" BASE_SETUP_CODE="$code" \
    ASPNETCORE_URLS="http://127.0.0.1:0" ${CAP_ENV:-} exec nice -n 10 dotnet "$dll" ) >"$work/app.log" 2>&1 &
app_pid=$!
address=""
for _ in $(seq 1 240); do
  address="$(grep -oE 'Now listening on: http://[0-9.]+:[0-9]+' "$work/app.log" | head -n1 | sed 's/.*: //')"
  [ -z "$address" ] || break; kill -0 "$app_pid" 2>/dev/null || break; sleep 0.5
done
[ -n "$address" ] || { tail -30 "$work/app.log"; exit 2; }
JAR=$work/jar; PAGE=$work/page.html; PASS=$(python3 -c 'import secrets;print(secrets.token_urlsafe(18))')
form(){ local path=$1; shift; curl -s -o "$PAGE" -w '%{http_code} %{redirect_url}' -c "$JAR" -b "$JAR" -H "Origin: $address" -X POST "$address$path" "$@"; }
totp(){ python3 - "$1" <<'PY'
import base64,hmac,hashlib,struct,sys,time
s=sys.argv[1].upper().replace(" ","");k=base64.b32decode(s+"="*(-len(s)%8));c=struct.pack(">Q",int(time.time())//30)
h=hmac.new(k,c,hashlib.sha1).digest();o=h[-1]&15
print("%06d"%((struct.unpack(">I",h[o:o+4])[0]&0x7fffffff)%1000000))
PY
}
echo "setup: $(form /setup --data-urlencode "code=$code" --data-urlencode user=walker --data-urlencode "password=$PASS")"
if grep -q 'name="step" value="welcome"' "$PAGE"; then
  # base 2.0.1 wizard (JulOS): step 1 Welcome (defaults), step 2 Account (the Password card, one name, one password); no second factor, the account is signed in
  echo "welcome: $(form /setup --data-urlencode step=welcome --data-urlencode "code=$code" --data-urlencode language=de --data-urlencode timezone=UTC)"
  echo "way: $(form /setup --data-urlencode step=account --data-urlencode "code=$code" --data-urlencode do=way --data-urlencode way=password)"
  echo "account: $(form /setup --data-urlencode step=account --data-urlencode "code=$code" --data-urlencode way=password --data-urlencode user=walker --data-urlencode "password=$PASS")"
else
SECRET=$(python3 -I - "$PAGE" <<'PY'
import re,sys
m=re.search(r'<code class="secret[^"]*">([^<]+)</code>',open(sys.argv[1],encoding="utf-8").read());print(m.group(1).replace(" ","") if m else "")
PY
)
echo "setup2: $(form /setup --data-urlencode step=2 --data-urlencode "code=$code" --data-urlencode user=walker --data-urlencode saved=1 --data-urlencode "totp=$(totp "$SECRET")")"
fi
# base 2.0: the setup may leave no session; then the sign-in asks the code after the password (/sign-in/code)
if [ -n "${SECRET:-}" ] && curl -s -o /dev/null -D - -b "$JAR" "$address/" | grep -qiE '^location: */?(sign-in|setup)'; then
  sleep 31   # a new 30 s step: the setup's code is used once
  echo "sign-in: $(form /sign-in --data-urlencode user=walker --data-urlencode "password=$PASS")"
  echo "sign-in/code: $(form /sign-in/code --data-urlencode "code=$(totp "$SECRET")")"
fi
echo "after sign-in, / answers: $(curl -s -o /dev/null -w '%{http_code} %{redirect_url}' -b "$JAR" "$address/")"
[ -n "$seed" ] || seed=${CAP_SEED:-scripts/walkthrough-seed.sql}
[ ! -f "$seed" ] || docker exec -i "$pg" psql -U postgres -q -v ON_ERROR_STOP=1 < "$seed" >/dev/null || echo "SEED FAILED"
curl -s -o /dev/null -b "$JAR" -H 'X-Base: 1' -H "Origin: $address" -d 'lang=de&next=/' "$address/preferences"
# optional: a snippet of the caller (CAP_AFTER) that shapes the data further through the app's own doors, with $address, $JAR and $pg at hand (JulOS desk: windows, folder)
[ -z "${CAP_AFTER:-}" ] || . "$CAP_AFTER"
for pp in $pages; do n=${pp%%=*}; u=${pp#*=}
  st=$(curl -s -o "$out/$n.html" -w '%{http_code}' -b "$JAR" "$address$u"); echo "$n $u $st $(wc -c < "$out/$n.html")"
done
# parts that arrive right after a page (b-deferred): fetched as the script would, saved for mk_live.py to put in place
mkdir -p "$out/_parts"
for u in $(grep -ohE '<b-deferred[^>]*data-src="[^"]*"' "$out"/*.html | sed -E 's/.*data-src="//; s/"$//' | sort -u); do
  f="$out/_parts/$(echo "$u" | tr '/?&=' '____').html"; echo "part $u $(curl -s -o "$f" -w '%{http_code}' -b "$JAR" -H 'X-Base-Part: 1' -H 'Accept: text/html' "$address$u")"; done
python3 -I "$here/crawl.py" "$address" "$out"

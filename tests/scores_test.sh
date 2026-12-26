#!/usr/bin/env bash
# Regression tests for scores.php (Jelly Chase high scores). Run: bash tests/scores_test.sh
# Starts PHP's built-in server against a scratch copy; sends no email and needs no network.
set -u
HERE="$(cd "$(dirname "$0")/.." && pwd)"
W="$(mktemp -d)"; mkdir -p "$W/public_html"; cp "$HERE/scores.php" "$HERE/ipcheck.php" "$W/public_html/"
PORT=8098; URL="http://127.0.0.1:$PORT/scores.php"; O='Origin: https://aitxsol.com'; J='Content-Type: application/json'
php -S 127.0.0.1:$PORT -t "$W/public_html" >/dev/null 2>&1 & PID=$!
trap 'kill $PID 2>/dev/null; rm -rf "$W"' EXIT
sleep 1
fail=0
code() { curl -s --noproxy '*' -o /dev/null -w '%{http_code}' "$@"; }
check() { if [ "$2" = "$3" ]; then echo "PASS  $1"; else echo "FAIL  $1 (expected $2, got $3)"; fail=1; fi; }
g() { echo "{\"name\":\"$1\",\"email\":\"$2\",\"score\":$3,\"stage\":$4,\"newsletter\":true,\"captcha\":\"x\"}"; }

check "GET returns the (empty) list"     200 "$(code $URL)"
check "GET list is valid JSON, no emails" "ok" "$(curl -s --noproxy '*' $URL | python3 -c "import sys,json;d=json.load(sys.stdin);print('ok' if d=={'scores':[]} else 'bad')")"
check "PUT rejected"                      405 "$(code -X PUT $URL)"
check "non-JSON content type rejected"    415 "$(code -X POST -H 'Content-Type: text/plain' -H "$O" -d "$(g T t@example.com 500 3)" $URL)"
check "missing Origin rejected"           403 "$(code -X POST -H "$J" -d "$(g T t@example.com 500 3)" $URL)"
check "foreign Origin rejected"           403 "$(code -X POST -H "$J" -H 'Origin: https://evil.example' -d "$(g T t@example.com 500 3)" $URL)"
check "oversized body rejected"           413 "$(python3 -c "print('{\"name\":\"'+'a'*6000+'\"}')" | code -X POST -H "$J" -H "$O" --data-binary @- $URL)"
check "malformed JSON rejected"           400 "$(code -X POST -H "$J" -H "$O" -d 'not json' $URL)"
check "honeypot silently accepted"        200 "$(code -X POST -H "$J" -H "$O" -d '{"website":"x"}' $URL)"
check "empty name rejected"               422 "$(code -X POST -H "$J" -H "$O" -d "$(g '' t@example.com 500 3)" $URL)"
check "bad email rejected"                422 "$(code -X POST -H "$J" -H "$O" -d "$(g T not-an-email 500 3)" $URL)"
check "profane name rejected"             422 "$(code -X POST -H "$J" -H "$O" -d "$(g 'FuckYou' t@example.com 500 3)" $URL)"
check "leet-speak profanity rejected"     422 "$(code -X POST -H "$J" -H "$O" -d "$(g 'sh1t head' t@example.com 500 3)" $URL)"
check "profanity reason is reported"      "name" "$(curl -s --noproxy '*' -X POST -H "$J" -H "$O" -d "$(g 'b1tch' t@example.com 500 3)" $URL | python3 -c "import sys,json;print(json.load(sys.stdin).get('reason'))")"
check "name with no letters rejected"     422 "$(code -X POST -H "$J" -H "$O" -d "$(g '!!!' t@example.com 500 3)" $URL)"
check "ordinary name passes the filter (then fails closed)" 503 "$(code -X POST -H "$J" -H "$O" -d "$(g 'Muneeb' t@example.com 500 3)" $URL)"
check "score too high rejected"           422 "$(code -X POST -H "$J" -H "$O" -d "$(g T t@example.com 999999 3)" $URL)"
check "score too low rejected"            422 "$(code -X POST -H "$J" -H "$O" -d "$(g T t@example.com 0 3)" $URL)"
check "score as string rejected"          422 "$(code -X POST -H "$J" -H "$O" -d '{"name":"T","email":"t@example.com","score":"500","stage":3}' $URL)"
check "stage 12 rejected"                 422 "$(code -X POST -H "$J" -H "$O" -d "$(g T t@example.com 500 12)" $URL)"
check "valid, FAILS CLOSED without secret" 503 "$(code -X POST -H "$J" -H "$O" -d "$(g T t@example.com 500 3)" $URL)"
echo 'dummy-secret' > "$W/recaptcha-secret.txt"
check "empty captcha token rejected"      403 "$(code -X POST -H "$J" -H "$O" -d '{"name":"T","email":"t@example.com","score":500,"stage":3,"captcha":""}' $URL)"
check "fake captcha token rejected"       403 "$(code -X POST -H "$J" -H "$O" -d "$(g T t@example.com 500 3)" $URL)"
check "nothing stored by rejected posts"  "none" "$([ -e "$W/aitxsol-leads.csv" ] && echo found || python3 -c "import sqlite3,os;f='$W/aitxsol-game.sqlite';print('none' if (not os.path.exists(f) or sqlite3.connect(f).execute('select count(*) from players').fetchone()[0]==0) else 'found')")"
hdrs=$(curl -s --noproxy '*' -D - -o /dev/null $URL)
if echo "$hdrs" | grep -qi '^x-powered-by'; then echo "FAIL  X-Powered-By still sent"; fail=1; else echo "PASS  no X-Powered-By"; fi
exit $fail

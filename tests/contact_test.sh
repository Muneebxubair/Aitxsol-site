#!/usr/bin/env bash
# Regression tests for contact.php. Run: bash tests/contact_test.sh
# Starts PHP's built-in server against a scratch copy; sends no email and needs no network.
set -u
HERE="$(cd "$(dirname "$0")/.." && pwd)"
W="$(mktemp -d)"; mkdir -p "$W/public_html"; cp "$HERE/contact.php" "$HERE/ipcheck.php" "$W/public_html/"
PORT=8099; URL="http://127.0.0.1:$PORT/contact.php"; O='Origin: https://aitxsol.com'; J='Content-Type: application/json'
php -S 127.0.0.1:$PORT -t "$W/public_html" >/dev/null 2>&1 & PID=$!
trap 'kill $PID 2>/dev/null; rm -rf "$W"' EXIT
sleep 1
fail=0
code() { curl -s --noproxy '*' -o /dev/null -w '%{http_code}' "$@"; }
check() { # name expected actual
  if [ "$2" = "$3" ]; then echo "PASS  $1"; else echo "FAIL  $1 (expected $2, got $3)"; fail=1; fi; }
good='{"name":"Test","email":"test@example.com","message":"hello","captcha":"x"}'
long=$(python3 -c "print('a'*1501)")

check "GET rejected"                    405 "$(code $URL)"
check "non-JSON content type rejected"  415 "$(code -X POST -H 'Content-Type: text/plain' -H "$O" -d "$good" $URL)"
check "missing Origin rejected"         403 "$(code -X POST -H "$J" -d "$good" $URL)"
check "foreign Origin rejected"         403 "$(code -X POST -H "$J" -H 'Origin: https://evil.example' -d "$good" $URL)"
check "oversized body rejected"         413 "$(python3 -c "print('{\"message\":\"'+'a'*20000+'\"}')" | code -X POST -H "$J" -H "$O" --data-binary @- $URL)"
check "malformed JSON rejected"         400 "$(code -X POST -H "$J" -H "$O" -d 'not json' $URL)"
check "honeypot silently accepted"      200 "$(code -X POST -H "$J" -H "$O" -d '{"website":"x","name":"a"}' $URL)"
check "message over 1500 rejected"      422 "$(code -X POST -H "$J" -H "$O" -d "{\"name\":\"T\",\"email\":\"t@example.com\",\"message\":\"$long\"}" $URL)"
check "quoted/odd email rejected"       422 "$(code -X POST -H "$J" -H "$O" -d '{"name":"T","email":"\"a b\"@example.com","message":"hi"}' $URL)"
check "empty name rejected"             422 "$(code -X POST -H "$J" -H "$O" -d '{"name":"","email":"t@example.com","message":"hi"}' $URL)"
check "FAILS CLOSED without secret"     503 "$(code -X POST -H "$J" -H "$O" -d "$good" $URL)"

D1=$(python3 -c "import datetime;print(datetime.date.today()+datetime.timedelta(days=5))")
DPAST=$(python3 -c "import datetime;print(datetime.date.today()-datetime.timedelta(days=10))")
DFAR=$(python3 -c "import datetime;print(datetime.date.today()+datetime.timedelta(days=400))")
mlong=$(python3 -c "print('a'*601)")
m() { echo "{\"type\":\"meeting\",\"name\":\"T\",\"email\":\"t@example.com\",\"date\":\"$1\",\"message\":\"$2\",\"captcha\":\"x\"}"; }
check "meeting: past date rejected"        422 "$(code -X POST -H "$J" -H "$O" -d "$(m $DPAST hi)" $URL)"
check "meeting: far-future date rejected"  422 "$(code -X POST -H "$J" -H "$O" -d "$(m $DFAR hi)" $URL)"
check "meeting: bad date format rejected"  422 "$(code -X POST -H "$J" -H "$O" -d "$(m 12/12/2026 hi)" $URL)"
check "meeting: impossible date rejected"  422 "$(code -X POST -H "$J" -H "$O" -d "$(m 2026-02-31 hi)" $URL)"
check "meeting: missing date rejected"     422 "$(code -X POST -H "$J" -H "$O" -d "$(m '' hi)" $URL)"
check "meeting: note over 600 rejected"    422 "$(code -X POST -H "$J" -H "$O" -d "$(m $D1 $mlong)" $URL)"
check "meeting: valid, fails closed"       503 "$(code -X POST -H "$J" -H "$O" -d "$(m $D1 hi)" $URL)"
echo 'dummy-secret' > "$W/recaptcha-secret.txt"
check "empty captcha token rejected"    403 "$(code -X POST -H "$J" -H "$O" -d '{"name":"T","email":"t@example.com","message":"hi","captcha":""}' $URL)"
check "fake captcha token rejected"     403 "$(code -X POST -H "$J" -H "$O" -d "$good" $URL)"
check "meeting: valid, bad captcha 403"   403 "$(code -X POST -H "$J" -H "$O" -d "$(m $D1 hi)" $URL)"
hdrs=$(curl -s --noproxy '*' -D - -o /dev/null $URL)
if echo "$hdrs" | grep -qi '^x-powered-by'; then echo "FAIL  X-Powered-By still sent"; fail=1; else echo "PASS  no X-Powered-By"; fi
check "ipcheck.php is not directly reachable" 404 "$(code http://127.0.0.1:$PORT/ipcheck.php)"
exit $fail

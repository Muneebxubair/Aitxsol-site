#!/usr/bin/env bash
# Tests api/posts.php with PHP's built-in server and a throwaway data folder.
cd "$(dirname "$0")/.."
php -l api/posts.php >/dev/null || { echo "FAIL api syntax"; exit 1; }
D=$(mktemp -d); export AITX_DATA_DIR="$D"; export AITX_TMP_DIR="$D"; P=8791
php -S 127.0.0.1:$P -t . >/dev/null 2>&1 & S=$!; sleep 1
U=http://127.0.0.1:$P/api/posts.php; T=testtoken-$RANDOM-$RANDOM
chk(){ [ "$2" = "$3" ] && echo "PASS  $1" || { echo "FAIL  $1 (got $2, want $3)"; FAILED=1; }; }
code(){ curl -s -o /dev/null -w '%{http_code}' "$@"; }
J='{"num":2,"title":"Golden Jellies #2: Test post","urn":"urn:li:activity:7600000000000000001","urn_ar":"urn:li:activity:7600000000000000002","keywords":"test one","keywords_ar":"اختبار","title_ar":"عنوان"}'
chk "GET empty list ok" "$(code $U)" 200
chk "POST refused before config" "$(code -X POST -d "$J" $U)" 503
printf '<?php return ["token_sha256"=>"%s"];' "$(printf %s "$T" | sha256sum | cut -d' ' -f1)" > "$D/config.php"
chk "POST without token 401" "$(code -X POST -d "$J" $U)" 401
chk "POST wrong token 401" "$(code -X POST -H "Authorization: Bearer nope" -d "$J" $U)" 401
chk "POST valid (Bearer) 200" "$(code -X POST -H "Authorization: Bearer $T" -d "$J" $U)" 200
chk "POST valid (X-Api-Token) 200" "$(code -X POST -H "X-Api-Token: $T" -d "${J/\"num\":2/\"num\":3}" $U)" 200
chk "bad urn 400" "$(code -X POST -H "Authorization: Bearer $T" -d '{"num":4,"title":"x","urn":"urn:li:activity:abc"}' $U)" 400
chk "markup in title 400" "$(code -X POST -H "Authorization: Bearer $T" -d '{"num":4,"title":"<b>x</b>","urn":"urn:li:activity:7600000000000000001"}' $U)" 400
chk "num as string 400" "$(code -X POST -H "Authorization: Bearer $T" -d '{"num":"4","title":"x","urn":"urn:li:activity:7600000000000000001"}' $U)" 400
chk "non-JSON 400" "$(code -X POST -H "Authorization: Bearer $T" -d 'nope' $U)" 400
chk "oversized 413" "$(code -X POST -H "Authorization: Bearer $T" -d "$(head -c 5000 /dev/zero | tr '\0' a)" $U)" 413
chk "PUT 405" "$(code -X PUT $U)" 405
L=$(curl -s $U)
chk "list newest first" "$(echo "$L" | python3 -c 'import sys,json;print([p["num"] for p in json.load(sys.stdin)["posts"]])')" "[3, 2]"
chk "title_ar round trip" "$(curl -s $U | python3 -c 'import sys,json;print(json.load(sys.stdin)["posts"][1]["title_ar"])')" "عنوان"
chk "markup in title_ar 400" "$(code -X POST -H "Authorization: Bearer $T" -d '{"num":5,"title":"x","title_ar":"<b>","urn":"urn:li:activity:7600000000000000001"}' $U)" 400
chk "unicode kept" "$(echo "$L" | python3 -c 'import sys,json;print(json.load(sys.stdin)["posts"][1]["keywords_ar"])')" "اختبار"
curl -s -o /dev/null -X POST -H "Authorization: Bearer $T" -d '{"num":3,"title":"t","urn":"urn:li:activity:7600000000000000001","published":0}' $U
chk "unpublish hides post" "$(curl -s $U | python3 -c 'import sys,json;print([p["num"] for p in json.load(sys.stdin)["posts"]])')" "[2]"
chk "db file not under web root" "$([ -f ./posts.sqlite ] && echo bad || echo ok)" ok
for i in 1 2 3 4 5 6 7 8; do code -X POST -H "Authorization: Bearer bad$i" -d "$J" $U >/dev/null; done
chk "locked after 8 wrong tokens (429)" "$(code -X POST -H "Authorization: Bearer bad9" -d "$J" $U)" 429
chk "lock also stops the right token" "$(code -X POST -H "Authorization: Bearer $T" -d "$J" $U)" 429
chk "spoofed CF-Connecting-IP does not dodge the lock" "$(code -X POST -H "CF-Connecting-IP: 8.8.8.8" -H "X-Forwarded-For: 8.8.4.4" -H "Authorization: Bearer $T" -d "$J" $U)" 429
chk "reading the list still works while locked" "$(code $U)" 200
kill $S 2>/dev/null; rm -rf "$D"
[ -z "$FAILED" ] || exit 1

#!/usr/bin/env bash
# Run before every upload:  bash tests/run_all.sh
# After uploading, check the live site:  python3 -I tests/csp_check.py https://aitxsol.com/
set -e
cd "$(dirname "$0")/.."
python3 build.py
php -l contact.php
bash tests/contact_test.sh
echo "Static checks:"
! grep -nE "innerHTML|document\.write|eval\(|insertAdjacentHTML" index.html team/index.html golden-jellies/index.html && echo "PASS no dangerous DOM sinks"
! grep -n "fonts.googleapis\|fonts.gstatic" index.html team/index.html golden-jellies/index.html && echo "PASS no Google Fonts requests"
for f in index.html team/index.html golden-jellies/index.html ar/index.html ar/team/index.html ar/golden-jellies/index.html; do [ "$(grep -c '<h1' $f)" = 1 ] || { echo "FAIL h1 count in $f"; exit 1; }; done; echo "PASS one h1 per page"
! grep -n "<iframe" golden-jellies/index.html ar/golden-jellies/index.html && echo "PASS no LinkedIn iframe in static HTML (built by script on scroll)"
! grep -nP 'data-urn="(?!urn:li:(activity|share|ugcPost):[0-9]+")' golden-jellies/index.html && echo "PASS embed ids well-formed"

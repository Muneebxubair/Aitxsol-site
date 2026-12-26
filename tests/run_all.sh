#!/usr/bin/env bash
# Run before every upload:  bash tests/run_all.sh
# After uploading, check the live site:  python3 -I tests/csp_check.py https://aitxsol.com/
set -e
cd "$(dirname "$0")/.."
python3 build.py
php -l contact.php
php -l ipcheck.php
php -l scores.php
php tests/ip_test.php
bash tests/contact_test.sh
bash tests/scores_test.sh
bash tests/api_test.sh
echo "Static checks:"
! grep -nE "innerHTML|document\.write|eval\(|insertAdjacentHTML" index.html team/index.html golden-jellies/index.html services/*/index.html ar/services/*/index.html privacy/index.html terms/index.html cookies/index.html ar/privacy/index.html ar/terms/index.html ar/cookies/index.html jelly-game/index.html ar/jelly-game/index.html jelly-game/highscores/index.html ar/jelly-game/highscores/index.html && echo "PASS no dangerous DOM sinks"
! grep -n "fonts.googleapis\|fonts.gstatic" index.html team/index.html golden-jellies/index.html && echo "PASS no Google Fonts requests"
for f in index.html team/index.html golden-jellies/index.html ar/index.html ar/team/index.html ar/golden-jellies/index.html services/*/index.html ar/services/*/index.html privacy/index.html terms/index.html cookies/index.html ar/privacy/index.html ar/terms/index.html ar/cookies/index.html jelly-game/index.html ar/jelly-game/index.html jelly-game/highscores/index.html ar/jelly-game/highscores/index.html; do [ "$(grep -c '<h1' $f)" = 1 ] || { echo "FAIL h1 count in $f"; exit 1; }; done; echo "PASS one h1 per page"
! grep -n "<iframe" golden-jellies/index.html ar/golden-jellies/index.html && echo "PASS no LinkedIn iframe in static HTML (built by script after the visitor chooses)"
! grep -nP 'data-urn="(?!urn:li:(activity|share|ugcPost):[0-9]+")' golden-jellies/index.html && echo "PASS embed ids well-formed"

cat > /tmp/svc_check.py <<'PY'
import re,glob,os,sys
root=os.getcwd(); bad=0
pages=['index.html','team/index.html','golden-jellies/index.html','ar/index.html','ar/team/index.html','ar/golden-jellies/index.html']+sorted(glob.glob('services/*/index.html')+glob.glob('ar/services/*/index.html'))+['privacy/index.html','terms/index.html','cookies/index.html','ar/privacy/index.html','ar/terms/index.html','ar/cookies/index.html','jelly-game/index.html','ar/jelly-game/index.html','jelly-game/highscores/index.html','ar/jelly-game/highscores/index.html']
def exists(p):
    p=p.split('#')[0].split('?')[0]
    if not p.startswith('/'): return True
    f=os.path.join(root,p.lstrip('/'))
    return os.path.isfile(f) or os.path.isfile(os.path.join(f,'index.html'))
for f in pages:
    h=open(f).read()
    for l in re.findall(r'href="(/[^"]*)"',h):
        if not exists(l): print('FAIL broken link',f,l); bad+=1
    ids=set(re.findall(r'\bid="([^"]+)"',h))
    for l in re.findall(r'href="#([^"]+)"',h):
        if l not in ids: print('FAIL dead anchor',f,l); bad+=1
    if f.startswith(('services','ar/services')):
        for pat,name in [(r'<link rel="canonical" href="https://aitxsol.com/(ar/)?services/[a-z-]+/">','canonical'),(r'hreflang="ar"','hreflang ar'),(r'hreflang="en"','hreflang en'),(r'<meta name="description" content="[^"]{60,200}">','description 60-200 chars')]:
            if not re.search(pat,h): print('FAIL',name,f); bad+=1
        if 'AiTxSol – Where AI' in h or 'AiTxSol – حيث' in h: print('FAIL home title leaked',f); bad+=1
home=open('index.html').read()
if '<title>AiTxSol – Where AI, IT and Technology become solutions</title>' not in home: print('FAIL home title changed'); bad+=1
if home.count('class="svc-card"')!=8: print('FAIL home grid cards'); bad+=1
sm=open('sitemap.xml').read()
if sm.count('<loc>')!=32: print('FAIL sitemap url count',sm.count('<loc>')); bad+=1
sys.exit(1 if bad else 0)
PY
for f in index.html ar/index.html; do grep -q 'class="cf-allow"' $f || { echo "FAIL consent checkbox missing in $f"; exit 1; }; done; echo "PASS reCAPTCHA consent checkbox on both home pages"
for f in index.html ar/index.html privacy/index.html ar/cookies/index.html; do grep -q 'href="/\(ar/\)\?privacy/"' $f || { echo "FAIL privacy link missing in $f"; exit 1; }; done; echo "PASS footer legal links"
grep -q "if(!capOn||!allowed()) return Promise.resolve();" src.html && grep -q "if(capOn&&!allowed())" src.html && echo "PASS reCAPTCHA cannot load or run without consent"
grep -q "if(liOK()){" src.html && echo "PASS LinkedIn posts load only after consent"
python3 -I /tmp/svc_check.py && echo "PASS service pages: links, anchors, SEO tags, sitemap, home grid, home title unchanged"

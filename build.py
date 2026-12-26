#!/usr/bin/env python3
"""Build index.html (home), team/index.html and sitemap.xml from src.html.
Each output contains only its own page (one <h1>, one <main>).
Add a page: add an entry to PAGES. Sitemap is generated from PAGES."""
import re, os, datetime
ROOT=os.path.dirname(os.path.abspath(__file__))
SITE=os.environ.get('SITE_URL','https://aitxsol.com').rstrip('/')
src=open(os.path.join(ROOT,'src.html')).read()
import services as SV
src=src.replace('<!--SERVICES-GRID-->',SV.home_grid())
src=src.replace('<!--FOOTER-SERVICES-->','\n          '.join(f'<li><a href="/services/{s["slug"]}/">{s["name"][0]}</a></li>' for s in SV.SERVICES))
TODAY=datetime.date.today().isoformat()

def drop_main(t, open_tag):
    i=t.index(open_tag); j=t.index('</main>',i)+len('</main>')
    return (t[:i]+t[j:]).replace('\n\n\n','\n\n')

ROUTE=re.compile(r"\(function\(\)\{\n  var home=document\.getElementById\('top'\).*?\n  route\(\);\n\}\)\(\);",re.S)
HOME_JS="""(function(){
  var old={'#team':'/team/','#staff-augmentation':'/services/staff-augmentation/','#digital-marketing':'/services/digital-marketing/'};
  if(old[location.hash]){location.replace(old[location.hash]);return}
  var h=location.hash;
  function go(){var h=location.hash; if(h&&h!=='#top'){var el=document.getElementById(h.slice(1)); if(el)setTimeout(function(){el.scrollIntoView()},0)}}
  window.addEventListener('hashchange',go); go();
})();"""
TEAM_JS="""(function(){
  var l=document.querySelector('nav.main a[href="/team/"]'); if(l)l.setAttribute('aria-current','page');
  window.scrollTo(0,0);
})();"""

home=drop_main(drop_main(src,'<main id="team-view" hidden>'),'<main id="jellies-view" hidden>')
assert ROUTE.search(home); home=ROUTE.sub(lambda m:HOME_JS,home)

t=drop_main(drop_main(src,'<main id="top" class="view-home">'),'<main id="jellies-view" hidden>')
t=t.replace('<main id="team-view" hidden>','<main id="team-view">')
assert ROUTE.search(t); t=ROUTE.sub(lambda m:TEAM_JS,t)
for k in ['contact','engagement','process','services','values','work','staff-augmentation','digital-marketing']: t=t.replace(f'href="#{k}"',f'href="/#{k}"')
t=t.replace('href="#top"','href="/"')
R=[("<title>AiTxSol – Where AI, IT and Technology become solutions</title>","<title>Our team – AiTxSol</title>"),
('content="AiTxSol is a software, AI and customer support company. Honest estimates, visible progress, clear ownership and work built to a high standard."','content="Meet the people behind AiTxSol: our founder Muneeb Zubair and the architects, developers, DevOps, support and HR leads who work as one family."'),
('<link rel="canonical" href="https://aitxsol.com/">','<link rel="canonical" href="https://aitxsol.com/team/">'),
('<meta property="og:title" content="AiTxSol – Where AI, IT and Technology become solutions">','<meta property="og:title" content="Our team – AiTxSol">'),
('<meta property="og:description" content="Software, AI and customer support delivered with honest estimates, visible progress and clear ownership.">','<meta property="og:description" content="Meet the founder and the go-to people in the AiTxSol family.">'),
('<meta property="og:url" content="https://aitxsol.com/">','<meta property="og:url" content="https://aitxsol.com/team/">'),
('<meta name="twitter:title" content="AiTxSol – Where AI, IT and Technology become solutions">','<meta name="twitter:title" content="Our team – AiTxSol">'),
('<meta name="twitter:description" content="Software, AI and customer support delivered with honest estimates, visible progress and clear ownership.">','<meta name="twitter:description" content="Meet the founder and the go-to people in the AiTxSol family.">')]
for a,b in R:
    assert a in t,a[:60]; t=t.replace(a,b,1)


# ---- Golden Jellies page ----
J_JS="""(function(){
  window.scrollTo(0,0);
})();"""
jp=drop_main(drop_main(src,'<main id="top" class="view-home">'),'<main id="team-view" hidden>')
jp=jp.replace('<main id="jellies-view" hidden>','<main id="jellies-view">')
assert ROUTE.search(jp); jp=ROUTE.sub(lambda m:J_JS,jp)
for k in ['contact','engagement','process','services','values','work','staff-augmentation','digital-marketing']: jp=jp.replace(f'href="#{k}"',f'href="/#{k}"')
jp=jp.replace('href="#top"','href="/"')
JR=[("<title>AiTxSol – Where AI, IT and Technology become solutions</title>","<title>Golden Jellies – AiTxSol</title>"),
('content="AiTxSol is a software, AI and customer support company. Honest estimates, visible progress, clear ownership and work built to a high standard."','content="Golden Jellies: short, practical tips on software, AI and support from the AiTxSol team, shared on LinkedIn."'),
('<link rel="canonical" href="https://aitxsol.com/">','<link rel="canonical" href="https://aitxsol.com/golden-jellies/">'),
('<meta property="og:title" content="AiTxSol – Where AI, IT and Technology become solutions">','<meta property="og:title" content="Golden Jellies – AiTxSol">'),
('<meta property="og:description" content="Software, AI and customer support delivered with honest estimates, visible progress and clear ownership.">','<meta property="og:description" content="Short, practical tips from the AiTxSol team, shared on LinkedIn.">'),
('<meta property="og:url" content="https://aitxsol.com/">','<meta property="og:url" content="https://aitxsol.com/golden-jellies/">'),
('<meta name="twitter:title" content="AiTxSol – Where AI, IT and Technology become solutions">','<meta name="twitter:title" content="Golden Jellies – AiTxSol">'),
('<meta name="twitter:description" content="Software, AI and customer support delivered with honest estimates, visible progress and clear ownership.">','<meta name="twitter:description" content="Short, practical tips from the AiTxSol team, shared on LinkedIn.">')]
for a_,b_ in JR:
    assert a_ in jp,a_[:60]; jp=jp.replace(a_,b_,1)


# ---- Service pages ----
SV_JS="(function(){\n  window.scrollTo(0,0);\n})();"
def service_page(s):
    p=drop_main(drop_main(src,'<main id="team-view" hidden>'),'<main id="jellies-view" hidden>')
    i=p.index('<main id="top" class="view-home">'); j=p.index('</main>',i)+len('</main>')
    p=p[:i]+SV.main_html(s)+p[j:]
    assert ROUTE.search(p); p=ROUTE.sub(lambda m:SV_JS,p)
    for k in ['contact','engagement','process','services','values','work']: p=p.replace(f'href="#{k}"',f'href="/#{k}"')
    p=p.replace('href="#top"','href="/"')
    url=f'https://aitxsol.com/services/{s["slug"]}/'; ti=SV.title(s); d=s['desc'][0]
    H=[("<title>AiTxSol – Where AI, IT and Technology become solutions</title>",f"<title>{ti}</title>"),
    ('content="AiTxSol is a software, AI and customer support company. Honest estimates, visible progress, clear ownership and work built to a high standard."',f'content="{d}"'),
    ('<link rel="canonical" href="https://aitxsol.com/">',f'<link rel="canonical" href="{url}">'),
    ('<meta property="og:title" content="AiTxSol – Where AI, IT and Technology become solutions">',f'<meta property="og:title" content="{ti}">'),
    ('<meta property="og:description" content="Software, AI and customer support delivered with honest estimates, visible progress and clear ownership.">',f'<meta property="og:description" content="{d}">'),
    ('<meta property="og:url" content="https://aitxsol.com/">',f'<meta property="og:url" content="{url}">'),
    ('<meta name="twitter:title" content="AiTxSol – Where AI, IT and Technology become solutions">',f'<meta name="twitter:title" content="{ti}">'),
    ('<meta name="twitter:description" content="Software, AI and customer support delivered with honest estimates, visible progress and clear ownership.">',f'<meta name="twitter:description" content="{d}">')]
    for a_,b_ in H:
        assert a_ in p,a_[:60]; p=p.replace(a_,b_,1)
    return p
SPAGES={s['slug']:service_page(s) for s in SV.SERVICES}


# ---- Legal pages (privacy, terms, cookies) ----
import legal as LG
def legal_page(slug, lang):
    d=(LG.AR if lang=='ar' else LG.EN)[slug]
    p=drop_main(drop_main(src,'<main id="team-view" hidden>'),'<main id="jellies-view" hidden>')
    i=p.index('<main id="top" class="view-home">'); j=p.index('</main>',i)+len('</main>')
    p=p[:i]+LG.main_html(slug,lang)+p[j:]
    assert ROUTE.search(p)
    js="(function(){\n  window.scrollTo(0,0);\n"+(("  "+LG.RESET_JS[lang]+"\n") if slug=='cookies' else "")+"})();"
    p=ROUTE.sub(lambda m:js,p)
    for k in ['contact','engagement','process','services','values','work']: p=p.replace(f'href="#{k}"',f'href="/#{k}"')
    p=p.replace('href="#top"','href="/"')
    url=f'https://aitxsol.com/{slug}/'; ti=d['title']; de=d['desc']
    H=[("<title>AiTxSol – Where AI, IT and Technology become solutions</title>",f"<title>{ti}</title>"),
    ('content="AiTxSol is a software, AI and customer support company. Honest estimates, visible progress, clear ownership and work built to a high standard."',f'content="{de}"'),
    ('<link rel="canonical" href="https://aitxsol.com/">',f'<link rel="canonical" href="{url}">'),
    ('<meta property="og:title" content="AiTxSol – Where AI, IT and Technology become solutions">',f'<meta property="og:title" content="{ti}">'),
    ('<meta property="og:description" content="Software, AI and customer support delivered with honest estimates, visible progress and clear ownership.">',f'<meta property="og:description" content="{de}">'),
    ('<meta property="og:url" content="https://aitxsol.com/">',f'<meta property="og:url" content="{url}">'),
    ('<meta name="twitter:title" content="AiTxSol – Where AI, IT and Technology become solutions">',f'<meta name="twitter:title" content="{ti}">'),
    ('<meta name="twitter:description" content="Software, AI and customer support delivered with honest estimates, visible progress and clear ownership.">',f'<meta name="twitter:description" content="{de}">')]
    for a_,b_ in H:
        assert a_ in p,a_[:60]; p=p.replace(a_,b_,1)
    return p
LPAGES={(s_,l_):legal_page(s_,l_) for s_ in LG.SLUGS for l_ in ('en','ar')}

import ar as AR
import re as _re
def _twin(html, lang):
    # Each post may carry data-urn-ar (its Arabic twin on LinkedIn). The Arabic page embeds the twin,
    # the English page ignores it. Posts without data-urn-ar use the same post on both pages.
    def fix(m):
        art=m.group(0)
        k=_re.search(r' data-kw-ar="([^"]*)"',art)
        if k:
            art=art.replace(k.group(0),'')
            if lang=='ar': art=_re.sub(r'(data-keywords="[^"]*)"',lambda m:m.group(1)+' '+k.group(1)+'"',art,count=1)
        ta=_re.search(r' data-title-ar="([^"]*)"',art)
        if ta:
            art=art.replace(ta.group(0),'')
            if lang=='ar': art=_re.sub(r'<h2 lang="en" dir="ltr">[^<]*</h2>',lambda m:'<h2 lang="ar" dir="rtl">'+ta.group(1)+'</h2>',art,count=1)
        t=_re.search(r' data-urn-ar="([^"]*)"',art)
        if not t: return art
        art=art.replace(t.group(0),'')
        if lang=='ar':
            old=_re.search(r'data-urn="([^"]*)"',art).group(1)
            art=art.replace(old,t.group(1))
        return art
    return _re.sub(r'<article class="jx"[\s\S]*?</article>',fix,html)
import json as _json
def _render_posts():
    posts=_json.load(open(os.path.join(ROOT,'posts.json'),encoding='utf-8'))
    posts=sorted([p for p in posts if p.get('published',1)],key=lambda p:-p['num'])
    assert posts, 'posts.json has no published posts'
    out=[]
    for p in posts:
        for k in ('urn','urn_ar'):
            if p.get(k): assert _re.fullmatch(r'urn:li:(activity|share|ugcPost):\d{10,25}',p[k]),(p['num'],k)
        for k in ('title','title_ar','keywords','keywords_ar'):
            assert '<' not in p.get(k,'') and '>' not in p.get(k,'') and '"' not in p.get(k,''),(p['num'],k)
        ua=f' data-urn-ar="{p["urn_ar"]}"' if p.get('urn_ar') else ''
        ka=f' data-kw-ar="{p["keywords_ar"]}"' if p.get('keywords_ar') else ''
        ka+=f' data-title-ar="{p["title_ar"]}"' if p.get('title_ar') else ''
        out.append(f'''<article class="jx" data-num="{p['num']}" data-urn="{p['urn']}"{ua} data-keywords="{p['keywords']}"{ka}>
          <h2 lang="en" dir="ltr">{p['title']}</h2>
          <div class="jbox">
            <p>LinkedIn shows this post. It loads when you choose to show it.</p>
            <button type="button" class="btn btn-amber jload">Show post from LinkedIn</button>
          </div>
          <a class="jlink" href="https://www.linkedin.com/feed/update/{p['urn']}/" target="_blank" rel="noopener noreferrer">Open on LinkedIn</a>
        </article>''')
    return '\n        '.join(out)
assert '<!--POSTS-->' in jp
jp=jp.replace('<!--POSTS-->',_render_posts())
jp_en=_twin(jp,'en'); jp_ar=_twin(jp,'ar')
PAGES=[('/','index.html',AR.english_alternates(home,'home')),('/team/','team/index.html',AR.english_alternates(t,'team')),
       ('/golden-jellies/','golden-jellies/index.html',AR.english_alternates(jp_en,'jellies')),
       ('/ar/','ar/index.html',AR.arabic(home,'home')),('/ar/team/','ar/team/index.html',AR.arabic(t,'team')),
       ('/ar/golden-jellies/','ar/golden-jellies/index.html',AR.arabic(jp_ar,'jellies'))]
for s_ in SV.SERVICES:
    sl=s_['slug']
    PAGES.append((f'/services/{sl}/',f'services/{sl}/index.html',AR.english_alternates(SPAGES[sl],'svc-'+sl)))
for s_ in SV.SERVICES:
    sl=s_['slug']
    PAGES.append((f'/ar/services/{sl}/',f'ar/services/{sl}/index.html',AR.arabic(SPAGES[sl],'svc-'+sl)))
for s_ in LG.SLUGS:
    PAGES.append((f'/{s_}/',f'{s_}/index.html',AR.english_alternates(LPAGES[(s_,'en')],s_)))
for s_ in LG.SLUGS:
    PAGES.append((f'/ar/{s_}/',f'ar/{s_}/index.html',AR.arabic(LPAGES[(s_,'ar')],s_)))
import game as GM
for _f,_h in GM.pages().items(): PAGES.append(('/'+_f[:-10],_f,_h))
os.makedirs(os.path.join(ROOT,'ar','team'),exist_ok=True)
os.makedirs(os.path.join(ROOT,'team'),exist_ok=True)
os.makedirs(os.path.join(ROOT,'golden-jellies'),exist_ok=True)
os.makedirs(os.path.join(ROOT,'ar','golden-jellies'),exist_ok=True)
for path,f,html in PAGES:
    os.makedirs(os.path.dirname(os.path.join(ROOT,f)),exist_ok=True)
    open(os.path.join(ROOT,f),'w').write(html)
ALT={'/jelly-game/':'/ar/jelly-game/','/ar/jelly-game/':'/jelly-game/','/jelly-game/highscores/':'/ar/jelly-game/highscores/','/ar/jelly-game/highscores/':'/jelly-game/highscores/','/':'/ar/','/team/':'/ar/team/','/golden-jellies/':'/ar/golden-jellies/','/ar/':'/','/ar/team/':'/team/','/ar/golden-jellies/':'/golden-jellies/'}
for s_ in SV.SERVICES:
    ALT[f'/services/{s_["slug"]}/']=f'/ar/services/{s_["slug"]}/'; ALT[f'/ar/services/{s_["slug"]}/']=f'/services/{s_["slug"]}/'
for s_ in LG.SLUGS: ALT[f'/{s_}/']=f'/ar/{s_}/'; ALT[f'/ar/{s_}/']=f'/{s_}/'
def entry(p):
    en,arp=(p,ALT[p]) if not p.startswith('/ar/') else (ALT[p],p)
    return (f'  <url><loc>{SITE}{p}</loc><lastmod>{TODAY}</lastmod>\n'
            f'    <xhtml:link rel="alternate" hreflang="en" href="{SITE}{en}"/>\n'
            f'    <xhtml:link rel="alternate" hreflang="ar" href="{SITE}{arp}"/>\n  </url>\n')
urls=''.join(entry(p) for p,_,_ in PAGES)
open(os.path.join(ROOT,'sitemap.xml'),'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'+urls+'</urlset>\n')
open(os.path.join(ROOT,'robots.txt'),'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')

# ---- 404 page (not in sitemap; served by ErrorDocument) ----
NF_CSS="""
.nf{background:var(--navy);color:var(--white);padding:104px 0 128px;position:relative;overflow:hidden}
.nf .nfw{max-width:var(--wrap);margin:0 auto;padding:0 28px;position:relative;z-index:2}
.nf .nf-code{color:var(--amber);font-weight:600;font-size:1rem;margin:0 0 14px}
.nf h1{font-size:clamp(2.4rem,5vw,4rem);font-weight:700;max-width:14em;color:var(--white)}
.nf p.lede{margin-top:22px;font-size:1.2rem;color:#D3D6DB;max-width:34em}
.nf .actions{margin-top:34px;display:flex;gap:14px;flex-wrap:wrap}
.nf .ar-note{margin-top:34px;font-size:1rem;color:#D3D6DB}
.nf .ar-note a{color:var(--white);text-decoration:underline;text-underline-offset:4px}
@media (max-width:640px){.nf{padding:64px 0 88px}}
"""
NF_MAIN='''<main id="top" class="view-404">
  <section class="nf">
    <div class="nfw">
      <p class="nf-code">Error 404</p>
      <h1>That page isn't here.</h1>
      <p class="lede">The link may be out of date, or the address was typed a little differently. These will get you back on track.</p>
      <div class="actions">
        <a class="btn btn-amber" href="/">Back to home</a>
        <a class="btn btn-light" href="/team/">Meet the team</a>
        <a class="btn btn-light" href="/#contact">Talk to us</a>
      </div>
      <p class="ar-note" dir="rtl" lang="ar" style="text-align:left"><a href="/ar/" hreflang="ar">الصفحة غير موجودة. العودة إلى النسخة العربية</a></p>
    </div>
  </section>
</main>'''
nf=drop_main(drop_main(src,'<main id="team-view" hidden>'),'<main id="jellies-view" hidden>')
nf=ROUTE.sub(lambda m:"(function(){})();",nf)
i=nf.index('<main id="top" class="view-home">'); j=nf.index('</main>',i)+len('</main>')
nf=nf[:i]+NF_MAIN+nf[j:]
for k in ['contact','engagement','process','services','values','work','staff-augmentation','digital-marketing']: nf=nf.replace(f'href="#{k}"',f'href="/#{k}"')
nf=nf.replace('href="#top"','href="/"')
nf=re.sub(r'<script type="application/ld\+json">.*?</script>\n?','',nf,flags=re.S)
nf=re.sub(r'<link rel="(canonical|alternate)"[^>]*>\n?','',nf)
nf=re.sub(r'<meta property="og:[^>]*>\n?|<meta name="twitter:[^>]*>\n?','',nf)
nf=nf.replace('<meta name="robots" content="index, follow, max-image-preview:large">','<meta name="robots" content="noindex">')
nf=nf.replace("<title>AiTxSol – Where AI, IT and Technology become solutions</title>","<title>Page not found – AiTxSol</title>")
nf=re.sub(r'<meta name="description" content="[^"]*">','<meta name="description" content="This page could not be found.">',nf,count=1)
nf=nf.replace('</style>',NF_CSS+'</style>',1)
assert 'noindex' in nf and 'Error 404' in nf
open(os.path.join(ROOT,'404.html'),'w').write(nf)
open(os.path.join(ROOT,'404.shtml'),'w').write(nf)   # GoDaddy/cPanel serves 404.shtml for missing URLs
print('built',[f for _,f,_ in PAGES])

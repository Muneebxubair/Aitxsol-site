# -*- coding: utf-8 -*-
"""Jelly Chase: a small Pac-Man style game. Elly eats dots, grabs a power pill and catches the service icons;
each catch opens a popup on how AiTxSol helps with that service, and the game resumes when it is closed.
Builds /jelly-game/index.html (EN) and /ar/jelly-game/index.html (AR). Service copy comes from services.py."""
import json, re
import services as SV

TXT = {
 'en': dict(lang='en', dir='ltr', title='Jelly Chase – AiTxSol', home='/', home_t='Back to AiTxSol',
   desc='A small game from AiTxSol: guide Elly the jelly, grab a power pill and catch the Sols to see how we help.',
   h1='Jelly Chase', score='Score', lives='Lives', met='Services met',
   how_t='How to play',
   b_name='Bubble Reef', b_in_t='Secret level!', b_in_p='Pop the bubbles to swim back to the chase.', b_hud='Bonus',
   b_aim='Drag to aim, release to shoot', b_aim_k='Arrow keys aim, Space shoots', b_clr='Reef %d cleared',
   b_fail_t='The bubbles got too close', b_fail_p='Try this bubble stage again.', b_retry='Try again', b_leave='Back to the chase',
   b_done_t='Bubble Reef cleared', b_done_p='Elly earns 1,000 bonus points, and an extra life if she has room for one.',
   how_alt='Elly the jellyfish chasing glowing Sols that carry AiTxSol services',
   how=['Guide Elly the jelly with the arrow keys, WASD or a swipe.', 'Eat all the dots and keep away from the Sols, the glowing orbs that carry our services.',
        'Grab a glowing pill, then catch a Sol to see how we help with that service.'],
   start='Start', again='Play again', resume='Resume', paused='Paused', tap='Tap or press any key to resume.',
   back='Back to the game', how_help='How we help', see='See the full service', cta='Start a conversation', cta_href='/#contact',
   over_t='Game over', won_t='Reef cleared', over_p='Elly ran out of lives.', won_p='Every dot is eaten.',
   met_n='You have met %d of %d services.', met_all='You have met all %d services. Thank you for playing.',
   pad='Controls', up='Up', down='Down', left='Left', right='Right', svc_base='/services/',
   jt='Jelly Chase, a game starring Elly the jelly. Use the arrow keys or swipe to move.',
   stage='Stage', clear_t='Stage cleared', clear_p='Elly swims on to the next stage.', next='Next stage',
   save='Save my score', board='High scores', joy='Joystick',
   won_all_t='All 11 stages cleared', won_all_p='Elly has swum through every stage, including the 3D dive.',
   stages=['Amber Reef','Sunlit Shallows','Lime Kelp','Green Current','Cyan Lagoon','Blue Deep','Violet Drift','Orchid Garden','Red Trench','Pearl Abyss','The 3D Dive']),
 'ar': dict(lang='ar', dir='rtl', title='مطاردة الجيلي – AiTxSol', home='/ar/', home_t='العودة إلى AiTxSol',
   desc='لعبة صغيرة من AiTxSol: وجّه «إيلي» الجيلي، والتقط حبة القوة، ثم أمسك «السولز» لترى كيف نساعدك.',
   h1='مطاردة الجيلي', score='النقاط', lives='المحاولات', met='الخدمات التي تعرفت عليها',
   how_t='طريقة اللعب',
   b_name='شعاب الفقاعات', b_in_t='مرحلة سرّية!', b_in_p='فرقع الفقاعات لتعود إلى المطاردة.', b_hud='مكافأة',
   b_aim='اسحب للتصويب وارفع إصبعك للإطلاق', b_aim_k='الأسهم للتصويب ومفتاح المسافة للإطلاق', b_clr='اكتملت شعاب الفقاعات %d',
   b_fail_t='اقتربت الفقاعات كثيراً', b_fail_p='جرّب هذه المرحلة مرة أخرى.', b_retry='حاول مجدداً', b_leave='العودة إلى المطاردة',
   b_done_t='اكتملت شعاب الفقاعات', b_done_p='تنال إيلي 1000 نقطة إضافية، وحياة جديدة إن كان لديها مكان لها.',
   how_alt='إيلي قنديل البحر تطارد كرات «السولز» المضيئة التي تحمل خدمات AiTxSol',
   how=['وجّه «إيلي» الجيلي بأسهم لوحة المفاتيح أو WASD أو بالسحب على الشاشة.', 'التهم كل النقاط وابتعد عن «السولز»، الكرات المضيئة التي تحمل خدماتنا.',
        'التقط حبة مضيئة، ثم أمسك «سول» لترى كيف نساعدك في تلك الخدمة.'],
   start='ابدأ', again='العب مجدداً', resume='متابعة', paused='متوقفة مؤقتاً', tap='المس الشاشة أو اضغط أي مفتاح للمتابعة.',
   back='العودة إلى اللعبة', how_help='كيف نساعدك', see='اطّلع على الخدمة كاملة', cta='ابدأ المحادثة', cta_href='/ar/#contact',
   over_t='انتهت اللعبة', won_t='تم تنظيف الشعاب', over_p='نفدت محاولات إيلي.', won_p='التُهمت كل النقاط.',
   met_n='تعرّفت على %d من %d خدمات.', met_all='تعرّفت على كل الخدمات الـ%d. شكراً لعبك معنا.',
   pad='أزرار التحكم', up='أعلى', down='أسفل', left='يسار', right='يمين', svc_base='/ar/services/',
   jt='مطاردة الجيلي، لعبة بطلتها إيلي. استخدم أسهم لوحة المفاتيح أو اسحب على الشاشة للتحرك.',
   stage='المرحلة', clear_t='اكتملت المرحلة', clear_p='تسبح إيلي إلى المرحلة التالية.', next='المرحلة التالية',
   save='احفظ نتيجتي', board='أعلى النتائج', joy='عصا التحكم',
   won_all_t='اكتملت المراحل الـ11', won_all_p='عبرت إيلي كل المراحل، ومنها الغوص ثلاثي الأبعاد.',
   stages=['الشعاب العنبرية','المياه المشمسة','عشب الجير','التيار الأخضر','البحيرة الفيروزية','الأعماق الزرقاء','الانجراف البنفسجي','حديقة الأوركيد','الخندق الأحمر','لؤلؤ الأعماق','الغوص ثلاثي الأبعاد']),
}

def _icon(slug):
    svg = SV.ICON[slug]
    svg = svg.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" width="96" height="96" ', 1)
    svg = svg.replace('currentColor', '#FFFFFF').replace('aria-hidden="true" focusable="false" ', '')
    svg = svg.replace('>', '><style>.mk{fill:#fff}</style>', 1)
    return svg

def _chip(slug):
    return SV.ICON[slug]

def _data(i):
    out = []
    for s in SV.SERVICES:
        out.append(dict(slug=s['slug'], name=s['name'][i], p=s['p'][i], bullets=[b[i] for b in s['bullets']],
                        icon=_icon(s['slug'])))
    return out

CSS = r'''
@font-face{font-family:"Bricolage Grotesque";font-style:normal;font-weight:200 800;font-display:swap;src:url(/fonts/bricolage-grotesque-latin-opsz.woff2) format("woff2");unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
@font-face{font-family:"Hanken Grotesk";font-style:normal;font-weight:400;font-display:swap;src:url(/fonts/hanken-grotesk-latin-400.woff2) format("woff2");unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
@font-face{font-family:"Hanken Grotesk";font-style:normal;font-weight:600;font-display:swap;src:url(/fonts/hanken-grotesk-latin-600.woff2) format("woff2");unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
@font-face{font-family:"IBM Plex Sans Arabic";font-weight:400;font-style:normal;font-display:swap;src:url(/fonts/ibm-plex-sans-arabic-400.woff2) format("woff2")}
@font-face{font-family:"IBM Plex Sans Arabic";font-weight:600;font-style:normal;font-display:swap;src:url(/fonts/ibm-plex-sans-arabic-600.woff2) format("woff2")}
:root{--amber:#F7792B;--gold:#F5B93A;--bg:#14161A;--panel:#1B1D20;--line:#383C42;--ink:#EDEFF1;--mute:#A9AFB8}
*{box-sizing:border-box}
html,body{margin:0;background:var(--bg);color:var(--ink);font-family:"Hanken Grotesk",system-ui,sans-serif;-webkit-text-size-adjust:100%}
html[lang=ar] body{font-family:"IBM Plex Sans Arabic","Hanken Grotesk",system-ui,sans-serif}
body{min-height:100vh;min-height:100dvh;display:flex;flex-direction:column;overflow-x:hidden}
a{color:var(--gold)}
.top{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:10px 14px;border-bottom:1px solid var(--line);background:var(--panel)}
.top a.back{display:inline-flex;align-items:center;gap:8px;min-height:40px;color:var(--ink);text-decoration:none;font-weight:600;font-size:.95rem}
.top a.back:hover{color:var(--gold)}
.top a.back svg{width:18px;height:18px}
[dir=rtl] .top a.back svg{transform:scaleX(-1)}
h1{font-family:"Bricolage Grotesque","Hanken Grotesk",sans-serif;font-size:1.15rem;margin:0;font-weight:700;letter-spacing:.01em}
html[lang=ar] h1{font-family:"IBM Plex Sans Arabic",sans-serif}
.hud{display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:10px 22px;padding:10px 12px 4px;font-size:.92rem}
.hud b{color:var(--gold);font-variant-numeric:tabular-nums}
.lives{display:inline-flex;gap:5px;vertical-align:middle}
.lives i{width:12px;height:12px;border-radius:50% 50% 30% 30%;background:var(--amber);display:block}
.lives i.off{background:#3A3D43}
.met{display:flex;align-items:center;gap:6px}
.chips{display:flex;gap:4px}
.chip{width:26px;height:26px;border-radius:8px;border:1px solid #50565F;color:#6B717A;display:flex;align-items:center;justify-content:center;transition:all .3s}
.chip svg{width:17px;height:17px}
.chip.on{border-color:var(--amber);color:var(--amber);background:rgba(247,121,43,.14)}
.stage{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-start;padding:6px 8px 10px;min-height:0}
.board{position:relative;line-height:0}
canvas{display:block;touch-action:none;border-radius:12px;background:#101216;outline:none}
canvas:focus-visible{box-shadow:0 0 0 2px var(--gold)}
.ov{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;background:rgba(16,18,22,.86);border-radius:12px;padding:16px;line-height:1.45;z-index:5}
.ov[hidden]{display:none}
.ov{overflow:auto}.ov .card{margin:auto}
.card{max-width:360px;text-align:center}
.card h2{font-family:"Bricolage Grotesque","Hanken Grotesk",sans-serif;margin:0 0 8px;font-size:1.5rem}
html[lang=ar] .card h2{font-family:"IBM Plex Sans Arabic",sans-serif}
.card p,.card li{color:#D5D9DF;font-size:.95rem;margin:6px 0}
.card .small{font-size:.88rem;margin-top:14px}
.card .hero{display:block;width:100%;height:auto;aspect-ratio:640/378;border-radius:12px;margin:0 0 12px;border:1px solid rgba(247,121,43,.35)}
@media (max-width:520px){.card .hero{width:56%;margin:0 auto 8px}}
@media (max-height:560px){.card .hero{display:none}}
.card ul{list-style:none;padding:0;margin:8px 0 14px;text-align:start}
.card ul li{padding-inline-start:18px;position:relative}
.card ul li::before{content:"";position:absolute;inset-inline-start:0;top:.55em;width:7px;height:7px;border-radius:50%;background:var(--amber)}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:46px;padding:0 24px;border-radius:999px;border:1.5px solid var(--amber);background:var(--amber);color:#1B1D20;font:inherit;font-weight:700;font-size:1rem;cursor:pointer;text-decoration:none}
.btn:hover{background:#ff8d45}
.btn.ghost{background:transparent;color:var(--ink);border-color:#50565F}
.btn.ghost:hover{border-color:var(--gold);color:var(--gold)}
.btn:focus-visible,.pad button:focus-visible,.pop .x:focus-visible{outline:2px solid var(--gold);outline-offset:3px}
.row{display:flex;gap:10px;justify-content:center;flex-wrap:wrap}
.joy{display:none;margin-top:8px;direction:ltr;touch-action:none;-webkit-user-select:none;user-select:none;-webkit-tap-highlight-color:transparent}
.joy svg{display:block;width:168px;height:150px;touch-action:none;outline:none}
.joy:focus-visible{outline:2px solid var(--gold);outline-offset:4px;border-radius:16px}
@media (pointer:coarse){.joy{display:block}}
.pop{position:fixed;inset:0;z-index:50;display:flex;align-items:center;justify-content:center;padding:16px;background:rgba(8,9,11,.78)}
.sr{position:absolute;width:1px;height:1px;margin:-1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.leave{position:absolute;bottom:8px;left:8px;z-index:4;line-height:1.2;font:600 .78rem "Hanken Grotesk",sans-serif;background:rgba(16,18,22,.82);color:#EDEFF1;border:1px solid #50565F;border-radius:999px;padding:6px 12px;cursor:pointer}
.leave[hidden],.btn[hidden]{display:none}
body.bub .joy{visibility:hidden}
.pop[hidden]{display:none}
.pop .box{position:relative;width:min(460px,100%);max-height:calc(100dvh - 32px);overflow:auto;background:var(--panel);border:1.5px solid var(--amber);border-radius:20px;padding:24px 22px 22px;box-shadow:0 18px 60px rgba(0,0,0,.6)}
.pop .ic{width:64px;height:64px;border-radius:16px;border:1.5px solid var(--amber);color:var(--amber);display:flex;align-items:center;justify-content:center;margin-bottom:12px}
.pop .ic svg{width:38px;height:38px}
.pop .ic .mk{fill:#fff}
.pop .kick{margin:0;color:var(--gold);font-size:.85rem;font-weight:600}
.pop h2{font-family:"Bricolage Grotesque","Hanken Grotesk",sans-serif;font-size:1.5rem;margin:2px 0 10px;line-height:1.2}
html[lang=ar] .pop h2{font-family:"IBM Plex Sans Arabic",sans-serif}
.pop p{margin:0 0 12px;color:#D5D9DF;line-height:1.55}
.pop ul{margin:0 0 16px;padding:0;list-style:none}
.pop li{position:relative;padding-inline-start:20px;margin:7px 0;color:#E6E9ED;line-height:1.45}
.pop li::before{content:"";position:absolute;inset-inline-start:0;top:.55em;width:8px;height:8px;border-radius:50%;background:var(--amber)}
.pop .more{display:inline-block;margin-bottom:16px;font-size:.92rem}
.pop .btn{width:100%}
@media (prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}
'''

JS = r'''
(function(){
"use strict";
var SVC=window.__SVC, TX=window.__TX, LANG=document.documentElement.lang, HS=window.__HS;
var TOPB=[["#........#","#o##.###.#","#.........","#.##.#.###","#....#...#"],
["#.........","#o#.#.##.#","#.....##..","#####.##.#","####..##.#"],
["#.........","#o####.#.#","#.####...#","#..#####..","##.......#"],
["#.........","#o#.##.#.#","#.#.##....","#....#####","###..#####"],
["#.........","#o##.#####","#....#####","###.#...##","###...#..."]];
var BOTB=[["#........#","#.##.###.#","#o.#.....P","##.#.#.###","#....#...#","#.######.#","#........."],
["#.........","#.##.#..#.","#o.#...#.P","##.#.#...#","##...#####","###.######","###......."],
["#.........","#.####.##.","#o.##..##P","#..##.###.","#.###.###.","#.###.###.","#........."],
["#.........","#.##.#####","#o##.###.P","#........#","##.#####..","##..######","##........"],
["#.........","#.###.#.##","#o#......P","#.#..##.##","#.##......","#.###.####","#........."]];
var MIDB=["####.### # ###.####","   #.#       #.#   ","####.# ##-## #.####","    .  #   #  .    ","####.# ##### #.####","   #.#       #.#   ","####.# ##### #.####"];
var PAIRS=[[0,0],[1,1],[2,2],[3,3],[4,4],[4,0],[0,1],[3,2],[2,3],[1,4],[2,1]];
var PAL=['#F7792B','#F5C518','#A3E635','#34D399','#22D3EE','#5B8CFF','#A78BFA','#E879F9','#F0525A','#E8EEF5','#22D3EE'];
var STAGES=11, MAP=[];
function mir(h){return h+h.slice(0,9).split('').reverse().join('')}
function mapFor(n){
  var pr=PAIRS[n-1], full='###################', out=[full], i;
  for(i=0;i<5;i++) out.push(mir(TOPB[pr[0]][i]));
  for(i=0;i<7;i++) out.push(MIDB[i]);
  for(i=0;i<7;i++) out.push(mir(BOTB[pr[1]][i]));
  out.push(full); return out;
}
function rgb(h,a){var n=parseInt(h.slice(1),16); return 'rgba('+(n>>16)+','+((n>>8)&255)+','+(n&255)+','+a+')'}
var COLS=19, ROWS=21;
var hatchUsed=false, grid, dotsLeft, score, lives, learned=[], seq=0, stage=1, bannerT=0;
var cv=document.getElementById('cv'), g=cv.getContext('2d'), ts=24, dpr=1;
var imgs=[], imgsReady=0;
var COL=['#F7792B','#3FC1C9','#E86AA6','#8FB8FF'];
var DIRS=[[1,0],[-1,0],[0,1],[0,-1]];
var state='ready', stateT=0, fright=0, jelly, ghosts=[], clock=0, mouth=0, want=[0,0], pulse=0, floats=[];
var $=function(id){return document.getElementById(id)};

/* service icons as images for the canvas */
SVC.forEach(function(s,i){
  var im=new Image(); im.onload=function(){imgsReady++}; im.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(s.icon); imgs.push(im);
});

function parse(){
  MAP=mapFor(stage); grid=[]; dotsLeft=0;
  for(var y=0;y<ROWS;y++){grid.push([]);
    for(var x=0;x<COLS;x++){
      var ch=MAP[y].charAt(x), v=0;
      if(ch==='#')v=1; else if(ch==='.'){v=2;dotsLeft++} else if(ch==='o'){v=3;dotsLeft++} else if(ch==='-')v=4;
      grid[y].push(v);
    }}
  /* enclosed empty pockets that nobody can reach are drawn as rock */
  var seen={}, st=[[9,15],[9,9]];
  while(st.length){ var c=st.pop(), k=c[0]+','+c[1]; if(seen[k]) continue; seen[k]=1;
    DIRS.forEach(function(d){ var nx=wrapX(c[0]+d[0]), ny=c[1]+d[1]; if(ny<0||ny>=ROWS) return; var v=grid[ny][nx]; if(v!==1&&v!==4) st.push([nx,ny]) }) }
  for(var y2=0;y2<ROWS;y2++)for(var x2=0;x2<COLS;x2++){ if(grid[y2][x2]===0&&!seen[x2+','+y2]) grid[y2][x2]=1 }
  /* a secret hatch in the floor of stage 1, drawn exactly like the wall around it */
  if(stage===1&&!hatchUsed) grid[ROWS-1][9]=5;
}
function isHatch(x,y){ return y>=0&&y<ROWS&&grid[y][wrapX(x)]===5 }
function wrapX(x){return x<0?COLS-1:(x>=COLS?0:x)}
function wall(x,y){ if(y<0||y>=ROWS) return true; x=wrapX(x); var v=grid[y][x]; return v===1||v===4 }

function usedSvc(){return ghosts.map(function(q){return q.svc})}
function nextSvc(){
  var used=usedSvc(), cand=[], i;
  for(i=0;i<SVC.length;i++){ if(used.indexOf(i)<0) cand.push(i) }
  var fresh=cand.filter(function(k){return learned.indexOf(k)<0});
  var pool=fresh.length?fresh:cand;
  return pool[Math.floor(Math.random()*pool.length)];
}

function resetActors(full){
  jelly={tx:9,ty:15,dx:0,dy:0,t:0,px:9,py:15,face:[-1,0]};
  want=[-1,0];
  var starts=[[9,7],[8,9],[9,9],[10,9]];
  if(full||!ghosts.length){
    ghosts=[];
    for(var i=0;i<4;i++) ghosts.push({idx:i,svc:i,mode:'house',gx:starts[i][0],gy:starts[i][1],tx:0,ty:0,dx:0,dy:0,t:0,px:starts[i][0],py:starts[i][1],rel:0,fr:false});
  } else {
    ghosts.forEach(function(q,i){q.mode='house';q.gx=starts[i][0];q.gy=starts[i][1];q.px=q.gx;q.py=q.gy;q.fr=false;q.dx=q.dy=0;q.t=0});
  }
  ghosts.forEach(function(q,i){q.rel=clock+0.8+i*2.2});
  /* the first ghost already waits at the door */
  ghosts[0].gx=9; ghosts[0].gy=7; ghosts[0].px=9; ghosts[0].py=7; ghosts[0].rel=clock+0.3;
  fright=0;
}

function newGame(keepLearned){
  stage=1; score=0; lives=3; hatchUsed=false; beginStage();
}
function beginStage(){
  parse(); floats=[]; clock=0; resetActors(true); bannerT=2.2; hud();
}
function gSpeed(){ return stage===11?4.6:Math.min(5.3,4.4+.1*(stage-1)) }
function frightLen(){ return stage===11?6:Math.max(4,7.5-.35*(stage-1)) }
function nextStage(){
  stage++; if(lives<3) lives++; beginStage(); show(null); state='play'; cv.focus();
}

function hud(){
  $('score').textContent=score; $('stg').textContent=stage+'/'+STAGES;
  var L=$('lives').children; for(var i=0;i<L.length;i++) L[i].className=i<lives?'':'off';
  var C=$('chips').children; for(var j=0;j<C.length;j++) C[j].className='chip'+(learned.indexOf(j)>=0?' on':'');
  $('metn').textContent=learned.length+'/'+SVC.length;
}

/* ---------- sizing ---------- */
function size(){
  var top=document.querySelector('.top').offsetHeight, h=$('hud').offsetHeight, pad=window.matchMedia('(pointer:coarse)').matches?$('joy').offsetHeight+12:0;
  var aw=Math.min(window.innerWidth-16,620), ah=window.innerHeight-top-h-pad-24;
  ts=Math.max(14,Math.min(36,Math.floor(Math.min(aw/COLS,ah/ROWS))));
  dpr=Math.min(window.devicePixelRatio||1,2);
  cv.style.width=(COLS*ts)+'px'; cv.style.height=(ROWS*ts)+'px';
  cv.width=COLS*ts*dpr; cv.height=ROWS*ts*dpr; g.setTransform(dpr,0,0,dpr,0,0);
  var b=document.querySelector('.board'); b.style.width=(COLS*ts)+'px';
}

/* ---------- movement ---------- */
function advance(e,speed,dt,choose){
  if(e.dx===0&&e.dy===0){ choose(e); if(e.dx===0&&e.dy===0) return }
  e.t+=speed*dt;
  while(e.t>=1){
    e.t-=1; e.tx=wrapX(e.tx+e.dx);
    e.ty+=e.dy;
    choose(e);
    if(e.dx===0&&e.dy===0){e.t=0;break}
  }
}
function setPos(e){
  var x=e.tx+e.dx*e.t, y=e.ty+e.dy*e.t;
  e.px=x; e.py=y;
}
function jChoose(e){
  var w=want;
  if(!wall(e.tx+w[0],e.ty+w[1])){e.dx=w[0];e.dy=w[1];e.face=[w[0],w[1]]}
  else if(wall(e.tx+e.dx,e.ty+e.dy)){e.dx=0;e.dy=0}
}
function jUpdate(dt){
  var j=jelly;
  /* allow an instant U-turn */
  if((j.dx!==0||j.dy!==0)&&want[0]===-j.dx&&want[1]===-j.dy&&(want[0]!==0||want[1]!==0)){
    j.tx=wrapX(j.tx+j.dx); j.ty+=j.dy; j.dx=want[0]; j.dy=want[1]; j.t=1-j.t; j.face=[j.dx,j.dy];
    if(j.t>=1){j.t=0}
  }
  advance(j,5.4,dt,jChoose); setPos(j);
  if(j.px<-0.5) j.px+=COLS; if(j.px>COLS-0.5) j.px-=COLS;
  var cx=Math.round(j.px), cy=Math.round(j.py);
  if(Math.abs(j.px-cx)<0.45&&Math.abs(j.py-cy)<0.45&&cy>=0&&cy<ROWS){
    cx=wrapX(cx); var v=grid[cy][cx];
    if(v===2){grid[cy][cx]=0;dotsLeft--;score+=10;hud()}
    else if(v===3){grid[cy][cx]=0;dotsLeft--;score+=50;power();hud()}
  }
  if(stage===1&&!hatchUsed&&jelly.py>ROWS-1.15){ enterBubbles(); return }
  if(dotsLeft<=0) finish(true);
}
function power(){
  fright=frightLen(); ghosts.forEach(function(q){ if(q.mode==='out'){ q.fr=true; if(q.dx||q.dy){ q.tx=wrapX(q.tx+q.dx); q.ty+=q.dy; q.dx=-q.dx; q.dy=-q.dy; q.t=1-q.t; if(q.t>=1)q.t=0 } } });
}
function gChoose(q){
  var opts=[], rx=-q.dx, ry=-q.dy, i;
  for(i=0;i<4;i++){ var d=DIRS[i]; if(d[0]===rx&&d[1]===ry&&(q.dx||q.dy)) continue; if(!wall(q.tx+d[0],q.ty+d[1])&&!isHatch(q.tx+d[0],q.ty+d[1])) opts.push(d) }
  if(!opts.length){ opts=[[rx,ry]] }
  var pick;
  if(q.fr||Math.random()<.22||q.dx===0&&q.dy===0&&false){ pick=opts[Math.floor(Math.random()*opts.length)] }
  else {
    var tx=jelly.px, ty=jelly.py;
    if(q.idx===1){tx+=jelly.face[0]*3;ty+=jelly.face[1]*3}
    if(q.idx===3){var dd=Math.hypot(q.tx-jelly.px,q.ty-jelly.py); if(dd<6){tx=1;ty=ROWS-2}}
    var best=1e9; opts.forEach(function(d){var dd=Math.hypot(q.tx+d[0]-tx,q.ty+d[1]-ty); if(dd<best){best=dd;pick=d}});
  }
  q.dx=pick[0]; q.dy=pick[1];
}
function gUpdate(q,dt){
  if(q.mode==='house'){
    if(clock>=q.rel) q.mode='exit';
    else { q.px=q.gx; q.py=q.gy+Math.sin(clock*3+q.idx)*0.06; return }
  }
  if(q.mode==='exit'){
    var sp=2.6*dt;
    if(Math.abs(q.gx-9)>0.05){ q.gx+=(q.gx<9?1:-1)*Math.min(sp,Math.abs(q.gx-9)) }
    else { q.gx=9; q.gy-=sp }
    q.px=q.gx; q.py=q.gy;
    if(q.gy<=7){ q.mode='out'; q.tx=9; q.ty=7; q.t=0; q.dx=Math.random()<.5?-1:1; q.dy=0; q.px=9; q.py=7 }
    return;
  }
  advance(q,q.fr?2.9:gSpeed(),dt,gChoose); setPos(q);
  if(q.px<-0.5) q.px+=COLS; if(q.px>COLS-0.5) q.px-=COLS;
}

/* ---------- game flow ---------- */
function update(dt){
  clock+=dt; mouth+=dt*9; pulse+=dt*4;
  floats=floats.filter(function(f){f.t-=dt;return f.t>0});
  if(bannerT>0&&state==='play'){ bannerT-=dt; return }
  if(state==='play'){
    if(fright>0){ fright-=dt; if(fright<=0){fright=0;ghosts.forEach(function(q){q.fr=false})} }
    jUpdate(dt);
    for(var i=0;i<ghosts.length;i++){
      var q=ghosts[i]; gUpdate(q,dt);
      if(q.mode!=='out') continue;
      var d=Math.hypot(q.px-jelly.px,q.py-jelly.py);
      if(d<0.62){
        if(q.fr){ eat(q); if(state!=='play') return }
        else { die(); return }
      }
    }
  } else if(state==='dying'){
    stateT-=dt; if(stateT<=0){
      if(lives<=0) finish(false); else { resetActors(false); state='play' }
    }
  }
}
function eat(q){
  score+=200; hud();
  floats.push({x:q.px,y:q.py,t:1,s:'+200'});
  var k=q.svc;
  if(learned.indexOf(k)<0){learned.push(k)} hud();
  /* the ghost goes back to the house with the next service */
  q.mode='house'; q.fr=false; q.gx=[8,9,10,9][q.idx]; q.gy=9; q.px=q.gx; q.py=q.gy; q.dx=q.dy=0; q.t=0; q.rel=clock+4+q.idx*.6;
  var others=ghosts.filter(function(o){return o!==q}).map(function(o){return o.svc});
  q.svc=-1; q.svc=nextSvc();
  openPop(k);
}
function die(){
  lives--; hud(); state='dying'; stateT=1.3; fright=0; ghosts.forEach(function(q){q.fr=false});
}
function finish(won){
  if(won&&stage<STAGES){
    state='clear'; $('clT').textContent=TX.clear_t+' '+stage+'/'+STAGES; $('clP').textContent=TX.clear_p+' '+TX.stage+' '+(stage+1)+': '+TX.stages[stage]+'.';
    show('clear'); return;
  }
  state=won?'won':'over';
  $('ovT').textContent=won?TX.won_all_t:TX.over_t;
  var m=learned.length>=SVC.length?TX.met_all.replace('%d',SVC.length):TX.met_n.replace('%d',learned.length).replace('%d',SVC.length);
  $('ovP').textContent=(won?TX.won_all_p:TX.over_p)+' '+TX.score+': '+score+'. '+TX.stage+' '+stage+'/'+STAGES+'. '+m;
  try{ sessionStorage.setItem('jc_last',JSON.stringify({s:score,st:stage,w:won?1:0,t:Date.now()})) }catch(e){}
  show('end');
}
function show(which){
  ['start','end','pause','clear','bub'].forEach(function(k){ $('ov-'+k).hidden=(k!==which) });
  if(which){ var b=$('ov-'+which).querySelector('.btn'); if(b) setTimeout(function(){b.focus()},30) }
}
function startGame(){
  newGame(); ['start','end','pause','clear','bub'].forEach(function(k){$('ov-'+k).hidden=true}); $('btnLeave').hidden=true; document.body.classList.remove('bub');
  state='play'; cv.focus();
}

/* ---------- popup ---------- */
var popFrom=null;
function openPop(k){
  state='popup'; popFrom=document.activeElement;
  var s=SVC[k], ic=$('popIc'); while(ic.firstChild) ic.removeChild(ic.firstChild);
  var doc=new DOMParser().parseFromString(s.icon,'image/svg+xml'), sv=document.importNode(doc.documentElement,true);
  sv.removeAttribute('width'); sv.removeAttribute('height'); sv.setAttribute('aria-hidden','true'); ic.appendChild(sv);
  $('popT').textContent=s.name; $('popP').textContent=s.p;
  var ul=$('popL'); while(ul.firstChild) ul.removeChild(ul.firstChild);
  s.bullets.forEach(function(b){var li=document.createElement('li'); li.textContent=b; ul.appendChild(li)});
  $('popMore').setAttribute('href',TX.svc_base+s.slug+'/');
  $('pop').hidden=false; $('popX').focus();
}
function closePop(){
  if($('pop').hidden) return;
  $('pop').hidden=true; state='play'; cv.focus();
}


/* ---------- secret level: Bubble Reef (five short bubble-shooter stages) ---------- */
/* one bubble type per service: its tint plus its icon; each stage uses its own few services so all eight appear */
var BUBS=['#F7792B','#22D3EE','#E879F9','#A3E635','#5B8CFF','#F5C518','#34D399','#F0525A'];
var BSET=[[0,1,2],[3,4,5],[6,7,0,1],[2,3,4,5],[6,7,0,1,2]], tipN=[0,0,0,0,0,0,0,0];
var BSTG=[{rows:4,cols:3,drop:0},{rows:5,cols:3,drop:9},{rows:5,cols:4,drop:8},{rows:6,cols:4,drop:7},{rows:6,cols:5,drop:6}];
var BN=9, BW=18, BH=18*21/19, RH=1.7320508, BLOSE=9, bub=[], boff=0, bs=null;
function bhud(){ hud(); if(bs) $('stg').textContent=TX.b_hud+' '+(bs.n+1)+'/'+BSTG.length }
function rowLen(r){ return ((r+boff)&1)?BN-1:BN }
function cellX(r,c){ return 1+2*c+(((r+boff)&1)?1:0) }
function cellY(r){ return 1+r*RH }
function getC(r,c){ return (r>=0&&r<bub.length&&c>=0&&c<bub[r].length)?bub[r][c]:-1 }
function setC(r,c,v){ while(bub.length<=r){ var a=[],n=rowLen(bub.length); for(var i=0;i<n;i++) a.push(-1); bub.push(a) } bub[r][c]=v }
function present(){ var seen={},o=[]; bub.forEach(function(r){ r.forEach(function(v){ if(v>=0&&!seen[v]){seen[v]=1;o.push(v)} }) }); return o }
function pickColor(){ var p=present(); return p.length?p[Math.floor(Math.random()*p.length)]:BSET[bs?bs.n:0][0] }
function fillB(){
  var sp=BSTG[bs.n]; bub=[]; boff=0;
  for(var r=0;r<sp.rows;r++){ var n=rowLen(r), row=[];
    for(var c=0;c<n;c++){
      var v=BSET[bs.n][Math.floor(Math.random()*BSET[bs.n].length)];
      if(c>0&&Math.random()<.5) v=row[c-1];
      else if(r>0&&Math.random()<.4){ var up=bub[r-1][Math.min(c,bub[r-1].length-1)]; if(up>=0) v=up }
      row.push(v);
    }
    bub.push(row);
  }
}
function layoutB(){ bs.k=(COLS*ts)/BW }
function enterBubbles(){
  state='bubbles'; want=[0,0];
  bs={n:0,phase:'intro',t:2.6,keys:0,pops:[],falls:[],fl:null,ang:-Math.PI/2,sx:BW/2,sy:BH-3.1,cur:0,next:0,miss:0,aimed:false,tip:null};
  tipN=[0,0,0,0,0,0,0,0];
  fillB(); bs.cur=pickColor(); bs.next=pickColor();
  $('btnLeave').hidden=false; document.body.classList.add('bub'); show(null); bhud(); cv.focus();
}
function exitBubbles(done){
  var was=bs; bs=null; document.body.classList.remove('bub'); $('btnLeave').hidden=true; show(null);
  if(done){ hatchUsed=true; grid[ROWS-1][9]=1; score+=1000; if(lives<3) lives++ }
  resetActors(false); jelly.tx=9; jelly.ty=ROWS-2; jelly.px=9; jelly.py=ROWS-2; jelly.dx=jelly.dy=0; jelly.t=0; jelly.face=[-1,0]; want=[-1,0];
  bannerT=0; hud(); state='play'; cv.focus();
}
function startBStage(){
  bs.pops=[]; bs.falls=[]; bs.fl=null; bs.miss=0; bs.phase='intro'; bs.t=1.5; fillB(); bs.cur=pickColor(); bs.next=pickColor(); bhud();
}
function fireB(){
  if(!bs||bs.phase!=='aim'||bs.fl) return;
  var sp=24; bs.fl={x:bs.sx,y:bs.sy,vx:Math.cos(bs.ang)*sp,vy:Math.sin(bs.ang)*sp,c:bs.cur};
  bs.cur=bs.next; bs.next=pickColor(); bs.aimed=true;
}
function aimAt(px,py){
  var a=Math.atan2(py-bs.sy,px-bs.sx);
  if(a>-0.17&&a<=Math.PI/2) a=-0.17; else if(a>Math.PI/2||a<-Math.PI+0.17) a=-Math.PI+0.17;
  bs.ang=a;
}
function neighbours(r,c){
  var o=[], x=cellX(r,c), y=cellY(r);
  for(var rr=r-1;rr<=r+1;rr++){ if(rr<0||rr>=bub.length) continue;
    for(var cc=0;cc<bub[rr].length;cc++){ if(rr===r&&cc===c) continue;
      if(Math.hypot(cellX(rr,cc)-x,cellY(rr)-y)<2.2) o.push([rr,cc]) } }
  return o;
}
function landB(f){
  var best=null,bd=1e9, r0=Math.round((f.y-1)/RH), r, c;
  for(r=Math.max(0,r0-1);r<=r0+1;r++){ var n=rowLen(r);
    for(c=0;c<n;c++){ if(getC(r,c)>=0) continue;
      var d=Math.hypot(cellX(r,c)-f.x,cellY(r)-f.y); if(d<bd){bd=d;best=[r,c]} } }
  if(!best) best=[Math.max(0,r0),0];
  setC(best[0],best[1],f.c);
  /* matches of three or more */
  var seen={}, st=[best], grp=[];
  while(st.length){ var q=st.pop(), k=q[0]+','+q[1]; if(seen[k]) continue; seen[k]=1; grp.push(q);
    neighbours(q[0],q[1]).forEach(function(nb){ if(getC(nb[0],nb[1])===f.c&&!seen[nb[0]+','+nb[1]]) st.push(nb) }) }
  var popped=false;
  if(grp.length>=3){
    popped=true; showTip(f.c);
    grp.forEach(function(q){ bs.pops.push({x:cellX(q[0],q[1]),y:cellY(q[0]),c:bub[q[0]][q[1]],t:.35}); bub[q[0]][q[1]]=-1; score+=10 });
    /* anything no longer joined to the ceiling falls */
    var ok={}, s2=[]; if(bub.length) for(c=0;c<bub[0].length;c++) if(bub[0][c]>=0) s2.push([0,c]);
    while(s2.length){ var u=s2.pop(), kk=u[0]+','+u[1]; if(ok[kk]) continue; ok[kk]=1;
      neighbours(u[0],u[1]).forEach(function(nb){ if(getC(nb[0],nb[1])>=0&&!ok[nb[0]+','+nb[1]]) s2.push(nb) }) }
    for(r=0;r<bub.length;r++)for(c=0;c<bub[r].length;c++){
      if(bub[r][c]>=0&&!ok[r+','+c]){ bs.falls.push({x:cellX(r,c),y:cellY(r),vy:-2+Math.random()*2,vx:(Math.random()-.5)*3,c:bub[r][c]}); bub[r][c]=-1; score+=20 } }
  }
  var sp=BSTG[bs.n];
  if(popped) bs.miss=0; else { bs.miss++; if(sp.drop&&bs.miss>=sp.drop){ bs.miss=0; topRow() } }
  while(bub.length&&bub[bub.length-1].every(function(v){return v<0})) bub.pop();
  bhud();
  var low=false; for(r=BLOSE;r<bub.length;r++) if(bub[r].some(function(v){return v>=0})) low=true;
  if(low){ bs.phase='fail'; $('bbT').textContent=TX.b_fail_t; $('bbP').textContent=TX.b_fail_p; $('bbA').textContent=TX.b_retry; $('bbB').hidden=false; $('ov-bub').hidden=false; $('bbA').focus(); return }
  if(!present().length){
    score+=100*(bs.n+1); bhud();
    if(bs.n>=BSTG.length-1){ bs.phase='done'; $('bbT').textContent=TX.b_done_t; $('bbP').textContent=TX.b_done_p; $('bbA').textContent=TX.b_leave; $('bbB').hidden=true; $('ov-bub').hidden=false; $('bbA').focus() }
    else { bs.phase='clear'; bs.t=1.6 }
    return;
  }
  if(!present().length||present().indexOf(bs.cur)<0) bs.cur=pickColor();
  if(present().indexOf(bs.next)<0) bs.next=pickColor();
}
function showTip(k){
  var sv=SVC[k]; if(!sv||!sv.bullets.length) return;
  var t=sv.bullets[tipN[k]%sv.bullets.length]; tipN[k]++;
  bs.tip={n:sv.name,t:t,c:BUBS[k],life:3.4,max:3.4};
  var lv=$('tipLive'); if(lv) lv.textContent=sv.name+'. '+t;
}
function wrapT(txt,maxW){
  var w=txt.split(' '), lines=[], cur='';
  w.forEach(function(x){ var tr=cur?cur+' '+x:x; if(cur&&g.measureText(tr).width>maxW){ lines.push(cur); cur=x } else cur=tr });
  if(cur) lines.push(cur); return lines;
}
function drawTip(){
  var tp=bs.tip; if(!tp) return;
  var W=COLS*ts, k=bs.k, fam=(LANG==='ar'?'"IBM Plex Sans Arabic","Hanken Grotesk"':'"Hanken Grotesk"')+',sans-serif';
  var fs=Math.max(13,Math.round(ts*.7)), px=ts*.5, pw=W-2*px, a=Math.min(1,tp.life*2.2,(tp.max-tp.life)*6+.2);
  g.save(); g.direction=LANG==='ar'?'rtl':'ltr'; g.textAlign='center'; g.textBaseline='alphabetic';
  g.font='500 '+fs+'px '+fam; var lines=wrapT(tp.t,pw-ts*1.2), lh=fs*1.35, h=ts*.55+fs*1.5+lines.length*lh+ts*.4;
  var bottom=(cellY(BLOSE)-1.25)*k, top=bottom-h;
  g.globalAlpha=Math.max(0,a); g.fillStyle='rgba(12,14,18,.9)'; g.strokeStyle=tp.c; g.lineWidth=2;
  g.beginPath(); if(g.roundRect) g.roundRect(px,top,pw,h,ts*.45); else g.rect(px,top,pw,h); g.fill(); g.stroke();
  g.fillStyle=tp.c; g.font='700 '+Math.round(fs*1.08)+'px '+fam; g.fillText(tp.n,W/2,top+ts*.45+fs);
  g.fillStyle='#EDEFF1'; g.font='500 '+fs+'px '+fam;
  lines.forEach(function(L,i){ g.fillText(L,W/2,top+ts*.45+fs*1.5+(i+1)*lh-fs*.2) });
  g.restore();
}
function topRow(){
  var sp=BSTG[bs.n], p=present(); boff^=1; var n=rowLen(0), row=[];
  for(var c=0;c<n;c++) row.push(p.length?p[Math.floor(Math.random()*p.length)]:BSET[bs.n][0]);
  bub.unshift(row);
}
function stepFl(dt){
  var f=bs.fl, steps=Math.max(1,Math.ceil(Math.hypot(f.vx,f.vy)*dt/.3)), h=dt/steps;
  for(var i=0;i<steps;i++){
    f.x+=f.vx*h; f.y+=f.vy*h;
    if(f.x<1){f.x=1;f.vx=-f.vx} else if(f.x>BW-1){f.x=BW-1;f.vx=-f.vx}
    var hit=f.y<=1;
    if(!hit){ for(var r=0;r<bub.length&&!hit;r++){ if(Math.abs(cellY(r)-f.y)>2) continue;
      for(var c=0;c<bub[r].length;c++){ if(bub[r][c]>=0&&Math.hypot(cellX(r,c)-f.x,cellY(r)-f.y)<1.8){hit=true;break} } } }
    if(hit){ bs.fl=null; landB(f); return }
  }
}
function bubUpdate(dt){
  layoutB(); pulse+=dt*4;
  bs.pops=bs.pops.filter(function(o){o.t-=dt;return o.t>0});
  if(bs.tip){ bs.tip.life-=dt; if(bs.tip.life<=0) bs.tip=null }
  bs.falls.forEach(function(o){o.vy+=38*dt;o.y+=o.vy*dt;o.x+=o.vx*dt}); bs.falls=bs.falls.filter(function(o){return o.y<BH+3});
  if(bs.phase==='intro'){ bs.t-=dt; if(bs.t<=0) bs.phase='aim'; return }
  if(bs.phase==='clear'){ bs.t-=dt; if(bs.t<=0){ bs.n++; startBStage() } return }
  if(bs.phase!=='aim') return;
  var d=((bs.keys&2)?1:0)-((bs.keys&1)?1:0);
  if(d){ bs.ang+=d*1.7*dt; bs.ang=Math.max(-Math.PI+0.17,Math.min(-0.17,bs.ang)) }
  if(bs.fl) stepFl(dt);
}
function bubble(x,y,c,r,a){
  var k=bs.k, X=x*k, Y=y*k, R=r*k, col=BUBS[c];
  var gr=g.createRadialGradient(X-R*.35,Y-R*.4,R*.1,X,Y,R);
  gr.addColorStop(0,'#FFFFFF'); gr.addColorStop(.25,col); gr.addColorStop(1,rgb(col,.78));
  g.globalAlpha=a===undefined?1:a;
  g.beginPath(); g.arc(X,Y,R*.94,0,6.283); g.fillStyle=gr; g.fill();
  g.lineWidth=Math.max(1,R*.08); g.strokeStyle='rgba(255,255,255,.55)'; g.stroke();
  g.beginPath(); g.ellipse(X-R*.32,Y-R*.4,R*.3,R*.17,-.6,0,6.283); g.fillStyle='rgba(255,255,255,.7)'; g.fill();
  var im=imgs[c]; if(im&&im.complete){ var is=R*1.18; g.globalAlpha=(a===undefined?1:a)*.96; g.drawImage(im,X-is/2,Y-is/2,is,is) }
  g.globalAlpha=1;
}
function drawBub(){
  layoutB(); var k=bs.k, W=COLS*ts, H=ROWS*ts;
  g.clearRect(0,0,W,H);
  var grd=g.createLinearGradient(0,0,0,H); grd.addColorStop(0,'#0F1A24'); grd.addColorStop(1,'#16202B'); g.fillStyle=grd; g.fillRect(0,0,W,H);
  g.strokeStyle='rgba(245,185,58,.55)'; g.lineWidth=Math.max(1.5,ts*.08); g.setLineDash([ts*.4,ts*.3]); g.beginPath(); g.moveTo(0,(cellY(BLOSE)-.95)*k); g.lineTo(W,(cellY(BLOSE)-.95)*k); g.stroke(); g.setLineDash([]);
  var r,c;
  for(r=0;r<bub.length;r++)for(c=0;c<bub[r].length;c++){ if(bub[r][c]>=0) bubble(cellX(r,c),cellY(r),bub[r][c],1) }
  bs.falls.forEach(function(o){ bubble(o.x,o.y,o.c,1,.9) });
  bs.pops.forEach(function(o){ var q=1-o.t/.35; g.globalAlpha=1-q; g.strokeStyle=BUBS[o.c]; g.lineWidth=Math.max(2,ts*.14*(1-q)); g.beginPath(); g.arc(o.x*k,o.y*k,(1+q*1.1)*k,0,6.283); g.stroke(); g.globalAlpha=1 });
  if(bs.phase==='aim'&&!bs.fl){
    var x=bs.sx,y=bs.sy,vx=Math.cos(bs.ang),vy=Math.sin(bs.ang),len=0;
    g.fillStyle='rgba(237,239,241,.65)';
    while(len<15){ x+=vx*.55; y+=vy*.55; len+=.55; if(x<1){x=1;vx=-vx} if(x>BW-1){x=BW-1;vx=-vx} if(y<1) break;
      var stop=false; for(r=0;r<bub.length&&!stop;r++){ if(Math.abs(cellY(r)-y)>2) continue; for(c=0;c<bub[r].length;c++){ if(bub[r][c]>=0&&Math.hypot(cellX(r,c)-x,cellY(r)-y)<1.8){stop=true;break} } }
      if(stop) break;
      if(Math.round(len/.55)%2===0){ g.beginPath(); g.arc(x*k,y*k,Math.max(1.5,ts*.07),0,6.283); g.fill() } }
  }
  if(bs.fl) bubble(bs.fl.x,bs.fl.y,bs.fl.c,1);
  drawTip();
  /* Elly at the bottom, holding the next bubble */
  jelly.face=[Math.cos(bs.ang),Math.sin(bs.ang)];
  g.save(); g.translate(bs.sx*k,(BH-.85)*k); g.scale(1.55,1.55); drawJelly(0,0); g.restore();
  if(!bs.fl&&bs.phase!=='clear'&&bs.phase!=='done') bubble(bs.sx+Math.cos(bs.ang)*0,bs.sy,bs.cur,1);
  bubble(bs.sx+3.7,BH-1.2,bs.next,.62);
  if(bs.phase==='intro'||bs.phase==='clear'){
    var a=Math.min(1,(bs.t)*1.5), pc='#22D3EE', first=(bs.phase==='intro'&&bs.n===0&&!bs.aimed);
    g.save(); g.globalAlpha=a; g.fillStyle='rgba(12,14,18,.82)'; g.fillRect(0,H*.36,W,ts*4.2); g.fillStyle=pc; g.fillRect(0,H*.36,W,2); g.fillRect(0,H*.36+ts*4.2-2,W,2);
    g.textAlign='center'; g.fillStyle='#EDEFF1'; g.font='700 '+Math.round(ts*1.1)+'px "Bricolage Grotesque","Hanken Grotesk",sans-serif';
    g.fillText(bs.phase==='clear'?TX.b_clr.replace('%d',bs.n+1):(first?TX.b_in_t:TX.b_name+' '+(bs.n+1)+'/'+BSTG.length),W/2,H*.36+ts*1.4);
    g.fillStyle=pc; g.font='600 '+Math.round(ts*.62)+'px "Hanken Grotesk",sans-serif';
    g.fillText(bs.phase==='clear'?'+'+(100*(bs.n+1)):(first?TX.b_name:(window.matchMedia('(pointer:coarse)').matches?TX.b_aim:TX.b_aim_k)),W/2,H*.36+ts*2.45);
    if(first){ g.fillStyle='#D5D9DF'; g.font='500 '+Math.round(ts*.55)+'px "Hanken Grotesk",sans-serif'; g.fillText(window.matchMedia('(pointer:coarse)').matches?TX.b_aim:TX.b_aim_k,W/2,H*.36+ts*3.3) }
    g.restore();
  }
}

/* ---------- drawing ---------- */
function drawWalls(){
  var pc=PAL[stage-1];
  g.fillStyle=rgb(pc,.12);
  for(var y=0;y<ROWS;y++)for(var x=0;x<COLS;x++){ if(grid[y][x]===1||grid[y][x]===5) g.fillRect(x*ts,y*ts,ts,ts) }
  g.lineCap='round'; g.lineWidth=Math.max(1.5,ts*.09);
  g.strokeStyle=rgb(pc,.95); g.beginPath();
  for(var y=0;y<ROWS;y++)for(var x=0;x<COLS;x++){
    if(grid[y][x]!==1&&grid[y][x]!==5) continue;
    var X=x*ts,Y=y*ts,i=ts*.08;
    function open(a,b){ if(b<0||b>=ROWS||a<0||a>=COLS) return false; return grid[b][a]!==1&&grid[b][a]!==5 }
    if(open(x,y-1)){g.moveTo(X+i,Y+i);g.lineTo(X+ts-i,Y+i)}
    if(open(x,y+1)){g.moveTo(X+i,Y+ts-i);g.lineTo(X+ts-i,Y+ts-i)}
    if(open(x-1,y)){g.moveTo(X+i,Y+i);g.lineTo(X+i,Y+ts-i)}
    if(open(x+1,y)){g.moveTo(X+ts-i,Y+i);g.lineTo(X+ts-i,Y+ts-i)}
  }
  g.stroke();
  /* gate */
  g.strokeStyle='#E86AA6'; g.lineWidth=Math.max(2,ts*.14); g.beginPath(); g.moveTo(9*ts+ts*.1,8*ts+ts/2); g.lineTo(10*ts-ts*.1,8*ts+ts/2); g.stroke();
}
function drawDots(){
  for(var y=0;y<ROWS;y++)for(var x=0;x<COLS;x++){
    var v=grid[y][x]; if(v!==2&&v!==3) continue;
    g.beginPath();
    if(v===2){ g.fillStyle='#F3E3C2'; g.arc(x*ts+ts/2,y*ts+ts/2,ts*.09,0,6.283) }
    else { g.fillStyle='#F5B93A'; g.shadowColor='#F5B93A'; g.shadowBlur=ts*.5; g.arc(x*ts+ts/2,y*ts+ts/2,ts*(.2+.05*Math.sin(pulse)),0,6.283) }
    g.fill(); g.shadowBlur=0;
  }
}
function drawJelly(ox,oy){
  var j=jelly, cx=ox===undefined?(j.px+.5)*ts:ox, cy=oy===undefined?(j.py+.5)*ts:oy, R=ts*.5, i;
  /* the bell leads, the tentacles trail behind */
  var ang=Math.atan2(j.face[1],j.face[0])+Math.PI/2;
  var dp=state==='dying'?Math.min(1,1-stateT/1.3):0;
  var moving=state==='play'&&(j.dx||j.dy);
  var ph=moving?Math.sin(clock*9):Math.sin(clock*3)*.5, q=Math.max(0,ph);
  var bw=1-.13*q+.04*(1-q), bh=1+.18*q-.07*(1-q);
  g.save(); g.translate(cx,cy-(moving?q*ts*.05:0)); g.rotate(ang+dp*5);
  if(state==='dying'){ g.globalAlpha=1-dp*.9; g.scale(1-dp*.6,1-dp*.6) }
  g.lineCap='round'; g.lineWidth=Math.max(1.4,ts*.07);
  for(i=-2;i<=2;i++){
    var x0=i*R*.36, sw=Math.sin(clock*7+i*1.3)*ts*.08*(moving?1.4:.7);
    g.beginPath(); g.moveTo(x0,R*.12); g.bezierCurveTo(x0+sw,R*.7,x0-sw,R*1.1,x0+sw*.6,R*1.55);
    g.strokeStyle='rgba(247,121,43,'+(i%2?.6:.9)+')'; g.stroke();
  }
  g.scale(bw,bh);
  g.beginPath(); g.arc(0,0,R,Math.PI,0); g.quadraticCurveTo(R*.5,R*.3,0,R*.18); g.quadraticCurveTo(-R*.5,R*.3,-R,0); g.closePath();
  var gr=g.createRadialGradient(-R*.2,-R*.55,R*.1,0,-R*.2,R*1.1); gr.addColorStop(0,'#FFB36B'); gr.addColorStop(1,'#F7792B');
  g.fillStyle=gr; g.shadowColor='#F7792B'; g.shadowBlur=ts*.5; g.fill(); g.shadowBlur=0;
  g.lineWidth=Math.max(1.2,ts*.06); g.strokeStyle='#FFC48F'; g.stroke();
  /* bell highlight, eyes, smile */
  g.beginPath(); g.arc(0,0,R*.74,Math.PI*1.12,Math.PI*1.45); g.strokeStyle='rgba(255,255,255,.55)'; g.lineWidth=Math.max(1.2,ts*.06); g.stroke();
  g.fillStyle='#1B1D20';
  g.beginPath(); g.ellipse(-R*.34,-R*.3,ts*.05,ts*.07,0,0,6.283); g.fill();
  g.beginPath(); g.ellipse(R*.34,-R*.3,ts*.05,ts*.07,0,0,6.283); g.fill();
  g.beginPath(); g.arc(0,-R*.22,R*.2,.2*Math.PI,.8*Math.PI); g.strokeStyle='#1B1D20'; g.lineWidth=Math.max(1.2,ts*.05); g.stroke();
  g.restore();
}
function drawGhost(q,ox,oy){
  var bob=Math.sin(clock*4+q.idx*1.7)*ts*.03;
  var cx=ox===undefined?(q.px+.5)*ts:ox, cy=(oy===undefined?(q.py+.5)*ts:oy)+bob, r=ts*.5, col=COL[q.idx];
  var flash=q.fr&&fright<2&&Math.floor(clock*6)%2===0;
  var glow=q.fr?'#7F9CFF':col;
  g.save(); g.shadowColor=glow; g.shadowBlur=ts*.7;
  var gr=g.createRadialGradient(cx-r*.3,cy-r*.35,r*.08,cx,cy,r);
  if(q.fr){ if(flash){gr.addColorStop(0,'#FFFFFF');gr.addColorStop(1,'#FFD9BE')} else {gr.addColorStop(0,'#6F90FF');gr.addColorStop(1,'#1F3AA8')} }
  else { gr.addColorStop(0,'#3B4252'); gr.addColorStop(1,'#14171C') }
  g.beginPath(); g.arc(cx,cy,r,0,6.283); g.fillStyle=gr; g.fill(); g.shadowBlur=0;
  g.lineWidth=Math.max(1.6,ts*.09); g.strokeStyle=q.fr?(flash?'#F7792B':'#B7C8FF'):col; g.stroke();
  /* inner rim and glass highlight */
  g.beginPath(); g.arc(cx,cy,r*.82,0,6.283); g.lineWidth=Math.max(1,ts*.03); g.strokeStyle=q.fr?'rgba(255,255,255,.35)':'rgba(255,255,255,.14)'; g.stroke();
  g.beginPath(); g.ellipse(cx-r*.34,cy-r*.46,r*.26,r*.13,-.6,0,6.283); g.fillStyle='rgba(255,255,255,.4)'; g.fill();
  g.restore();
  /* a small spark circles each Sol */
  var a=clock*2.2+q.idx*1.6, sx=cx+Math.cos(a)*r*1.22, sy=cy+Math.sin(a)*r*1.22;
  g.beginPath(); g.arc(sx,sy,ts*.055,0,6.283); g.fillStyle=glow; g.fill();
  var im=imgs[q.svc], s=ts*.68;
  if(im&&im.complete){ if(q.fr&&flash){g.globalAlpha=0} g.drawImage(im,cx-s/2,cy-s/2,s,s); g.globalAlpha=1 }
}
/* ---------- stage 11: the 3D dive ---------- */
function draw3d(){
  var W=COLS*ts, H=ROWS*ts, pc=PAL[stage-1], i, x, y;
  var gr=g.createLinearGradient(0,0,0,H); gr.addColorStop(0,'#04060B'); gr.addColorStop(1,'#0C1220');
  g.fillStyle=gr; g.fillRect(0,0,W,H);
  var jx=jelly.px+.5, jy=jelly.py+.5, cam={x:jx,y:jy+3.6,z:6.6};
  var len=Math.hypot(6,6.6), fy=-6/len, fz=-6.6/len, FL=W*.78, cy0=H*.58;
  function pr(X,Y,Z){
    var py=Y-cam.y, pz=Z-cam.z, zc=py*fy+pz*fz, yc=py*fz+pz*(-fy);
    return {x:W/2+FL*(X-cam.x)/zc, y:cy0-FL*yc/zc, z:zc, k:FL/zc};
  }
  var y0=Math.max(0,Math.floor(jy)-13), y1=Math.min(ROWS-1,Math.floor(jy)+4);
  /* floor and grid lines */
  var f=[pr(0,y0,0),pr(COLS,y0,0),pr(COLS,y1+1,0),pr(0,y1+1,0)];
  if(f.every(function(q){return q.z>.4})){
    g.beginPath(); g.moveTo(f[0].x,f[0].y); for(i=1;i<4;i++) g.lineTo(f[i].x,f[i].y); g.closePath(); g.fillStyle='#0A0E17'; g.fill();
  }
  g.lineWidth=1; g.strokeStyle=rgb(pc,.14); g.beginPath();
  for(y=y0;y<=y1+1;y++){ var a=pr(Math.max(0,jx-7),y,0), b=pr(Math.min(COLS,jx+7),y,0); if(a.z>.4&&b.z>.4){g.moveTo(a.x,a.y);g.lineTo(b.x,b.y)} }
  for(x=Math.max(0,Math.floor(jx)-7);x<=Math.min(COLS,Math.ceil(jx)+7);x++){ var c=pr(x,y0,0), d=pr(x,y1+1,0); if(c.z>.4&&d.z>.4){g.moveTo(c.x,c.y);g.lineTo(d.x,d.y)} }
  g.stroke();
  var HW=.55, sprites=[];
  function mc(a){var n=parseInt(pc.slice(1),16),r=n>>16,gg=(n>>8)&255,b=n&255; return 'rgb('+Math.round(10+(r-10)*a)+','+Math.round(14+(gg-14)*a)+','+Math.round(23+(b-23)*a)+')'}
  ghosts.forEach(function(q){sprites.push({t:0,q:q,y:q.py})}); sprites.push({t:1,y:jelly.py});
  function face(pts,fill,stroke){
    for(var k=0;k<pts.length;k++) if(pts[k].z<.4) return;
    g.beginPath(); g.moveTo(pts[0].x,pts[0].y); for(var k2=1;k2<pts.length;k2++) g.lineTo(pts[k2].x,pts[k2].y); g.closePath();
    g.fillStyle=fill; g.fill(); g.strokeStyle=stroke; g.lineWidth=Math.max(1,ts*.07); g.stroke();
  }
  function open(a,b){ if(b<0||b>=ROWS) return false; a=wrapX(a); return grid[b][a]!==1 }
  for(y=y0;y<=y1;y++){
    /* dots on this row */
    for(x=0;x<COLS;x++){
      var v=grid[y][x]; if(v!==2&&v!==3) continue;
      var q=pr(x+.5,y+.5,.14); if(q.z<.4) continue;
      g.beginPath();
      if(v===2){ g.fillStyle='#F3E3C2'; g.arc(q.x,q.y,q.k*.07,0,6.283) }
      else { g.fillStyle='#F5B93A'; g.shadowColor='#F5B93A'; g.shadowBlur=q.k*.4; g.arc(q.x,q.y,q.k*(.17+.04*Math.sin(pulse)),0,6.283) }
      g.fill(); g.shadowBlur=0;
    }
    /* walls on this row, far to near sideways */
    var xs=[]; for(x=0;x<COLS;x++) if(grid[y][x]===1) xs.push(x);
    xs.sort(function(a,b){return Math.abs(b+.5-cam.x)-Math.abs(a+.5-cam.x)});
    xs.forEach(function(x){
      var X=x,X1=x+1,Y=y,Y1=y+1;
      if(cam.x<X&&open(x-1,y)) face([pr(X,Y,0),pr(X,Y1,0),pr(X,Y1,HW),pr(X,Y,HW)],mc(.2),rgb(pc,.75));
      if(cam.x>X1&&open(x+1,y)) face([pr(X1,Y,0),pr(X1,Y1,0),pr(X1,Y1,HW),pr(X1,Y,HW)],mc(.2),rgb(pc,.75));
      if(open(x,y+1)) face([pr(X,Y1,0),pr(X1,Y1,0),pr(X1,Y1,HW),pr(X,Y1,HW)],mc(.34),rgb(pc,.95));
      face([pr(X,Y,HW),pr(X1,Y,HW),pr(X1,Y1,HW),pr(X,Y1,HW)],mc(.5),pc);
    });
    /* sprites standing in this row */
    sprites.forEach(function(sp){
      if(Math.round(sp.y)!==y) return;
      if(sp.t===0){ var q=sp.q; if(q.mode==='house'||q.mode==='exit'){} bill(q.px+.5,q.py+.5,function(){drawGhost(q,0,0)}) }
      else bill(jelly.px+.5,jelly.py+.5,function(){drawJelly(0,0)});
    });
  }
  function bill(X,Y,fn){
    var base=pr(X,Y,0), c=pr(X,Y,.5); if(base.z<.4) return;
    g.save(); g.translate(base.x,base.y); g.scale(1,.38); g.beginPath(); g.arc(0,0,base.k*.36,0,6.283); g.fillStyle='rgba(0,0,0,.45)'; g.fill(); g.restore();
    g.save(); g.translate(c.x,c.y); var sc=c.k/ts; g.scale(sc,sc); fn(); g.restore();
  }
  var fg=g.createLinearGradient(0,0,0,H*.42); fg.addColorStop(0,'rgba(4,6,11,1)'); fg.addColorStop(1,'rgba(4,6,11,0)'); g.fillStyle=fg; g.fillRect(0,0,W,H*.42);
  g.font='700 '+Math.round(ts*.55)+'px "Hanken Grotesk",sans-serif'; g.textAlign='center'; g.fillStyle='#F5B93A';
  floats.forEach(function(fl){ var q=pr(fl.x+.5,fl.y+.5,.9+(1-fl.t)*.6); if(q.z<.4) return; g.globalAlpha=Math.min(1,fl.t*1.6); g.fillText(fl.s,q.x,q.y); }); g.globalAlpha=1;
}
function drawBanner(){
  if(bannerT<=0||state!=='play') return;
  var a=Math.min(1,bannerT*1.5), W=COLS*ts, H=ROWS*ts, pc=PAL[stage-1];
  g.save(); g.globalAlpha=a; g.fillStyle='rgba(12,14,18,.78)'; g.fillRect(0,H*.40,W,ts*3.4);
  g.fillStyle=pc; g.fillRect(0,H*.40,W,2); g.fillRect(0,H*.40+ts*3.4-2,W,2);
  g.textAlign='center'; g.fillStyle='#EDEFF1'; g.font='700 '+Math.round(ts*1.1)+'px "Bricolage Grotesque","Hanken Grotesk",sans-serif';
  g.fillText(TX.stage+' '+stage,W/2,H*.40+ts*1.35);
  g.fillStyle=pc; g.font='600 '+Math.round(ts*.8)+'px "Hanken Grotesk",sans-serif';
  g.fillText(TX.stages[stage-1],W/2,H*.40+ts*2.5); g.restore();
}
function draw(){
  if(state==='bubbles'&&bs){ drawBub(); return }
  if(stage===STAGES){ draw3d(); drawBanner(); return }
  g.clearRect(0,0,COLS*ts,ROWS*ts);
  drawWalls(); drawDots();
  ghosts.forEach(function(q){drawGhost(q)});
  drawJelly();
  g.font='700 '+Math.round(ts*.55)+'px "Hanken Grotesk",sans-serif'; g.textAlign='center'; g.fillStyle='#F5B93A';
  floats.forEach(function(f){ g.globalAlpha=Math.min(1,f.t*1.6); g.fillText(f.s,(f.x+.5)*ts,(f.y-(1-f.t)*.8)*ts+ts*.3) }); g.globalAlpha=1;
  drawBanner();
}

var last=0;
function loop(ts_){
  var dt=Math.min(.05,(ts_-last)/1000)||0; last=ts_;
  if(state==='play'||state==='dying') update(dt); else if(state==='bubbles'&&bs) bubUpdate(dt); else { pulse+=dt*4; clock+=0 }
  draw(); requestAnimationFrame(loop);
}

/* ---------- input ---------- */
var KEYS={37:[-1,0],38:[0,-1],39:[1,0],40:[0,1],65:[-1,0],87:[0,-1],68:[1,0],83:[0,1]};
document.addEventListener('keydown',function(e){
  if(state==='bubbles'&&bs){
    var kc=e.keyCode;
    if(kc===37||kc===65){ bs.keys|=1; e.preventDefault(); return }
    if(kc===39||kc===68){ bs.keys|=2; e.preventDefault(); return }
    if((kc===32||kc===13||kc===38||kc===87)&&e.target===cv){ fireB(); e.preventDefault(); return }
    return;
  }
  if(!$('pop').hidden){ if(e.key==='Escape'){closePop()} return }
  var d=KEYS[e.keyCode];
  if(d&&(state==='play'||state==='ready')){ want=d; e.preventDefault(); return }
  if(state==='paused'){ resume(); return }
  if(e.key==='p'||e.key==='P'){ if(state==='play') pause() }
});
document.addEventListener('keyup',function(e){ if(!bs) return; var kc=e.keyCode; if(kc===37||kc===65) bs.keys&=~1; if(kc===39||kc===68) bs.keys&=~2 });
function bPoint(e){ var r=cv.getBoundingClientRect(); return [(e.clientX-r.left)/r.width*BW,(e.clientY-r.top)/r.height*BH] }
cv.addEventListener('pointerdown',function(e){ if(state!=='bubbles'||!bs) return; var p=bPoint(e); aimAt(p[0],p[1]) });
cv.addEventListener('pointermove',function(e){ if(state!=='bubbles'||!bs) return; var p=bPoint(e); aimAt(p[0],p[1]) });
cv.addEventListener('pointerup',function(e){ if(state!=='bubbles'||!bs) return; var p=bPoint(e); aimAt(p[0],p[1]); fireB() });
$('btnLeave').addEventListener('click',function(){ exitBubbles(false) });
$('bbA').addEventListener('click',function(){ if(!bs) return; if(bs.phase==='done') exitBubbles(true); else if(bs.phase==='fail'){ show(null); startBStage(); cv.focus() } });
$('bbB').addEventListener('click',function(){ exitBubbles(false) });
function pause(){ state='paused'; $('ovPT').textContent=TX.paused; show('pause') }
function resume(){ state='play'; show(null); cv.focus() }
document.addEventListener('visibilitychange',function(){ if(document.hidden&&state==='play') pause() });
var sx=0,sy=0,sid=null;
cv.addEventListener('touchstart',function(e){ var t=e.changedTouches[0]; sx=t.clientX; sy=t.clientY; sid=t.identifier; },{passive:true});
cv.addEventListener('touchmove',function(e){ e.preventDefault(); swipe(e) },{passive:false});
cv.addEventListener('touchend',function(e){ swipe(e) },{passive:true});
function swipe(e){
  for(var i=0;i<e.changedTouches.length;i++){ var t=e.changedTouches[i]; if(t.identifier!==sid) continue;
    var dx=t.clientX-sx, dy=t.clientY-sy;
    if(Math.max(Math.abs(dx),Math.abs(dy))<18) return;
    want=Math.abs(dx)>Math.abs(dy)?[dx>0?1:-1,0]:[0,dy>0?1:-1]; sx=t.clientX; sy=t.clientY;
  }
}
(function(){
  var el=$('joy'), svg=el.querySelector('svg'), ball=$('jBall'), sh=$('jShaft'), act=null, R=30;
  function put(dx,dy){ ball.setAttribute('transform','translate('+dx+' '+dy+')'); sh.setAttribute('x2',84+dx); sh.setAttribute('y2',62+dy*.95) }
  function move(e){
    var r=svg.getBoundingClientRect(), k=168/r.width, dx=(e.clientX-(r.left+84/k))*k, dy=(e.clientY-(r.top+52/k))*k, m=Math.hypot(dx,dy);
    if(m>R){dx=dx/m*R;dy=dy/m*R}
    put(dx,dy*.8);
    if(m>12){ want=Math.abs(dx)>Math.abs(dy)?[dx>0?1:-1,0]:[0,dy>0?1:-1] }
  }
  svg.addEventListener('pointerdown',function(e){ e.preventDefault(); act=e.pointerId; try{svg.setPointerCapture(act)}catch(x){} move(e) });
  svg.addEventListener('pointermove',function(e){ if(e.pointerId===act){ e.preventDefault(); move(e) } });
  function end(e){ if(e.pointerId===act){ act=null; put(0,0) } }
  svg.addEventListener('pointerup',end); svg.addEventListener('pointercancel',end); svg.addEventListener('lostpointercapture',end);
})();
$('btnNext').addEventListener('click',nextStage);
$('btnSave').addEventListener('click',function(){ location.href=HS });
$('btnStart').addEventListener('click',startGame);
$('btnAgain').addEventListener('click',startGame);
$('btnResume').addEventListener('click',resume);
$('popX').addEventListener('click',closePop);
$('pop').addEventListener('click',function(e){ if(e.target===$('pop')) closePop() });
window.addEventListener('resize',function(){size()});

/* ---------- start ---------- */
stage=1; parse(); resetActors(true); learned=[]; score=0; lives=3; size(); hud(); state='ready'; show('start');
requestAnimationFrame(loop);
})();
'''

def _page(lang):
    t = TXT[lang]; i = 0 if lang == 'en' else 1
    me = '/jelly-game/' if lang == 'en' else '/ar/jelly-game/'
    hs = me + 'highscores/'
    other = '/ar/jelly-game/' if lang == 'en' else '/jelly-game/'
    data = _data(i)
    tx = {k: v for k, v in t.items() if isinstance(v, (str, list))}
    chips = ''.join(f'<span class="chip" title="{s["name"][i]}">{_chip(s["slug"])}</span>' for s in SV.SERVICES)
    how = ''.join(f'<li>{h}</li>' for h in t['how'])
    arrow = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M15 5l-7 7 7 7"/></svg>'
    joy = ('<svg viewBox="0 0 168 150" aria-hidden="true" focusable="false">'
           '<ellipse cx="84" cy="124" rx="76" ry="22" fill="#0B0C0F"/>'
           '<path d="M10 118 Q10 100 30 98 L138 98 Q158 100 158 118 Q158 140 84 142 Q10 140 10 118Z" fill="#26292F" stroke="#454B54" stroke-width="2"/>'
           '<ellipse cx="84" cy="112" rx="50" ry="14" fill="#14161A" stroke="#383C42" stroke-width="2"/>'
           '<circle cx="26" cy="116" r="3.5" fill="#6B717A"/><circle cx="142" cy="116" r="3.5" fill="#6B717A"/>'
           '<line id="jShaft" x1="84" y1="112" x2="84" y2="62" stroke="#C9CDD3" stroke-width="9" stroke-linecap="round"/>'
           '<g id="jBall"><circle cx="84" cy="52" r="27" fill="#D8343C" stroke="#8E1E25" stroke-width="2.5"/>'
           '<ellipse cx="75" cy="41" rx="10" ry="6.5" fill="#FF9A9F" opacity=".65" transform="rotate(-25 75 41)"/></g></svg>')
    alt_l = 'ar' if lang == 'en' else 'en'
    alts = (f'<link rel="alternate" hreflang="en" href="https://aitxsol.com/jelly-game/">\n<link rel="alternate" hreflang="ar" href="https://aitxsol.com/ar/jelly-game/">\n'
            f'<link rel="alternate" hreflang="x-default" href="https://aitxsol.com/jelly-game/">\n')
    svcjson = json.dumps(data, ensure_ascii=False).replace('</', '<\\/')
    txjson = json.dumps(tx, ensure_ascii=False).replace('</', '<\\/')
    return f'''<!doctype html>
<html lang="{t['lang']}" dir="{t['dir']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{t['title']}</title>
<meta name="description" content="{t['desc']}">
<meta name="theme-color" content="#14161A">
<link rel="canonical" href="https://aitxsol.com{me}">
{alts}<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<style>{CSS}</style>
</head>
<body>
<header class="top">
  <a class="back" href="{t['home']}">{arrow}<span>{t['home_t']}</span></a>
  <h1>{t['h1']}</h1>
</header>
<div class="hud" id="hud">
  <span>{t['stage']}: <b id="stg">1/11</b></span>
  <span>{t['score']}: <b id="score">0</b></span>
  <span>{t['lives']}: <span class="lives" id="lives" aria-hidden="true"><i></i><i></i><i></i></span></span>
  <span class="met"><span>{t['met']}: <b id="metn">0/8</b></span><span class="chips" id="chips" aria-hidden="true">{chips}</span></span>
</div>
<main class="stage">
  <div class="board">
    <button class="leave" id="btnLeave" type="button" hidden>{t['b_leave']}</button>
    <canvas id="cv" tabindex="0" role="img" aria-label="{t['jt']}"></canvas>
    <div class="ov" id="ov-start"><div class="card"><img class="hero" src="/img/jelly-chase-howto.jpg" width="640" height="378" alt="{t['how_alt']}" decoding="async"><h2>{t['how_t']}</h2><ul>{how}</ul><button class="btn" id="btnStart" type="button">{t['start']}</button></div></div>
    <div class="ov" id="ov-end" hidden><div class="card"><h2 id="ovT"></h2><p id="ovP"></p><div class="row"><button class="btn" id="btnSave" type="button">{t['save']}</button><button class="btn ghost" id="btnAgain" type="button">{t['again']}</button></div><p class="small"><a href="{hs}">{t['board']}</a> &middot; <a href="{t['cta_href']}">{t['cta']}</a></p></div></div>
    <div class="ov" id="ov-clear" hidden><div class="card"><h2 id="clT"></h2><p id="clP"></p><button class="btn" id="btnNext" type="button">{t['next']}</button></div></div>
    <div class="ov" id="ov-bub" hidden><div class="card"><h2 id="bbT"></h2><p id="bbP"></p><div class="row"><button class="btn" id="bbA" type="button"></button><button class="btn ghost" id="bbB" type="button">{t['b_leave']}</button></div></div></div>
    <div class="ov" id="ov-pause" hidden><div class="card"><h2 id="ovPT"></h2><p>{t['tap']}</p><button class="btn" id="btnResume" type="button">{t['resume']}</button></div></div>
  </div>
  <div class="joy" id="joy" role="group" aria-label="{t['joy']}">{joy}</div>
</main>
<div class="sr" id="tipLive" aria-live="polite"></div>
<div class="pop" id="pop" role="dialog" aria-modal="true" aria-labelledby="popT" hidden>
  <div class="box">
    <div class="ic" id="popIc"></div>
    <p class="kick">{t['how_help']}</p>
    <h2 id="popT"></h2>
    <p id="popP"></p>
    <ul id="popL"></ul>
    <a class="more" id="popMore" href="#" target="_blank" rel="noopener noreferrer">{t['see']}</a>
    <button class="btn x" id="popX" type="button">{t['back']}</button>
  </div>
</div>
<script>window.__SVC={svcjson};window.__TX={txjson};window.__HS={json.dumps(hs)};</script>
<script>{JS}</script>
</body>
</html>
'''

HS = {
 'en': dict(title='High scores – Jelly Chase – AiTxSol', desc='The Jelly Chase high scores, and a place to save your own.', h1='High scores',
   sub_play='Play Jelly Chase', your='Your score', stage='Stage', of='of 11',
   intro='Save your score to get on the list. We use your email to say well done and, only if you tick the box, to send you news.',
   name='Your name', name_h='Only the first 3 letters appear on the list, like an old arcade machine.', email='Email address',
   news='Send me news and updates from AiTxSol by email. I can unsubscribe at any time.',
   cap='I agree that Google reCAPTCHA runs when I send this form, to stop spam. It sets cookies and sends technical data to Google. See the <a href="/privacy/">privacy policy</a> and <a href="/cookies/">cookie policy</a>.',
   privacy='We use your name and email to save your score and, if you tick the news box, to email you. Your email is never shown on the list. See the <a href="/privacy/">privacy policy</a>.',
   save='Save my score', saving='Saving...', top='Top 10', empty='No scores yet. Be the first.', loading='Loading...', fail_load='The list could not be loaded just now.',
   bad='Please enter your name and a valid email address.', badname='Please choose a different name.', needcap='Please tick the box to allow Google reCAPTCHA, or email us at hello@aitxsol.com instead.',
   ok='Saved. Thank you for playing.', ok_rank='Saved. You are number %d on the list.', err='We could not save your score. Please try again, or email hello@aitxsol.com.',
   none='Play a round and come back here to save your score.', anon='Anonymous jelly', home='/', home_t='Back to AiTxSol', game='/jelly-game/',
   th_name='Player', th_score='Score', th_stage='Stage', lang='en', dir='ltr', me='/jelly-game/highscores/'),
 'ar': dict(title='أعلى النتائج – مطاردة الجيلي – AiTxSol', desc='أعلى نتائج مطاردة الجيلي، ومكان لحفظ نتيجتك.', h1='أعلى النتائج',
   sub_play='العب مطاردة الجيلي', your='نتيجتك', stage='المرحلة', of='من 11',
   intro='احفظ نتيجتك لتظهر في القائمة. نستخدم بريدك الإلكتروني لنشكرك، ولإرسال أخبارنا إليك فقط إذا وضعت علامة على الخانة.',
   name='اسمك', name_h='تظهر أول 3 أحرف فقط من اسمك في القائمة، كما في ألعاب الأركيد القديمة.', email='البريد الإلكتروني',
   news='أرسلوا إليّ الأخبار والمستجدات من AiTxSol عبر البريد الإلكتروني. ويمكنني إلغاء الاشتراك في أي وقت.',
   cap='أوافق على تشغيل Google reCAPTCHA عند إرسال هذا النموذج لمنع الرسائل المزعجة. فهو يضبط ملفات تعريف ارتباط ويرسل بيانات تقنية إلى Google. راجع <a href="/ar/privacy/">سياسة الخصوصية</a> و<a href="/ar/cookies/">سياسة ملفات تعريف الارتباط</a>.',
   privacy='نستخدم اسمك وبريدك الإلكتروني لحفظ نتيجتك، ولمراسلتك إن وضعت علامة على خانة الأخبار. ولا يظهر بريدك في القائمة أبداً. راجع <a href="/ar/privacy/">سياسة الخصوصية</a>.',
   save='احفظ نتيجتي', saving='جارٍ الحفظ...', top='أفضل 10', empty='لا توجد نتائج بعد. كن الأول.', loading='جارٍ التحميل...', fail_load='تعذّر تحميل القائمة الآن.',
   bad='يرجى إدخال اسمك وبريد إلكتروني صحيح.', badname='يرجى اختيار اسم آخر.', needcap='يرجى وضع علامة على الخانة للسماح بـGoogle reCAPTCHA، أو راسلنا على hello@aitxsol.com.',
   ok='تم الحفظ. شكراً لعبك معنا.', ok_rank='تم الحفظ. ترتيبك %d في القائمة.', err='تعذّر حفظ نتيجتك. حاول مجدداً أو راسلنا على hello@aitxsol.com.',
   none='العب جولة ثم عد إلى هنا لحفظ نتيجتك.', anon='جيلي مجهول', home='/ar/', home_t='العودة إلى AiTxSol', game='/ar/jelly-game/',
   th_name='اللاعب', th_score='النقاط', th_stage='المرحلة', lang='ar', dir='rtl', me='/ar/jelly-game/highscores/'),
}
HS_CSS = r"""
.wrap{width:min(560px,100%);margin:0 auto;padding:18px 16px 40px}
.wrap h2{font-family:"Bricolage Grotesque","Hanken Grotesk",sans-serif;font-size:1.3rem;margin:26px 0 10px}
html[lang=ar] .wrap h2{font-family:"IBM Plex Sans Arabic",sans-serif}
.wrap p{color:#D5D9DF;line-height:1.55;margin:0 0 12px}
.score-card{border:1.5px solid var(--amber);border-radius:18px;padding:16px 18px;background:var(--panel);margin-bottom:16px}
.score-card .big{font-family:"Bricolage Grotesque",sans-serif;font-size:2.2rem;font-weight:700;color:var(--gold);line-height:1.1}
.fld{display:block;margin:12px 0}.fld span{display:block;font-weight:600;margin-bottom:5px}.fld small{display:block;color:var(--mute);margin-top:4px}
.fld input{width:100%;min-height:46px;padding:0 14px;border-radius:12px;border:1.5px solid #50565F;background:#101216;color:var(--ink);font:inherit;font-size:1rem}
.fld input:focus-visible{outline:2px solid var(--gold);outline-offset:2px}
.fld input[aria-invalid=true]{border-color:#F0525A}
.chk{display:flex;gap:10px;align-items:flex-start;margin:12px 0;color:#D5D9DF;font-size:.93rem;line-height:1.45}
.chk input{width:20px;height:20px;min-width:20px;margin:1px 0 0;accent-color:var(--amber)}
.hp{position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden}
.st{min-height:1.4em;margin:12px 0 0;font-weight:600}.st.err{color:#FF8A8F}.st.ok{color:#8BE0A4}
table.bd{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}
table.bd th{text-align:start;color:var(--mute);font-weight:600;font-size:.85rem;padding:6px 8px;border-bottom:1px solid var(--line)}
table.bd td{padding:10px 8px;border-bottom:1px solid #2A2D33}
table.bd td.n{color:var(--gold);width:2.2em}
table.bd td.tag{font-family:ui-monospace,Menlo,Consolas,monospace;letter-spacing:.2em;font-weight:700}
.small{font-size:.86rem;color:var(--mute)}
"""
HS_JS = r"""
(function(){
"use strict";
var TX=window.__TX, $=function(i){return document.getElementById(i)}, SITEKEY='6LebojouAAAAAPTDuVeYsbUutm8X6IytLnQZt1gq', KEY='aitx_recaptcha', capP=null;
function last(){ try{ var j=JSON.parse(sessionStorage.getItem('jc_last')||'null'); if(j&&typeof j.s==='number'&&j.s>0) return j }catch(e){} return null }
function stored(){try{return localStorage.getItem(KEY)==='1'}catch(e){return false}}
function board(){
  var body=$('bdBody'); body.textContent=TX.loading;
  fetch('/scores.php',{headers:{'Accept':'application/json'}}).then(function(r){return r.json()}).then(function(j){
    var tb=$('bdTable'), tbody=tb.querySelector('tbody'); while(tbody.firstChild) tbody.removeChild(tbody.firstChild);
    var rows=(j&&j.scores)||[];
    if(!rows.length){ body.textContent=TX.empty; tb.hidden=true; return }
    rows.forEach(function(r,i){ var tr=document.createElement('tr');
      [i+1,r.n||TX.anon,r.s,r.st+'/11'].forEach(function(v,k){ var td=document.createElement('td'); if(k===0) td.className='n'; if(k===1) td.className='tag'; td.textContent=v; tr.appendChild(td) });
      tbody.appendChild(tr) });
    body.textContent=''; tb.hidden=false;
  }).catch(function(){ body.textContent=TX.fail_load });
}
board();
var cur=last(), f=$('hsForm');
if(!cur){ $('noScore').hidden=false; return }
f.hidden=false; $('scoreCard').hidden=false; $('sc').textContent=cur.s; $('stg').textContent=cur.st;
var allow=$('cap'); allow.checked=stored();
allow.addEventListener('change',function(){ try{ if(allow.checked) localStorage.setItem(KEY,'1'); else localStorage.removeItem(KEY) }catch(e){} load() });
function load(){
  if(!allow.checked) return Promise.resolve();
  if(capP) return capP;
  capP=new Promise(function(res){ var s=document.createElement('script'); s.src='https://www.google.com/recaptcha/api.js?render='+SITEKEY; s.async=true; s.onload=function(){res()}; s.onerror=function(){res()}; document.head.appendChild(s) });
  return capP;
}
f.addEventListener('focusin',load); f.addEventListener('pointerdown',load);
function token(){ return load().then(function(){ return new Promise(function(res){
  if(!window.grecaptcha){res('');return}
  var done=false,t=setTimeout(function(){if(!done){done=true;res('')}},8000);
  grecaptcha.ready(function(){ grecaptcha.execute(SITEKEY,{action:'score'}).then(function(tk){if(!done){done=true;clearTimeout(t);res(tk)}}).catch(function(){if(!done){done=true;clearTimeout(t);res('')}}) });
}) }) }
var st=$('hsStatus'), btn=$('hsSend'), t0=Date.now();
function say(m,c){ st.textContent=m; st.className='st'+(c?' '+c:'') }
f.addEventListener('submit',function(e){
  e.preventDefault();
  var name=f.elements.name.value.trim(), email=f.elements.email.value.trim(), ok=/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email);
  f.elements.name.setAttribute('aria-invalid',name?'false':'true'); f.elements.email.setAttribute('aria-invalid',ok?'false':'true');
  if(!name||!ok){ say(TX.bad,'err'); return }
  if(f.elements.website.value||Date.now()-t0<2500){ say(TX.ok,'ok'); return }
  if(!allow.checked){ say(TX.needcap,'err'); return }
  btn.disabled=true; say(TX.saving);
  token().then(function(tk){ return fetch('/scores.php',{method:'POST',headers:{'Content-Type':'application/json','Accept':'application/json'},
    body:JSON.stringify({name:name,email:email,newsletter:f.elements.newsletter.checked,score:cur.s,stage:cur.st,captcha:tk})}) })
  .then(function(r){ return r.json().catch(function(){return {}}).then(function(j){ if(!r.ok||!j.success){ var er=new Error('x'); er.name_bad=(j.reason==='name'); throw er } return j }) })
  .then(function(j){ say(j.rank?TX.ok_rank.replace('%d',j.rank):TX.ok,'ok'); try{sessionStorage.removeItem('jc_last')}catch(e){} f.querySelectorAll('input,button').forEach(function(el){el.disabled=true}); board() })
  .catch(function(er){ say(er&&er.name_bad?TX.badname:TX.err,'err'); btn.disabled=false });
});
})();
"""

def _hs_page(lang):
    t = HS[lang]
    tx = {k: v for k, v in t.items() if isinstance(v, str)}
    txjson = json.dumps(tx, ensure_ascii=False).replace('</', '<\\/')
    arrow = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M15 5l-7 7 7 7"/></svg>'
    alts = ('<link rel="alternate" hreflang="en" href="https://aitxsol.com/jelly-game/highscores/">\n<link rel="alternate" hreflang="ar" href="https://aitxsol.com/ar/jelly-game/highscores/">\n'
            '<link rel="alternate" hreflang="x-default" href="https://aitxsol.com/jelly-game/highscores/">\n')
    return f"""<!doctype html>
<html lang="{t['lang']}" dir="{t['dir']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{t['title']}</title>
<meta name="description" content="{t['desc']}">
<meta name="theme-color" content="#14161A">
<link rel="canonical" href="https://aitxsol.com{t['me']}">
{alts}<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<style>{CSS}{HS_CSS}</style>
</head>
<body>
<header class="top">
  <a class="back" href="{t['game']}">{arrow}<span>{t['sub_play']}</span></a>
  <h1>{t['h1']}</h1>
</header>
<main class="wrap">
  <p id="noScore" hidden>{t['none']}</p>
  <div class="score-card" id="scoreCard" hidden><div>{t['your']}</div><div class="big" id="sc">0</div><div>{t['stage']} <b id="stg">1</b> {t['of']}</div></div>
  <form id="hsForm" hidden novalidate>
    <p>{t['intro']}</p>
    <label class="fld"><span>{t['name']}</span><input name="name" type="text" maxlength="24" autocomplete="given-name" required><small>{t['name_h']}</small></label>
    <label class="fld"><span>{t['email']}</span><input name="email" type="email" maxlength="200" autocomplete="email" inputmode="email" required></label>
    <label class="hp" aria-hidden="true">Website <input name="website" type="text" tabindex="-1" autocomplete="off"></label>
    <label class="chk"><input type="checkbox" name="newsletter"><span>{t['news']}</span></label>
    <label class="chk"><input type="checkbox" id="cap"><span>{t['cap']}</span></label>
    <p class="small">{t['privacy']}</p>
    <button class="btn" id="hsSend" type="submit">{t['save']}</button>
    <p class="st" id="hsStatus" role="status" aria-live="polite"></p>
  </form>
  <h2>{t['top']}</h2>
  <p id="bdBody"></p>
  <table class="bd" id="bdTable" hidden><thead><tr><th>#</th><th>{t['th_name']}</th><th>{t['th_score']}</th><th>{t['th_stage']}</th></tr></thead><tbody></tbody></table>
  <p style="margin-top:22px"><a class="btn ghost" href="{t['game']}">{t['sub_play']}</a></p>
</main>
<script>window.__TX={txjson};</script>
<script>{HS_JS}</script>
</body>
</html>
"""

def pages():
    return {'jelly-game/index.html': _page('en'), 'ar/jelly-game/index.html': _page('ar'),
            'jelly-game/highscores/index.html': _hs_page('en'), 'ar/jelly-game/highscores/index.html': _hs_page('ar')}

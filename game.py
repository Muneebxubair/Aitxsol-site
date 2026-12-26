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
   how=['Guide Elly the jelly with the arrow keys, WASD or a swipe.', 'Eat all the dots and keep away from the Sols, the glowing orbs that carry our services.',
        'Grab a glowing pill, then catch a Sol to see how we help with that service.'],
   start='Start', again='Play again', resume='Resume', paused='Paused', tap='Tap or press any key to resume.',
   back='Back to the game', how_help='How we help', see='See the full service', cta='Start a conversation', cta_href='/#contact',
   over_t='Game over', won_t='Reef cleared', over_p='Elly ran out of lives.', won_p='Every dot is eaten.',
   met_n='You have met %d of %d services.', met_all='You have met all %d services. Thank you for playing.',
   pad='Controls', up='Up', down='Down', left='Left', right='Right', svc_base='/services/',
   jt='Jelly Chase, a game starring Elly the jelly. Use the arrow keys or swipe to move.'),
 'ar': dict(lang='ar', dir='rtl', title='مطاردة الجيلي – AiTxSol', home='/ar/', home_t='العودة إلى AiTxSol',
   desc='لعبة صغيرة من AiTxSol: وجّه «إيلي» الجيلي، والتقط حبة القوة، ثم أمسك «السولز» لترى كيف نساعدك.',
   h1='مطاردة الجيلي', score='النقاط', lives='المحاولات', met='الخدمات التي تعرفت عليها',
   how_t='طريقة اللعب',
   how=['وجّه «إيلي» الجيلي بأسهم لوحة المفاتيح أو WASD أو بالسحب على الشاشة.', 'التهم كل النقاط وابتعد عن «السولز»، الكرات المضيئة التي تحمل خدماتنا.',
        'التقط حبة مضيئة، ثم أمسك «سول» لترى كيف نساعدك في تلك الخدمة.'],
   start='ابدأ', again='العب مجدداً', resume='متابعة', paused='متوقفة مؤقتاً', tap='المس الشاشة أو اضغط أي مفتاح للمتابعة.',
   back='العودة إلى اللعبة', how_help='كيف نساعدك', see='اطّلع على الخدمة كاملة', cta='ابدأ المحادثة', cta_href='/ar/#contact',
   over_t='انتهت اللعبة', won_t='تم تنظيف الشعاب', over_p='نفدت محاولات إيلي.', won_p='التُهمت كل النقاط.',
   met_n='تعرّفت على %d من %d خدمات.', met_all='تعرّفت على كل الخدمات الـ%d. شكراً لعبك معنا.',
   pad='أزرار التحكم', up='أعلى', down='أسفل', left='يسار', right='يمين', svc_base='/ar/services/',
   jt='مطاردة الجيلي، لعبة بطلتها إيلي. استخدم أسهم لوحة المفاتيح أو اسحب على الشاشة للتحرك.'),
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
.card{max-width:340px;text-align:center}
.card h2{font-family:"Bricolage Grotesque","Hanken Grotesk",sans-serif;margin:0 0 8px;font-size:1.5rem}
html[lang=ar] .card h2{font-family:"IBM Plex Sans Arabic",sans-serif}
.card p,.card li{color:#D5D9DF;font-size:.95rem;margin:6px 0}
.card ul{list-style:none;padding:0;margin:8px 0 14px;text-align:start}
.card ul li{padding-inline-start:18px;position:relative}
.card ul li::before{content:"";position:absolute;inset-inline-start:0;top:.55em;width:7px;height:7px;border-radius:50%;background:var(--amber)}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:46px;padding:0 24px;border-radius:999px;border:1.5px solid var(--amber);background:var(--amber);color:#1B1D20;font:inherit;font-weight:700;font-size:1rem;cursor:pointer;text-decoration:none}
.btn:hover{background:#ff8d45}
.btn.ghost{background:transparent;color:var(--ink);border-color:#50565F}
.btn.ghost:hover{border-color:var(--gold);color:var(--gold)}
.btn:focus-visible,.pad button:focus-visible,.pop .x:focus-visible{outline:2px solid var(--gold);outline-offset:3px}
.row{display:flex;gap:10px;justify-content:center;flex-wrap:wrap}
.pad{display:none;margin-top:10px;grid-template-columns:repeat(3,58px);grid-template-rows:repeat(2,58px);gap:6px;direction:ltr}
.pad button{border:1.5px solid #50565F;background:#1B1D20;color:var(--ink);border-radius:14px;font-size:1.3rem;display:flex;align-items:center;justify-content:center;touch-action:manipulation;-webkit-tap-highlight-color:transparent}
.pad button:active{background:var(--amber);color:#1B1D20;border-color:var(--amber)}
.pad .u{grid-column:2;grid-row:1}.pad .l{grid-column:1;grid-row:2}.pad .d{grid-column:2;grid-row:2}.pad .r{grid-column:3;grid-row:2}
.pad svg{width:22px;height:22px}
@media (pointer:coarse){.pad{display:grid}}
.pop{position:fixed;inset:0;z-index:50;display:flex;align-items:center;justify-content:center;padding:16px;background:rgba(8,9,11,.78)}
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
var SVC=window.__SVC, TX=window.__TX, LANG=document.documentElement.lang;
var MAP=[
"###################",
"#........#........#",
"#o##.###.#.###.##o#",
"#.................#",
"#.##.#.#####.#.##.#",
"#....#...#...#....#",
"####.### # ###.####",
"   #.#       #.#   ",
"####.# ##-## #.####",
"    .  #   #  .    ",
"####.# ##### #.####",
"   #.#       #.#   ",
"####.# ##### #.####",
"#........#........#",
"#.##.###.#.###.##.#",
"#o.#.....P.....#.o#",
"##.#.#.#####.#.#.##",
"#....#...#...#....#",
"#.######.#.######.#",
"#.................#",
"###################"];
var COLS=19, ROWS=21;
var grid, dotsLeft, score, lives, learned=[], seq=0;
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
  grid=[]; dotsLeft=0;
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
}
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
  parse(); score=0; lives=3; floats=[]; clock=0;
  resetActors(true); hud();
}

function hud(){
  $('score').textContent=score;
  var L=$('lives').children; for(var i=0;i<L.length;i++) L[i].className=i<lives?'':'off';
  var C=$('chips').children; for(var j=0;j<C.length;j++) C[j].className='chip'+(learned.indexOf(j)>=0?' on':'');
  $('metn').textContent=learned.length+'/'+SVC.length;
}

/* ---------- sizing ---------- */
function size(){
  var top=document.querySelector('.top').offsetHeight, h=$('hud').offsetHeight, pad=window.matchMedia('(pointer:coarse)').matches?$('pad').offsetHeight+16:0;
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
  if(dotsLeft<=0) finish(true);
}
function power(){
  fright=7.5; ghosts.forEach(function(q){ if(q.mode==='out'){ q.fr=true; if(q.dx||q.dy){ q.tx=wrapX(q.tx+q.dx); q.ty+=q.dy; q.dx=-q.dx; q.dy=-q.dy; q.t=1-q.t; if(q.t>=1)q.t=0 } } });
}
function gChoose(q){
  var opts=[], rx=-q.dx, ry=-q.dy, i;
  for(i=0;i<4;i++){ var d=DIRS[i]; if(d[0]===rx&&d[1]===ry&&(q.dx||q.dy)) continue; if(!wall(q.tx+d[0],q.ty+d[1])) opts.push(d) }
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
  advance(q,q.fr?2.9:4.5,dt,gChoose); setPos(q);
  if(q.px<-0.5) q.px+=COLS; if(q.px>COLS-0.5) q.px-=COLS;
}

/* ---------- game flow ---------- */
function update(dt){
  clock+=dt; mouth+=dt*9; pulse+=dt*4;
  floats=floats.filter(function(f){f.t-=dt;return f.t>0});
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
  state=won?'won':'over';
  $('ovT').textContent=won?TX.won_t:TX.over_t;
  var m=learned.length>=SVC.length?TX.met_all.replace('%d',SVC.length):TX.met_n.replace('%d',learned.length).replace('%d',SVC.length);
  $('ovP').textContent=(won?TX.won_p:TX.over_p)+' '+m;
  show('end');
}
function show(which){
  ['start','end','pause'].forEach(function(k){ $('ov-'+k).hidden=(k!==which) });
  if(which){ var b=$('ov-'+which).querySelector('.btn'); if(b) setTimeout(function(){b.focus()},30) }
}
function startGame(){
  newGame(); ['start','end','pause'].forEach(function(k){$('ov-'+k).hidden=true});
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

/* ---------- drawing ---------- */
function drawWalls(){
  g.fillStyle='#1B1E24';
  for(var y=0;y<ROWS;y++)for(var x=0;x<COLS;x++){ if(grid[y][x]===1) g.fillRect(x*ts,y*ts,ts,ts) }
  g.lineCap='round'; g.lineWidth=Math.max(1.5,ts*.09);
  g.strokeStyle='rgba(247,121,43,.9)'; g.beginPath();
  for(var y=0;y<ROWS;y++)for(var x=0;x<COLS;x++){
    if(grid[y][x]!==1) continue;
    var X=x*ts,Y=y*ts,i=ts*.08;
    function open(a,b){ if(b<0||b>=ROWS||a<0||a>=COLS) return false; return grid[b][a]!==1 }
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
function drawJelly(){
  var j=jelly, cx=(j.px+.5)*ts, cy=(j.py+.5)*ts, R=ts*.5, i;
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
function drawGhost(q){
  var bob=Math.sin(clock*4+q.idx*1.7)*ts*.03;
  var cx=(q.px+.5)*ts, cy=(q.py+.5)*ts+bob, r=ts*.5, col=COL[q.idx];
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
function draw(){
  g.clearRect(0,0,COLS*ts,ROWS*ts);
  drawWalls(); drawDots();
  ghosts.forEach(drawGhost);
  drawJelly();
  g.font='700 '+Math.round(ts*.55)+'px "Hanken Grotesk",sans-serif'; g.textAlign='center'; g.fillStyle='#F5B93A';
  floats.forEach(function(f){ g.globalAlpha=Math.min(1,f.t*1.6); g.fillText(f.s,(f.x+.5)*ts,(f.y-(1-f.t)*.8)*ts+ts*.3) }); g.globalAlpha=1;
}

var last=0;
function loop(ts_){
  var dt=Math.min(.05,(ts_-last)/1000)||0; last=ts_;
  if(state==='play'||state==='dying') update(dt); else { pulse+=dt*4; clock+=0 }
  draw(); requestAnimationFrame(loop);
}

/* ---------- input ---------- */
var KEYS={37:[-1,0],38:[0,-1],39:[1,0],40:[0,1],65:[-1,0],87:[0,-1],68:[1,0],83:[0,1]};
document.addEventListener('keydown',function(e){
  if(!$('pop').hidden){ if(e.key==='Escape'){closePop()} return }
  var d=KEYS[e.keyCode];
  if(d&&(state==='play'||state==='ready')){ want=d; e.preventDefault(); return }
  if(state==='paused'){ resume(); return }
  if(e.key==='p'||e.key==='P'){ if(state==='play') pause() }
});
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
[['pu',[0,-1]],['pd',[0,1]],['pl',[-1,0]],['pr',[1,0]]].forEach(function(p){
  var b=$(p[0]); b.addEventListener('pointerdown',function(e){e.preventDefault();want=p[1]});
  b.addEventListener('click',function(){want=p[1]});
});
$('btnStart').addEventListener('click',startGame);
$('btnAgain').addEventListener('click',startGame);
$('btnResume').addEventListener('click',resume);
$('popX').addEventListener('click',closePop);
$('pop').addEventListener('click',function(e){ if(e.target===$('pop')) closePop() });
window.addEventListener('resize',function(){size()});

/* ---------- start ---------- */
parse(); resetActors(true); learned=[]; score=0; lives=3; size(); hud(); state='ready'; show('start');
requestAnimationFrame(loop);
})();
'''

def _page(lang):
    t = TXT[lang]; i = 0 if lang == 'en' else 1
    me = '/jelly-game/' if lang == 'en' else '/ar/jelly-game/'
    other = '/ar/jelly-game/' if lang == 'en' else '/jelly-game/'
    data = _data(i)
    tx = {k: v for k, v in t.items() if isinstance(v, (str, list))}
    chips = ''.join(f'<span class="chip" title="{s["name"][i]}">{_chip(s["slug"])}</span>' for s in SV.SERVICES)
    how = ''.join(f'<li>{h}</li>' for h in t['how'])
    arrow = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M15 5l-7 7 7 7"/></svg>'
    ar_ = lambda p: f'<path d="{p}"/>'
    pad = lambda cls, idn, lab, d: f'<button type="button" class="{cls}" id="{idn}" aria-label="{lab}"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">{ar_(d)}</svg></button>'
    padh = (pad('u', 'pu', t['up'], 'M6 15l6-6 6 6') + pad('l', 'pl', t['left'], 'M15 6l-6 6 6 6') + pad('d', 'pd', t['down'], 'M6 9l6 6 6-6') + pad('r', 'pr', t['right'], 'M9 6l6 6-6 6'))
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
  <span>{t['score']}: <b id="score">0</b></span>
  <span>{t['lives']}: <span class="lives" id="lives" aria-hidden="true"><i></i><i></i><i></i></span></span>
  <span class="met"><span>{t['met']}: <b id="metn">0/8</b></span><span class="chips" id="chips" aria-hidden="true">{chips}</span></span>
</div>
<main class="stage">
  <div class="board">
    <canvas id="cv" tabindex="0" role="img" aria-label="{t['jt']}"></canvas>
    <div class="ov" id="ov-start"><div class="card"><h2>{t['how_t']}</h2><ul>{how}</ul><button class="btn" id="btnStart" type="button">{t['start']}</button></div></div>
    <div class="ov" id="ov-end" hidden><div class="card"><h2 id="ovT"></h2><p id="ovP"></p><div class="row"><button class="btn" id="btnAgain" type="button">{t['again']}</button><a class="btn ghost" href="{t['cta_href']}">{t['cta']}</a></div></div></div>
    <div class="ov" id="ov-pause" hidden><div class="card"><h2 id="ovPT"></h2><p>{t['tap']}</p><button class="btn" id="btnResume" type="button">{t['resume']}</button></div></div>
  </div>
  <div class="pad" id="pad" role="group" aria-label="{t['pad']}">{padh}</div>
</main>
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
<script>window.__SVC={svcjson};window.__TX={txjson};</script>
<script>{JS}</script>
</body>
</html>
'''

def pages():
    return {'jelly-game/index.html': _page('en'), 'ar/jelly-game/index.html': _page('ar')}

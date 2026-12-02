#!/usr/bin/env python3
"""H4 round 5 (from build4.py): map-centred variants with a week selector, a 'fresh this week' view and a video slot. usage: build4.py outdir (reads data/index.json and pt-map-source.svg).
Technique borrowed from the PrompTugal showreel: a dot-matrix coast with additive glow, and time as a scrubbable value. Canvas 2D only, no network request."""
import sys,re,json
out=sys.argv[1]
exec(open(f'{out}/build.py').read().split("DATA=json.dumps")[0].split("out=sys.argv[1]\n",1)[1].replace("svg=open(f'{out}/pt-map-source.svg').read()","svg=open(f'{out}/pt-map-source.svg').read()"),globals()) if False else None
svg=open(f'{out}/pt-map-source.svg').read(); IDX=json.load(open(f'{out}/data/index.json'))
pt=re.search(r'<path class="pt" d="([^"]+)"',svg).group(1); es=re.search(r'<path class="es" d="([^"]+)"',svg).group(1)
SLUG={'braga':'portugal/braga','porto':'portugal/porto','aveiro':'portugal/aveiro','coimbra':'portugal/coimbra','evora':'portugal/evora','faro':'algarve/faro','loule':'algarve/loule','lisboa':'portugal/lisboa'}
pos={}
for m in re.finditer(r'<a href="([^"]+)/index.html"><title>([^:<]+):[^<]*</title><circle class="\w+" cx="([\d.\-]+)" cy="([\d.\-]+)"',svg): pos[m.group(1)]=(m.group(2),float(m.group(3)),float(m.group(4)))
WEEKS=[w for w in sorted(IDX['weeks']) if w<='2026-W49']; L=WEEKS[-10:]
towns=[dict(id=t,name=pos[SLUG[t]][0],x=pos[SLUG[t]][1],y=pos[SLUG[t]][2],usable=i['usable'],sources=i['sources'],wk={w:IDX['weeks'][w].get(t,{'count':0,'tech':0}) for w in L}) for t,i in IDX['towns'].items()]
NR={}
for x in json.load(open(f'{out}/data/not-reachable.json'))['sources']:
    a=NR.setdefault(x['town'],[0,0]); 
    if x['status'] in('refused','blocked'): a[0]+=1
    elif x['items_2026']==0: a[1]+=1
for t in towns: t['refused'],t['noroute']=NR.get(t['id'],[0,0])
DATA=json.dumps(dict(towns=towns,weeks=L,last=WEEKS[-1]))
CSS='''*{box-sizing:border-box}:root{--bg:#f6f3ec;--ink:#121317;--ink3:#595c64;--rule:#9d9580;--hair:#d9d2c1;--panel:#fffdf8;--g:#006600;--amber:#8a5200}
@media(prefers-color-scheme:dark){:root{--bg:#14161a;--ink:#f1eee6;--ink3:#a9aab0;--rule:#6b6a63;--hair:#2c2e33;--panel:#1c1f24;--g:#4fb36a;--amber:#e0a04a}}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.4 Newsreader,Georgia,serif}.w{max-width:1100px;margin:0 auto;padding:0 16px 24px}.mono{font:12px/1.4 "IBM Plex Mono",monospace;color:var(--ink3)}
.mast{padding:10px 0;border-bottom:2px solid var(--ink);display:flex;justify-content:space-between}.wm{border:1px dashed var(--rule);padding:2px 8px;font:12px monospace;color:var(--ink3)}
h2{font:700 12px "IBM Plex Mono",monospace;letter-spacing:.08em;text-transform:uppercase;margin:18px 0 8px;border-top:2px solid var(--ink);padding-top:8px;display:flex;justify-content:space-between;gap:8px}
.ex{border:2px dashed var(--amber);padding:6px 8px;font:11px "IBM Plex Mono",monospace;margin:6px 0;color:var(--ink3);background:var(--panel)}
.cv{width:100%;display:block;border-radius:12px;border:1px solid var(--hair);aspect-ratio:420/820;max-height:80vh;background:#10241a}
.bar{display:flex;gap:4px;align-items:flex-end;height:64px;margin:8px 0}.bar button{flex:1;border:1px solid var(--rule);background:var(--panel);min-height:44px;height:100%;padding:0;position:relative;color:var(--ink);cursor:pointer;display:flex;align-items:flex-end}.bar button i{display:block;width:100%;background:color-mix(in srgb,var(--g) 55%,transparent)}.bar button span{position:absolute;top:2px;left:0;right:0;text-align:center;font:600 9px "IBM Plex Mono",monospace}.bar button.on{outline:3px solid var(--ink);outline-offset:-1px}.bar button.so i{opacity:.4}
.chips{display:flex;gap:6px;flex-wrap:wrap;margin:8px 0}.chip{border:1px solid var(--rule);padding:8px 14px;font:600 13px "IBM Plex Mono",monospace;min-height:44px;display:inline-flex;align-items:center;background:var(--panel);color:var(--ink);border-radius:22px;cursor:pointer}.chip.on{background:var(--ink);color:var(--bg)}
.video{border:1px solid var(--rule);border-radius:12px;overflow:hidden;background:var(--panel)}.video .poster{aspect-ratio:16/9;background:linear-gradient(135deg,#0b1d12,#14301f);display:flex;align-items:center;justify-content:center;color:#f6f3ec;position:relative}.video .play{width:56px;height:56px;border-radius:50%;background:rgba(246,243,236,.9);color:#0b3d17;display:flex;align-items:center;justify-content:center;font-size:22px}.video .lab{position:absolute;left:8px;bottom:6px;font:11px "IBM Plex Mono",monospace;color:#cfd9cf}.video .t{padding:10px}
.near{border-left:5px solid var(--amber);background:var(--panel);padding:8px 10px}
@media(min-width:900px){.cols{display:grid;grid-template-columns:420px 1fr;gap:28px}}'''
JS='''const D=%s;const PT=%s;const W=D.weeks;const T=D.towns;let wk=W.length-1,fresh=false;
const cnt=(t,w)=>t.wk[w].count,tot=w=>T.reduce((a,t)=>a+cnt(t,w),0);
const nums=PT.match(/-?\\d+\\.?\\d*/g).map(Number);const poly=[];for(let i=0;i<nums.length;i+=2)poly.push([nums[i],nums[i+1]]);
function inside(x,y){let c=false;for(let i=0,j=poly.length-1;i<poly.length;j=i++){const[a,b]=poly[i],[p,q]=poly[j];if((b>y)!=(q>y)&&x<(p-a)*(y-b)/(q-b)+a)c=!c}return c}
const land=[];for(let y=-20;y<830;y+=11)for(let x=20;x<400;x+=11)if(inside(x,y))land.push([x,y]);
const cv=document.getElementById('cv'),cx=cv.getContext('2d');const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;const MODE=document.body.dataset.mode;
function size(){const r=window.devicePixelRatio||1,w=cv.clientWidth,h=w*820/420;cv.width=w*r;cv.height=h*r;return[r,w/420]}
function base(k){cx.fillStyle='#10241a';cx.fillRect(0,0,cv.width,cv.height);cx.fillStyle='rgba(150,175,150,.28)';land.forEach(([x,y])=>{cx.beginPath();cx.arc(x*k,y*k,1.3*k,0,7);cx.fill()})}
function label(k){T.forEach(t=>{cx.fillStyle='#f6f3ec';cx.font=`600 ${11*Math.max(k,.9)}px "IBM Plex Mono",monospace`;cx.fillText(t.name,(t.x+(MODE=='dots'?24:30))*k,(t.y+4)*k)})}
function itemdots(k,ph){ // one dot per item, a sunflower spiral round each town; the chosen week bright, the week before as hollow ghosts
  const w=W[wk],pw=wk>0?W[wk-1]:null;T.forEach(t=>{const n=cnt(t,w),pn=pw?cnt(t,pw):0;const c=2.7;
   if(!fresh&&pn){for(let i=0;i<pn;i++){const a=i*2.39996,r=c*Math.sqrt(i+.5);cx.strokeStyle='rgba(255,214,120,.4)';cx.lineWidth=1;cx.beginPath();cx.arc((t.x+r*Math.cos(a))*k,(t.y+r*Math.sin(a))*k,1.6*k,0,7);cx.stroke()}}
   cx.globalCompositeOperation='lighter';for(let i=0;i<n;i++){const a=i*2.39996,r=c*Math.sqrt(i+.5);const x=(t.x+r*Math.cos(a))*k,y=(t.y+r*Math.sin(a))*k,tw=reduce?1:1+.25*Math.sin(ph*2+i);const g=cx.createRadialGradient(x,y,0,x,y,4.5*k*tw);g.addColorStop(0,'rgba(255,214,120,1)');g.addColorStop(1,'rgba(255,190,90,0)');cx.fillStyle=g;cx.beginPath();cx.arc(x,y,4.5*k*tw,0,7);cx.fill()}cx.globalCompositeOperation='source-over'})}
function ripples(k,ph){ // one ring per week round each town, the newest outermost; stroke width is the week's items
  T.forEach(t=>{W.forEach((w,j)=>{const n=cnt(t,w);if(!n)return;const r=(6+(j+1)*4.2)*k;const on=j==wk;const dim=fresh&&j!=W.length-1&&!on;cx.strokeStyle=on?'rgba(255,214,120,.95)':(dim?'rgba(150,175,150,.18)':'rgba(150,200,160,.5)');cx.lineWidth=Math.max(1,Math.sqrt(n)*1.1)*k*(on&&!reduce?1+.1*Math.sin(ph*2):1);cx.beginPath();cx.arc(t.x*k,t.y*k,r,0,7);cx.stroke()});cx.fillStyle='rgba(255,214,120,.9)';cx.beginPath();cx.arc(t.x*k,t.y*k,2.2*k,0,7);cx.fill()})}
function swarm(){const c=document.getElementById('sw'),g=c.getContext('2d');const r=window.devicePixelRatio||1,w=c.clientWidth,rows=T.length,rh=Math.max(34,w<500?36:30),h=rows*rh+26;c.style.height=h+'px';c.width=w*r;c.height=h*r;g.setTransform(r,0,0,r,0,0);
 const left=w<500?58:78,cw=(w-left-4)/W.length,ink='#e8eadf';g.font='11px "IBM Plex Mono",monospace';
 const order=[...T].sort((a,b)=>W.reduce((x,k)=>x+cnt(b,k),0)-W.reduce((x,k)=>x+cnt(a,k),0));
 W.forEach((k,j)=>{const x0=left+j*cw;if(j==wk){g.fillStyle='rgba(224,160,74,.22)';g.fillRect(x0,0,cw,h-22)}if(j==W.length-1){g.strokeStyle='#e0a04a';g.setLineDash([3,3]);g.strokeRect(x0+.5,.5,cw-1,h-23);g.setLineDash([])}g.fillStyle=ink;g.globalAlpha=.7;g.textAlign='center';g.fillText(k.slice(6)+(j==W.length-1?'*':''),x0+cw/2,h-8);g.globalAlpha=1});
 order.forEach((t,i)=>{const y0=i*rh,cy=y0+rh/2;g.fillStyle=ink;g.textAlign='left';g.fillText(t.name,2,cy+4);g.globalAlpha=.15;g.fillRect(left,y0+rh-.5,w-left,1);g.globalAlpha=1;
  W.forEach((k,j)=>{const n=cnt(t,k),cx0=left+j*cw+cw/2,R=Math.min(cw,rh)/2-2,step=n>0?Math.min(2.6,R/Math.sqrt(n+.5)):0;const dr=Math.max(1.2,Math.min(2.2,step*.42));
   for(let q=0;q<n;q++){const a=q*2.39996,rr=step*Math.sqrt(q+.5);g.fillStyle=j==wk?'rgba(255,190,70,1)':'rgba(150,200,160,.85)';if(j==W.length-1&&j!=wk)g.fillStyle='rgba(224,160,74,.85)';g.beginPath();g.arc(cx0+rr*Math.cos(a),cy+rr*Math.sin(a),dr,0,7);g.fill()}})});
 c.onclick=e=>{const x=e.offsetX-left;if(x>=0){wk=Math.min(W.length-1,Math.floor(x/cw));ui()}}}
let t0=performance.now();function frame(now){const[r,k]=size();cx.setTransform(1,0,0,1,0,0);base(k*r);const ph=reduce?0:(now-t0)/1000;MODE=='dots'?itemdots(k*r,ph):ripples(k*r,ph);label(k*r);if(!reduce)requestAnimationFrame(frame)}
function ui(){const mx=Math.max(...W.map(tot));document.querySelectorAll('.bar button').forEach((b,i)=>{b.querySelector('i').style.height=(tot(W[i])/mx*100)+'%%';b.querySelector('span').textContent=W[i].slice(6)+' '+tot(W[i]);b.classList.toggle('on',i==wk);b.classList.toggle('so',i==W.length-1)});
 const w=W[wk],last=wk==W.length-1;document.getElementById('wtot').textContent=w.replace('-',' ')+(last?' (in progress)':'')+': '+tot(w)+' items';
 document.querySelectorAll('.chip[data-f]').forEach(c=>c.classList.toggle('on',(c.dataset.f=='1')==fresh));
 const ranked=[...T].sort((a,b)=>cnt(b,w)-cnt(a,w));const top=ranked.filter(t=>cnt(t,w)>0).slice(0,3).map(t=>t.name+' '+cnt(t,w)).join(', ');
 const near=T.filter(t=>W.reduce((a,x)=>a+cnt(t,x),0)<20).map(t=>t.name+' ('+t.usable+' of '+t.sources+' sources usable; '+t.refused+' refused us, '+t.noroute+' no route)').join('; ');
 document.getElementById('read').innerHTML='<b>This week, most: '+top+'.</b> <span class="mono">Items are what the town\\'s institutions published, counted, not read.</span>';
 document.getElementById('near').innerHTML='<b>Near empty over these ten weeks (fewer than 20 items):</b> '+near+'.<div class="mono">Said plainly: it is where we could not read the institutions, not where nothing happens.</div>';
 swarm();if(reduce)frame(performance.now())}
document.querySelectorAll('.bar button').forEach((b,i)=>b.onclick=()=>{wk=i;ui()});document.querySelectorAll('.chip[data-f]').forEach(c=>c.onclick=()=>{fresh=c.dataset.f=='1';if(fresh)wk=W.length-1;ui()});
window.addEventListener('resize',()=>{swarm();if(reduce)frame(performance.now())});ui();requestAnimationFrame(frame);''' % (DATA,json.dumps(pt))
mast='<div class="mast"><span class="wm">[the real brand v2.0 wordmark]</span><span class="mono">2 Dec</span></div><p class="mono" style="margin:6px 0">Front page updated [build time placeholder] · Data: Editor index of 2 Dec 03:16 UTC</p>'
BAR='<div class="bar" role="group" aria-label="Choose a week">'+''.join(f'<button aria-label="{w}"><i></i><span></span></button>' for w in L)+'</div>'
FRESH='<div class="chips" role="group" aria-label="View"><button class="chip on" data-f="0" type="button">Pick a week</button><button class="chip" data-f="1" type="button">Fresh this week</button></div>'
LEG='<div class="ex"><b>Reading the map.</b> One glowing dot per item, packed round its town; the chosen week is bright, the week before is hollow ghosts. Dots are counts of what institutions published, not of what happened, and not items you can open.</div>'
UP='<h2>Coming up <span class="mono">next week</span></h2><div class="ex">Placeholder, no real events yet: each line will be source, date and topics (mostly Técnico events, class C), linking to Técnico\'s own events listing, not the item.</div><div class="near"><span class="mono">Fresh this week shows the ISO week in progress. A small "new since the last run" count appears beside the week once the Editor\'s index carries it (not there yet: nothing is invented).</span></div>'
VID='<h2>Video <span class="mono">a place for the showreel</span></h2><div class="video"><div class="poster"><div class="play">▶</div><div class="lab">Apresentadores e vozes feitos por IA / Presenters and voices made by AI</div></div><div class="t"><b>PrompTugal.news showreel</b> <span class="mono">draft, not yet approved</span><div class="mono">Plays in the Studio\'s own player, never YouTube. Poster only until the video is cleared (rights, captions, transcript); the newsreels follow it as a row of past videos.</div></div></div><div class="ex">Placeholder: no media is loaded here. The title is that of the live draft; its length and scene count change as it is rebuilt, so none is shown.</div>'
NOTE='<div class="ex"><b>Real weekly counts, no item text.</b> Every figure comes from the Editor\'s public index (f1d3c08 to 8fa9577): items by town and ISO week, last ten weeks. One dot or ring is a count, not an item you can open. The week in progress is marked.</div>'
SW='<h2>The same items along the weeks <span class="mono">beeswarm</span></h2><div class="ex">One dot per item. Rows are towns (most items first), columns are the ten ISO weeks; the week in progress (*) has a dashed frame; tap a column to choose that week on the map too.</div><canvas id="sw" style="width:100%;display:block;border:1px solid var(--hair);border-radius:12px;background:#10241a" role="img" aria-label="Beeswarm: one dot per item, a row for each town and a column for each of the ten weeks"></canvas>'
def page(n,mode,tech,note):
    LEG_,UP_=LEG,UP
    body=mast+f'<h2>What local institutions published <span id="wtot"></span></h2>'+NOTE+f'<div class="ex"><b>Technique borrowed from the showreel:</b> {tech}</div><div class="cols"><div><canvas id="cv" class="cv" role="img" aria-label="Map of Portugal: {note}"></canvas></div><div>{FRESH}{BAR}<p id="read"></p>{LEG_}{UP_}<div class="near" id="near"></div>{SW}{VID}</div></div>'
    open(f'{out}/{n}.html','w').write(f'<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{n}</title><style>{CSS}</style></head><body data-mode="{mode}"><div class="w">{body}</div><script>{JS}</script></body></html>')
page('variant-5-dots-and-swarm','dots','the dot-matrix coast and the additive glow (one glowing dot per item, last week as ghosts); the week is a scrubbable time value; a still frame under reduced motion.','a glowing dot for each item, clustered round its town')

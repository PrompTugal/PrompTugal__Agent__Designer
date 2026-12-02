#!/usr/bin/env python3
"""H4 round 5.1: map-centred variants with a week selector, a 'fresh this week' view and a video slot. usage: build4.py outdir (reads data/index.json and pt-map-source.svg).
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
SRC=json.load(open(f'{out}/data/source.json'));LITE=json.load(open(f'{out}/data/items-lite.json'));NRJ=json.load(open(f'{out}/data/not-reachable.json'))

import datetime
def mon(w): y,k=w.split('-W');return datetime.date.fromisocalendar(int(y),int(k),1)
D0=mon(L[0]);NDAYS=70
towns=[]
for t,i in IDX['towns'].items():
    wk={};days={}
    for w in L:
        its=LITE['items'][t].get(w,[]);c=IDX['weeks'][w].get(t,{'count':0,'tech':0})['count']
        assert len(its)==c,(t,w,len(its),c)
        up=[x for x in its if x[5]];past=[x for x in its if not x[5]]
        wk[w]=dict(count=c,up=len(up),n=len(past))
        for x in past:
            d=(datetime.date.fromisoformat(x[0])-D0).days
            days.setdefault(d,[]).append(1 if x[1]=='sitemap_lastmod' else 0)
    ca=LITE['sources'][t]['counted_as']
    towns.append(dict(id=t,name=pos[SLUG[t]][0],x=pos[SLUG[t]][1],y=pos[SLUG[t]][2],usable=i['usable'],sources=i['sources'],wk=wk,days={str(k):v for k,v in days.items()},st=i['state_by_week'],cf=i.get('coverage_from'),refused=ca.get('refused_us',0),noroute=ca.get('no_route',0)))
for t in towns: t['st']={w:IDX['towns'][t['id']]['state_by_week'][w] for w in L}
UPC=[]
for t in IDX['towns']:
    for w,its in LITE['items'][t].items():
        for x in its:
            if x[5]:UPC.append((x[0],x[6],x[4],t))
UPC.sort()
DATA=json.dumps(dict(towns=towns,weeks=L,last=WEEKS[-1],ndays=NDAYS))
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
button.vb{font:600 13px 'IBM Plex Mono',monospace;min-height:44px;padding:8px 14px;border:1px solid var(--ink);background:var(--ink);color:var(--bg);border-radius:22px;cursor:pointer;margin:8px 0}.vid iframe{width:100%;aspect-ratio:16/9;border:0;display:block}.key{display:flex;gap:12px;flex-wrap:wrap;font:12px/1.4 'IBM Plex Mono',monospace;margin:6px 0}.key span{display:inline-flex;align-items:center;gap:6px}.key svg{flex:none}ul.cu{margin:6px 0;padding-left:18px}@media(min-width:900px){.cols{display:grid;grid-template-columns:420px 1fr;gap:28px}}'''
JS='''const D=%s;const PT=%s;const W=D.weeks;const T=D.towns;let wk=W.length-1,fresh=false;
const cnt=(t,w)=>t.wk[w].count,dc=(t,w)=>t.wk[w].n,tot=w=>T.reduce((a,t)=>a+cnt(t,w),0);
const nums=PT.match(/-?\\d+\\.?\\d*/g).map(Number);const poly=[];for(let i=0;i<nums.length;i+=2)poly.push([nums[i],nums[i+1]]);
function inside(x,y){let c=false;for(let i=0,j=poly.length-1;i<poly.length;j=i++){const[a,b]=poly[i],[p,q]=poly[j];if((b>y)!=(q>y)&&x<(p-a)*(y-b)/(q-b)+a)c=!c}return c}
const land=[];for(let y=-20;y<830;y+=11)for(let x=20;x<400;x+=11)if(inside(x,y))land.push([x,y]);
const cv=document.getElementById('cv'),cx=cv.getContext('2d');const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
function state(t,w){const s=t.st[w];return s=='items'?'data':(s=='no_items'?'none-week':'none-yet')}
const before=(t,w)=>t.st[w]=='before_coverage';
function size(){const r=window.devicePixelRatio||1,w=cv.clientWidth,h=w*820/420;cv.width=w*r;cv.height=h*r;return[r,w/420]}
function base(k){cx.fillStyle='#10241a';cx.fillRect(0,0,cv.width,cv.height);cx.fillStyle='rgba(150,175,150,.28)';land.forEach(([x,y])=>{cx.beginPath();cx.arc(x*k,y*k,1.3*k,0,7);cx.fill()})}
function label(k){T.forEach(t=>{const s=state(t,W[wk]);cx.fillStyle=s=='data'?'#f6f3ec':'#aeb8ae';cx.font=`${s=='data'?600:400} ${11*Math.max(k,.9)}px "IBM Plex Mono",monospace`;const tx=(t.x+24)*k;cx.fillText(t.name,tx,(t.y+(s=='data'?4:-1))*k);if(s!='data'){cx.font=`${10*Math.max(k,.9)}px "IBM Plex Mono",monospace`;cx.fillText(s=='none-yet'?(before(t,W[wk])?'before our sources reach':'still to source'):'none this week',tx,(t.y+11)*k)}})}
function itemdots(k,ph){const w=W[wk],pw=wk>0?W[wk-1]:null;T.forEach(t=>{const s=state(t,w);const n=dc(t,w),pn=pw?dc(t,pw):0;const c=2.7;
  if(s=='none-yet'){cx.setLineDash([3*k,3*k]);cx.strokeStyle='rgba(255,214,120,.9)';cx.lineWidth=1.5*k;cx.beginPath();cx.arc(t.x*k,t.y*k,7*k,0,7);cx.stroke();cx.setLineDash([]);return}
  if(s=='none-week'){cx.fillStyle='rgba(150,175,150,.55)';cx.beginPath();cx.arc(t.x*k,t.y*k,2.4*k,0,7);cx.fill()}
  if(!fresh&&pn){for(let i=0;i<pn;i++){const a=i*2.39996,r=c*Math.sqrt(i+.5);cx.strokeStyle='rgba(255,214,120,.4)';cx.lineWidth=1;cx.beginPath();cx.arc((t.x+r*Math.cos(a))*k,(t.y+r*Math.sin(a))*k,1.6*k,0,7);cx.stroke()}}
  cx.globalCompositeOperation='lighter';for(let i=0;i<n;i++){const a=i*2.39996,r=c*Math.sqrt(i+.5);const x=(t.x+r*Math.cos(a))*k,y=(t.y+r*Math.sin(a))*k,tw=reduce?1:1+.25*Math.sin(ph*2+i);const g=cx.createRadialGradient(x,y,0,x,y,4.5*k*tw);g.addColorStop(0,'rgba(255,214,120,1)');g.addColorStop(1,'rgba(255,190,90,0)');cx.fillStyle=g;cx.beginPath();cx.arc(x,y,4.5*k*tw,0,7);cx.fill()}cx.globalCompositeOperation='source-over'})}
function swarm(){const c=document.getElementById('sw'),g=c.getContext('2d');const r=window.devicePixelRatio||1,w=c.clientWidth;const left=w<500?58:78,dw=(w-left-4)/D.ndays,ink='#e8eadf';
 const order=[...T].sort((a,b)=>W.reduce((x,k)=>x+cnt(b,k),0)-W.reduce((x,k)=>x+cnt(a,k),0));const dr=Math.max(1.1,Math.min(1.9,dw*.38)),pitch=dr*2+.6;
 const hs=order.map(t=>{const m=Math.max(1,...Object.values(t.days).map(a=>a.length));return Math.max(22,Math.min(64,m*pitch+10))});const h=hs.reduce((a,b)=>a+b,0)+26;c.style.height=h+'px';c.width=w*r;c.height=h*r;g.setTransform(r,0,0,r,0,0);g.font='11px "IBM Plex Mono",monospace';
 W.forEach((k,j)=>{const x0=left+j*7*dw;if(j==wk){g.fillStyle='rgba(224,160,74,.22)';g.fillRect(x0,0,7*dw,h-22)}if(j==W.length-1){g.strokeStyle='#e0a04a';g.setLineDash([3,3]);g.strokeRect(x0+.5,.5,7*dw-1,h-23);g.setLineDash([])}g.strokeStyle='rgba(232,234,223,.12)';g.beginPath();g.moveTo(x0,0);g.lineTo(x0,h-22);g.stroke();g.fillStyle=ink;g.globalAlpha=.7;g.textAlign='center';g.fillText(k.slice(6)+(j==W.length-1?'*':''),x0+3.5*dw,h-8);g.globalAlpha=1});
 let y0=0;order.forEach((t,i)=>{const rh=hs[i],base=y0+rh-5;g.save();g.beginPath();W.forEach((k,j)=>{if(t.st[k]=='before_coverage'||t.st[k]=='no_source')g.rect(left+j*7*dw,y0,7*dw,rh)});g.clip();g.strokeStyle='rgba(232,234,223,.28)';g.lineWidth=1;for(let hx=left-rh;hx<w;hx+=6){g.beginPath();g.moveTo(hx,y0+rh);g.lineTo(hx+rh,y0);g.stroke()}g.restore();g.fillStyle=ink;g.textAlign='left';g.fillText(t.name,2,y0+rh/2+4);g.globalAlpha=.15;g.fillRect(left,y0+rh-.5,w-left,1);g.globalAlpha=1;
  Object.entries(t.days).forEach(([d,a])=>{const x=left+(+d+.5)*dw,wi=Math.floor(d/7);a.forEach((hol,q)=>{const y=base-dr-q*pitch;const col=wi==W.length-1?'rgba(224,160,74,1)':(wi==wk?'rgba(255,190,70,1)':'rgba(150,200,160,.9)');if(hol){g.strokeStyle=col;g.lineWidth=1;g.beginPath();g.arc(x,y,dr*.85,0,7);g.stroke()}else{g.fillStyle=col;g.beginPath();g.arc(x,y,dr,0,7);g.fill()}})});y0+=rh});
 c.onclick=e=>{const x=e.offsetX-left;if(x>=0){wk=Math.min(W.length-1,Math.floor(x/(7*dw)));ui()}}}
let t0=performance.now();function frame(now){const[r,k]=size();cx.setTransform(1,0,0,1,0,0);base(k*r);const ph=reduce?0:(now-t0)/1000;itemdots(k*r,ph);label(k*r);if(!reduce)requestAnimationFrame(frame)}
function ui(){const mx=Math.max(...W.map(tot));document.querySelectorAll('.bar button').forEach((b,i)=>{b.querySelector('i').style.height=(tot(W[i])/mx*100)+'%%';b.querySelector('span').textContent=W[i].slice(6)+' '+tot(W[i]);b.classList.toggle('on',i==wk);b.classList.toggle('so',i==W.length-1)});
 const w=W[wk],last=wk==W.length-1;const up=T.reduce((a,t)=>a+t.wk[w].up,0);document.getElementById('wtot').textContent=w.replace('-',' ')+(last?' (in progress)':'')+': '+tot(w)+' items';
 document.querySelectorAll('.chip[data-f]').forEach(c=>c.classList.toggle('on',(c.dataset.f=='1')==fresh));
 const ranked=[...T].sort((a,b)=>dc(b,w)-dc(a,w));const pos=ranked.filter(t=>dc(t,w)>0),thr=pos.length?dc(pos[Math.min(2,pos.length-1)],w):0;const top=pos.filter(t=>dc(t,w)>=thr).map(t=>t.name+' '+dc(t,w)).join(', ');
 const nw=T.filter(t=>state(t,w)=='none-week').map(t=>t.name).join(', ')||'none',ny=T.filter(t=>state(t,w)=='none-yet').map(t=>t.name+(before(t,w)?' (before our sources reach)':'')).join(', ')||'none';
 document.getElementById('read').innerHTML='<b>'+w.replace('-',' ')+', most: '+top+'.</b> <span class="mono">Items are what the town\\'s institutions published, counted, not read.'+(up?' Of the '+tot(w)+', '+up+' are dated later in the week and sit under Coming up, not on the map.':'')+'</span><br><span class="mono">No data this week: '+nw+'. No data yet: '+ny+'.</span>';
 const near=T.filter(t=>t.usable==0||W.reduce((a,x)=>a+cnt(t,x),0)<20).map(t=>t.name+' ('+t.usable+' of '+t.sources+' sources usable; '+t.refused+' refused us, '+t.noroute+' no route)').join('; ');
 document.getElementById('near').innerHTML='<b>Near empty over these ten weeks (fewer than 20 items):</b> '+near+'.<div class="mono">Said plainly: it is where we could not read the institutions, not where nothing happens.</div>';
 swarm();if(reduce)frame(performance.now())}
document.querySelectorAll('.bar button').forEach((b,i)=>b.onclick=()=>{wk=i;ui()});document.querySelectorAll('.chip[data-f]').forEach(c=>c.onclick=()=>{fresh=c.dataset.f=='1';if(fresh)wk=W.length-1;ui()});
const vb=document.getElementById('vb');if(vb)vb.onclick=()=>{const f=document.createElement('iframe');f.src=vb.dataset.src;f.title='PrompTugal.news showreel, draft';f.allow='fullscreen';f.setAttribute('referrerpolicy','no-referrer');document.getElementById('vp').replaceWith(f);vb.remove()};
window.addEventListener('resize',()=>{swarm();if(reduce)frame(performance.now())});ui();requestAnimationFrame(frame);''' % (DATA,json.dumps(pt))

mast='<div class="mast"><span class="wm">[the real brand v2.0 wordmark]</span><span class="mono">2 Dec</span></div><p class="mono" style="margin:6px 0">Front page updated [build time placeholder] · Data: Editor index of '+IDX['generated'][:16].replace('T',' ')+' UTC</p>'
BAR='<div class="bar" role="group" aria-label="Choose a week">'+''.join(f'<button aria-label="{w}"><i></i><span></span></button>' for w in L)+'</div>'
FRESH='<div class="chips" role="group" aria-label="View"><button class="chip on" data-f="0" type="button">Pick a week</button><button class="chip" data-f="1" type="button">Fresh this week</button></div>'
def sv(c): return c
KEY='<div class="key" aria-label="Map key"><span><svg width="22" height="22" viewBox="0 0 22 22"><circle cx="11" cy="11" r="4" fill="#ffd678"/><circle cx="11" cy="11" r="9" fill="#ffbe5a" opacity=".35"/></svg>data this week: glowing dots, one per item</span><span><svg width="22" height="22"><circle cx="11" cy="11" r="3" fill="#8a9a8a"/></svg>no data this week: we read it, nothing dated in the week</span><span><svg width="22" height="22"><circle cx="11" cy="11" r="8" fill="none" stroke="#e0a04a" stroke-width="2" stroke-dasharray="3 3"/></svg>no data yet: no usable source yet, or before our sources reach that town (a past week there is not a quiet one)</span></div>'
def dfmt(d): return datetime.date.fromisoformat(d).strftime('%a %-d %b')
SHOWN=[u for u in UPC if datetime.date.fromisoformat(u[0]).isocalendar()[:2]<=(2026,50)];LATER=len(UPC)-len(SHOWN)
UPLI=''.join(f'<li><b>{dfmt(d)}</b> · {n} · {", ".join(tp) or "no topic"}</li>' for d,n,tp,t in SHOWN)+(f'<li class="mono">and {LATER} later</li>' if LATER else '')
TECH=[h for n,h in LITE['sources']['lisboa']['homes'].items() if 'cnico' in n]
UPB='<h2>Coming up <span class="mono">rest of this week and next</span></h2><div class="ex">Real upcoming items from the Editor\'s week files, the rest of this week and next week only ('+str(len(SHOWN))+' of '+str(len(UPC))+'): date, source and topics only. No title or link to the item (rights class C); the link goes to the source\'s own site.</div><ul class="cu">'+UPLI+'</ul>'+(f'<p class="mono"><a href="{TECH[0]}">Técnico\'s own site</a> for the events listing</p>' if TECH else '')
PN={'covilha':'Covilhã','funchal':'Funchal','ponta-delgada':'Ponta Delgada','viseu':'Viseu','leiria':'Leiria','vila-real':'Vila Real'}
PL='<h2>Places we still need to get data from</h2><div class="near"><b>Aveiro</b> (0 of 5 sources usable) is on the map as "still to source". Planned, not yet tried, so not on the map: '+', '.join(f"<b>{PN.get(p['town'],p['town'])}</b> ({p['anchor']})" for p in IDX['planned'])+'. <span class="mono">Where a town has data but a source refused us or has no route, the count is on its line above.</span><div class="mono"><a href="https://github.com/PrompTugal/AgileCell__Sites__PrompTugal-Homepage/blob/a55ff54/notes/2026-12-02-places-to-source.md">The fuller list</a>, in the homepage cell (notes/2026-12-02-places-to-source.md at a55ff54).</div></div>'
VID='<h2>Video <span class="mono">draft</span></h2><div class="video"><div id="vp" class="poster"><img src="poster-draft-v0.5.jpg" alt="Frame from the showreel draft v0.5" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover"></div><div class="t"><b>PrompTugal.news showreel</b> <span class="mono">Draft, not yet approved</span><div class="mono">Apresentadores e vozes feitos por IA / Presenters and voices made by AI</div><div><button id="vb" class="vb" type="button" data-src="https://promptugal-showreel.video.cells.sovereignweb.site/drafts/live/reel/">Play the draft</button></div><div class="mono">Nothing is requested from the video site until you tap. Plays in the Studio\'s own player, never YouTube; poster: a frame of the draft v0.5 (credit: b.showreel\'s showreel), 1280x720, sha256 61404fbe…4cae. The draft changes as it is rebuilt, so no length is shown.</div></div></div>'
SW='<h2>The same items day by day <span class="mono">beeswarm</span></h2><div class="ex">One dot per item, placed on the day it is dated. Rows are towns (most items first); columns are the ten ISO weeks, the week in progress (*) dashed; tap a week to choose it on the map too. <b>Hatched cells</b> = before our sources reach that town (or no usable source yet): not a quiet week. <b>Hollow dot</b> = the date is a sitemap modified date (Porto council, Lisboa start-ups), not surely the publication day. Items dated later than today are under Coming up, not here.</div><canvas id="sw" style="width:100%;display:block;border:1px solid var(--hair);border-radius:12px;background:#10241a" role="img" aria-label="Beeswarm: one dot per item on its day, a row per town, ten weeks"></canvas>'
NOTE='<div class="ex"><b>Real counts and dates, no item text.</b> Every figure and dot comes from the Editor\'s public files (index and week files, Editor commit '+SRC['editor_commit']+'): items by town, ISO week and day. Per-day dots plus the items dated later add up to the index count for every town and week (checked in the build).</div>'
def page(n,mode,tech):
    body=mast+'<h2>What local institutions published <span id="wtot"></span></h2>'+NOTE+f'<div class="ex"><b>Technique borrowed from the showreel:</b> {tech}</div><div class="cols"><div><canvas id="cv" class="cv" role="img" aria-label="Map of Portugal: a glowing dot for each item round its town; towns with no data this week or no data yet are marked differently"></canvas>'+KEY+f'</div><div>{FRESH}{BAR}<p id="read"></p><div class="near" id="near"></div>{UPB}{PL}{SW}{VID}</div></div>'
    open(f'{out}/{n}.html','w').write(f'<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{n}</title><style>{CSS}</style></head><body data-mode="{mode}"><div class="w">{body}</div><script>{JS}</script></body></html>')
page('variant-5-dots-and-swarm','dots','the dot-matrix coast and the additive glow (one glowing dot per item, last week as ghosts); the week is a scrubbable time value; a still frame under reduced motion.')

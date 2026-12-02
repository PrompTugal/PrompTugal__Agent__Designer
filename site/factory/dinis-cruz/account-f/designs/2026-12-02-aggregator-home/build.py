#!/usr/bin/env python3
"""H4 round 2: the aggregator concept on the Editor's REAL public data (PrompTugal__Agent__Editor 6981c10 / 3042e4a: index.json, not-reachable.json, items.json, sources.json).
usage: build.py outdir   (reads data/ and pt-map-source.svg in outdir). Real: map outline, 34 places, weekly counts per town, tech counts, sources tried and not usable.
Placeholders: item titles (withheld by the Editor until Dinis and cl-6.rights decide) and the five signed headlines' stand-ins are labelled."""
import sys,re,json,html
esc=html.escape
out=sys.argv[1]
svg=open(f'{out}/pt-map-source.svg').read()
es=re.search(r'<path class="es" d="([^"]+)"',svg).group(1); pt=re.search(r'<path class="pt" d="([^"]+)"',svg).group(1)
IDX=json.load(open(f'{out}/data/index.json')); NR=json.load(open(f'{out}/data/not-reachable.json'))['sources']
SLUG={'braga':'portugal/braga','porto':'portugal/porto','aveiro':'portugal/aveiro','coimbra':'portugal/coimbra','evora':'portugal/evora','faro':'algarve/faro','loule':'algarve/loule','lisboa':'portugal/lisboa'}
pos={}
for m in re.finditer(r'<a href="([^"]+)/index.html"><title>([^:<]+):[^<]*</title><circle class="\w+" cx="([\d.\-]+)" cy="([\d.\-]+)"',svg): pos[m.group(1)]=(m.group(2),float(m.group(3)),float(m.group(4)))
WEEKS=[w for w in sorted(IDX['weeks']) if w<='2026-W49']   # W50-52 hold upcoming events only
last10=WEEKS[-10:]
towns=[]
for t,i in IDX['towns'].items():
    nm,x,y=pos[SLUG[t]]
    nr=[s for s in NR if s['town']==t]
    towns.append(dict(id=t,name=nm,x=x,y=y,region=i['region'],sources=i['sources'],usable=i['usable'],items=i['items'],tech=i['tech'],companies=i['companies'],techco=i['tech_companies'],nr=i['sources']-i['usable'],
        wk={w:IDX['weeks'][w].get(t,{'count':0,'tech':0}) for w in WEEKS}))
others=[dict(x=x,y=y,name=n) for k,(n,x,y) in pos.items() if k not in SLUG.values()]
STAT={'no_feed':'no feed','unreachable':'unreachable','blocked':'blocked','sitemap_only':'sitemap only','usable_feed':'usable feed','sitemap_dates_unusable':'sitemap dates unusable','feed_empty':'feed empty'}
HEAVY={}
for t,w in [('porto','2026-W48'),('lisboa','2026-W48'),('faro','2026-W49')]:
    its=json.load(open(f'{out}/data/it-{t}-{w}.json'))['items']; c={}
    for x in its: c[x['source_type']]=c.get(x['source_type'],0)+1
    if its and max(c.values())/len(its)>=.8: HEAVY[t]=max(c,key=c.get)
MADE={}
for t,w in [('porto','2026-W48'),('lisboa','2026-W48'),('faro','2026-W49')]:
    its=json.load(open(f'{out}/data/it-{t}-{w}.json'))['items']; c={}
    for x in its: c[x['source_type']]=c.get(x['source_type'],0)+1
    k=max(c,key=c.get); MADE[t]=(k.replace('_',' ')+' only so far') if c[k]==len(its) else ('mostly '+k.replace('_',' '))
for t in towns:
    t['heavy']=HEAVY.get(t['id']); t['made']=MADE.get(t['id']) or f"{t['usable']} of {t['sources']} sources usable"

DATA=json.dumps(dict(towns=towns,others=others,weeks=WEEKS,last10=last10))
CSS=open(f'{out}/style.css').read() if False else None
CSS='''*{box-sizing:border-box}:root{--bg:#f6f3ec;--ink:#121317;--ink3:#595c64;--rule:#9d9580;--hair:#d9d2c1;--panel:#fffdf8;--g:#006600;--lead:#0b3d17;--amber:#8a5200;--tint:#e9efe6;--es:#e3ddcd;--pt:#f0ece0}
@media(prefers-color-scheme:dark){:root{--bg:#14161a;--ink:#f1eee6;--ink3:#a9aab0;--rule:#6b6a63;--hair:#2c2e33;--panel:#1c1f24;--g:#4fb36a;--amber:#e0a04a;--tint:#1d2a20;--es:#23262b;--pt:#1b1d21}}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.4 Newsreader,Georgia,serif}.w{max-width:1100px;margin:0 auto;padding:0 16px 24px}.mono{font:12px/1.4 "IBM Plex Mono",monospace;color:var(--ink3)}
.mast{padding:10px 0;border-bottom:2px solid var(--ink);display:flex;justify-content:space-between;align-items:center}.wm{border:1px dashed var(--rule);padding:2px 8px;font:12px monospace;color:var(--ink3)}
h2{font:700 12px "IBM Plex Mono",monospace;letter-spacing:.08em;text-transform:uppercase;margin:20px 0 8px;border-top:2px solid var(--ink);padding-top:8px;display:flex;justify-content:space-between;gap:8px}
.ex{border:2px dashed var(--amber);padding:6px 8px;font:11px "IBM Plex Mono",monospace;margin:6px 0;color:var(--ink3);background:var(--panel)}
.lead{background:var(--lead);color:#f6f3ec;margin:8px -16px 0;padding:14px 16px}.lead h1{font-size:23px;line-height:1.15;margin:4px 0}.btn{display:inline-block;background:#f6f3ec;color:#0b3d17;padding:10px 14px;font:600 13px "IBM Plex Mono",monospace;text-decoration:none;min-height:44px}
.map{width:100%;max-height:88vh;height:auto;display:block;background:var(--pt);border:1px solid var(--hair);border-radius:12px}.es{fill:var(--es)}.pt{fill:var(--pt);stroke:var(--rule);stroke-width:1}
.pl{cursor:pointer}.pl circle.b{fill:color-mix(in srgb,var(--g) 55%,transparent);stroke:var(--g);stroke-width:1.5}.pl circle.r{fill:none;stroke:var(--ink);stroke-width:3}.pl circle.k{fill:var(--amber)}.pl:focus{outline:none}.pl.sel circle.b{stroke:var(--ink);stroke-width:3}.pl circle.q{fill:none;stroke:var(--rule);stroke-width:1.5;stroke-dasharray:2 2}.pl text{font:600 11px "IBM Plex Mono",monospace;fill:var(--ink)}
.bar{display:flex;gap:4px;align-items:flex-end;height:64px;margin:8px 0}.bar button{flex:1;border:1px solid var(--rule);background:var(--panel);min-height:44px;height:100%;padding:0;position:relative;color:var(--ink);cursor:pointer;display:flex;align-items:flex-end}.bar button i{display:block;width:100%;background:color-mix(in srgb,var(--g) 55%,transparent)}.bar button span{position:absolute;top:2px;left:0;right:0;text-align:center;font:600 10px "IBM Plex Mono",monospace}.bar button.on{outline:3px solid var(--ink);outline-offset:-1px}
.year{display:flex;gap:1px;align-items:flex-end;height:90px;overflow-x:auto;padding-bottom:6px}.year button{flex:0 0 11px;border:0;padding:0;background:none;height:100%;display:flex;flex-direction:column;justify-content:flex-end;cursor:pointer}.year button i{display:block;background:color-mix(in srgb,var(--g) 45%,transparent)}.year button b{display:block;background:var(--g)}.year button.on{outline:2px solid var(--ink)}
.sheet{border:2px solid var(--ink);background:var(--panel);padding:12px;border-radius:12px;margin-top:8px}.sheet b{font-size:18px}.chips{display:flex;gap:6px;flex-wrap:wrap;margin-top:8px}.chip{border:1px solid var(--rule);padding:8px 12px;font:600 13px "IBM Plex Mono",monospace;min-height:44px;display:inline-flex;align-items:center;background:var(--panel);color:var(--ink);text-decoration:none;border-radius:22px}.zb.on{background:var(--ink);color:var(--bg)}
.partial i{opacity:.35}.partial .spark i:last-child{opacity:.35}.bar button.so i{opacity:.4}.bar button.so span:after{content:' so far'}.reg{display:grid;gap:6px}.reg div{display:grid;grid-template-columns:130px 1fr 40px;gap:8px;align-items:center;font:12px "IBM Plex Mono",monospace}.reg i{display:block;height:14px;background:color-mix(in srgb,var(--g) 55%,transparent)}
.row{display:flex;gap:10px;align-items:center;padding:10px 0;border-bottom:1px solid var(--hair);color:var(--ink);text-decoration:none;min-height:44px}.row b{flex:1}.spark{display:flex;gap:2px;align-items:flex-end;height:24px;width:70px}.spark i{flex:1;background:var(--g);opacity:.7;min-height:1px}
.s{padding:10px 0;border-bottom:1px solid var(--hair)}.s a{color:var(--ink);font-weight:600;text-decoration:none}.nums{display:grid;grid-template-columns:repeat(4,1fr);gap:6px}.nums div{border:1px solid var(--rule);background:var(--panel);padding:8px}.nums b{display:block;font:700 20px "IBM Plex Mono",monospace}
.tag{font:600 10px "IBM Plex Mono",monospace;border:1px solid var(--g);color:var(--g);padding:1px 5px;margin-left:6px}.blk{border-left:5px solid var(--amber);background:var(--panel);padding:8px 10px;margin-bottom:6px}.blk.ok{border-left-color:var(--g)}.held{font:11px "IBM Plex Mono",monospace;color:var(--ink3);border:1px dashed var(--rule);padding:1px 6px;margin-right:6px}
@media(min-width:900px){.cols{display:grid;grid-template-columns:420px 1fr;gap:28px}.lead{margin:8px 0 0;padding:20px}}'''
JS='''const D=%s;let wk=D.last10.length-1,sel=null,zoom=0;const WK=D.last10;const T=D.towns;
const cnt=(t,w)=>t.wk[w].count,tch=(t,w)=>t.wk[w].tech;const tot=w=>T.reduce((a,t)=>a+cnt(t,w),0);
function setZoom(z){zoom=z;document.getElementById('mp').setAttribute('viewBox',z?'30 735 270 110':'0 0 420 820');document.querySelectorAll('.zb').forEach((b,i)=>b.classList.toggle('on',i==z));draw()}
function draw(){const w=WK[wk];const sc=zoom?0.7:1;document.querySelectorAll('.pl[data-t]').forEach(g=>{const t=T.find(x=>x.id==g.dataset.t);const n=cnt(t,w);const r=(5+Math.sqrt(n)*1.9)*sc;const b=g.querySelector('.b'),ring=g.querySelector('.r');b.setAttribute('r',r);b.style.opacity=n?1:.25;const sh=n?tch(t,w)/n:0;ring.setAttribute('r',r+4);ring.setAttribute('stroke-dasharray',(2*Math.PI*(r+4)*sh)+' 999');g.classList.toggle('sel',sel==t.id)});
document.querySelectorAll('.bar button').forEach((b,i)=>{const mx=Math.max(...WK.map(tot));b.querySelector('i').style.height=(tot(WK[i])/mx*100)+'%%';b.querySelector('span').textContent=WK[i].slice(5)+' · '+tot(WK[i]);b.classList.toggle('on',i==wk)});
const part=w==D.weeks[D.weeks.length-1];['sofar1','sofar2'].forEach(i=>{const e=document.getElementById(i);if(e)e.textContent=part?'so far':''});['reg','top'].forEach(i=>{const e=document.getElementById(i);if(e)e.classList.toggle('partial',part)});document.querySelectorAll('.bar button').forEach((b,i)=>b.classList.toggle('so',WK[i]==D.weeks[D.weeks.length-1]));
document.querySelectorAll('.year button').forEach((b,i)=>{b.classList.toggle('on',D.weeks[i]==w)});
const e=document.getElementById('wtot');if(e)e.textContent=w.replace('-',' ')+(w==D.weeks[D.weeks.length-1]?' (in progress)':'')+': '+tot(w)+' items, '+T.reduce((a,t)=>a+tch(t,w),0)+' tech (keyword tag)';
const R={};T.forEach(t=>R[t.region]=(R[t.region]||0)+cnt(t,w));const m=Math.max(...Object.values(R),1);const rg=document.getElementById('reg');if(rg)rg.innerHTML=Object.entries(R).sort((a,b)=>b[1]-a[1]).map(([k,v])=>`<div><span>${k}</span><i style="width:${v/m*100}%%"></i><span>${v}</span></div>`).join('');
const tp=document.getElementById('top');if(tp)tp.innerHTML=[...T].sort((a,b)=>cnt(b,w)-cnt(a,w)).map(t=>{const mx=Math.max(1,...WK.map(x=>cnt(t,x)));return `<a class="row" href="${['porto','faro','lisboa'].includes(t.id)?'area-'+t.id+'.html':'#'}"><b>${t.name}<span class="mono" style="display:block;font-weight:400">${t.made}</span></b><span class="spark">${WK.map(x=>`<i style="height:${cnt(t,x)/mx*100}%%"></i>`).join('')}</span><span class="mono">${cnt(t,w)} ${cnt(t,w)==1?'item':'items'} · ${tch(t,w)} tech</span></a>`}).join('');
const sh=document.getElementById('sheet');if(sh){if(!sel)sh.innerHTML='<span class="mono">Tap a town. Bubble area is items that week, the ring the share tagged tech by keyword (secondary), an amber dot a source we could not use. Dotted rings are places not yet covered.</span>';else{const t=T.find(x=>x.id==sel);sh.innerHTML=`<b>${t.name}</b> <span class="mono">${w.replace('-',' ')} · ${t.made}</span><div class="mono">${cnt(t,w)} ${cnt(t,w)==1?'item':'items'} · ${tch(t,w)} tech (keyword tag) · ${t.usable} of ${t.sources} sources usable${t.nr?' · '+t.nr+' not usable':''}</div>${t.heavy?`<div class="mono">${t.heavy[0].toUpperCase()+t.heavy.slice(1).replace('_',' ')}-heavy: mostly one kind of source, not ${t.name}'s whole output.</div>`:''}<div class="chips"><a class="chip" href="${['porto','faro','lisboa'].includes(t.id)?'area-'+t.id+'.html':'#'}">Open ${t.name} →</a></div>`}}}
document.querySelectorAll('.bar button').forEach((b,i)=>b.onclick=()=>{wk=i;draw()});
document.querySelectorAll('.year button').forEach((b,i)=>b.onclick=()=>{const j=WK.indexOf(D.weeks[i]);if(j>=0){wk=j}else{WK.push(D.weeks[i]);wk=WK.length-1;WK.shift();wk=WK.length-1}draw()});
document.querySelectorAll('.pl[data-t]').forEach(g=>{const f=()=>{sel=g.dataset.t;draw()};g.onclick=f;g.onkeydown=e=>{if(e.key=='Enter'||e.key==' '){e.preventDefault();f()}}});
document.querySelectorAll('.zb').forEach((b,i)=>b.onclick=()=>setZoom(i));draw();''' % DATA
def mapsvg():
    g=''.join(f'<g class="pl" tabindex="-1"><circle class="q" cx="{o["x"]}" cy="{o["y"]}" r="4"/></g>' for o in others)
    g+=''.join(f'<g class="pl" data-t="{t["id"]}" tabindex="0" role="button" aria-label="{esc(t["name"])}"><circle class="r" cx="{t["x"]}" cy="{t["y"]}" r="10" transform="rotate(-90 {t["x"]} {t["y"]})"/><circle class="b" cx="{t["x"]}" cy="{t["y"]}" r="6"/>{"<circle class=k cx=%s cy=%s r=3 />"%(t["x"]+7,t["y"]-7) if t["nr"] else ""}<text x="{t["x"]+12}" y="{t["y"]+4}">{esc(t["name"])}</text></g>' for t in towns)
    return f'<svg id="mp" class="map" viewBox="0 0 420 820" role="group" aria-label="Map of Portugal: eight towns with weekly data, other places with stories only"><path class="es" d="{es}"/><path class="pt" d="{pt}"/>{g}</svg>'
ZOOM='<div class="chips"><button class="chip zb on" type="button">Whole of Portugal</button><button class="chip zb" type="button">The Algarve, zoomed</button></div>'
BAR='<div class="bar" role="group" aria-label="Choose a week">'+''.join(f'<button aria-label="{w}"><i></i><span></span></button>' for w in last10)+'</div>'
mx=max(sum(v['count'] for v in IDX['weeks'][w].values()) for w in WEEKS)
YEAR='<div class="year" role="group" aria-label="All weeks of 2026">'+''.join(f'<button aria-label="{w}" title="{w}: {sum(v["count"] for v in IDX["weeks"][w].values())} items"><i style="height:{max(2,sum(v["count"] for v in IDX["weeks"][w].values())/mx*100)}%"><b style="display:block;height:{(sum(v["tech"] for v in IDX["weeks"][w].values())/max(1,sum(v["count"] for v in IDX["weeks"][w].values())))*100}%"></b></i></button>' for w in WEEKS)+'</div><p class="mono">Weeks 1 to 49 of 2026, items per week (the darker part is tagged tech). The tall bars in weeks 32 to 34 are Porto; the Editor can say what they are.</p>'
NOTE='<div class="ex"><b>Real counts and rows, on the Editor\'s rules.</b> Numbers are from the Editor\'s public index (2 Dec 2026, PrompTugal__Agent__Editor f1d3c08). A row shows a title and link only where cl-6.rights allows it (classes A and B, c91d80b); a class C source shows its name, date and topics and links to its news listing page; every other item is counted, not listed. Uneven on purpose: Porto is council-heavy, several towns are near zero.</div>'
tot_nr=len(NR); st={}
for s in NR: st[s['status']]=st.get(s['status'],0)+1
def isref(x): return x['status'] in ('blocked','refused')
REF=sum(map(isref,NR)); NOR=len(NR)-REF-st.get('usable_feed',0)
TRIED=f'<h2>What we tried and could not read <span>{REF+NOR} sources</span></h2><div class="blk"><b>Refused us: {REF}</b><div class="mono">a 403, a challenge page, or a robots file that bars AI crawlers. We never work round a refusal.</div></div><div class="blk"><b>No route: {NOR}</b><div class="mono">no feed or sitemap, unreachable, or dates we cannot use.</div><div class="mono" style="margin-top:4px">Counts only on the home; the names are on the next page, pending cl-6.rights.</div><div class="chips"><a class="chip" href="not-reachable.html">See each one →</a></div></div>'
mast='<div class="mast"><span class="wm">[the real brand v2.0 wordmark]</span><span class="mono">2 Dec</span></div><p class="mono" style="margin:6px 0">Front page updated 2 Dec 06:40 UTC · Nothing new since 1 Dec</p>'
lead='<div class="lead"><div class="mono" style="color:#cfd9cf">EUROPE · 29 Nov, updated 30 Nov · signed</div><h1>Portugal\'s AI gigafactory plan and where the EU call stands</h1><a class="btn" href="#">Read the full story</a></div>'
today='<h2>Today <span>signed stories, each once</span></h2>'+''.join(f'<div class="s"><a href="#">{esc(t)}</a><div class="mono">{d} · signed</div></div>' for t,d in [("AWS interruption and an AI tool: what is reported and denied","1 Dec, about an interruption in December 2025"),("Portugal's tech investment is set to enter Europe's top ten","26 Nov"),("Porto's Smartex names Tony Fadell chair and launches fabric checks","26 Nov")])
def page(n,b,js=True): open(f'{out}/{n}.html','w').write(f'<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{n}</title><style>{CSS}</style></head><body><div class="w">{b}</div>{"<script>"+JS+"</script>" if js else ""}</body></html>')
page('variant-1-map-first',mast+lead+'<h2>What local institutions published, week by week <span id="wtot"></span></h2>'+NOTE+'<div class="cols"><div>'+mapsvg()+ZOOM+'<div class="sheet" id="sheet"></div></div><div><h2 style="margin-top:0">Weeks <span class="mono">last ten; move the map</span></h2>'+BAR+'<h2>By region <span class="mono" id="sofar1"></span></h2><div class="reg" id="reg"></div><h2>Towns this week <span class="mono" id="sofar2"></span></h2><div id="top"></div>'+TRIED+'</div></div>'+today)
#page('variant-2-timeline-first',mast+'<h2>This year, by week <span id="wtot"></span></h2>'+NOTE+YEAR+BAR+'<div class="reg" id="reg"></div>'+lead+'<div class="cols"><div><h2>The map</h2>'+mapsvg()+ZOOM+'<div class="sheet" id="sheet"></div></div><div><h2>Towns this week <span class="mono" id="sofar2"></span></h2><div id="top"></div>'+TRIED+today+'</div></div>')
# area pages from real items.json and sources.json: four row kinds (cl-6.rights c91d80b, the Editor's call)
def kind(x):
    if x.get('title') and x.get('url'): return 'titled'
    if x.get('title_held')=='rights class C' or (not x.get('url') and x.get('title_held')): return 'classc'
    if 'person' in str(x.get('title_held')): return 'held'
    return 'untitled'
def area(t,wkid):
    it=json.load(open(f'{out}/data/it-{t}-{wkid}.json')); sr=json.load(open(f'{out}/data/src-{t}.json'))
    ti=IDX['towns'][t]; nm=pos[SLUG[t]][0]; its=it['items']
    home={s['name']:s['home'] for s in sr['sources']}
    groups={'titled':[],'classc':[],'held':[],'untitled':[]}
    for x in its: groups[kind(x)].append(x)
    def meta(x): return f'{esc(x["source_name"])} · {x["date"][:10]}'+(' · '+esc(', '.join((x.get('categories') or x.get('topics') or [])[:3])) if (x.get('categories') or x.get('topics')) else '')
    rows=''
    for x in groups['titled'][:6]: rows+=f'<div class="s"><a href="{esc(x["url"])}">{esc(x["title"])}</a>{"<span class=tag>tech</span>" if x["tech"] else ""}<div class="mono">{meta(x)} · read {esc((x.get("read_at") or x["date"])[:10])} · link to the source</div></div>'
    for x in groups['classc'][:3]:
        tp=', '.join(x.get('topics') or []) or 'no topic'
        rows+=f'<div class="s"><a href="{esc(home.get(x["source_name"],"#"))}">{esc(x["source_name"])}, {x["date"][:10]}, {esc(tp)}</a><div class="mono">Link only: goes to the source\'s news listing page, not the item (rights class C)</div></div>'
    shown=min(6,len(groups['titled']))+min(3,len(groups['classc']))
    import collections
    shown_ids={id(x) for x in groups['titled'][:6]}|{id(x) for x in groups['classc'][:3]}
    rest=[x for x in its if id(x) not in shown_ids]
    cnt=collections.Counter(x['source_name'] for x in rest)
    left=len(rest)
    more=''
    if left>0:
        bysrc=[]
        for sname,n in cnt.most_common():
            tp=collections.Counter(tt for x in rest if x['source_name']==sname for tt in (x.get('topics') or ['no topic']))
            bysrc.append(f'<li>{n} from {esc(sname)}: '+', '.join(f'{k} {v}' for k,v in tp.most_common(4))+'</li>')
        more=f'<h2>The other {left} this week <span>counts, not rows</span></h2><ul style="margin:0;padding-left:18px" class="mono">'+''.join(bysrc)+'</ul>'
    tc={}
    for x in its: tc[x['source_type']]=tc.get(x['source_type'],0)+1
    heavy=''
    if its and max(tc.values())/len(its)>=.8:
        k=max(tc,key=tc.get); heavy=f'<div class="ex"><b>{esc(k.replace("_"," ").capitalize())}-heavy.</b> {tc[k]} of this week\'s {len(its)} items come from one kind of source ({esc(k)}). This is that source\'s output, not {nm}\'s whole.</div>'
    srcs=''.join(f'<div class="blk {"ok" if s["status"]=="usable_feed" else ""}"><b>{esc(s["name"])}</b> <span class="tag" style="border-color:var(--amber);color:var(--amber)">{esc(STAT.get(s["status"],s["status"]))}</span><div class="mono">{esc(s.get("reason") or ("read through "+str(s.get("method") or "its feed")))}</div></div>' for s in sr['sources'])
    ys=''.join(f'<i style="flex:0 0 11px;display:inline-block;height:{max(2,IDX["weeks"][w].get(t,{"count":0})["count"]/max(1,max(IDX["weeks"][x].get(t,{"count":0})["count"] for x in WEEKS))*60)}px;background:color-mix(in srgb,var(--g) 55%,transparent);margin-right:1px;vertical-align:bottom"></i>' for w in WEEKS)
    page(f'area-{t}',mast+f'<p class="mono"><a href="variant-1-map-first.html">← Back to the map</a></p><h2 style="margin-top:6px">{nm} <span>{esc(ti["region"])}</span></h2>'+NOTE+f'<p class="mono">Week {wkid.replace("-"," ")}</p><div class="nums"><div><b>{it["count"]}</b>items</div><div><b>{it["tech"]}</b>tech (keyword tag)</div><div><b>{ti["usable"]} of {ti["sources"]}</b>sources usable</div><div><b>{ti["companies"]}</b>companies mapped</div></div>{heavy}<h2>This week <span>what has titles first</span></h2>{rows or "<p class=mono>Nothing with a title or a link this week.</p>"}{more}<h2>The year here <span>{ti["items"]} items, {sum(1 for w in WEEKS if IDX['weeks'][w].get(t,{'count':0})['count']>0)} of {len(WEEKS)} weeks so far</span></h2><div style="overflow-x:auto;white-space:nowrap;height:70px;display:flex;align-items:flex-end">{ys}</div><p class="mono">Items per week, weeks 1 to 49 of 2026.</p><h2>Sources, and what we tried <span>{ti["sources"]} tried</span></h2>{srcs}',js=False)
area('lisboa','2026-W48'); area('porto','2026-W48'); area('faro','2026-W49')
# the full not-reachable list
byt={}
for s in NR: byt.setdefault(s['town'],[]).append(s)
body=mast+'<p class="mono"><a href="variant-1-map-first.html">← Back to the map</a></p><h2 style="margin-top:6px">What we tried and could not read <span>'+str(tot_nr)+' sources</span></h2><p class="mono">Part of the record: we tried, and some sites do not allow us or cannot be reached. We never work round a refusal. From the Editor\'s not-reachable.json (2 Dec 2026).</p>'
for t,l in sorted(byt.items()):
    pass
body+='<h2>Refused us <span>'+str(REF)+'</span></h2>'+''.join(f'<div class="blk"><b>{esc(s["name"])}</b> <span class="mono">{esc(pos[SLUG[s["town"]]][0])}</span> <span class="tag" style="border-color:var(--amber);color:var(--amber)">{esc(STAT.get(s["status"],s["status"]))}</span><div class="mono">{esc(s.get("reason") or "")}</div></div>' for s in NR if isref(s))+'<h2>No route <span>'+str(NOR)+'</span></h2>'
for t,l in sorted(byt.items()):
    l=[x for x in l if not isref(x) and x['status']!='usable_feed']
    if not l: continue
    body+=f'<h2>{esc(pos[SLUG[t]][0])} <span>{len(l)}</span></h2>'+''.join(f'<div class="blk"><b>{esc(s["name"])}</b> <span class="tag" style="border-color:var(--amber);color:var(--amber)">{esc(STAT.get(s["status"],s["status"]))}</span><div class="mono">{esc(s["type"])} · {esc(s.get("reason") or "no reason recorded")}</div></div>' for s in l)
page('not-reachable',body,js=False)

# Variant 3 (technique study): a dot-matrix map with glowing towns, Canvas 2D, after the showreel's coast of Europe (dots on a grid inside the land, glow where it matters)
DOTJS='''const D=%s;const PT=%s;const WK=D.last10;let wk=WK.length-1,sel=null;const T=D.towns;
const cnt=(t,w)=>t.wk[w].count,tot=w=>T.reduce((a,t)=>a+cnt(t,w),0);
const nums=PT.match(/-?\\d+\\.?\\d*/g).map(Number);const poly=[];for(let i=0;i<nums.length;i+=2)poly.push([nums[i],nums[i+1]]);
function inside(x,y){let c=false;for(let i=0,j=poly.length-1;i<poly.length;j=i++){const[a,b]=poly[i],[p,q]=poly[j];if((b>y)!=(q>y)&&x<(p-a)*(y-b)/(q-b)+a)c=!c}return c}
const dots=[];for(let y=-20;y<830;y+=9)for(let x=20;x<400;x+=9)if(inside(x,y))dots.push([x,y]);
const cv=document.getElementById('cv'),cx=cv.getContext('2d');const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
function size(){const r=window.devicePixelRatio||1,w=cv.clientWidth,h=w*820/420;cv.width=w*r;cv.height=h*r;cv.style.height=h+'px';return[r,w/420]}
let t0=performance.now();
function frame(now){const[r,k]=size();const dark=matchMedia('(prefers-color-scheme: dark)').matches;cx.setTransform(r,0,0,r,0,0);cx.fillStyle=dark?'#0b1d12':'#10241a';cx.fillRect(0,0,cv.width,cv.height);const w=WK[wk];const ph=reduce?0:(now-t0)/1000;
dots.forEach(([x,y])=>{let glow=0;T.forEach(t=>{const n=cnt(t,w);const d2=(x-t.x)**2+(y-t.y)**2;const R=14+Math.sqrt(n)*5;glow+=Math.exp(-d2/(R*R))*Math.min(1,.35+Math.sqrt(n)/6)});glow=Math.min(1,glow);cx.fillStyle=`rgba(${Math.round(120+120*glow)},${Math.round(150+80*glow)},${Math.round(130-40*glow)},${.28+.62*glow})`;cx.beginPath();cx.arc(x*k,y*k,(1.1+1.3*glow)*k*1.6,0,7);cx.fill()});
cx.globalCompositeOperation='lighter';T.forEach(t=>{const n=cnt(t,w);if(!n)return;const pulse=reduce?1:1+.12*Math.sin(ph*2+t.x);const R=(7+Math.sqrt(n)*2.6)*k*pulse;const g=cx.createRadialGradient(t.x*k,t.y*k,0,t.x*k,t.y*k,R*2.4);g.addColorStop(0,'rgba(255,214,120,.95)');g.addColorStop(.35,'rgba(255,190,90,.35)');g.addColorStop(1,'rgba(255,190,90,0)');cx.fillStyle=g;cx.beginPath();cx.arc(t.x*k,t.y*k,R*2.4,0,7);cx.fill()});cx.globalCompositeOperation='source-over';
T.forEach(t=>{cx.fillStyle='#f6f3ec';cx.font=`600 ${11*Math.max(k,.85)}px "IBM Plex Mono",monospace`;cx.fillText(t.name,(t.x+12)*k,(t.y+4)*k)});
if(!reduce)requestAnimationFrame(frame)}
function ui(){document.querySelectorAll('.bar button').forEach((b,i)=>{const mx=Math.max(...WK.map(tot));b.querySelector('i').style.height=(tot(WK[i])/mx*100)+'%%';b.querySelector('span').textContent=WK[i].slice(5)+' · '+tot(WK[i]);b.classList.toggle('on',i==wk);b.classList.toggle('so',i==WK.length-1)});document.getElementById('wtot').textContent=WK[wk].replace('-',' ')+(wk==WK.length-1?' (in progress)':'')+': '+tot(WK[wk])+' items';if(reduce)frame(performance.now())}
document.querySelectorAll('.bar button').forEach((b,i)=>b.onclick=()=>{wk=i;ui()});window.addEventListener('resize',()=>{if(reduce)frame(performance.now())});ui();requestAnimationFrame(frame);''' % (DATA,json.dumps(pt))
DOTCSS='.cv{width:100%;display:block;border-radius:12px;border:1px solid var(--hair);aspect-ratio:420/820;max-height:88vh;object-fit:contain;background:#10241a}'
body=mast+'<h2>Technique study: a dot-matrix map <span id="wtot"></span></h2><div class="ex"><b>Study, not a proposal for the home yet.</b> After the showreel\'s coast of Europe: dots on a grid inside the land, a glow where the week\'s items are, a slow pulse (off under reduced motion). Canvas 2D only, no three.js, no network request; same real weekly counts as variant 1. The map itself is not interactive here; the SVG map is.</div><canvas id="cv" class="cv" role="img" aria-label="Dot-matrix map of Portugal, glowing where local institutions published this week"></canvas>'+BAR+'<p class="mono">Glow size is items that week. Porto, Lisboa and Évora are bright; the rest nearly dark: the unevenness is the picture.</p>'
open(f'{out}/variant-3-dot-map-study.html','w').write(f'<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>dot map study</title><style>{CSS}{DOTCSS}</style></head><body><div class="w">{body}</div><script>{DOTJS}</script></body></html>')

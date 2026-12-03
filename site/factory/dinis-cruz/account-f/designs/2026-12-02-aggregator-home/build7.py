#!/usr/bin/env python3
"""H4 round 7: a front page that celebrates. usage: build7.py outdir. Reads data/stories/batch-*.json (the Editor's real stories) and pt-map-source.svg.
No logistics on the home (they stay on coverage.html, the round 5.4 page). Links between stories are derived from the stories' own sources and towns (the Editor's shared keys, when they arrive, replace this).
Technique borrowed from the showreel: the dot-matrix coast, additive glow, thin node-and-line links (the idea only). Canvas 2D, no network request."""
import sys,re,json,glob,html,urllib.parse,datetime
out=sys.argv[1]
svg=open(f'{out}/pt-map-source.svg').read()
pt=re.search(r'<path class="pt" d="([^"]+)"',svg).group(1)
SLUG={'braga':'portugal/braga','porto':'portugal/porto','coimbra':'portugal/coimbra','evora':'portugal/evora','faro':'algarve/faro','lisboa':'portugal/lisboa'}
pos={}
for m in re.finditer(r'<a href="([^"]+)/index.html"><title>([^:<]+):[^<]*</title><circle class="\w+" cx="([\d.\-]+)" cy="([\d.\-]+)"',svg): pos[m.group(1)]=(m.group(2),float(m.group(3)),float(m.group(4)))
TOWN={t:dict(name=pos[s][0],x=pos[s][1],y=pos[s][2]) for t,s in SLUG.items()}
TOWN['funchal']=dict(name='Funchal',x=45,y=64,inset='Madeira');TOWN['ponta-delgada']=dict(name='Ponta Delgada',x=165,y=64,inset='Açores');TOWN['national']=dict(name='Portugal-wide',x=40,y=380,nat=True)
SJ=json.load(open(f'{out}/data/stories/stories.json'));ST=SJ['stories'];LEADID=SJ['lead']['id']
ECOMMIT=open(f'{out}/data/stories/EDITOR_COMMIT').read().strip()
REGS=['National','Norte','Centro','Lisboa e Vale do Tejo','Alentejo','Algarve','Madeira','Açores']
RC={'National':'#cfd8cf','Norte':'#4fb0e8','Centro':'#b388f0','Lisboa e Vale do Tejo':'#f08a8a','Alentejo':'#e8a24f','Algarve':'#5fd1a0','Madeira':'#e86fb0','Açores':'#8fd0e0'}
def host(u): return urllib.parse.urlparse(u).netloc.replace('www.','')
def short(x):
    h=host(x['url'])
    if x['name'].startswith('dados.gov.pt'): return 'dados.gov.pt'
    if x['name'].startswith('Wikidata'): return 'Wikidata (CC0)'
    if x['rights']=='our own record': return 'our own reading record'
    return x['name']
def dfmt(d): return datetime.date.fromisoformat(d[:10]).strftime('%-d %b %Y')
def dateline(x):
    k=x['date_kind'];d=dfmt(x['date'])
    if k=='dataset_modified': return f'updated on dados.gov.pt, {d}'
    if k=='read_date': return f'read {d}, {short(x)}'
    return f'published {d}, {short(x)}'
def newest(s):
    pub=[x for x in s['sources'] if x['date_kind']!='read_date']
    return max(pub,key=lambda x:x['date']) if pub else max(s['sources'],key=lambda x:x['date'])
# newest first by publication or update date, ties in the Editor's order; stories known only by a read date follow
order={s['id']:i for i,s in enumerate(ST)}
ST.sort(key=lambda s:(any(x['date_kind']!='read_date' for x in s['sources']),newest(s)['date'],-order[s['id']]),reverse=True)
ST.sort(key=lambda s:s['id']!=LEADID)  # stable: the Editor's lead first, the rest newest first
for i,s in enumerate(ST): s['n']=i+1
ID={s['id']:s for s in ST}
def lead_ok(s): return s['town']!='national' and s['id']!='s17'
LEAD=ST[0]
# links from the Editor's shared keys: places (not 'national'), organisations, datasets
LK=[]
for i,a in enumerate(ST):
    for c in ST[i+1:]:
        sh=[]
        for p in sorted(set(a['keys']['places'])&set(c['keys']['places'])-{'national'}):
            sh.append('same place: '+TOWN.get(p,{'name':p})['name'])
        for k,lab in (('orgs','same organisation'),('datasets','same dataset')):
            for v in sorted(set(a['keys'][k])&set(c['keys'][k])): sh.append(lab)
        if sh:
            wide=('s17' in (a['id'],c['id']))
            LK.append(dict(a=a['n']-1,b=c['n']-1,sh=sh,wide=wide))
# points: fan round the town on its inland side
import math
groups={}
for s in ST: groups.setdefault(s['town'],[]).append(s)
for t,g in groups.items():
    n=len(g)
    for i,s in enumerate(g):
        if t=='national': s['dx'],s['dy']=0,(i-(n-1)/2)*34;continue
        r=22 if n<=2 else 30
        ang=math.radians(0 if n==1 else -80+i*160/(n-1))
        s['dx']=round(r*math.cos(ang)+(0 if n>1 else 0)); s['dy']=round(r*math.sin(ang)-(14 if n==1 else 0))
D=dict(stories=[dict(n=s['n'],r=s['region'],town=s['town'],h=s['headline'],dx=s['dx'],dy=s['dy'],connects=s.get('connects'),wide=s['id']=='s17') for s in ST],towns=TOWN,rc=RC,links=LK)
E=html.escape
def lic(x):
    m=re.search(r'\(([^)]*)\)',x['rights']);return ' · '+E(m.group(1)) if m else ''
def card(s,lead=False,compact=False):
    nw=newest(s);fx=''.join(f'<li><span class="mono">{E(dateline(x))}{lic(x)}</span><br>{E(x["claim"])} <a href="{E(x["url"])}" rel="noopener">{E(short(x))}</a></li>' for x in s['sources'])
    cn=f'<p class="mono">Where two sources meet: {E(s["connects"])}</p>' if s.get('connects') else ''
    cr=f'<p class="mono">{E(s["credit"])}</p>' if s.get('credit') else ''
    dn=f'<p class="mono">{E(s["date_note"])}</p>' if s.get('date_note') else ''
    place='Portugal-wide' if s['town']=='national' else TOWN[s['town']]['name']
    btn=f'<button class="st" type="button" data-i="{s["n"]-1}" aria-pressed="false">Show on the map</button>'
    hn=2 if lead else 3
    return (f'<article class="card{" lead" if lead else ""}{" compact" if compact else ""}" style="--c:{RC[s["region"]]}"><div class="meta"><span class="num">{s["n"]}</span><span class="reg">{E("Portugal" if s["region"]=="National" else s["region"])} · {E(place)}</span></div>'
      f'<h{hn}>{E(s["headline"])}</h{hn}>'+('' if compact else f'<p class="dek">{E(s["standfirst"])}</p>')+f'<p class="mono">{E(dateline(nw))} · {len(s["sources"])} source{"s" if len(s["sources"])!=1 else ""}</p>{cr}'
      f'<details{" open" if lead else ""}><summary>Read it, and see every source</summary>{"<p class=dek>"+E(s["standfirst"])+"</p>" if compact else ""}<p>{E(s["body"])}</p>{cn}{dn}<ul class="src">{fx}</ul>{btn if compact else ""}</details>{"" if compact else btn}</article>')
REST=[s for s in ST if s is not LEAD]
HERO='<section aria-labelledby="h-new"><h2 class="sec" id="h-new">Newest from across Portugal</h2>'+card(LEAD,True)+'<div class="grid">'+''.join(card(s) for s in REST[:6])+'</div><h2 class="sec">And more, newest first</h2><div class="grid">'+''.join(card(s,compact=True) for s in REST[6:])+'</div></section>'
COLS=''.join(f'<div class="col" style="--c:{RC[r]}"><h3>{E(r)} · {sum(1 for s in ST if s["region"]==r)}</h3>'+(''.join(f'<button class="st mini" type="button" data-i="{s["n"]-1}" aria-pressed="false" style="--c:{RC[r]}"><span class="num">{s["n"]}</span>{E(s["headline"])}</button>' for s in ST if s['region']==r) or '<div class="mono">No story yet.</div>')+'</div>' for r in REGS)
BAND='<section aria-labelledby="h-reg"><h2 class="sec" id="h-reg">The country this week</h2><div class="band" role="group" aria-label="Stories by region">'+COLS+'</div></section>'
MAP='<section aria-labelledby="h-map"><h2 class="sec" id="h-map">Connecting the dots</h2><p class="lede">Every story sits on the map in its town (Portugal-wide stories sit in the sea, left). Tap one and a thin line runs to each story that shares a place, an organisation or a dataset with it.</p><div class="mapwrap"><canvas id="cv" class="cv" role="img" aria-label="Map of Portugal with Madeira and the Azores as insets: numbered story points that connect when tapped"></canvas><div id="sp" class="sp" aria-live="polite"><span class="mono">Tap a numbered point, or Show on the map on a story.</span></div></div></section>'
PROMO=('<aside class="promo" aria-label="Promotional video"><div class="poster"><img src="poster-draft-v0.5.jpg" alt="Frame from the PrompTugal.news showreel" width="1280" height="720"></div>'
  '<div class="pt"><b>PrompTugal.news: Portugal, town by town</b><div class="mono">Apresentadores e vozes feitos por IA / Presenters and voices made by AI</div>'
  '<button class="vb" type="button" id="vb" disabled>Watch on YouTube</button><div class="mono" style="font-size:10px">Poster frame: b.showreel\'s showreel.</div><div class="ex">Mock only: no request is made here; the YouTube player and link come from cl-6.dev and cl-6.video.</div></div></aside>')
HOW='<p class="how"><a href="coverage.html" data-live-href="/newsroom/sources/">How we source</a></p>'
CSS=open(f'{out}/build7.css').read()
JS=open(f'{out}/build7.js').read().replace('__DATA__',json.dumps(D,ensure_ascii=False)).replace('__PT__',json.dumps(pt))
mast='<header class="mast"><span class="wm">[the real brand v2.0 wordmark]</span><span class="mono">Portugal, town by town</span></header>'
body=mast+'<div class="layout"><main>'+HERO+MAP+'</main><div class="rail">'+PROMO+HOW+'</div></div>'+BAND
open(f'{out}/variant-7-celebration.html','w').write(f'<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>variant-7-celebration</title><style>{CSS}</style></head><body><div class="w">{body}</div><script>{JS}</script></body></html>')
print('ok',len(ST),'stories',len(LK),'links',ECOMMIT)

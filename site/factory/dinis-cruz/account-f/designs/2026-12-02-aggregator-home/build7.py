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
TOWN['funchal']=dict(name='Funchal',x=75,y=66,inset='Madeira');TOWN['ponta-delgada']=dict(name='Ponta Delgada',x=195,y=66,inset='Açores')
ST=[]
for f in sorted(glob.glob(f'{out}/data/stories/batch-*.json')): ST+=json.load(open(f))['stories']
ECOMMIT=open(f'{out}/data/stories/EDITOR_COMMIT').read().strip()
REGS=['Norte','Centro','Lisboa e Vale do Tejo','Alentejo','Algarve','Madeira','Açores']
RC={'Norte':'#4fb0e8','Centro':'#b388f0','Lisboa e Vale do Tejo':'#f08a8a','Alentejo':'#e8a24f','Algarve':'#5fd1a0','Madeira':'#e86fb0','Açores':'#8fd0e0'}
def host(u): return urllib.parse.urlparse(u).netloc.replace('www.','')
def short(x):
    h=host(x['url'])
    if h=='dados.gov.pt': return 'dados.gov.pt'
    if h=='query.wikidata.org': return 'Wikidata (CC0)'
    return re.split(r' - cl-6\.|, cl-6\.| \(cl-6\.',x['source_name'])[0].strip()
def dfmt(d): return datetime.date.fromisoformat(d[:10]).strftime('%-d %b %Y')
def dateline(x):
    k=x['date_kind'];d=dfmt(x['date'])
    if k=='dataset_modified': return f'updated on dados.gov.pt, {d}'
    if k=='read_date': return f'read {d}, {short(x)}'
    return f'published {d}, {short(x)}'
def newest(s):
    pub=[x for x in s['facts'] if x['date_kind']!='read_date']
    return max(pub,key=lambda x:x['date']) if pub else max(s['facts'],key=lambda x:x['date'])
# newest first by publication or update date; stories known only by a read date follow
ST.sort(key=lambda s:(any(x['date_kind']!='read_date' for x in s['facts']),newest(s)['date']),reverse=True)
for i,s in enumerate(ST): s['n']=i+1
# links from what the stories themselves share: a source (not the open-data portal, shared by too many) or a town
def keys(s):
    k=set()
    for x in s['facts']:
        if host(x['url'])!='dados.gov.pt': k.add('same source: '+short(x))
    k.add('same town: '+TOWN[s['town']]['name'])
    return k
LK=[]
for i,a in enumerate(ST):
    for b in ST[i+1:]:
        sh=sorted(keys(a)&keys(b))
        if sh: LK.append(dict(a=a['n']-1,b=b['n']-1,sh=sh))
# fan points round a shared town
seen={}
for s in ST:
    c=seen.get(s['town'],0);seen[s['town']]=c+1
    s['dx']=[22,-22,0,0][c];s['dy']=[-14,-14,24,-24][c]
    if TOWN[s['town']].get('inset'): s['dx']=[0,0][c];s['dy']=[0,0][c]
D=dict(stories=[dict(n=s['n'],r=s['region'],town=s['town'],h=s['headline'],dx=s['dx'],dy=s['dy'],connects=s.get('connects')) for s in ST],towns=TOWN,rc=RC,links=LK)
E=html.escape
def lic(x): return '' if x['licence'].startswith('cl-6.') else ' · '+E(x['licence'])
def card(s,lead=False):
    nw=newest(s);fx=''.join(f'<li><span class="mono">{E(dateline(x))}{lic(x)}</span><br>{E(x["claim"])} <a href="{E(x["url"])}" rel="noopener">{E(short(x))}</a></li>' for x in s['facts'])
    cn=f'<p class="mono">Where two sources meet: {E(s["connects"])}</p>' if s.get('connects') else ''
    body=f'<p>{E(s["body"])}</p>'
    return (f'<article class="card{" lead" if lead else ""}" style="--c:{RC[s["region"]]}"><div class="meta"><span class="num">{s["n"]}</span><span class="reg">{E(s["region"])} · {E(TOWN[s["town"]]["name"])}</span></div>'
      f'<h{2 if lead else 3}>{E(s["headline"])}</h{2 if lead else 3}><p class="dek">{E(s["dek"])}</p><p class="mono">{E(dateline(nw))} · {len(s["facts"])} source{"s" if len(s["facts"])!=1 else ""}</p>'
      f'<details{" open" if lead else ""}><summary>Read it, and see every source</summary>{body}{cn}<ul class="src">{fx}</ul></details>'
      f'<button class="st" type="button" data-i="{s["n"]-1}" aria-pressed="false">Show on the map</button></article>')
HERO='<section aria-labelledby="h-new"><h2 class="sec" id="h-new">Newest from across Portugal</h2>'+card(ST[0],True)+'<div class="grid">'+''.join(card(s) for s in ST[1:])+'</div></section>'
COLS=''.join(f'<div class="col" style="--c:{RC[r]}"><h3>{E(r)} · {sum(1 for s in ST if s["region"]==r)}</h3>'+(''.join(f'<button class="st mini" type="button" data-i="{s["n"]-1}" aria-pressed="false" style="--c:{RC[r]}"><span class="num">{s["n"]}</span>{E(s["headline"])}</button>' for s in ST if s['region']==r) or '<div class="mono">No story yet.</div>')+'</div>' for r in REGS)
BAND='<section aria-labelledby="h-reg"><h2 class="sec" id="h-reg">The country this week</h2><div class="band" role="group" aria-label="Stories by region">'+COLS+'</div></section>'
MAP='<section aria-labelledby="h-map"><h2 class="sec" id="h-map">Connecting the dots</h2><p class="lede">Every story sits on the map in its town. Tap one and a thin line runs to each story that shares a source or a town with it.</p><div class="mapwrap"><canvas id="cv" class="cv" role="img" aria-label="Map of Portugal with Madeira and the Azores as insets: ten numbered story points that connect when tapped"></canvas><div id="sp" class="sp" aria-live="polite"><span class="mono">Tap a numbered point, or Show on the map on a story.</span></div></div></section>'
PROMO=('<aside class="promo" aria-label="Promotional video"><div class="poster"><img src="poster-draft-v0.5.jpg" alt="Frame from the PrompTugal.news showreel" width="1280" height="720"></div>'
  '<div class="pt"><b>PrompTugal.news showreel</b> <span class="mono">Draft</span><div class="mono">Apresentadores e vozes feitos por IA / Presenters and voices made by AI</div>'
  '<button class="vb" type="button" id="vb" disabled>Watch on YouTube</button><div class="ex">Mock only: the YouTube link and its player come from cl-6.video and cl-6.security; no request is made here. Frame: b.showreel\'s showreel.</div></div></aside>')
HOW='<p class="how"><a href="coverage.html">How we source</a></p>'
CSS=open(f'{out}/build7.css').read()
JS=open(f'{out}/build7.js').read().replace('__DATA__',json.dumps(D,ensure_ascii=False)).replace('__PT__',json.dumps(pt))
mast='<header class="mast"><span class="wm">[the real brand v2.0 wordmark]</span><span class="mono">Portugal, town by town</span></header>'
body=mast+'<div class="layout"><main>'+HERO+MAP+'</main><div class="rail">'+PROMO+HOW+'</div></div>'+BAND
open(f'{out}/variant-7-celebration.html','w').write(f'<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>variant-7-celebration</title><style>{CSS}</style></head><body><div class="w">{body}</div><script>{JS}</script></body></html>')
print('ok',len(ST),'stories',len(LK),'links',ECOMMIT)

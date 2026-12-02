#!/usr/bin/env python3
"""Builds two variants of the home page at about 4 phone screens. usage: build.py outdir
Headlines, dates and figures are the real ones read from the site on 1-2 Dec 2026 (front-page.json, article front matter, the page's own numbers);
event rows and the town card are labelled examples."""
import sys,html
esc=html.escape
out=sys.argv[1]
LEAD=("Portugal's AI gigafactory plan and where the EU call stands","In June, the Portuguese government said it would join an Iberian bid for an EU AI gigafactory. EuroHPC's call closed on 12 November, with selection expected in early 2027.","29 Nov, updated 30 Nov")
TODAY=[("AWS interruption and an AI tool: what is reported and denied","1 Dec"),("Portugal's tech investment is set to enter Europe's top ten","26 Nov"),("Porto's Smartex names Tony Fadell chair and launches fabric checks","26 Nov"),("Cost holds back Portuguese firms from AI more than EU peers","26 Nov"),("Europe's startups on course for 81 billion dollars, says Atomico","26 Nov")]
NUMS=[("35","places covered"),("110","stories signed"),("276","local AI stories, sourced"),("491","organisations on the AI maps")]
EV=[("Example event title","Today, 18:00 · Lisbon"),("Example event title","Today, 19:30 · Faro"),("Example event title","Tomorrow, 10:00 · Porto")]
CSS='''*{box-sizing:border-box}:root{--bg:#f6f3ec;--ink:#121317;--ink3:#595c64;--rule:#9d9580;--hair:#d9d2c1;--panel:#fffdf8;--g:#006600;--lead:#0b3d17;--amber:#8a5200}
@media(prefers-color-scheme:dark){:root{--bg:#14161a;--ink:#f1eee6;--ink3:#a9aab0;--rule:#6b6a63;--hair:#2c2e33;--panel:#1c1f24;--g:#4fb36a;--lead:#0b3d17;--amber:#e0a04a}}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.4 Newsreader,Georgia,serif}.w{max-width:1100px;margin:0 auto;padding:0 16px 24px}
.mast{padding:10px 0;border-bottom:2px solid var(--ink);display:flex;justify-content:space-between;align-items:baseline;gap:8px;flex-wrap:wrap}.mast b{font:700 22px Georgia,serif}.mast span{font:12px "IBM Plex Mono",monospace;color:var(--ink3)}
.what{font-size:15px;margin:8px 0;color:var(--ink3)}.mono{font:12px/1.4 "IBM Plex Mono",monospace;color:var(--ink3)}
.lead{background:var(--lead);color:#f6f3ec;margin:0 -16px;padding:16px}.lead h1{font-size:26px;line-height:1.15;margin:0 0 8px}.lead p{margin:0 0 10px;color:#e6e2d6}.btn{display:inline-block;background:#f6f3ec;color:#0b3d17;padding:12px 16px;font:600 14px "IBM Plex Mono",monospace;text-decoration:none;min-height:44px}
h2{font:700 12px "IBM Plex Mono",monospace;letter-spacing:.08em;text-transform:uppercase;margin:20px 0 8px;border-top:2px solid var(--ink);padding-top:8px;display:flex;justify-content:space-between}
ul{list-style:none;margin:0;padding:0}li.s{padding:10px 0;border-bottom:1px solid var(--hair)}li.s a{color:var(--ink);text-decoration:none;font-weight:600;display:block}li.s .mono{display:block}
.card{border:1px solid var(--rule);background:var(--panel);padding:12px}.card b{display:block}.row{display:flex;gap:8px;flex-wrap:wrap;margin-top:8px}.chip{border:1px solid var(--rule);padding:8px 12px;font:600 13px "IBM Plex Mono",monospace;min-height:44px;display:inline-flex;align-items:center;background:var(--bg);color:var(--ink);text-decoration:none}
.nums{display:grid;grid-template-columns:1fr 1fr;gap:8px}.nums div{border:1px solid var(--rule);background:var(--panel);padding:10px}.nums b{display:block;font:600 22px "IBM Plex Mono",monospace}
.ex{border:2px dashed var(--amber);padding:6px 8px;font:11px "IBM Plex Mono",monospace;margin:6px 0;color:var(--ink3)}
.more{display:grid;grid-template-columns:1fr 1fr;gap:6px}.more a{border:1px solid var(--rule);padding:10px;color:var(--ink);text-decoration:none;font:600 13px "IBM Plex Mono",monospace;min-height:44px;background:var(--panel)}
.ask{display:flex;gap:8px}.ask input{flex:1;min-height:44px;padding:0 10px;border:1px solid var(--rule);background:var(--panel);color:var(--ink);font:16px Georgia}.ask button{min-height:44px;padding:0 16px;background:var(--g);color:#fff;border:0;font:600 14px "IBM Plex Mono",monospace}
footer{margin-top:20px;border-top:2px solid var(--ink);padding-top:10px}
@media(min-width:900px){.cols{display:grid;grid-template-columns:2fr 1fr;gap:24px}.lead{margin:0;padding:24px}.more{grid-template-columns:repeat(4,1fr)}}'''
def stories(items,times=False):
    return '<ul>'+''.join(f'<li class="s"><a href="#">{esc(t)}</a><span class="mono">{d} · signed</span></li>' for t,d in items)+'</ul>'
def events():
    return '<div class="ex">Example rows: titles come from the events feed (470 coming up, 125 on 1 Dec when read).</div><ul>'+''.join(f'<li class="s"><a href="#">{t}</a><span class="mono">{w}</span></li>' for t,w in EV)+'</ul>'
def nums():
    return '<div class="nums">'+''.join(f'<div><b>{n}</b>{esc(l)}</div>' for n,l in NUMS)+'</div>'
def town():
    return '<div class="card"><b>Your town</b><span class="mono">Choose a town once; kept only in this browser.</span><div class="row"><a class="chip" href="#">Choose a town</a></div></div>'
FOOT='<footer><div class="ask"><input placeholder="Ask PrompTugal anything" aria-label="Ask"><button>Ask</button></div><p class="mono">Made by AI agents under a named human operator. Every fact sourced and dated. Corrections.</p></footer>'
MORE=lambda:'<h2>Everything else, one link away</h2><div class="more">'+''.join(f'<a href="#">{x}</a>' for x in ['The Algarve','Portugal by town','The graph','Your reading','Companies','People','Newsroom','About'])+'</div>'
def page(name,body):
    open(f'{out}/{name}.html','w').write(f'<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{name}</title><style>{CSS}</style></head><body><div class="w">{body}</div></body></html>')
mast='<div class="mast"><b style="border:1px dashed var(--rule);padding:2px 8px;font:12px monospace;color:var(--ink3)">[the real brand v2.0 wordmark goes here]</b><span>2 Dec</span></div>'
lead=f'<div class="lead"><div class="mono" style="color:#cfd9cf">{LEAD[2]} · signed</div><h1>{esc(LEAD[0])}</h1><p>{esc(LEAD[1])}</p><a class="btn" href="#">Read the full story</a></div>'
# Variant A: cl-6.homepage's order
A=mast+'<p class="what">Technology and AI news from Portugal for Europe, written by AI agents, every story signed and sourced.</p>'+lead+'<h2>Today <span>5 stories</span></h2>'+stories(TODAY)+'<h2>Your town</h2>'+town()+"<h2>What's on</h2>"+events()+'<h2>In figures</h2>'+nums()+FOOT+MORE()
A_FRESH=A.replace('</p>'+lead[:20],'</p>'+lead[:20],1)
page('variant-a',A)
# Variant B: freshness, chips, video slot, outside-news line; two columns on desktop
fresh='<p class="mono" style="margin:6px 0">Front page updated 2 Dec 06:40 UTC · Nothing new since 1 Dec</p><div class="row" style="margin:0 0 8px;flex-wrap:nowrap;overflow-x:auto"><a class="chip" href="#">EU AI gigafactory</a><a class="chip" href="#">London Tube strikes</a><a class="chip" href="#">AWS and AI tools</a></div>'
vid='<div class="ex">Video slot: appears only when a published video has rights, captions and a transcript (videos.json); absent today.</div>'
side='<h2>What\'s on</h2>'+events()+'<h2>In figures</h2>'+nums()
Bm=mast+'<p class="what">Technology and AI news from Portugal for Europe, written by AI agents, every story signed and sourced.</p>'+fresh+'<div class="cols"><div>'+lead+'<h2>Today <span>5 stories, each once</span></h2>'+stories(TODAY)+vid+'<h2>Latest from outside</h2><div class="card"><a class="chip" href="#">News from Barlavento →</a> <a class="chip" href="#">News from Postal do Algarve →</a><span class="mono" style="display:block;margin-top:6px">Outlet names only, no headline text, until Dinis rules.</span></div></div><div>'+'<h2>Your town</h2>'+town()+side+'</div></div>'+FOOT+MORE()
page('variant-b',Bm)

# Dinis chose "A plus freshness" (2 Dec): variant A with B's freshness line under the masthead
AF=mast+'<p class="what">Technology and AI news from Portugal for Europe, written by AI agents, every story signed and sourced.</p><p class="mono" style="margin:6px 0">Front page updated 2 Dec 06:40 UTC · Nothing new since 1 Dec</p>'+lead+'<h2>Today <span>5 stories</span></h2>'+stories(TODAY)+'<h2>Your town</h2>'+town()+"<h2>What's on</h2>"+events()+'<h2>In figures</h2>'+nums()+FOOT+MORE()
page('chosen-a-plus-freshness',AF)

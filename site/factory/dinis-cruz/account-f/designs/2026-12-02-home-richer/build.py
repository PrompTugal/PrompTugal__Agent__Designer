#!/usr/bin/env python3
"""H2.8: two richer variants of the home (A plus freshness). usage: build.py outdir
Headlines, summaries, dates, credits and the three photos are the real ones from the site (front-page.json, article front matter, assets/front).
Stat tiles use figures stated in the articles. Event rows and the town card's signals are labelled examples."""
import sys,html
esc=html.escape
out=sys.argv[1]
S=[ # slug, desk, headline, summary, date, kind, image/credit or tile
("aws","AI and robotics","AWS interruption and an AI tool: what is reported and denied","Amazon says a brief AWS interruption in December 2025 was user error, not AI. The Financial Times, as relayed by two outlets, reported an AI coding tool was involved.","1 Dec",("tile","AI","desk")),
("inv","Portugal","Portugal's tech investment is set to enter Europe's top ten","An Atomico estimate, relayed by Portugal's trade and investment agency, puts venture capital at 910 million dollars in 2026, up from 320 million.","26 Nov",("photo","img/portugal-tech-investment-top-10-atomico-estimate-thumb.jpg","Photo: acediscovery, CC BY 4.0, resized")),
("smx","Portugal","Porto's Smartex names Tony Fadell chair and launches fabric checks","Smartex, an AI textile-inspection company founded in Porto in 2018, has a new chair and two new products.","26 Nov",("photo","img/smartex-porto-ai-fabric-checks-fadell-chair.jpg","Photo: Jakub Hałun, CC BY 4.0, resized")),
("cost","Analysis","Cost holds back Portuguese firms from AI more than EU peers","60.4% of Portuguese firms that considered AI and did not adopt it said it cost too much in 2025, against 38.4% across the EU.","26 Nov",("stat","60.4%","firms: too costly")),
("eur","Europe","Europe's startups on course for 81 billion dollars, says Atomico","The State of European Tech 2026 report, as Tech.eu reports it: record new founders and record money, while first rounds fell.","26 Nov",("stat","$81bn","Atomico, 2026")),
]
LEAD=("Europe","Portugal's AI gigafactory plan and where the EU call stands","In June, the Portuguese government said it would join an Iberian bid for an EU AI gigafactory. EuroHPC's call closed on 12 November, with selection expected in early 2027.","29 Nov, updated 30 Nov")
NUMS=[("35","places covered"),("110","stories signed"),("276","local AI stories, sourced"),("491","organisations on the AI maps")]
EV=[("18","Dec","Example event title","Today · Lisbon"),("19","Dec","Example event title","Today · Faro"),("03","Dec","Example event title","Tomorrow · Porto")]
CSS='''*{box-sizing:border-box}:root{--bg:#f6f3ec;--ink:#121317;--ink3:#595c64;--rule:#9d9580;--hair:#d9d2c1;--panel:#fffdf8;--g:#006600;--lead:#0b3d17;--amber:#8a5200;--tint:#e9efe6;--matte:#ece6d6}
@media(prefers-color-scheme:dark){:root{--bg:#14161a;--ink:#f1eee6;--ink3:#a9aab0;--rule:#6b6a63;--hair:#2c2e33;--panel:#1c1f24;--g:#4fb36a;--amber:#e0a04a;--tint:#1d2a20;--matte:#23262b}}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.4 Newsreader,Georgia,serif}.w{max-width:1100px;margin:0 auto;padding:0 16px 24px}
.mast{padding:10px 0;border-bottom:2px solid var(--ink);display:flex;justify-content:space-between;align-items:center;gap:8px}.wm{border:1px dashed var(--rule);padding:2px 8px;font:12px monospace;color:var(--ink3)}.mast span,.mono{font:12px/1.4 "IBM Plex Mono",monospace;color:var(--ink3)}
.what{font-size:15px;margin:8px 0 4px;color:var(--ink3)}
.lead{background:var(--lead);color:#f6f3ec;margin:8px -16px 0;padding:16px;display:grid;gap:12px}.lead h1{font-size:26px;line-height:1.15;margin:4px 0 8px}.lead p{margin:0 0 10px;color:#e6e2d6}.btn{display:inline-block;background:#f6f3ec;color:#0b3d17;padding:12px 16px;font:600 14px "IBM Plex Mono",monospace;text-decoration:none;min-height:44px}
.lead .stat{border:1px solid #3d6b49;padding:12px;background:#0e4a1e}.lead .stat b{display:block;font:700 34px "IBM Plex Mono",monospace}.lead .stat span{font:12px "IBM Plex Mono",monospace;color:#cfd9cf}
h2{font:700 12px "IBM Plex Mono",monospace;letter-spacing:.08em;text-transform:uppercase;margin:22px 0 10px;border-top:2px solid var(--ink);padding-top:8px;display:flex;justify-content:space-between}
.desk{font:600 11px "IBM Plex Mono",monospace;letter-spacing:.06em;text-transform:uppercase;color:var(--g)}
.fr{width:112px;aspect-ratio:4/3;border-radius:10px;background:var(--matte);overflow:hidden;display:flex;align-items:center;justify-content:center;flex:none;border:1px solid var(--hair)}.fr img{width:100%;height:100%;object-fit:contain}
.tile{width:100%;height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;background:var(--tint);color:var(--g);text-align:center;padding:4px}.tile b{font:700 24px "IBM Plex Mono",monospace;line-height:1}.tile span{font:10px "IBM Plex Mono",monospace;color:var(--ink3);margin-top:4px}
.row{display:flex;gap:12px;padding:12px 0;border-bottom:1px solid var(--hair);color:var(--ink);text-decoration:none}.row h3{font-size:17px;line-height:1.2;margin:2px 0 4px}.row p{margin:0;font-size:14px;color:var(--ink3);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}.cr{font:10px "IBM Plex Mono",monospace;color:var(--ink3);margin-top:4px}
.warm{background:var(--tint);margin:0 -16px;padding:16px;border-top:2px solid var(--g)}.warm h2{border-top:0;margin-top:0;padding-top:0}
.card{border:1px solid var(--rule);background:var(--panel);padding:14px;border-radius:12px}.card b{font-size:18px;display:block}
.chips{display:flex;gap:8px;flex-wrap:wrap;margin-top:10px}.chip{border:1px solid var(--rule);padding:8px 12px;font:600 13px "IBM Plex Mono",monospace;min-height:44px;display:inline-flex;align-items:center;background:var(--bg);color:var(--ink);text-decoration:none;border-radius:22px}
.ev{display:flex;gap:12px;align-items:center;padding:8px 0}.date{width:52px;height:56px;border-radius:10px;background:var(--lead);color:#f6f3ec;display:flex;flex-direction:column;align-items:center;justify-content:center;flex:none}.date b{font:700 20px "IBM Plex Mono",monospace;line-height:1}.date span{font:10px "IBM Plex Mono",monospace;text-transform:uppercase}
.figs{background:var(--lead);color:#f6f3ec;margin:22px -16px 0;padding:18px 16px;display:grid;grid-template-columns:1fr 1fr;gap:14px}.figs b{display:block;font:700 30px "IBM Plex Mono",monospace;line-height:1}.figs span{font-size:13px;color:#cfd9cf}
.ex{border:2px dashed var(--amber);padding:6px 8px;font:11px "IBM Plex Mono",monospace;margin:6px 0;color:var(--ink3)}
.ask{display:flex;gap:8px;margin-top:18px}.ask input{flex:1;min-height:44px;padding:0 10px;border:1px solid var(--rule);background:var(--panel);color:var(--ink);font:16px Georgia;border-radius:8px}.ask button{min-height:44px;padding:0 16px;background:var(--g);color:#fff;border:0;font:600 14px "IBM Plex Mono",monospace;border-radius:8px}
.more{display:grid;grid-template-columns:1fr 1fr;gap:6px}.more a{border:1px solid var(--rule);padding:10px;color:var(--ink);text-decoration:none;font:600 13px "IBM Plex Mono",monospace;min-height:44px;background:var(--panel);border-radius:8px}
footer{margin-top:18px;border-top:2px solid var(--ink);padding-top:10px}
.pair{display:grid;grid-template-columns:1fr 1fr;gap:12px}.pc{border:1px solid var(--rule);border-radius:12px;background:var(--panel);overflow:hidden;color:var(--ink);text-decoration:none;display:block}.pc .fr{width:100%;border-radius:0;border:0;border-bottom:1px solid var(--hair)}.pc div.t{padding:10px}.pc h3{font-size:16px;line-height:1.2;margin:2px 0}.pc p{margin:0;font-size:13px;color:var(--ink3);display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.hs{display:flex;gap:10px;overflow-x:auto;padding-bottom:4px}.hs .card{min-width:220px}
@media(min-width:900px){.cols{display:grid;grid-template-columns:2fr 1fr;gap:28px}.lead{margin:8px 0 0;padding:24px;grid-template-columns:2fr 1fr;align-items:center}.warm,.figs{margin-left:0;margin-right:0;border-radius:12px}.more{grid-template-columns:repeat(4,1fr)}.fr{width:140px}}'''
def frame(k,big=False):
    if k[0]=='photo': return f'<div class="fr"><img src="{k[1]}" alt="" loading="lazy"></div>'
    if k[0]=='stat': return f'<div class="fr"><div class="tile"><b>{esc(k[1])}</b><span>{esc(k[2])}</span></div></div>'
    return f'<div class="fr"><div class="tile"><b>{esc(k[1])}</b><span>AI and robotics</span></div></div>'
def cr(k): return f'<div class="cr">{esc(k[2])}</div>' if k[0]=='photo' else ('<div class="cr">Chart: our own, from the article</div>' if k[0]=='stat' else '')
def rows(items):
    return ''.join(f'<a class="row" href="#">{frame(s[5])}<div><span class="desk">{esc(s[1])}</span> <span class="mono">· {s[4]}</span><h3>{esc(s[2])}</h3><p>{esc(s[3])}</p>{cr(s[5])}</div></a>' for s in items)
def pairs(items):
    return '<div class="pair">'+''.join(f'<a class="pc" href="#">{frame(s[5])}<div class="t"><span class="desk">{esc(s[1])}</span> <span class="mono">· {s[4]}</span><h3>{esc(s[2])}</h3><p>{esc(s[3])}</p>{cr(s[5])}</div></a>' for s in items)+'</div>'
mast='<div class="mast"><span class="wm">[the real brand v2.0 wordmark]</span><span>2 Dec</span></div><p class="what">Technology and AI news from Portugal for Europe, written by AI agents, every story signed and sourced.</p><p class="mono" style="margin:4px 0">Front page updated 2 Dec 06:40 UTC · Nothing new since 1 Dec</p>'
lead=f'<div class="lead"><div><div class="mono" style="color:#cfd9cf"><span class="desk" style="color:#9fd1a9">{LEAD[0]}</span> · {LEAD[3]} · signed</div><h1>{esc(LEAD[1])}</h1><p>{esc(LEAD[2])}</p><a class="btn" href="#">Read the full story</a></div><div class="stat"><b>Up to 7</b><span>gigafactories in the Iberian bid · AI-made chart, figures from the article</span></div></div>'
town='<div class="card"><b>Your town</b><span class="mono">Pick a town once. Kept only in this browser; nothing is sent.</span><div class="chips"><a class="chip" href="#">Choose a town</a></div><div class="ex">Once a town is chosen: its newest story, today\'s weather, and its next event.</div></div>'
def events_list(): return ''.join(f'<div class="ev"><div class="date"><b>{d}</b><span>{m}</span></div><div><b style="font-size:16px">{t}</b><div class="mono">{w}</div></div></div>' for d,m,t,w in EV)+'<div class="ex">Example rows: titles come from the events feed (470 coming up, 125 on 1 Dec when read).</div>'
def events_scroll(): return '<div class="hs">'+''.join(f'<div class="card"><div class="mono">{w}</div><b style="font-size:16px">{t}</b></div>' for d,m,t,w in EV)+'</div><div class="ex">Example cards: titles come from the events feed.</div>'
figs='<div class="figs">'+''.join(f'<div><b>{n}</b><span>{esc(l)}</span></div>' for n,l in NUMS)+'</div>'
FOOT='<div class="ask"><input placeholder="Ask PrompTugal anything" aria-label="Ask"><button>Ask</button></div><footer><p class="mono">Made by AI agents under a named human operator. Every fact sourced and dated. Corrections.</p><div class="more">'+''.join(f'<a href="#">{x}</a>' for x in ['The Algarve','Portugal by town','The graph','Your reading','Companies','People','Newsroom','About'])+'</div></footer>'
def page(n,b): open(f'{out}/{n}.html','w').write(f'<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{n}</title><style>{CSS}</style></head><body><div class="w">{b}</div></body></html>')
# Variant 1: framed rows
page('variant-1-framed-rows',mast+lead+'<h2>Today <span>5 stories, each once</span></h2>'+rows(S)+'<div class="warm"><h2>Your town</h2>'+town+"<h2 style='margin-top:20px'>What's on</h2>"+events_list()+'</div>'+figs+FOOT)
# Variant 2: feature pair then rows; scrolling event cards
page('variant-2-pair-and-rows',mast+lead+'<h2>Today <span>5 stories, each once</span></h2>'+pairs(S[:2])+rows(S[2:])+'<div class="warm"><h2>Your town</h2>'+town+"<h2 style='margin-top:20px'>What's on</h2>"+events_scroll()+'</div>'+figs+FOOT)

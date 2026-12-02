#!/usr/bin/env python3
"""Round 5.1 data prep. usage: prep5.py <editor lets dir>. Copies index.json and not-reachable.json and writes data/items-lite.json with only date, date_kind, source_type, tech, topics, upcoming (no titles, no URLs) plus each town's source counted_as tally and home of the first university source (for the Coming up link)."""
import sys,json,shutil,os
L=sys.argv[1];o=os.path.join(os.path.dirname(os.path.abspath(__file__)),'data')
for f in('index.json','not-reachable.json'):shutil.copy(f'{L}/{f}',f'{o}/{f}')
idx=json.load(open(f'{L}/index.json'));out={}
for t in idx['towns']:
    out[t]={}
    for w in sorted(idx['weeks']):
        p=f'{L}/{t}/weeks/{w}/items.json'
        if not os.path.exists(p):continue
        d=json.load(open(p));out[t][w]=[[x['date'][:10],x['date_kind'],x['source_type'],bool(x['tech']),x.get('topics',[]),bool(x.get('upcoming')),x.get('source_name')] for x in d['items']]
src={}
for t in idx['towns']:
    s=json.load(open(f'{L}/{t}/sources.json'))['sources'];c={}
    for x in s:c[x.get('counted_as')]=c.get(x.get('counted_as'),0)+1
    src[t]={'counted_as':c,'homes':{x['name']:x['home'] for x in s}}
json.dump(dict(items=out,sources=src),open(f'{o}/items-lite.json','w'),separators=(',',':'),ensure_ascii=False)
import subprocess
c=subprocess.run(['git','-C',L,'rev-parse','--short','HEAD'],capture_output=True,text=True).stdout.strip()
json.dump(dict(editor_commit=c,index_generated=idx['generated']),open(f'{o}/source.json','w'))
print('ok',sum(len(v) for t in out.values() for v in t.values()),'items')

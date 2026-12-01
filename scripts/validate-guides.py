import json,re
from pathlib import Path
r=Path(__file__).resolve().parents[1]/'docs/data';idx=json.loads((r/'index.json').read_text());seen=set()
for item in idx['levels']:
 n=item['level'];assert n not in seen;seen.add(n);d=json.loads((r/f'{n}.json').read_text());assert d['level']==n
 assert d['clicks']==len(d['steps']) and d['cards']==sum(len(s['cards'])for s in d['steps'])
 assert d['source'].startswith('https://www.youtube.com/')
 for i,s in enumerate(d['steps'],1):
  assert s['step']==i and isinstance(s['column'],int) and s['column']>0
  assert s['linked']==(len(s['cards'])>1)
  for c in s['cards']:assert c['column']>0 and isinstance(c['count'],int) and c['count']>0 and re.fullmatch(r'#[0-9a-fA-F]{6}',c['hex'])
print(f'Validated {len(seen)} guides: source, order, columns, cards, links, colors.')

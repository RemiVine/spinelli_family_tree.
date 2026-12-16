import json
from pathlib import Path
from datetime import date
root=Path(__file__).resolve().parent
D=json.loads((root/'family.json').read_text(encoding='utf-8'))
P=D['people']; ids={p['id'] for p in P}
assert len(ids)==len(P), 'Duplicate IDs'
assert D['root'] in ids
for p in P:
 assert set(p['parents'])<=ids and p['id'] not in p['parents'], p['id']
 for key in ('birth','death'):
  d=p[key]
  if len(d)==10: date.fromisoformat(d)
for u in D['unions']:
 assert len(set(u['partners']))==2 and set(u['partners'])<=ids, u
 if len(u['date'])==10: date.fromisoformat(u['date'])
assert len({tuple(sorted(u['partners'])) for u in D['unions']})==len(D['unions'])
byid={p['id']:p for p in P}
def visit(i,trail):
 assert i not in trail, 'Parent cycle: '+i
 for parent in byid[i]['parents']: visit(parent,trail|{i})
for i in ids: visit(i,set())
raw=json.dumps(D,ensure_ascii=False).replace('<','\\u003c')
(root/'index.html').write_text((root/'template.html').read_text(encoding='utf-8').replace('__FAMILY_DATA__',raw),encoding='utf-8')
print(f'Validated {len(P)} people and {len(D["unions"])} unions; built index.html')

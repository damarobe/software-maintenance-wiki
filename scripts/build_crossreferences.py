"""Regenerate the graph from editable registries and course chapter data."""
from pathlib import Path
import yaml,json
from chapters import CHAPTERS
R=Path(__file__).resolve().parents[1]
concepts=yaml.safe_load((R/'metadata/concepts.yml').read_text());edges=yaml.safe_load((R/'metadata/lecture-relations.yml').read_text())
nodes=[{'id':f'lecture-{c["id"]:02}','label':f'{c["id"]:02} · {c["title"]}','url':f'lectures/lecture-{c["id"]:02}/','kind':'lecture'} for c in CHAPTERS]+[{**c,'kind':'concept'} for c in concepts]
for lab in sorted({c['lab'] for c in CHAPTERS}):
 nodes.append({'id':'lab-'+lab,'label':lab.title()+' lab','url':f'tutorials/{lab}/','kind':'tutorial'})
 for c in CHAPTERS:
  if c['lab']==lab:edges.append({'source':f'lecture-{c["id"]:02}','target':'lab-'+lab,'type':'practices'})
ids={n['id'] for n in nodes}
assert len(ids)==len(nodes),'Duplicate node ID'
assert all(e['source'] in ids and e['target'] in ids for e in edges),'Unresolved edge'
(R/'docs/assets/graph.json').write_text(json.dumps({'nodes':nodes,'edges':edges},ensure_ascii=False));print(len(nodes),'nodes;',len(edges),'edges')

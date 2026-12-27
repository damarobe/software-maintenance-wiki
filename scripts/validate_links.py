"""Validate built local links, fragments, graph targets, source coverage, and PDF exclusion."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlparse, unquote
import json,sys
ROOT=Path(__file__).resolve().parents[1]
class Parser(HTMLParser):
 def __init__(self):super().__init__();self.ids=set();self.links=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if 'id' in a:self.ids.add(a['id'])
  for key in ('href','src'):
   if key in a:self.links.append(a[key])
def validate():
 site=ROOT/'site';errors=[];parsed={}
 if not site.exists():raise SystemExit('Run python -m mkdocs build --strict first.')
 for f in site.rglob('*.html'):
  p=Parser();p.feed(f.read_text());parsed[f.resolve()]=p
 for f,p in parsed.items():
  for value in p.links:
   u=urlparse(value)
   if u.scheme or u.netloc:continue
   if not u.path:target=f
   elif u.path.startswith('/'):
    path=u.path.removeprefix('/software-maintenance-wiki/')
    if path.startswith('/'):continue # absolute application paths outside project
    target=(site/path).resolve()
   else:target=(f.parent/unquote(u.path)).resolve()
   if target.is_dir():target=target/'index.html'
   if not target.exists():errors.append(f'{f.relative_to(site)}: missing {value}')
   elif u.fragment and target in parsed and unquote(u.fragment) not in parsed[target].ids:errors.append(f'{f.relative_to(site)}: missing fragment {value}')
 slides=json.loads((ROOT/'metadata/slides.json').read_text());sources=json.loads((ROOT/'metadata/sources.json').read_text());graph=json.loads((ROOT/'docs/assets/graph.json').read_text());ids={n['id'] for n in graph['nodes']}
 for source in sources:
  n=source['lecture'];group=[s for s in slides if s['lecture']==n]
  if sorted(s['slide'] for s in group)!=list(range(1,source['slides']+1)):errors.append(f'Incomplete lecture {n}')
  for s in group:
   if not (ROOT/'docs/assets/slides'/s['image']).exists():errors.append('Missing source visual '+s['image'])
 for e in graph['edges']:
  if e['source'] not in ids or e['target'] not in ids:errors.append('Graph contains unknown node')
 for n in graph['nodes']:
  if not (site/n['url']/'index.html').exists():errors.append('Missing graph target '+n['url'])
 if list(ROOT.rglob('*.pdf')):errors.append('PDF files found in package')
 report={'html_pages':len(parsed),'source_lectures':len(sources),'source_slides':len(slides),'graph_nodes':len(ids),'graph_edges':len(graph['edges']),'errors':errors,'checks':'Built local paths and fragments, graph targets, slide coverage, PDF exclusion. External URLs are not exhaustively tested.'}
 (ROOT/'validation-results.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2));return len(errors)
if __name__=='__main__':sys.exit(bool(validate()))

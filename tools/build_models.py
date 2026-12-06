#!/usr/bin/env python3
"""Build deterministic model pages from canonical model and case JSON files."""
import argparse,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load(p): return json.loads(p.read_text(encoding='utf-8'))
def compact(obj): return json.dumps(obj,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
def main():
 p=argparse.ArgumentParser();p.add_argument('--check',action='store_true');a=p.parse_args()
 models=[load(p) for p in sorted((ROOT/'data/models').glob('*.json'))]; by={x['id']:x for x in models}
 assert len(by)==len(models)
 order=["vector-unification","quadratic-unification","derivative-abstraction","symmetry-invariance","equivalence-elimination","parameter-critical","discrete-recurrence","construction-contradiction","graph-feasible-region","extremal-boundary"]
 models.sort(key=lambda m:(order.index(m['id']) if m['id'] in order else len(order),m['id']))
 rows=[json.loads(l) for p in (ROOT/'data/topics').rglob('*.jsonl') for l in p.read_text(encoding='utf-8').splitlines() if l.strip()]
 topics={x['id'] for x in rows}; domains=set(load(ROOT/'data/taxonomy.json')['domains'])
 lessons={x['id']:x for x in load(ROOT/'data/lessons.json')}
 cases={x['id']:x for p in (ROOT/'data/model-cases').glob('*.json') for x in [load(p)]}
 assert not(set(cases)&set(lessons))
 for c in cases.values(): assert set(c['topic_ids'])<=topics
 css=(ROOT/'assets/site.css').read_text(encoding='utf-8')
 tpl=(ROOT/'templates/model.html').read_text(encoding='utf-8'); itpl=(ROOT/'templates/model-index.html').read_text(encoding='utf-8')
 v2=(ROOT/'templates/model-v2.html').read_text(encoding='utf-8')
 def write(path,s):
  if a.check: assert path.read_text(encoding='utf-8')==s,f'stale: {path}'
  else: path.parent.mkdir(parents=True,exist_ok=True);path.write_text(s,encoding='utf-8')
 registry=[]
 for m in models:
  assert set(m['topic_ids'])<=topics and set(m['domains'])<=domains,m['id']
  subs={s['id'] for s in m['submodels']}; assert len(subs)==len(m['submodels'])
  assert set(m['related_models'])<=set(by)-{m['id']}
  resolved={}
  for l in m['links']:
   id=l['target_id'];assert l['submodel_id'] in subs and l['relation'] in ('direct','analogy','contrast') and l['mapping'] and l['condition']
   if l['target_type']=='exercise':
    x=lessons[id];resolved[id]=dict(title=x['title'],source_label=f"PDF 第{x['source_page']}页 · 第{x['question_number']}题 · {x['status']}",lesson=x['lesson'])
   else:
    assert l['target_type']=='source_case'
    x=cases[id];s=x['source'];resolved[id]=dict(title=x['title'],source_label=f"{s['exam']} · PDF 第{s['page']}页 · {s['question']} · {x['status']}",problem=x['problem'],answer=x['answer'],solution=x['solution'],check=x['check'])
  related=[dict(id=id,title=by[id]['title']) for id in m['related_models']]
  path='models/'+m['id']+'/index.html'
  registry.append(dict(id=m['id'],title=m['title'],subtitle=m['subtitle'],stage=m['stage'],submodels=len(m['submodels']),links=len(m['links']),path=path,status=m['review_status']))
  active_tpl=tpl if m['lab'] in ('vector','quadratic','derivative','none') else v2
  write(ROOT/path,active_tpl.replace('__CSS__',css).replace('__DATA__',compact(dict(model=m,cases=resolved,related=related))))
 write(ROOT/'data/model-index.json',json.dumps(registry,ensure_ascii=False,indent=2)+'\n')
 write(ROOT/'models/index.html',itpl.replace('__CSS__',css).replace('__DATA__',compact(registry)))
 print(f"{len(models)} models, {sum(len(m['submodels']) for m in models)} submodels, {sum(len(m['links']) for m in models)} links")
if __name__=='__main__': main()

"""Rebuild offline catalog of published-in-repository classroom assets."""
import argparse,json,re
from pathlib import Path
R=Path(__file__).resolve().parents[1]
load=lambda p:json.loads(p.read_text(encoding='utf-8'))
def main():
 p=argparse.ArgumentParser();p.add_argument('--check',action='store_true');a=p.parse_args()
 lessons=load(R/'data/lessons.json');models=load(R/'data/model-index.json');spec=load(R/'data/refactor/v29-openings.json')
 report=load(R/'data/refactor/v29-report.json');by={x['id']:x for x in report['items']}
 tax=load(R/'data/taxonomy.json');methods={x['id']:x['title'] for x in models};rows=[]
 for x in lessons:
  i=x['id'];m=x.get('method_ids',spec.get(i.removeprefix('SH-SPRINT-'),{}).get('methods', ['vector-unification','quadratic-unification','extremal-boundary'] if i=='CHAT-VECTOR-EXTREMA-Q11' else []))
  source=x.get('source_document') or ('学生版数学冲刺 PDF' if i.startswith('SH-SPRINT-') else '对话综合专题' if i.startswith('CHAT-') else '其他原题')
  row=dict(id=i,title=x['title'],kind='exercise',stage=x['stage'],domain=x['domain'],topic_ids=x['topic_ids'],method_ids=list(dict.fromkeys(m)),source=source,path=x['lesson'],slides=x['slides'],status=x['status'],revision_commit=by.get(i,{}).get('commit'))
  rows.append(row)
 for x in models:
  i=x['id'];path='models/'+i+'/classroom.html'
  if not (R/path).is_file():continue
  rows.append(dict(id=i,title=x['title'],kind='model',stage=x['stage'],domain='cross-model',topic_ids=[],method_ids=[i],source='数学思想与解题模型',path=path,reader=x['path'],status=x['status'],revision_commit=by.get(i,{}).get('commit')))
 for x in rows:
  assert set(x['method_ids'])<=set(methods),x['id']
  assert (R/x['path']).is_file() and (not x.get('reader') or (R/x['reader']).is_file()),x['id']
 data=dict(rows=rows,domains={**tax['domains'],'cross-model':'跨章节模型'},stages=tax['stages'],methods=methods)
 out=R/'data/classroom-index.json';page=R/'classrooms.html';tpl=(R/'templates/classroom-catalog.html').read_text(encoding='utf-8')
 text=tpl.replace('__DATA__',json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c'))
 if a.check:
  assert load(out)==data,'stale classroom-index'
  assert page.read_text(encoding='utf-8')==text,'stale classroom page'
 else:
  out.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');page.write_text(text,encoding='utf-8')
 print(f'{len(rows)} classroom resources, {len(methods)} method facets')
if __name__=='__main__':main()

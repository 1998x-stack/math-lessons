from pathlib import Path
import json,re,subprocess
r=Path(__file__).resolve().parents[1]
load=lambda p:json.loads(p.read_text(encoding='utf-8'))
rows=[json.loads(l) for p in (r/'data/topics').rglob('*.jsonl') for l in p.read_text(encoding='utf-8').splitlines() if l.strip()]
ids={x['id'] for x in rows}
assert len(ids)==len(rows), 'duplicate topic ID'
assert len(rows)==load(r/'data/upstream-snapshot.json')['topic_count']
domains=load(r/'data/taxonomy.json')['domains']
for x in rows:
 assert x['domain'] in domains
 for f in ('prerequisite_ids','successor_ids','related_topic_ids'):
  assert set(x.get(f,[]))<=ids,(x['id'],f,'dangling')
model_ids={m['id'] for m in load(r/'data/model-index.json')}
lessons=load(r/'data/lessons.json'); eids={x['id'] for x in lessons}; assert len(eids)==len(lessons)
for x in lessons:
 e=load(r/x['exercise']); assert e['id']==x['id'] and set(e['topic_ids'])<=ids and e['domain'] in domains
 assert set(e.get('method_ids',[]))<=model_ids,e['id']
 h=r/x['lesson']; s=h.with_name('storyboard.json'); qa=load(h.with_name('qa.json')); assert qa['exercise_id']==e['id']
 text=h.read_text(encoding='utf-8'); assert ('data-role="practice"' in text or (load(s).get('renderer')=='math-sprint-v29' and "section.dataset.role=i===lesson.slides.length-1?'practice':'lesson'" in text) or (load(s).get('renderer')=='vector-extrema-v29' and 'sec.dataset.role=s.role' in text)) and not re.search(r"""<(?:script|link)\b[^>]*(?:src|href)=["']https?://""",text,re.I)
 subprocess.run(['node',str(r/'tools/check_storyboard.cjs'),str(s),str(h),'--new-deck'],check=True)
 if load(s).get('renderer')=='math-sprint-v29':
  subprocess.run(['node',str(r/'tools/check_opening.cjs'),str(s)],check=True)
for p in (r/'data/collections').glob('*.json'):
 c=load(p); assert set(c['exercise_ids'])<=eids
print(f'{len(rows)} topics, {len(lessons)} lessons; structural checks passed')

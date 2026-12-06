#!/usr/bin/env python3
"""Rebuild derived indexes from canonical topic shards and exercise/lesson files."""
import argparse,json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load(p): return json.loads(p.read_text(encoding='utf-8'))
def output(p,x,check):
    if check:
        assert load(p)==x, f'stale generated index: {p}'
    else:
        p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def main():
    p=argparse.ArgumentParser(); p.add_argument('--check',action='store_true'); a=p.parse_args()
    shards=sorted((ROOT/'data/topics').rglob('*.jsonl'))
    topics=[json.loads(l) for s in shards for l in s.read_text(encoding='utf-8').splitlines() if l.strip()]
    ids={t['id'] for t in topics}
    assert len(ids)==len(topics),'duplicate topic IDs'
    index=[]
    for p in sorted((ROOT/'data/exercises').rglob('*.json')):
        e=load(p); folder=ROOT/'lessons'/e['stage']/e['id']; html=folder/'lesson.html'
        assert set(e['topic_ids'])<=ids,e['id']
        if not html.is_file(): continue
        story=load(folder/'storyboard.json'); qa=load(folder/'qa.json')
        assert story['exercise_id']==qa['exercise_id']==e['id']
        index.append(dict(id=e['id'],title=e['title'],domain=e['domain'],stage=e['stage'],topic_ids=e['topic_ids'],lesson=html.relative_to(ROOT).as_posix(),exercise=p.relative_to(ROOT).as_posix(),status=qa['status'],source_page=e['source']['page'],question_number=e['source']['question_number'],slides=len(story['slides'])))
        if e.get('collection_id'):
            index[-1].update(collection_id=e['collection_id'],source_document=e['source']['document'],exam=e['source']['exam'],method_ids=e.get('method_ids',[]))
    index.sort(key=lambda t:t['id'])
    assert len({x['id'] for x in index})==len(index)
    output(ROOT/'data/lessons.json',index,a.check)
    output(ROOT/'data/topic-shards.json',[s.relative_to(ROOT).as_posix() for s in shards],a.check)
    # Keep offline and hosted exercise directories consistent with canonical catalog.
    tax=load(ROOT/'data/taxonomy.json'); models=load(ROOT/'data/model-index.json')
    snapshot=dict(items=index,domains=tax['domains'],stages=tax['stages'],models=[dict(id=m['id'],title=m['title']) for m in models])
    page=ROOT/'exercises.html'; text=page.read_text(encoding='utf-8')
    pattern=r'(<script type="application/json" id="catalog-snapshot">)(.*?)(</script>)'
    match=re.search(pattern,text,re.S); assert match,'missing exercise catalog snapshot'
    if a.check: assert json.loads(match.group(2))==snapshot,'stale exercise catalog snapshot'
    else:
        payload=json.dumps(snapshot,ensure_ascii=False,separators=(',',':')).replace('<',chr(92)+'u003c')
        page.write_text(re.sub(pattern,lambda m:m.group(1)+payload+m.group(3),text,count=1,flags=re.S),encoding='utf-8')
    print(f'{len(topics)} topics; {len(index)} lesson records')
if __name__=='__main__': main()

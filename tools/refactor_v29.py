"""One-time, source-preserving V2.9 migration. Run from repo root after pinned skill checkout."""
import argparse,html,json,math,re,subprocess,shutil,hashlib
from pathlib import Path
from bs4 import BeautifulSoup,NavigableString
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1]
S=R/'.pi/skills/math-html-lesson'
SHA='29c8e94e39f04544618faf95b5a2ccb79002c175'
load=lambda p:json.loads(p.read_text(encoding='utf-8'))
def dump(p,o):
 p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def read(p):return p.read_text(encoding='utf-8')
def write(p,s):p.write_text(s,encoding='utf-8')
def git(*a):return subprocess.check_output(['git',*a],cwd=R,text=True).strip()
def commit(paths,msg):
 git('add','--',*[str(p.relative_to(R)) for p in paths])
 git('commit','-m',msg)
 print('COMMITTED',git('rev-parse','HEAD'),msg,flush=True)
 if msg.startswith(('chore(skill)','refactor(lesson)')): git('push','origin','HEAD:main')
def escape(x):return html.escape(str(x),quote=True)
def svg(body,label):return '<svg data-opening-scene="true" viewBox="0 0 440 180" role="img" aria-label="'+escape(label)+'" xmlns="http://www.w3.org/2000/svg"><g font-size="13" fill="#192c36" font-family="system-ui,sans-serif">'+body+'</g></svg>'
def line(x,y,u,v,c='#91a4a2',dash=''):return f'<line x1="{x}" y1="{y}" x2="{u}" y2="{v}" stroke="{c}" stroke-width="2" stroke-dasharray="{dash}"/>'
def dot(x,y,t='',color='#17664d'):return f'<circle cx="{x}" cy="{y}" r="4" fill="{color}"/><text x="{x+7}" y="{y-7}">{escape(t)}</text>'
def text(x,y,t):return f'<text x="{x}" y="{y}">{escape(t)}</text>'
def poly(points,c='#17664d',dash=''):return '<polyline points="'+' '.join(f'{x:.2f},{y:.2f}' for x,y in points)+f'" fill="none" stroke="{c}" stroke-width="2.5" stroke-dasharray="{dash}"/>'
def scene(key):
 g='#17664d'; o='#a84d14'
 if key=='triangle':
  return svg('<path d="M85 145 L355 145 L135 32 Z" fill="#eaf3ee" stroke="#17664d" stroke-width="2.5"/>'+text(64,163,'A')+text(359,162,'B')+text(123,24,'C')+text(175,120,'三个内角')+text(175,168,'示意 · 不按比例'),'三角形ABC；角度示意')
 if key=='disk':
  return svg(line(40,90,400,90)+line(220,7,220,173)+'<circle cx="220" cy="90" r="69" fill="#eaf3ee" stroke="#17664d" stroke-width="2.5"/>'+dot(244,71,'(m,n)')+text(294,105,'1')+text(404,94,'m')+text(226,13,'n'),'单位闭圆盘与一般可行点')
 if key=='vcircle':
  X=lambda x:170+30*x;Y=lambda y:90-30*y
  return svg(line(15,90,427,90)+line(X(0),8,X(0),172)+poly([(X(-2),Y(0)),(X(.6),Y(2.6))])+poly([(X(-2),Y(0)),(X(.6),Y(-2.6))])+f'<circle cx="{X(1)}" cy="90" r="60" fill="none" stroke="{o}" stroke-width="2.5"/>'+dot(X(-2),90,'顶点')+dot(X(1),90,'(a,0)',o)+text(310,15,'例 a=1，r=2')+text(420,105,'x')+text(178,12,'y'),'V形射线及移动圆的示例')
 if key=='periodic':
  X=lambda x:45+44*(x+2);Y=lambda y:65-24*y
  pts=[(-2,-3),(0,1),(2,-3),(4,1),(6,-3)]
  return svg(line(15,Y(0),425,Y(0))+line(X(0),8,X(0),164)+poly([(X(x),Y(y)) for x,y in pts[:2]])+poly([(X(x),Y(y)) for x,y in pts[1:]],'#91a4a2','4 3')+dot(X(.6),Y(-.2),'x₁',o)+dot(X(1.4),Y(-1.8),'x₂',o)+dot(X(2.7),Y(-1.6),'…',o)+text(18,26,'实线：已知')+text(245,165,'虚线：条件延拓')+text(420,78,'x'),'偶周期函数与示例采样')
 if key=='even':
  return svg(line(65,135,375,135)+line(220,30,220,145,'#91a4a2','4 3')+dot(105,135,'−x')+dot(335,135,'x')+line(105,130,105,68,g,'4 3')+line(335,130,335,68,g,'4 3')+line(105,68,335,68,g,'4 3')+text(91,57,'f(−x)')+text(315,57,'f(x)')+text(170,22,'相同输出（偶性条件）')+text(225,152,'0'),'偶性要求成对输入具有相同输出，非求解后的图像')
 if key=='sine':
  X=lambda t:30+380*t/math.pi;Y=lambda v:150-110*v
  pts=[(X(k*math.pi/7),Y(math.sin(k*math.pi/7))) for k in range(8)]
  return svg(line(22,150,424,150)+poly([(X(i*math.pi/100),Y(math.sin(i*math.pi/100))) for i in range(101)])+''.join(dot(x,y,str(k)) for k,(x,y) in enumerate(pts))+text(20,172,'0')+text(410,172,'π')+text(165,16,'示例 n=7（非答案）'),'正弦曲线与n=7采样')
 if key=='vectors':
  X=lambda x:65+125*x;Y=lambda y:145-125*y
  # e1=(1,0),e2=(1/2,sqrt(3)/2); c=(7/4,sqrt(3)/4) satisfies original constraint; t=.55.
  a=(X(0),Y(0)); e1=(X(1),Y(0));e2=(X(.5),Y(math.sqrt(3)/2)); c=(X(1.75),Y(math.sqrt(3)/4)); t=(X(.55),Y(0))
  return svg(line(22,145,425,145)+line(*a,*e1,g)+line(*a,*e2,g)+line(*e2,*e1,g,'4 3')+line(*a,*c,o)+line(*t,*c,o,'4 3')+dot(*a,'O')+dot(*e1,'e₁')+dot(*e2,'e₂')+dot(*t,'te₁',o)+dot(*c,'c',o)+text(236,27,'一般可行构型')+text(211,89,'c−te₁'),'原始单位向量及一般c、t的构型（等比例坐标）')
 if key=='ap':
  body=''
  for k in range(1,8):
   x=20+(k-1)*57;body+=f'<rect x="{x}" y="42" width="48" height="46" rx="5" fill="#eaf3ee" stroke="{g}"/>'+text(x+12,61,'a'+str(k))+text(x+17,80,'2' if k==3 else '?')
  return svg(body+line(20,100,239,100,g)+line(20,94,20,106,g)+line(239,94,239,106,g)+text(109,118,'S₄')+line(20,136,410,136,o)+line(20,130,20,142,o)+line(410,130,410,142,o)+text(200,156,'S₇ = S₄（已知）'),'等差数列项与两个累计终点')
 if key=='sequence':
  return svg(''.join(f'<rect x="{35+65*i}" y="{112-6*v}" width="36" height="{6*v}" fill="#eaf3ee" stroke="{g}"/>'+text(39+65*i,130,'a'+str(i+1))+text(40+65*i,107-6*v,str(v)) for i,v in enumerate([7,12,15]))+text(242,70,'… 后续项')+line(30,142,214,142,o)+text(60,162,'S₃ = a₁+a₂+a₃'),'前三项示例与累计定义，未展示最优项')
 return ''
specs=load(R/'data/refactor/v29-openings.json')
def opening(s):
 return dict(visualRequired=s['mode']!='none',mode=s['mode'],objects=s['objects'],relations=s['relations'],target=s['target'],reason='题设对象及关系先于结论；'+s['cues'][1],answerHidden=True)
def scene_block(s):
 cues=''.join('<p>'+escape(x)+'</p>' for x in s['cues'])
 return '<div class="opening-layout">'+('<div class="opening-figure">'+scene(s['scene'])+'</div>' if s['scene']!='none' else '')+'<aside class="opening-cues"><strong>读题线索 · 已知与所求</strong>'+cues+'</aside></div>'
def mathml_convert(doc,pairs):
 count=0
 # Only exact author-specified spans; never infer arbitrary slash scope.
 pairs=sorted(pairs,key=lambda x:-len(x[0]))
 for el in list(doc.select('.inner p,.inner .step,.inner .model span,.inner .task')):
  for n in list(el.find_all(string=True,recursive=False)):
   st=str(n)
   if not any(a in st for a,_ in pairs):continue
   pat=re.compile('|'.join(re.escape(a) for a,_ in pairs))
   mapping=dict(pairs); at=0
   for mt in pat.finditer(st):
    if mt.start()>at:n.insert_before(NavigableString(st[at:mt.start()]))
    a=mt.group(); node=BeautifulSoup('<math xmlns="http://www.w3.org/1998/Math/MathML" aria-label="'+escape(a)+'">'+mapping[a]+'</math>','html.parser').math
    n.insert_before(node);count+=1;at=mt.end()
   if at:
    if at<len(st):n.insert_before(NavigableString(st[at:]))
    n.extract()
 return count
EXTRA_CSS=""" .opening-layout{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);align-items:start;gap:1.5cqw}.opening-figure{border:1px solid #d9e2e4;border-radius:6px;background:#fff;padding:.5cqw}.opening-figure svg{max-height:19cqw;width:100%;display:block}.opening-cues{font-size:1.65cqw;line-height:1.4;color:#4b6069;min-width:0}.opening-cues strong{display:block;color:#17664d;margin-bottom:.6cqw}.opening-cues p{font-size:inherit;line-height:inherit;margin:.3cqw 0}.opening-layout:not(:has(.opening-figure)){grid-template-columns:1fr}.slide math{font-size:1em}.toolbar{flex-wrap:wrap}.toolbar button{font-size:13px}.slide[data-opening=true] .inner{gap:1cqw}.slide[data-opening=true] .task{font-size:1.95cqw}.slide[data-opening=true] .source{font-size:1.2cqw}.slide[data-opening=true] .steps .step{font-size:1.65cqw}.model-navigation{display:flex;gap:.5cqw;flex-wrap:wrap}.model-navigation a{color:#17664d;font-size:1.5cqw}.slide .inner{min-width:0}.slide .step{overflow-wrap:anywhere}.slide .pending{visibility:hidden}.toolbar strong{max-width:100%;overflow-wrap:anywhere}.toolbar button{min-height:34px}.slide .inner>h2{margin:0} @media(max-width:700px) and (orientation:portrait){.toolbar strong{flex-basis:100%}.opening-layout{grid-template-columns:1fr}.opening-figure svg{max-height:43cqw}.opening-cues{font-size:3.8cqw}.slide[data-opening=true] .task{font-size:4.2cqw}.slide[data-opening=true] .source{font-size:3cqw}.slide[data-opening=true] .inner{gap:2.5cqw}.slide[data-opening=true] .steps .step{font-size:3.8cqw}.model-navigation a{font-size:3.5cqw}.toolbar button{min-height:40px}} @media print{.slide .pending{visibility:visible!important}}"""
def upgrade_shell(raw,identity):
 # Add exactly upstream runtime, replace old competing document keydown handler.
 css='\n'.join(read(S/'assets/components'/p) for p in ['ink.css','lesson-ui.css'])+EXTRA_CSS
 scripts='\n'.join(read(S/'assets/components'/p) for p in ['mathml.js','ink.js','shortcuts.js'])
 raw=raw.replace('</head>','<meta name="math-lesson-skill" content="'+SHA+'"><style>'+css+'</style></head>',1)
 start=raw.index("document.addEventListener('keydown',e=>{")
 end=raw.index("let start=null;",start)
 raw=raw[:start]+raw[end:]
 marker=raw.index("const slides=$$('.slide')")
 script_start=raw.rfind('<script',0,marker)
 script_end=raw.index('</script>',marker)
 tail=raw.rfind('})();',marker,script_end)
 assert script_start>=0 and tail>marker
 binding='MathLessonShortcuts.bind({ink:MathLessonInk.mount({id:'+json.dumps(identity)+'}),next,prev,fullscreen});\n'
 raw=raw[:tail]+binding+raw[tail:]
 raw=raw[:script_start]+'<script>'+scripts+'</script>'+raw[script_start:]
 assert 'MathLessonShortcuts.bind({ink:MathLessonInk.mount' in raw
 return raw
def static_upgrade(path,story,ex,s):
 raw=read(path); doc=BeautifulSoup(raw,'html.parser')
 first=doc.select_one('section.slide')
 first['data-opening']='true'
 prompt=first.select_one('.steps')
 prompt.insert_before(BeautifulSoup(scene_block(s),'html.parser'))
 # Earlier old visual groups can show derived conclusions before matching reveal.
 # Hide each summary strip until the corresponding page's last step.
 for sec in doc.select('section.slide'):
  steps=[int(e.get('data-step',1)) for e in sec.select('.step.reveal')]
  for item in sec.select('.model.reveal'):
   if steps:item['data-step']=str(max(steps))
 count=mathml_convert(doc,s['formula'])
 result=str(doc)
 story['version']='2.9';story['opening']=opening(s)
 story['slides'][0]['visual']='；'.join(s['objects'] or ['结构化原方程与命题'])
 story['slides'][0]['visualMode']='schematic' if s['mode']=='none' else s['mode']
 return upgrade_shell(result,ex['id']+'-v29'),count
def story_slide(i,title,question,reveals,role='lesson',visual='文字与结构化数学关系'):
 return dict(id='m'+str(i+1),title=title,goal=question,entry='首屏情境' if i==0 else '前页的数学结论',question=question,visual=visual,visualMode='schematic',reveal=reveals,exit=reveals[-1],teacher='先预测，再揭晓；要求说出适用条件。',dependencies=[] if i==0 else ['m'+str(i)],role=role)
def model_classroom(shell,m,catalog):
 # Reader retains its full interactive lab. Classroom adds source-first, progressive presentation.
 firstlink=next(x for x in m['links'] if x['target_type']=='exercise')
 ref=load(R/catalog[firstlink['target_id']]['exercise'])
 s=specs.get(ref['id'].replace('SH-SPRINT-',''),dict(mode='none',objects=[],relations=[],target='识别模型',cues=['阅读题设','先识别结构，再证明','不要预猜答案'],scene='none',formula=[]))
 slides=[];sections=[]
 def slide(title,question,steps,role='lesson',extra=''):
  i=len(slides);slides.append(story_slide(i,title,question,steps,role))
  stepshtml=''.join('<div class="step reveal" data-step="'+str(j+1)+'">'+escape(v)+'</div>' for j,v in enumerate(steps))
  sections.append('<section class="slide'+(' practice' if role=='practice' else '')+'" data-title="'+escape(title)+'" data-role="'+role+'"'+(' data-opening="true"' if i==0 else '')+'><div class="inner"><div class="eyebrow">'+escape(m['id'])+' / '+str(i+1)+'</div><h2>'+escape(title)+'</h2><p class="task">'+escape(question)+'</p>'+extra+'<div class="steps">'+stepshtml+'</div></div></section>')
 slide('先读一题','原题要求什么？哪些约束决定方法？',['先用自己的话复述已知与所求。','寻找可保留的结构；不要先套结论。'],extra='<p class="task qbody">'+escape(ref['problem'])+'</p>'+scene_block(s))
 slide('抽取核心结构','怎样用一个数学对象统一题面？',[m['core'],m['canonical']])
 for k in m['submodels']:
  slide(k['title'],'何时可以使用 '+k['id']+'，又何时失效？',[k['formula'],k['derivation'],'边界：'+k['boundary'],'反例：'+k['counterexample']])
 slide('解题决策链','在陌生题里怎样选择方法？',m['workflow'])
 for k in m['links']:
  t=k['target_id']; isex=k['target_type']=='exercise'
  title=catalog[t]['title'] if isex else load(R/'data/model-cases'/f'{t}.json')['title']
  # Two links may share a title; use submodel in the heading/question.
  slide('迁移 · '+k['submodel_id']+' · '+title,'本案例如何对应 '+k['submodel_id']+' 的条件？（'+t+'）',['关系：'+{'direct':'直接应用','analogy':'方法类比','contrast':'边界反例'}[k['relation']],k['mapping'],'保留条件：'+k['condition']])
 slide('独立迁移练习',m['practice']['problem'],m['practice']['hints']+['答案：'+m['practice']['answer'],'验算：'+m['practice']['check']],'practice')
 raw=re.sub(r'<title>.*?</title>','<title>'+escape(m['title'])+' · 课堂</title>',shell,count=1)
 raw=re.sub(r'<strong>Math Lessons · .*?</strong>','<strong>Math Lessons · '+escape(m['title'])+'</strong>',raw,count=1)
 raw=re.sub(r'<main id="stage">[\s\S]*?</main>','<main id="stage">'+''.join(sections)+'</main>',raw,count=1)
 doc=BeautifulSoup(raw,'html.parser');count=mathml_convert(doc,s['formula']);raw=upgrade_shell(str(doc),'MODEL-'+m['id']+'-v29')
 story=dict(version='2.9',title=m['title'],exercise_id='MODEL-'+m['id'],opening=opening(s),slides=slides)
 return raw,story,count
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def smoke(browser,path,story,shots):
 """Actual default, each reveal, pen mode, pointer stroke, directory, final practice, two views."""
 n=len(story['slides']); checks=0
 for w,h in [(1280,720),(390,844)]:
  page=browser.new_page(viewport={'width':w,'height':h}); errors=[]; requests=[]
  page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda req:requests.append(req.url) if req.url.startswith(('http://','https://')) else None)
  page.goto(path.as_uri());page.wait_for_selector('.slide:visible')
  assert page.locator('.slide').count()==n,(path,'count')
  assert page.locator('.slide:visible').count()==1
  first=page.locator('.slide').first;assert first.get_attribute('data-opening')=='true'
  if story['opening']['visualRequired']:assert first.locator('svg:visible').count(),(path,'opening svg')
  assert page.locator('.ml-ink-toggle').count()==1 and page.locator('.ml-key-help').count()==1
  assert first.locator('.reveal:not([aria-hidden="true"]), .step:not([aria-hidden="true"])').count()==0,(path,'opening leak')
  shots.mkdir(parents=True,exist_ok=True);page.screenshot(path=str(shots/f'first-{w}.png'))
  if w==1280:
   page.keyboard.press('r');assert page.locator('.ml-ink-toggle').get_attribute('data-mode')=='red'
   canvas=first.locator('canvas');box=canvas.bounding_box();assert box and box['width']>50
   page.mouse.move(box['x']+40,box['y']+40);page.mouse.down();page.mouse.move(box['x']+100,box['y']+60,steps=4);page.mouse.up()
   page.keyboard.press('Control+z');page.keyboard.press('Control+Shift+z');page.keyboard.press('p')
   assert page.locator('.ml-ink-toggle').get_attribute('data-mode')=='pointer'
  # test keyboard when next button focused, reveal groups and progress, no horizontal overflow.
  page.locator('#next').focus();page.keyboard.press('ArrowRight')
  for i in range(300):
   active=page.locator('.slide:visible')
   assert active.count()==1
   assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+2'),(path,w,'document overflow')
   # MathML structure and size for visible formulas.
   assert active.locator('math:visible').evaluate_all('(els)=>els.every(e=>e.namespaceURI==="http://www.w3.org/1998/Math/MathML"&&e.getBoundingClientRect().width>0)')
   if page.locator('#next').is_disabled():break
   page.locator('#next').evaluate('(el)=>el.click()');checks+=1
  else:raise AssertionError((path,'navigation did not terminate'))
  assert page.locator('.slide:visible').get_attribute('data-role')=='practice'
  page.screenshot(path=str(shots/f'practice-{w}.png'))
  # Fresh hash jump to final must not expose solution.
  page.goto(path.as_uri()+'#'+str(n));page.reload();page.wait_for_selector('.slide:visible')
  # teacher renderer may start at first on refresh; use actual directory when needed.
  if page.locator('.slide:visible').get_attribute('data-role')!='practice':
   toc=page.locator('#overviewBtn,#toc').first;toc.click();page.locator('#overview button,#directoryList button').last.click()
  assert page.locator('.slide:visible').get_attribute('data-role')=='practice'
  assert page.locator('.slide:visible .reveal:not([aria-hidden="true"]),.slide:visible .step:not([aria-hidden="true"])').count()==0,(path,'practice leak')
  assert not errors,(path,errors);assert not requests,(path,requests)
  page.close()
 return checks
def verify_story(path,story,htmlpath):
 subprocess.run(['node',str(S/'scripts/check_opening.cjs'),str(path)],check=True)
 # repository checker handles existing dynamic teacher decks.
 subprocess.run(['node',str(R/'tools/check_storyboard.cjs'),str(path),str(htmlpath),'--new-deck'],check=True)
def main():
 a=argparse.ArgumentParser();a.add_argument('--upstream',required=True);a.add_argument('--evidence',required=True);args=a.parse_args()
 up=Path(args.upstream).resolve();evidence=Path(args.evidence).resolve();evidence.mkdir(parents=True,exist_ok=True)
 assert subprocess.check_output(['git','-C',str(up),'rev-parse','HEAD'],text=True).strip()==SHA
 S.parent.mkdir(parents=True,exist_ok=True)
 files=[x for x in subprocess.check_output(['git','-C',str(up),'ls-files','-z']).decode().split('\0') if x]
 if S.exists():
  assert load(S.parent/'skill-lock.json')['commit']==SHA
  for p in files:assert sha(up/p)==sha(S/p),p
  print('RESUME: verified existing pinned skill',len(files),flush=True)
 else:
  for p in files:
   target=S/p;target.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(up/p,target);assert sha(up/p)==sha(target)
  dump(S.parent/'skill-lock.json',dict(name='math-html-lesson',version='2.9',commit=SHA,repository='1998x-stack/math-html-lesson',file_count=len(files)))
  commit([S,S.parent/'skill-lock.json'],'chore(skill): vendor pinned math-html-lesson v2.9 verbatim')
 catalog={x['id']:x for x in load(R/'data/lessons.json')}
 seed=git('show','d50407270012cb9406512728c393c0f7b4eb395e:'+catalog['SH-SPRINT-P01-Q11']['lesson'])
 report=[]
 with sync_playwright() as pw:
  browser=pw.chromium.launch()
  for id,row in catalog.items():
   path=R/row['lesson'];folder=path.parent;sp=folder/'storyboard.json';qap=folder/'qa.json';story=load(sp);ex=load(R/row['exercise'])
   rev=folder/'revision-v29.json'
   if rev.exists():
    old=load(rev);assert old['skill_commit']==SHA and old['current_sha256']==sha(path) and old['browser']['status']=='PASS'
    report.append(dict(id=id,kind='exercise',commit=git('log','-1','--format=%H','--',str(rev.relative_to(R))),steps=old['browser']['navigation_steps']))
    print('RESUME verified',id,flush=True);continue
   before=sha(path);previous=load(qap)
   if story.get('renderer') in ('math-sprint-v29','vector-extrema-v29'):
    # Already V2.9: keep the proven renderer/scene, add provenance metadata only.
    assert story['version']=='2.9' and story.get('opening') and 'MathLessonShortcuts.bind' in read(path)
    raw=read(path).replace('</head>','<meta name="math-lesson-skill" content="'+SHA+'"></head>',1)
    count=None; change='Retained V2.9 renderer and scene; provenance and full navigation smoke added.'
   else:
    s=specs[id.replace('SH-SPRINT-','')]
    raw,count=static_upgrade(path,story,ex,s);dump(sp,story)
    change='Source-specific default scene, explicit MathML spans, shared Ink 2.0 and keyboard router, delayed summary strips.'
   write(path,raw)
   verify_story(sp,story,path)
   checks=smoke(browser,path,story,evidence/id)
   revision=dict(exercise_id=id,skill_commit=SHA,prior_sha256=before,current_sha256=sha(path),author_change=change,mathml_explicit_replacements=count,opening=story['opening'],browser=dict(status='PASS',viewports=['1280x720','390x844'],navigation_steps=checks,screenshots='workflow artifact'),manual_math_review='NOT_RUN',manual_visual_review='NOT_RUN',remaining_mathml_review='NOT_RUN',source='existing repository exercise record; source PDF not reopened')
   dump(folder/'revision-v29.json',revision)
   # Preserve historical QA as nested evidence, not current certification; fingerprint changed.
   dump(qap,dict(exercise_id=id,skill_commit=SHA,status='draft',revision='2.9-refactor',artifact_sha256=sha(path),math={'status':'NOT_RUN','evidence':'Existing math ledger preserved; independent source/math review not performed.'},pedagogy={'status':'PASS','scope':'opening and final practice declaration; source-specific author design'},visual={'status':'NOT_RUN','evidence':'Screenshots captured; manual visual review not performed.'},engineering={'status':'PASS','scope':'two-view Chromium smoke, page/reveal navigation, pen/pointer/undo/redo, final practice default, no JS/network errors'},historical_qa=previous))
   commit([folder],f'refactor(lesson): V2.9 {id}')
   report.append(dict(id=id,kind='exercise',commit=git('rev-parse','HEAD'),steps=checks))
  # Build reference pages with one link to classroom, and individually commit each deck.
  for filename in ['model.html','model-v2.html']:
   p=R/'templates'/filename
   t=read(p).replace('<a href="../index.html">全部模型</a>','<a href="../index.html">全部模型</a><a href="classroom.html">逐页课堂版</a>')
   write(p,t)
  commit([R/'templates/model.html',R/'templates/model-v2.html'],'feat(models): link reference readers to progressive classroom editions')
  subprocess.run(['python','tools/build_models.py'],cwd=R,check=True)
  for row in load(R/'data/model-index.json'):
   id=row['id'];folder=R/'models'/id;m=load(R/'data/models'/f'{id}.json')
   raw,story,count=model_classroom(seed,m,catalog);path=folder/'classroom.html';sp=folder/'classroom-storyboard.json'
   write(path,raw);dump(sp,story);verify_story(sp,story,path)
   checks=smoke(browser,path,story,evidence/('MODEL-'+id))
   dump(folder/'classroom-qa.json',dict(model_id=id,skill_commit=SHA,status='draft',artifact_sha256=sha(path),mathml_explicit_replacements=count,math={'status':'NOT_RUN','evidence':'Existing model and cases preserved; independent review pending.'},pedagogy={'status':'PASS','scope':'source-first, separate submodels and final practice structural contract'},visual={'status':'NOT_RUN','evidence':'Screenshots captured but not manually reviewed.'},engineering={'status':'PASS','scope':'two viewport Chromium smoke','navigation_steps':checks},reader='index.html retains original interactive lab and full source links'))
   commit([folder],f'refactor(model): V2.9 classroom {id}')
   report.append(dict(id=id,kind='model',commit=git('rev-parse','HEAD'),steps=checks))
  browser.close()
 dump(R/'data/refactor/v29-report.json',dict(skill_commit=SHA,items=report,count=len(report),manual_math='NOT_RUN',manual_visual='NOT_RUN',source_pdf_review='NOT_RUN'))
 commit([R/'data/refactor/v29-report.json'],'docs: record individual V2.9 migration commits and browser evidence')
 print('MIGRATION COMPLETE',len(report),flush=True)
if __name__=='__main__':main()

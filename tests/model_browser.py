"""Browser smoke tests for actual file:// model pages; no external resources."""
from pathlib import Path
from playwright.sync_api import sync_playwright,expect
ROOT=Path(__file__).resolve().parents[1]
def run():
 with sync_playwright() as p:
  browser=p.chromium.launch(headless=True)
  for size in ((1280,720),(390,844)):
   page=browser.new_page(viewport={'width':size[0],'height':size[1]})
   errors=[];requests=[]
   page.on('pageerror',lambda e: errors.append(str(e)))
   page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http://','https://')) else None)
   for slug,title,initial,test_val,expected in [
    ('vector-unification','向量统一模型','x=1.5','0','PQ·QR=3.00'),
    ('quadratic-unification','二次型统一模型','h=3.5','4','最佳整数 n=4'),
    ('derivative-abstraction','导数抽象统一模型','m=1.50','1','不恒成立'),
    ('symmetry-invariance','对称性与不变量','n=8','5','互异值=3'),
    ('equivalence-elimination','等价转化与消元','c=2','0','合法解数=2'),
    ('parameter-critical','参数分离与临界状态','合法根数=1','0.25','合法根数=2'),
    ('discrete-recurrence','离散差分与递推','Sₙ=84','9','Sₙ=75'),
    ('construction-contradiction','构造法与反证法','整数候选','4','非整数，排除'),
    ('graph-feasible-region','数形结合与可行域','交点数=2','1','交点数=1'),
    ('extremal-boundary','极端原理与边界分析','下确界不可达','-0.5','最小值可达'),
   ]:
    page.goto((ROOT/'models'/slug/'index.html').as_uri())
    expect(page.get_by_role('heading',name=title,exact=True)).to_be_visible()
    param=page.locator('#param');out=page.locator('.lab .formula')
    expect(out).to_contain_text(initial)
    if slug=='quadratic-unification': expect(out).to_contain_text('最佳整数 n=3、4')
    param.evaluate("(el,v)=>{el.value=v;el.dispatchEvent(new Event('input',{bubbles:true}))}",test_val)
    expect(out).to_contain_text(expected)
    page.get_by_role('button',name='恢复初始值').click()
    expect(out).to_contain_text(initial)
    special={
     'symmetry-invariance':[('1','互异值=1'),('12','互异值=7')],
     'equivalence-elimination':[('0','合法解数=2'),('12','合法解数=1')],
     'parameter-critical':[('-1','合法根数=0'),('0','合法根数=1'),('1','合法根数=1'),('2','合法根数=0')],
     'discrete-recurrence':[('4','aₙ=16'),('7','Sₙ=84'),('8','Sₙ=84'),('12','Sₙ=-26')],
     'construction-contradiction':[('3','整数候选'),('6','非整数，排除')],
     'graph-feasible-region':[('-1','交点数=1'),('1.5','交点数=0'),('0','交点数=2')],
     'extremal-boundary':[('0','下确界不可达'),('1.5','下确界=2.25'),('-1.5','最小值可达')]
    }
    for value,expected_text in special.get(slug,[]):
     param.evaluate("(el,v)=>{el.value=v;el.dispatchEvent(new Event('input',{bubbles:true}))}",value)
     expect(out).to_contain_text(expected_text)
    for value in (param.get_attribute('min'),param.get_attribute('max')):
     param.evaluate("(el,v)=>{el.value=v;el.dispatchEvent(new Event('input',{bubbles:true}))}",value)
     assert 'NaN' not in out.inner_text() and 'Infinity' not in out.inner_text()
    practice=page.get_by_text('查看答案与验算',exact=True)
    assert not practice.locator('..').evaluate('(e)=>e.open')
    practice.click()
    assert practice.locator('..').evaluate('(e)=>e.open')
    assert page.evaluate('document.documentElement.scrollWidth<=window.innerWidth+1'),slug
   page.goto((ROOT/'models'/'index.html').as_uri())
   assert page.locator('#grid article').count()>=10
   page.goto((ROOT/'index.html').as_uri())
   expect(page.get_by_role('link',name='02 数学思想与模型')).to_be_visible()
   assert not errors,errors
   assert not requests,requests
   page.close()
  browser.close()
 print('10 model labs × 2 viewports, navigation, reset, boundary controls, practice disclosure, no runtime errors or network requests')
if __name__=='__main__':
 run()
 from vector_lesson_browser import run as vector_lesson_run
 vector_lesson_run()

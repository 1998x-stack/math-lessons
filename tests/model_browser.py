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
    ('derivative-abstraction','导数抽象统一模型','m=1.50','1','不恒成立')]:
    page.goto((ROOT/'models'/slug/'index.html').as_uri())
    expect(page.get_by_role('heading',name=title,exact=True)).to_be_visible()
    param=page.locator('#param');out=page.locator('.lab .formula')
    expect(out).to_contain_text(initial)
    if slug=='quadratic-unification': expect(out).to_contain_text('最佳整数 n=3、4')
    param.evaluate("(el,v)=>{el.value=v;el.dispatchEvent(new Event('input',{bubbles:true}))}",test_val)
    expect(out).to_contain_text(expected)
    page.get_by_role('button',name='恢复初始值').click()
    expect(out).to_contain_text(initial)
    for value in (param.get_attribute('min'),param.get_attribute('max')):
     param.evaluate("(el,v)=>{el.value=v;el.dispatchEvent(new Event('input',{bubbles:true}))}",value)
     assert 'NaN' not in out.inner_text() and 'Infinity' not in out.inner_text()
    practice=page.get_by_text('查看答案与验算',exact=True)
    assert not practice.locator('..').evaluate('(e)=>e.open')
    practice.click()
    assert practice.locator('..').evaluate('(e)=>e.open')
    assert page.evaluate('document.documentElement.scrollWidth<=window.innerWidth+1'),slug
   page.goto((ROOT/'models'/'index.html').as_uri())
   assert page.locator('#grid article').count()>=3
   page.goto((ROOT/'index.html').as_uri())
   expect(page.get_by_role('link',name='02 数学思想与模型')).to_be_visible()
   assert not errors,errors
   assert not requests,requests
   page.close()
  browser.close()
 print('3 model labs × 2 viewports, navigation, reset, boundary controls, practice disclosure, no runtime errors or network requests')
if __name__=='__main__': run()

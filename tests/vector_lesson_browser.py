"""Browser regression for the standalone vector lesson; actual file navigation."""
from pathlib import Path
from playwright.sync_api import sync_playwright, expect
ROOT=Path(__file__).resolve().parents[1]
def run():
 with sync_playwright() as p:
  browser=p.chromium.launch(headless=True)
  for w,h in [(1280,720),(1920,1080),(1024,768),(390,844),(844,390)]:
   page=browser.new_page(viewport={"width":w,"height":h})
   errors=[]; requests=[]
   page.on("pageerror",lambda e:errors.append(str(e)))
   page.on("request",lambda r:requests.append(r.url) if r.url.startswith(("http://","https://")) else None)
   page.goto((ROOT/"lessons/senior/CHAT-VECTOR-EXTREMA-Q11"/"lesson.html").as_uri())
   assert page.locator(".slide").count()==30
   slide=page.locator(".slide:not([hidden])")
   expect(slide).to_have_attribute("data-opening","true")
   expect(slide.locator("[data-opening-scene] svg")).to_be_visible()
   expect(slide.locator(".intro")).to_contain_text("棱长为 1 的正四面体")
   assert slide.locator("math").count()>0
   assert slide.locator(".reveal:not(.pending)").count()==0
   assert page.locator(".ml-ink-canvas").count()==30
   page.locator("#next").click()
   page.keyboard.press("ArrowRight")
   expect(page.locator("#counter")).to_contain_text("2 / 30")
   page.locator("#overviewBtn").click()
   page.locator("#overview button").nth(7).click()
   slider=slide.locator("input[type=range]").first
   slider.focus()
   value=slider.input_value()
   page.keyboard.press("ArrowRight")
   assert slider.input_value()!=value
   page.keyboard.press("r")
   expect(page.locator(".ml-ink-toggle")).to_have_attribute("data-mode","red")
   page.keyboard.press("p")
   expect(page.locator(".ml-ink-toggle")).to_have_attribute("data-mode","pointer")
   page.keyboard.press("PageDown")
   expect(slide.locator(".reveal:not(.pending)").first).to_be_visible()
   page.locator("#restart").click()
   # Every reveal, including reverse. Avoid screenshot-based claims in automated checks.
   steps=0
   while not page.locator("#next").is_disabled():
    assert page.evaluate("document.documentElement.scrollWidth<=window.innerWidth+1")
    assert slide.locator("svg").count()>=1
    assert slide.locator("math").evaluate_all("(els)=>els.every(e=>e.namespaceURI==='http://www.w3.org/1998/Math/MathML')")
    page.locator("#next").click()
    steps+=1
    assert steps<150
   expect(slide).to_have_attribute("data-role","practice")
   assert slide.locator(".reveal.pending").count()==0
   while not page.locator("#prev").is_disabled():
    page.locator("#prev").click()
   expect(page.locator("#counter")).to_contain_text("1 / 30")
   page.locator("#overviewBtn").click()
   page.locator("#overview button").nth(29).click()
   assert slide.locator(".reveal:not(.pending)").count()==0
   assert not errors,errors
   assert not requests,requests
   page.close()
  browser.close()
 print("vector lesson: 30 slides, five viewports, forward/reverse, focus-aware controls, MathML namespaces, final practice; no HTTP requests")
if __name__=="__main__":run()

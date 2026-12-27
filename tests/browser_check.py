"""Usage: python tests/browser_check.py BASE_URL [chromium_path]. Requires playwright."""
from playwright.sync_api import sync_playwright
from pathlib import Path
import sys,json
Path(__file__).resolve().parents[2].joinpath('work').mkdir(exist_ok=True)
base=sys.argv[1] if len(sys.argv)>1 else 'http://127.0.0.1:8765/software-maintenance-wiki/'
exe=sys.argv[2] if len(sys.argv)>2 else None
checks=[];errors=[];root=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
 b=p.chromium.launch(headless=True,**({'executable_path':exe} if exe else {}));page=b.new_page(viewport={'width':1440,'height':1000});page.on('pageerror',lambda e:errors.append(str(e)))
 for mode in ['debt','migration','evolution','availability','coupling','refactoring','process','slice','review','carbon']:
  page.goto(base+'tutorials/'+mode+'/',wait_until='networkidle');lab=page.locator('maintenance-lab');lab.locator('.lab-output').wait_for();assert lab.locator('.lab-output').inner_text();lab.locator('[data-act=step]').click();assert 'Step 1 ' in lab.locator('.lab-status').inner_text();lab.locator('[data-act=play]').click();page.wait_for_timeout(750);lab.locator('[data-act=pause]').click();v=lab.locator('.lab-status').inner_text();page.wait_for_timeout(750);assert v==lab.locator('.lab-status').inner_text();lab.locator('[data-act=replay]').click();page.wait_for_timeout(750);lab.locator('[data-act=pause]').click();lab.locator('[data-act=reset]').click();assert 'Step 0 ' in lab.locator('.lab-status').inner_text();checks.append(mode+' step/play/pause/replay/reset')
  if mode=='debt':
   for _ in range(8):lab.locator('[data-act=step]').click()
   assert 'net benefit 2 h' in lab.locator('.lab-output').inner_text();checks.append('Debt break-even numeric result')
  if mode=='availability':assert '99%' in lab.locator('.lab-output').inner_text();checks.append('Availability 99%')
  if mode=='coupling':
   assert 'I=0.2, A=0.75, D=0.05' in lab.locator('.lab-output').inner_text();lab.locator('[name=ca]').fill('0');lab.locator('[name=ce]').fill('0');assert 'undefined' in lab.locator('.lab-output').inner_text();checks.append('Coupling numeric and zero denominator')
  if mode=='carbon':assert 'SCI 0.7 ' in lab.locator('.lab-output').inner_text();checks.append('SCI numeric result')
  if mode=='process':
   lab.locator('[name=testpass]').fill('0')
   for _ in range(10):lab.locator('[data-act=step]').click()
   assert 'Release blocked' in lab.locator('.lab-output').inner_text();checks.append('Failed validation blocks release')
  if mode=='slice':
   lab.locator('[name=target]').fill('1');lab.locator('[data-act=step]').click();assert 'label, currency' in lab.locator('.lab-output').inner_text();checks.append('Backward slice criterion')
 page.goto(base+'quizzes/',wait_until='networkidle');assert page.locator('course-quiz form').count()==12
 page.locator('course-quiz').first.locator('input').first.check();page.locator('course-quiz').first.locator('[type=submit]').click();assert page.locator('course-quiz').first.locator('.feedback').inner_text();checks.append('12 quizzes loaded and feedback works')
 page.locator('numeric-check input').fill('99');page.locator('numeric-check button').click();assert 'Correct' in page.locator('numeric-check .feedback').inner_text()
 for i,v in enumerate(['corrective','adaptive','perfective','preventive']):page.locator(f'matching-check [name=m{i}]').select_option(v)
 page.locator('matching-check button').click();assert '4/4 correct' in page.locator('matching-check .feedback').inner_text();page.locator('true-false-check [value=f]').check();page.locator('true-false-check button').click();assert 'Correct' in page.locator('true-false-check .feedback').inner_text();checks.append('Numerical/matching/true-false assessments')
 page.goto(base+'graph/',wait_until='networkidle');assert page.locator('course-graph svg').count()==1;page.locator('course-graph input').fill('coupling');assert page.locator('course-graph select option').count()>=1;page.locator('course-graph select').select_option('coupling');page.locator('course-graph svg a').first.click();assert '/concepts/coupling/' in page.url;checks.append('Knowledge graph search and navigation at project base path')
 page.goto(base+'lectures/lecture-01/',wait_until='networkidle');page.locator('course-progress button').click();page.reload(wait_until='networkidle');assert 'Mark incomplete' in page.locator('course-progress').inner_text();checks.append('Local progress persists on reload')
 page.locator('figure img').scroll_into_view_if_needed();page.wait_for_timeout(300);assert page.locator('figure img').evaluate('(img)=>img.complete && img.naturalWidth > 0');checks.append('Source figure loaded');checks.append('Math rendered: '+str(page.locator('mjx-container').count()>0))
 page.goto(base+'tutorials/process/',wait_until='networkidle');checks.append('Mermaid rendered: '+str(page.locator('.mermaid svg').count()>0))
 page.goto(base,wait_until='networkidle');page.screenshot(path=str(root.parent/'work/desktop.png'),full_page=True)
 page.locator('label[for="__search"]').first.click();page.locator('input[data-md-component="search-query"]').fill('technical debt');page.wait_for_timeout(900);assert page.locator('[data-md-component="search-result"]').inner_text();checks.append('Search returns content')
 page.set_viewport_size({'width':390,'height':844});page.goto(base,wait_until='networkidle');assert page.evaluate('document.documentElement.scrollWidth <= window.innerWidth');page.screenshot(path=str(root.parent/'work/mobile.png'),full_page=True);checks.append('390px homepage no horizontal overflow')
 page.goto(base+'tutorials/coupling/',wait_until='networkidle');assert page.evaluate('document.documentElement.scrollWidth <= window.innerWidth');checks.append('390px lab no horizontal overflow');page.screenshot(path=str(root.parent/'work/lab-mobile.png'),full_page=True)
 page.locator('label[for="__palette_1"]').click();assert page.locator('body').get_attribute('data-md-color-scheme')=='slate';checks.append('Dark theme switches');b.close()
report={'checks':checks,'page_errors':errors,'browser':'Chromium','base_path':base};(root/'browser-results.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2));assert not errors

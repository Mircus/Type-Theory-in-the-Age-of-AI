from playwright.sync_api import sync_playwright
import pathlib,os
with sync_playwright() as play:
 b=play.chromium.launch(executable_path=os.environ.get('CHROMIUM'))
 for width in [1280,390]:
  p=b.new_page(viewport={'width':width,'height':890},offline=True)
  errors=[]
  p.on("pageerror",lambda error: errors.append(str(error)))
  p.goto(pathlib.Path('workshop.html').resolve().as_uri())
  def txt():return p.locator('#result').text_content()
  def pick(id,value):p.locator('#'+id).select_option(label=value)
  def op(name):p.locator('[data-op="'+name+'"]').click()
  for i in range(1,8):
   p.locator('nav a').nth(i-1).click()
   if i==7: p.wait_for_function('()=>document.querySelector("#pages").textContent.startsWith("Model studio")')
   else: p.wait_for_function('()=>document.querySelector("#pages").textContent.startsWith("Lab 0'+str(i)+'")',timeout=3500)
   print(width,i,txt(),errors,flush=True)
   assert p.evaluate('document.body.scrollWidth<=innerWidth')
   if i==1:
    assert 'preserves' in txt()
    pick('g','Identity')
    assert 'does not preserve' in txt()
   if i==2:
    assert '36 sections' in txt()
    op('empty')
    assert '0 sections' in txt()
   if i==3:
    assert 'disagree' in txt()
    pick('w','Identity')
    assert 'agree on both' in txt() and 'costs 0' in txt()
   if i==4:
    op('minus');assert '-1' in txt() and 'bit 1' in txt()
    op('example');assert 'number 1' in txt()
    op('reset');assert 'number 0' in txt()
   if i==5:
    op('search');assert 'Counterexample' in txt()
    p.locator('#ys').fill('x');assert 'ten digits' in txt()
    p.locator('#ys').fill('001');assert 'valid sort' in txt()
   if i==6:
    assert 'Every pair' in txt()
    pick('C','?');assert '1 completion.' in txt()
    op('free');assert '3 completions.' in txt()
   if i==7:
    assert 'F(3) = 0.00' in txt()
    pick('match','Align by swapping')
    assert 'F(3) = 3.00' in txt()
    pick('match','Use slot numbers')
    p.locator('#mix').fill('25')
    assert 'F(3) = 1.50' in txt()
   for a in p.locator('aside a[download]').all():
    assert pathlib.Path(a.get_attribute('href')).is_file()
   p.locator('summary').click()
   assert p.locator('#why').is_visible()
  assert errors==[],errors
  p.close()
 b.close()

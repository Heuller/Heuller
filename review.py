import shutil
for i,k in enumerate(['before','after']):shutil.copy(f'shots/{i}.png',f'site/aw-{k}.png')
for w in [390,1366,320]:
 t=b.new_page(viewport={'width':w,'height':880},reduced_motion='reduce')
 errors=[]
 t.on('pageerror',lambda e: errors.append(str(e)))
 t.goto('http://localhost:8123/site/aw2.html')
 t.evaluate('document.fonts.ready')
 t.set_default_timeout(3500)
 if w==1366:t.locator('#gallery').screenshot(path='shots/grid.png')
 for k in 'ABCD':
  t.locator('#tabs button').nth('ABCD'.index(k)).click()
  for theme in [0,1]:
   if theme:t.locator('.theme').click()
   assert t.evaluate('document.documentElement.scrollWidth<=innerWidth'),(k,w)
   if w!=320:
    for name in ['home','open','demo']:
     t.locator('#'+name).screenshot(path=f'shots/{w}-{k}-{theme}-{name}.jpg',quality=82)
   t.locator('.switch').nth(theme).click()
   t.wait_for_function('document.querySelector(".crop img").naturalWidth>0')
   if theme:t.locator('.theme').click()
  print(k,w,errors)
 assert not errors
 t.close()
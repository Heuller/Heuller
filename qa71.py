import urllib.request,hashlib,time
from concurrent.futures import ThreadPoolExecutor
from playwright.sync_api import sync_playwright
base="https://heuller.vercel.app/"
manifest={"atelie-motion.js":"bf370751bc87bb7f74c6599b5671f84d175f59f905b0c5e6fdcbd73b6555f371","atelie.html":"2a65af882534d0dd5ddbd2aa12c5516cd0d853d66f8288634a9adee64be7e869","atelie.svg":"58f166308f0605cf2882a467bd5552367b02bd166e27c3ffd7c0e963bea51f11","atlas.html":"ba0a17572a90b842554fc45cd80b4148eaef3b497a98a3958554734e5b8206b4","atlas.svg":"f355e6e362bdf96cb7b393a7f792717dbcd278215eb119f97d16095141f671db","braghin-interface.webp":"168a647d889cd6503d380c318f9115790447525f7a6eaf17c4792ab99cdbbc35","braghin.html":"f1fa87e447866ded47e7174af3cab83e7858d06dc828aa953a6237e47c3b5ee9","braghin.svg":"7a619ae71b77e8f944e7de04f2c5a41501c796a787c5450a65f6e2e845886cb4","camadas.svg":"8a26a8c8163afa7bff2cddf19e3c1880da0e8b8ba647c949d5ff20926d49a52b","contato.css":"9332c66f23d1536da781f65e7a62a8b4b572373c3ca9fd5d8504fcaccb699526","contato.html":"6092d81654526f24fbe6f5f36b0ae2137b0b2fce05dcf10ab3c7caa37efc6ace","contato.js":"599b67b837025f7299befcb0ff2f46a21f69ae457056a8b9716e12127eec9623","correio.js":"eff15ab11b5d640daf7151f9fa3de2a36f00e656e4785257985927a4dbc7e484","correio.svg":"2d85fd13024b94f8029b09b04b784814b11b10440deaf559d3f7ee2e72035afa","corte.svg":"edacf1cd511c8884824570431c0a98c4d0179c6fd072f727be1a842c26910b21","envelope.svg":"3614ebf2cbd240b1bcc4f5d7f0a116379bdd42179334dffa6c4e7bc7202fd1a9","estudos.css":"f92309a058c8fc0bced2f5206d3a2261d7e610026a0a528ba88cc762fbd23b5e","exposicao.js":"3503a857dd2de18bbf31347b1f4802db213265bcd5dd561e225d63e21ee61066","flor.js":"1b309127c749fc6ee9dcc6ba74dd3c55e3b7ac1741fcd16d4efaf9335b123328","flor.svg":"bbd81c7cc2b916bdfef48839b33ad59d1d97365c96ec906a87e12dbde83e2c6e","fonts/OFL":"6fbd040a29c2037a765dfb9f2561e9965b5c95c6dcb5dce516089d63d5f17af7","fonts/anton/OFL":"9267baca92b7a7ce9db6dd9e6cc32c9fe3ddf1ac96e421d5f87c5746b9089d6a","fonts/anton/anton.woff2":"d0fa07ff63dd60cbc0e2f58e29c802dca2a5ae0276c999f59c6111ab7bbaec3b","fonts/dm-sans.woff2":"9fea608a947e67020c33cad9a6fe3d60c54119dfb8cff87768a8117a15ed7543","fonts/instrument/OFL":"b6106a757902d2d412e09d94dc4a226fe3da80485208a98003969f1b8b6b1d74","fonts/instrument/instrument.woff2":"5eb09b5ac0e28b67c2f041c8ba6d244604ca0c0980d65912ab2d47fed84ddc31","fonts/instrument/italic.woff2":"5a51946dfffa82972bc98745359c46761515641fda557c25116459a9f83da4a7","fpb-lab.js":"abb69437913a2c35b728dfed5a7488958d40d5802c660af806d3fed74d571133","fpb-laboratorio.html":"0fc9673ab82c2220b409f3461dbf46ebc406c3433fd8386433d6fce56f43767d","fpb-motion.js":"1bb4d6dd464f97925c4b8a107cf9603d9f8af5df59a8b061fa53e9a276432226","fpb-player.js":"7a6db8de405c2f8f89c4656e2c09bc579122466a37d617bf0c7e887d7f0541dc","fpb-re2.css":"60f550a68b572919f25840e2ad51c2952b629f12292b7ffe209f042d461fede1","fpb-scene.js":"632cd3f928177b29327f08223dbc1e4b0612109f6ee5d67fa738c469e67c3639","fpb.css":"6fc2ccdffd87b6f7e44d52cb0617874fab1814eda0e58ab28d04966a7b00b4e9","fpb.html":"86dbbc6cb554261bd1d6208361acec235cca3d64173a863fb2aa90182aecb1a0","fpb.svg":"4678b128c94b20de5686664dead29033e24eb63a52862aa17a5074f20284c3b8","gabi.html":"316b3ca3d0bf317f022033988bc165d63020647ba22248b7935c749a67cda757","gabi.svg":"922c3bb7820f45baeb2f19d14e6ab9e84f3b6ac6450b6c9f9c3f41f64bda00a9","gravuras.css":"9dafbc4aa488191f47f8c700cc44b58e19f35ea4fbdf4dee3c3f7564c8a59410","gravuras.html":"2751d6794537a734a8d8222810021a3d1cc11e96352d0329e59b02b35ed7a5d8","gravuras.js":"2d9ba107c4661d6084ce33e4f5241a96cb7d6553b557d918f18186f49da503cc","hd-motion.js":"45975adf24c4348cac156da3f4d6733965ab19b99da37489b168ff5a8eea7ab1","humanidades.html":"e1b1fd7e593ad768330e69df0692e5aa4a6472795ce46cec38bd22a143459cdf","humanidades.svg":"f8fac8fc27b844dde06dce3b0543ec4b0e4dd1d551c63dcd1ebfcd0dfc30dda3","index.html":"ace39d84e04ce177e0c84e4b29424f035e1028d9db1255af5c81e0b4e099b0cc","inside.css":"180fc19787fbbb98c7769995bf2d2cd0394bab26610b4e487e52b885dc9eac06","inside.js":"675537b67e5f4b52e673fdb9433cc6472b5154085cfb0f5eb72c06a7cd2a9769","intervalo.svg":"6b1ee9703bec0854aa8edda51bc6cc68edd5f75838eb3be35ad7658438ac4adc","jackeline-desktop.webp":"4c01dfbc0f07cfa474d85f2532f1d251b517b9a661f2f7920e65b23056254dd9","jackeline.html":"18fb58bb78fe280b54dba2e9b9b0a3b97c0f5593b0bb1b473ad5d8cd93e0004d","jackeline.svg":"351b062a37eb51403ca4c0e6d201e5bec9ecff254724db0f4415589cefbe9c78","maracuja.svg":"843709bdde1bc4a298d0d3aacef889df3aea2488d4bf94ceeaab65c023212ea2","marca.svg":"aa5a8315c1b7fb8038e11f4ab8596d2a5b128717c01689687e59a121b5abec99","narrativa.css":"37703f88ee0a393d985859ae982e3a50a987fa1219ce41230e68e3e0d50b4a4c","narrativa.js":"c5b3eeb04ab61860c28289f7136899beea4448af33ba39b732df0e6e4554343e","noite.css":"08b710bc637c4c9345b5152f8ea2029a885a18a6d2fa3edef3a968ccf7c089f3","noite.js":"edbd95260369af897fdd7a2696ac331dc66fa845038dab57c0c516f2bfc18d37","nucleo.css":"4aae08cdcdff9cd55bc83ebbd08dd69e082a99a9b0c5a6c96d26d235ab76f84e","oficina-geometrica.svg":"30e0555d5b574e0bcfde95b9021d3479be5e82a43597711007bf267b43afa981","oficina-mesa.css":"5d3a116e67c6b915cd7ff04020a43a2f30fc4635e1c21e8df54a8cb4c344bff4","oficina-movimento.js":"9ab01e8fcd94ce52f461b633cbc5419b215a5a3587b0f2657dbe6833c9db57f9","oficina-paladar.svg":"b754dcf38266100ba89ad5841b57974ab5820c445cface9f2fdbac4ecba5c61c","oficina.css":"eed41da77cff62d94c9bcd3d8c3b04625622d5901db9d689267e1cc726558244","oficina.html":"e56247859f9cfae205f428701fb002d63833b7811a1436b9dc060386e2d815ec","percurso.css":"87039ba259dcbe7956a82f78d8c2a4b5a42b6976d4b31e59f41b5f717db9876c","pratica.css":"120e5ba6486bde54a7167e22331453219445419356d4330fe16e3a3428d79a55","prisma-lab.js":"892ba445b1ff86f771ee10447a2b5752e2de207373f2851df07817fd1fe8e200","prisma-laboratorio.html":"39a60505589f09215de24c871f2a90c9857d4b967bc31eb2875265bdb075ab20","prisma-motion.js":"9d140a052ad5d1a05e1e24ce176bbeb8d61e79e1ecaf6343c00bcf93bbbf2b75","prisma-scene.js":"73b13e53beaebe7d2a94d53a055a28e2a4106ce353ae0973bac73225bc1ac1cd","prisma.css":"852230204b80591491643ea153138951c8232b3b3ff3a25138e107af9a5eaf4d","prisma.html":"ecbc461ed5658efdbd1710cf04d8836fa27bdcd2275fd8544a773690a0b7e65b","prisma.svg":"d375383db2d4a6a53be4153dc22b514ab58b87f84742ba3accbb69cb4dae0557","servicos.html":"1426a91acfd604c754043ce575cba6d45e31ad8f155bb46bc60f192885d264a2","sobre.html":"dbef283d75c9cbfa2aa5d867d26358f9a36ab6340c9861f6e4de1819eda5904d","style.css":"6fd59225a1a5865004c1fbea0ed2a25fe598cdf377302855b94e4806611cb2c0","tintas.css":"feadf3f71acc03dfb4aedea8fa50e21b725bcff3c87147561e439de893e830ff","torta-frutas.webp":"8bc093cd3432c73c381e42134dddbeebd3015ab67d08925de5759a30e1c7bbc0","ui.js":"31bcd080e2db493c58d811de98eedd3dcf57a6fc6a95fb5cbe18281ef795f215","voo.svg":"436d5e76b54713ac50a36110d68801ef4769b0fbf76b9e86bc8736e7699a4294"}
def validate(f):
 for i in range(3):
  try:
   with urllib.request.urlopen(base+f,timeout=18) as r:
    data=r.read()
    assert r.status==200 and hashlib.sha256(data).hexdigest()==manifest[f or "index.html"],f
    if not f or f.endswith(".html"):assert b'noindex,nofollow' in data,f
   return
  except Exception:
   if i==2:raise
   time.sleep(2)
validate("")
with ThreadPoolExecutor(5) as pool:list(pool.map(validate,sorted(manifest,key=lambda f:not f.endswith('.html'))))
print("HTTP 200 + SHA256 for root and 80 assets; noindex,nofollow on all pages")
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='chrome',args=['--no-sandbox'])
 for w,h in [(390,844),(1366,900)]:
  for dark in [False,True]:
   p=b.new_page(viewport=dict(width=w,height=h),color_scheme='dark' if dark else 'light',has_touch=w<800,is_mobile=w<800,reduced_motion='reduce' if dark else 'no-preference')
   p.set_default_timeout(16000)
   e=[]
   p.on('pageerror',lambda x:e.append(str(x)))
   def check():
    p.evaluate('document.fonts.ready')
    assert p.evaluate('document.documentElement.scrollWidth<=innerWidth'),(w,p.url)
   def go(n):
    p.goto(base+n)
    check()
   go('index.html')
   p.locator('.plate-link[href$="#floracao"]').click()
   p.wait_for_url('**/gravuras.html#floracao')
   check()
   l=p.locator('#floracao .button')
   assert l.bounding_box()['width']<=w
   l.click()
   p.wait_for_url('**/index.html#topo')
   go('gabi.html')
   for i in [1,0]:
    a=p.locator('.am-switch button').nth(i)
    a.click()
    assert a.get_attribute('aria-pressed')=='true'
    check()
   go('prisma-laboratorio.html?via=indice#decisao-interativa')
   p.wait_for_timeout(450)
   note=p.locator('#demo-limites')
   print(w,dark,note.bounding_box()['y'],e,flush=True)
   assert note.is_visible() and note.bounding_box()['y'] < p.locator('#decision-controls').bounding_box()['y']
   if w==390 and not dark:p.screenshot(path='../lab71.png')
   titles=set()
   for a in p.locator('.decision-demo .pattern-choice').all():
    a.click()
    for j in range(3):
     p.locator('.intent-options label').nth(j).click()
     titles.add(p.locator('#decision-title').inner_text())
     check()
   assert len(titles)==9 and not e,(titles,e)
   p.close()
 print("OK")

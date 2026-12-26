"""AC6 · runs on an active Playwright sync page. No external submissions."""
from urllib.parse import urlparse, parse_qs
def test(p, base):
    p.set_default_timeout(3000)
    result={}
    areas=['','sites','direcao','arquitetura','ia','editorial','audiovisual','outro']
    names=['Ainda estou descobrindo','Sites e experiências digitais','Direção criativa','Arquitetura da informação','Inteligência artificial aplicada','Conteúdo e projetos editoriais','Imagens e animações','Outro assunto']
    samples=['Minha equipe perde tempo procurando documentos. Quero entender o que podemos melhorar.',
             'Dou aulas e presto consultoria. Quero apresentar as duas atividades no mesmo site.',
             'Já tenho uma marca e quero definir a aparência das minhas apresentações e publicações.',
             'Temos dez anos de boletins. Precisamos abrir vários arquivos para encontrar um assunto.',
             'Quero testar uma forma de localizar as fontes usadas nos relatórios da equipe.',
             'Preciso de um modelo de apresentação que minha equipe possa atualizar a cada reunião.',
             'Quero mostrar no meu site como as peças de um produto se encaixam.',
             'Gostaria de conversar sobre…']
    wa='https://wa.me/'+''.join(c for c in __import__('re').search(r'id="number">([^<]+)',__import__('urllib.request',fromlist=['urlopen']).urlopen(base+'contato.html').read().decode())[1] if c.isdigit())
    ig=__import__('re').search(r'id="instagram" href="([^"]+)',__import__('urllib.request',fromlist=['urlopen']).urlopen(base+'contato.html').read().decode())[1]
    goal='Ação fictícia, café & pão.'
    submit='#brief [type=submit]'
    L=p.locator
    def check(name,fn):
        try:
            result[name]=fn() or 'OK'
        except Exception as e:
            import traceback
            result[name]='ERRO '+traceback.format_exc(limit=1).splitlines()[-1][:90]+' '+str(e)[:180]+' L'+str(traceback.extract_tb(e.__traceback__)[-1].lineno)
    def load(path='contato.html'):
        p.goto(base+path,wait_until='domcontentloaded',timeout=3000)
    def assert_channels(q):
        for s,h in [('#whatsapp',wa),('#instagram',ig)]:
            el=q.locator(s)
            assert el.count()==1 and el.is_visible() and el.get_attribute('href').rstrip('/')==h.rstrip('/'),s
    def area_flow(i):
        k=areas[i]
        load('servicos.html')
        assert L('details[id]').evaluate_all('(els)=>els.map(x=>x.id)')==areas[1:-1], 'ordem'
        item=L('#'+k)
        assert not item.evaluate('d=>d.open')
        item.locator('summary').focus()
        p.keyboard.press('Enter')
        item.locator('.scope').wait_for(state='visible')
        assert names[i] in item.locator('summary').text_content(),names[i]
        assert item.locator('dd').count()>=2 and item.locator('.evidence a').count()>=1, 'entregas/exemplos'
        assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+1'), 'overflow'
        item.locator('a[href="contato.html?area='+k+'"]').click()
        p.wait_for_url('**/contato.html?area='+k,wait_until='domcontentloaded')
        assert L('#area').input_value()==k
        assert names[i] in L('.correspondence .lead').text_content()
        assert L('#goal').get_attribute('placeholder')==samples[i],L('#goal').get_attribute('placeholder')
        assert L('footer a[href$="servicos.html#'+k+'"]').count()==1,'retorno'
    for i in range(1,7): check('servico_'+areas[i],lambda i=i:area_flow(i))
    def channels():
        load('contato.html?area=invalid')
        assert L('#area').input_value()==''
        assert L('footer a[href="servicos.html"]').count()==1
        assert_channels(p)
        assert L('#area option').all_text_contents()==names
        assert L('#area option').evaluate_all('es=>es.map(e=>e.value)')==areas
    check('canais_ordem_invalida',channels)
    def option(i):
        load()
        L('#area').select_option(areas[i])
        assert L('#goal').input_value()==''
        assert L('#goal').get_attribute('placeholder')==samples[i],L('#goal').get_attribute('placeholder')
        L('#goal').fill(goal)
        L(submit).click()
        intro=['Olá, Heuller!']
        if i==0: intro.append('Gostaria de conversar sobre um projeto.')
        elif i!=7: intro.append('Quero conversar sobre '+names[i].lower()+'.')
        assert L('#message').input_value().splitlines()[::2]==intro+[goal], L('#message').input_value()
    for i in range(8):check('opcao_'+(areas[i] or 'indefinida'),lambda i=i:option(i))
    def empty():
        load()
        L('#goal').fill('  ')
        L(submit).click()
        assert L('#goal-error').text_content().strip() and L('#goal').get_attribute('aria-invalid')=='true'
        L('#goal').fill(goal)
        L(submit).click()
        L('#message').fill('')
        L('#copy').click()
        assert L('#draft-error').text_content().strip() and L('#message').get_attribute('aria-invalid')=='true'
    check('vazios', empty)
    def edits():
        load('contato.html?area=sites')
        L('#goal').fill(goal)
        L('#brief summary').click()
        for k,v in [('audience','alunos'),('materials','imagens'),('date','junho')]:L('#'+k).fill(v)
        L(submit).click()
        L('#message').fill('Edição manual')
        L('#back').click()
        L('#area').select_option('ia')
        assert names[4] in L('.correspondence .lead').text_content()
        assert L('footer a[href$="servicos.html#sites"]').count()==1
        assert L('#goal').input_value()==goal
        L(submit).click()
        txt=L('#message').input_value()
        assert all(x in txt for x in ['alunos','imagens','junho',goal,names[4].lower()])
        L('#restore').click()
        assert L('#message').input_value()=='Edição manual'
        L('#restore').click()
        assert L('#message').input_value()==txt
    check('troca_edicao_retorno',edits)
    def draft():
        load()
        p.evaluate("""() => {
          window.open=url=>{window.__testedUrl=url;return null};
          window.__copyFail=false;
          Object.defineProperty(navigator,'clipboard',{configurable:true,value:{writeText:async t=>{
            if(window.__copyFail)throw Error('denied');window.__copied=t
          }}});
        }""")
        L('#goal').fill(goal)
        L(submit).click()
    def copy():
        draft()
        L('#copy').click()
        assert p.evaluate('window.__copied')==L('#message').input_value()
        assert 'copiada' in L('#feedback').text_content()
        p.evaluate('window.__copyFail=true')
        L('#copy').click()
        assert 'Copiar' in L('#feedback').text_content()
        assert L('#message').evaluate('e=>e.selectionStart===0 && e.selectionEnd===e.value.length')
    check('copia_simulada_e_falha',copy)
    def limit(n):
        draft()
        txt='á'+'x'*(n-6)
        L('#message').fill(txt)
        assert p.evaluate('encodeURIComponent(document.querySelector("#message").value).length')==n
        assert ('sem o rascunho' in L('#review-hint').text_content())==(n>1750)
        L('#open-chat').click()
        uri=p.evaluate('window.__testedUrl')
        assert uri.split('?')[0]==wa
        assert parse_qs(urlparse(uri).query)==({'text':[txt]} if n==1750 else {})
        assert L('#profile').get_attribute('href').rstrip('/')==ig.rstrip('/')
    for n in [1750,1751]:check('limite_'+str(n),lambda n=n:limit(n))
    def nojs():
        q=p.context.browser.new_page(java_script_enabled=False,viewport={'width':390,'height':844},ignore_https_errors=True)
        try:
            q.set_default_timeout(3000)
            q.goto(base+'contato.html',wait_until='domcontentloaded',timeout=3000)
            assert_channels(q)
            assert not q.locator('#roteiro').is_visible()
        finally:q.close()
    check('canais_sem_js',nojs)
    return result

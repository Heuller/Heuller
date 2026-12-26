def test(p,base):
    results={}
    loc=p.locator
    def click(selector):
        loc(selector).click(timeout=3000)
    def read(selector):
        return loc(selector).text_content(timeout=3000).strip()
    def fill(selector,value):
        loc(selector).fill(value,timeout=3000)
    def select(selector,value):
        loc(selector).select_option(value,timeout=3000)
    def check(cond,msg):
        if not cond:
            raise AssertionError(msg)
    def prism_sample():
        chips=loc('.atlas-record').evaluate_all('els=>els.map(el=>({...el.dataset}))')
        check([x['id'] for x in chips]==['D%02d'%i for i in range(1,25)],'IDs de cores')
        for chip in chips:
            click('.atlas-record[data-id="%s"]'%chip['id'])
            check(read('#atlas-detail-hex')==chip['hex'] and read('#atlas-detail-name')==chip['name'],chip['id'])
        return len(chips)
    def prism_search():
        fill('#atlas-search','D09')
        check(loc('.atlas-record:visible').count()==1 and read('#atlas-detail-hex')=='#214B34','D09')
        select('#atlas-family','azuis')
        check(loc('.atlas-record:visible').count()==0 and 'Nenhum' in read('#atlas-detail-name'),'busca sem resultado')
        click('#atlas-clear')
        check(loc('.atlas-record:visible').count()==24,'reset catálogo')
        return 'D09 / #214B34, vazio e limpeza'
    def gamut():
        sample=read('#lab-hex')
        loc('#lab-c').press('End',timeout=3000)
        msg=read('#lab-gamut')
        check('solicitado' in msg and '0,320' in msg,msg)
        check(read('#lab-hex')!=sample,'cor não mudou')
        for name in ('warm','similar','neutral'):
            select('#lab-context',name)
            check(read('#lab-hex') in loc('.lab-pair').get_attribute('aria-label',timeout=3000),'nome da amostra')
        loc('#lab-l').press('ArrowRight',timeout=3000)
        loc('#lab-h').press('ArrowLeft',timeout=3000)
        click('#lab-reset')
        check(sample==read('#lab-hex')=='#53A367' and 'dentro' in read('#lab-gamut'),read('#lab-hex'))
        return msg+' Reset '+sample
    def intents():
        summaries=set()
        for pattern in ('botanica','listras','blocos'):
            el='.pattern-choice[data-pattern="%s"]'%pattern
            click(el)
            check(loc(el).get_attribute('aria-pressed',timeout=3000)=='true',pattern)
            for intent in ('discreto','coordenado','impacto'):
                radio='input[name=demo-intent][value="%s"]'%intent
                click('label:has('+radio+')')
                check(loc(radio).is_checked(timeout=3000),intent)
                summaries.add(read('#decision-summary'))
                check(all(read('#decision-'+i) for i in ('plus','minus','action','title')),intent)
        check(len(summaries)==9,'pareceres repetidos')
        return len(summaries)
    def lenses():
        visited=[]
        for key in ('memoria','territorio','cultura','poder','trabalho','saberes'):
            btn='button[data-lens="%s"]'%key
            click(btn)
            check(loc('[data-lens-panel="%s"]:visible'%key).count()==1 and loc('[data-lens-panel]:visible').count()==1,key)
            check(loc(btn).get_attribute('aria-pressed',timeout=3000)=='true',key)
            visited.append(read('#lens-status'))
        check(len(set(visited))==6,'anúncios de lentes')
        return visited
    def sources():
        visited=[]
        for key in ('receita','inventario','relato','estatistica'):
            click('[data-source-choice="%s"]'%key)
            panel='.fpb-source-panel[data-source="%s"]'%key
            check(loc(panel).is_visible(),key)
            click(panel+' summary')
            check(loc(panel+' blockquote').is_visible(),key)
            visited.append(read('#source-status'))
        check(len(set(visited))==4,'anúncios de fontes')
        return visited
    def search():
        n={}
        for word,expected in [('farinha',1),('acesso',1),('trabalho',7),('xxyyzzyy',0)]:
            fill('#fpb-query',word)
            n[word]=loc('.fpb-topic:visible').count()
            check(n[word]==expected and read('#fpb-archive-count').startswith(str(expected)+' de 12'),str(n))
            check(loc('#fpb-empty').is_visible()==(expected==0),'estado vazio')
        click('#fpb-archive-reset')
        check(loc('.fpb-topic:visible').count()==12,'reset')
        select('#fpb-lens-filter','trabalho')
        select('#fpb-source-filter','relato')
        check(loc('.fpb-topic:visible').count()==1 and loc('[data-topic=T10]').is_visible(),'T10')
        click('#fpb-archive-reset')
        return n
    def back():
        click('#fpb-archive-reset')
        click('[data-topic=T02] summary')
        btn='[data-topic=T02] button[data-topic-source]'
        click(btn)
        check(loc('.fpb-source-panel[data-source=inventario]').is_visible() and 'T02' in read('.topic-return'),'destino')
        click('.topic-return')
        check(loc(btn+':focus').count()==1 and not loc('.topic-return').is_visible(),'foco após retorno')
        return 'T02 / Inventário / T02'
    for path,steps in [('prisma-laboratorio.html',[prism_sample,prism_search,gamut,intents]),('fpb-laboratorio.html',[lenses,sources,search,back])]:
        r=results[path]={'errors':[]}
        try:
            p.goto(base+path,wait_until='domcontentloaded',timeout=3000)
        except Exception as e:
            r['errors'].append('goto '+str(e)[:250])
        for step in steps:
            try:
                r[step.__name__]=step()
            except Exception as e:
                r['errors'].append(step.__name__+' '+str(e)[:350])
        r['ok']=not r['errors']
    return results

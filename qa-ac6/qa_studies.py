def test(p,base):
    p.set_default_timeout(3000)
    p.set_default_navigation_timeout(3000)
    L=p.locator
    result={}
    def check(ok,msg):
        if not ok: raise AssertionError(msg)
    def activate(b):
        b.scroll_into_view_if_needed()
        b.press("Enter")
    for page in ('gabi','braghin','jackeline','prisma','oficina','fpb','atlas','atelie','humanidades','gravuras'):
        log=[]
        try:
            p.goto(base+page+'.html',wait_until='domcontentloaded',timeout=3000,referer=base+'atelie.html?via=indice' if page=='gravuras' else None)
            if page in ('gabi','braghin','jackeline'):
                b=p.get_by_role('button',name='Ampliar',exact=True)
                activate(b)
                dialog=L('dialog.record-view[open]')
                dialog.wait_for()
                p.wait_for_function("()=>{let i=document.querySelector('dialog[open] img');return i&&i.complete&&i.naturalWidth>0}")
                z=dialog.locator('button').first
                if z.is_visible():
                    activate(z)
                    check(z.get_attribute('aria-pressed')=='true','zoom')
                    activate(z)
                    check(z.get_attribute('aria-pressed')=='false','ajustar')
                    log.append('zoom')
                p.keyboard.press('Escape')
                dialog.wait_for(state='hidden')
                log.append('ampliar/esc')
            if page in ('prisma','oficina','fpb','atelie','humanidades'):
                buttons=L('#estudo .am-switch button')
                n=4 if page=='humanidades' else 2
                check(buttons.count()==n,'botões')
                captions=[]
                for i in list(range(1,n))+[0]:
                    b=buttons.nth(i)
                    activate(b)
                    check(b.get_attribute('aria-pressed')=='true' and L('#estudo').get_attribute('data-state')==str(i),'estado '+str(i))
                    cap=L('#estudo figcaption > span:not([hidden])')
                    check(cap.count()==1 and cap.is_visible(),'legenda')
                    captions.append(cap.inner_text())
                    if page=='atelie': check(('19' if i else '12') in captions[-1],'data')
                check(len(set(captions))==n,'legendas distintas')
                log.append(captions)
                if page=='oficina':
                    labels=L('#estudo svg text').all_text_contents()
                    check(all(a in labels for a in ('01','02','03','04')) and L('#estudo .am-maybe').count()==3,'semanas')
                    log.append('4 semanas')
                if page=='atelie':
                    for group in ('#detalhe','#metodo'):
                        caps=[]
                        for i in [0,1]:
                            b=L(group+' .switch button').nth(i)
                            activate(b)
                            check(b.get_attribute('aria-pressed')=='true',group)
                            caps.append(L(group+' .lab figcaption').inner_text())
                        check(caps[0]!=caps[1],group+' legenda')
                        log.append(group)
                if page=='humanidades':
                    for i in [1,2,0]:
                        activate(L('#controls button').nth(i))
                        check(L('#ficha article').nth(i).is_visible(),'ficha '+str(i))
                    quote=' '.join(L('#ficha blockquote').inner_text().split())
                    check(quote=='“O resultado nos testes acaba influenciando e modificando individualmente o conteúdo que será apresentado a seguir, como se o conteúdo se adaptasse ao aluno, e não o contrário. Esse tipo de ensino se faz possível a partir da junção de inteligência artificial, aprendizado de máquina, e consequentemente um bom trabalho de indexação e taxonomia feito por profissionais da informação.”','transcrição')
                    activate(L('#pergunta summary'))
                    check(L('#pergunta p').inner_text().strip()=='“A biblioteca oferece suporte e treinamento à comunidade escolar acerca da criação de blogs, sites, wikis e outros recursos da web voltados ao compartilhamento de conteúdos?”','pergunta')
                    log.append('transcrições')
                    activate(L('#extra > summary'))
                    for k in [1,3,4,1]:
                        check(L('#ensaio li.hit').count()==k and L('#ensaio output').inner_text().startswith(str(k)+' de 4'),'resultados '+str(k))
                        log.append(k)
                        if len(log)<6: activate(L('#ensaio button'))
            if page=='atlas':
                for i in (1,2,3,0):
                    b=L('#chapters button').nth(i)
                    activate(b)
                    check(b.get_attribute('aria-pressed')=='true' and L('#film').get_attribute('data-scene')==str(i),'obra '+str(i))
                    check(L('#title').text_content().strip().lower() in b.text_content().lower(),'título')
                    check(L('#author').text_content().strip() and L('#reading').text_content().strip(),'leitura')
                    log.append(L('#source').get_attribute('href'))
                check(len(set(log))==4,'editoras')
            if page=='gravuras':
                p.evaluate('()=>{window.print=()=>window.__printTest=true}')
                check(L('.print').count()==16,'total')
                for i in range(16):
                    proof=L('.proofs a').nth(i)
                    check(proof.get_attribute('aria-current')=='true' and L('.print').nth(i).is_visible(),'prancha '+str(i+1))
                    log.append(proof.get_attribute('aria-label'))
                    activate(L('.turn button').last)
                activate(L('.loupe'))
                L('.impression.inspecting').wait_for()
                p.keyboard.press('ArrowRight')
                p.keyboard.press('Escape')
                check(L('.loupe').get_attribute('aria-pressed')=='false','lupa')
                log.append('lupa')
                activate(L('.print-book'))
                check(p.evaluate('()=>window.__printTest===true'),'impressão')
                log.append('impressão interceptada')
                activate(L('.album-actions .origin'))
                p.wait_for_url('**/atelie.html?via=indice',wait_until='domcontentloaded')
                log.append('retorno')
            result[page]={'ok':True,'steps':log}
        except Exception as e:
            result[page]={'ok':False,'steps':log,'error':str(e)[:450]}
    return result

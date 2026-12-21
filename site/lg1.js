(() => {
  const $ = s => document.querySelector(s);
  const frame = $('#stage'), root = document.documentElement;
  const params = new URLSearchParams(location.search);
  const types = {
    0:['Original','O acabamento aprovado, com fundo sólido e a seleção sublinhada.'],
    a:['Acetinado','Uma lâmina fosca. A cor atravessa o painel e os contornos se dissolvem.'],
    b:['Cristal','Bordas arredondadas e luz móvel. Passe o dedo perto da borda para deslocar o reflexo.'],
    c:['Prisma','Um brilho entre azul e âmbar. Os símbolos vêm antes dos nomes e a abertura é elástica.']
  };
  let mat = Object.hasOwn(types,params.get('v')) ? params.get('v') : 'b';
  let scene = params.get('cena')==='seletor'?'seletor':'menu';
  let dark = params.get('tema')==='noite';
  let stage;
  function update(){
    root.classList.toggle('dark',dark);
    $('#theme span').textContent=dark?'Dia':'Noite';
    $('#theme').setAttribute('aria-label',dark?'Dia · mudar para o tema claro':'Noite · mudar para o tema escuro');
    document.querySelectorAll('[data-mat]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.mat===mat));
    document.querySelectorAll('[data-scene]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.scene===scene));
    $('#name').textContent=types[mat][0];
    $('#note').textContent=scene==='seletor' && mat!=='0'?'Toque em Índice ou arraste a seleção. Volte para Exposição e compare a resposta do vidro.':types[mat][1];
    const link = new URL(location.href);
    link.searchParams.set('v',mat);
    link.searchParams.set('cena',scene);
    link.searchParams.set('tema',dark?'noite':'dia');
    history.replaceState(null,'',link);
    if(!stage)return;
    const html=stage.d.documentElement;
    if(mat==='0')delete html.dataset.lg;
    else html.dataset.lg=mat;
    if(html.classList.contains('dark')!==dark)stage.theme.click();
    stage.theme.setAttribute('aria-pressed',dark);
  }
  function show(){
    if(!stage){frame.src='index.html';return}
    const {d,w,nav,trigger,modes}=stage;
    const menu=scene==='menu';
    if(nav.classList.contains('expanded')!==menu)trigger.click();
    const plate=d.querySelector('.opening .plate');
    const r=menu?plate.getBoundingClientRect():modes.getBoundingClientRect();
    const y=menu?Math.min(w.innerHeight*.59,nav.offsetHeight+nav.parentElement.offsetHeight-48)-r.height*.5:Math.min(w.innerHeight*.32,232);
    w.scrollBy({top:r.y-y,behavior:'instant'});
    if(menu)nav.scrollTop=0;
  }
  function slide(w, modes){
    const liquid=w.document.createElement('span');
    liquid.className='liquid';
    liquid.setAttribute('aria-hidden','true');
    modes.append(liquid);
    const options=modes.querySelectorAll('button');
    let drag,skip=false;
    const reduce=w.matchMedia('(prefers-reduced-motion:reduce)');
    modes.addEventListener('pointerdown',e=>{
      if(!e.isPrimary||e.button!==0||mat==='0')return;
      skip=false;
      const step=(modes.clientWidth-8)*.5;
      drag={id:e.pointerId,step,start:e.clientX,initial:options[1].getAttribute('aria-pressed')==='true'?1:0,active:false};
    });
    modes.addEventListener('pointermove',e=>{
      if(!drag||e.pointerId!==drag.id||!e.buttons)return;
      const dx=e.clientX-drag.start;
      if(!drag.active && Math.abs(dx)<5)return;
      if(!drag.active){
        drag.active=true;
        modes.setPointerCapture(e.pointerId);
        modes.classList.add('held');
      }
      drag.pos=Math.min(1,Math.max(0,drag.initial+dx/drag.step));
      liquid.style.setProperty('--slide',drag.pos*100+'%');
    });
    function finish(e){
      if(drag?.id!==e.pointerId)return;
      const old=drag;drag=null;
      if(!old.active)return;
      modes.classList.remove('held');
      liquid.style.removeProperty('--slide');
      if(e.type==='pointerup'){
        skip=true;
        options[Math.round(old.pos)].click();
        w.setTimeout(()=>skip=false,300);
      }
    }
    for(const type of ['pointerup','pointercancel','lostpointercapture'])modes.addEventListener(type,finish);
    modes.addEventListener('click',e=>{
      if(e.isTrusted&&skip&&e.detail){e.preventDefault();e.stopImmediatePropagation();return}
      if(mat==='0'||mat==='a'||reduce.matches||!e.target.closest('button[aria-pressed=false]'))return;
      liquid.animate([{scale:'1'},{scale:mat==='c'?'1.27 .87':'1.13 .94',offset:.37},{scale:'1'}],{duration:mat==='c'?475:345,easing:'ease-out'});
    },true);
  }
  function setup(){
    const w=frame.contentWindow,d=frame.contentDocument;
    if(!d)return;
    const modes=d.querySelector('.modes');
    const theme=d.querySelector('.theme'),nav=d.querySelector('#menu');
    if(!modes||!theme){stage=null;return}
    const css=d.createElement('link');
    css.rel='stylesheet';css.href='lg1.css';
    stage={d,w,modes,theme,nav,trigger:d.querySelector('.toggle')};
    d.documentElement.classList.add('lab');
    update();
    slide(w,modes);
    let pending=0;
    nav.addEventListener('pointermove',e=>{
      if(mat==='0'||mat==='a'||pending||w.matchMedia('(prefers-reduced-motion: reduce)').matches)return;
      pending=w.requestAnimationFrame(()=>{
        pending=0;
        const r=nav.getBoundingClientRect();
        nav.style.setProperty('--mx',Math.round(e.clientX-r.x)+'px');
        nav.style.setProperty('--my',Math.round(e.clientY-r.y)+'px');
      });
    },{passive:true});
    theme.addEventListener('click',e=>{
      const wasOpen=nav.classList.contains('expanded');
      dark=d.documentElement.classList.contains('dark');
      update();
      if(wasOpen)e.stopPropagation();
    });
    d.querySelector('.toggle').addEventListener('click',()=>{if(nav.classList.contains('expanded')){scene='menu';update()}});
    d.addEventListener('click',e=>{
      const a=e.target.closest('a');
      if(!a||!a.hasAttribute('href')||e.defaultPrevented)return;
      if(a.getAttribute('href')==='#projetos'){scene='seletor';update()}
      if(a.getAttribute('href')==='#topo'){e.preventDefault();w.scrollTo(0,0)}
      if(!a.getAttribute('href').startsWith('#')){a.target='_blank';a.rel='noopener'}
    },true);
    css.onload=async()=>{await d.fonts.ready;w.requestAnimationFrame(show)};
    d.head.append(css);
  }
  document.querySelectorAll('[data-mat]').forEach(b=>b.onclick=()=>{mat=b.dataset.mat;update()});
  document.querySelectorAll('[data-scene]').forEach(b=>b.onclick=()=>{scene=b.dataset.scene;update();show()});
  $('#theme').onclick=()=>{dark=!dark;update()};
  update();
  frame.onload=setup;
  frame.src='index.html';
})();

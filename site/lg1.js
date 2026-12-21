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
      if(drag?.id!==e.pointerId || (e.type==='lostpointercapture' && e.target!==modes))return;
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
  // Mapa da borda arredondada. O mapa permanece estático até mudar o tamanho do painel.
  function optics(w,d,nav){
    const html=d.documentElement;
    const bar=nav.parentElement;
    new w.ResizeObserver(()=>html.style.setProperty('--bar',bar.offsetHeight+'px')).observe(bar);
    if(!w.CSS.supports("backdrop-filter",'url("#lg-bend") blur(1px)'))return;
    d.body.insertAdjacentHTML('beforeend','<svg width="0" height="0" aria-hidden="true" style="position:absolute;top:0;left:0"><defs><filter id="lg-bend" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB"><feImage preserveAspectRatio="none" x="0" y="0" width="100%" height="100%" result="map"/><feDisplacementMap in="SourceGraphic" in2="map" scale="38" xChannelSelector="R" yChannelSelector="G"/></filter></defs></svg>');
    const map=d.querySelector('#lg-bend feImage');
    let key='';
    function bake(){
      const material=html.dataset.lg;
      if(!['b','c'].includes(material)||!nav.offsetWidth)return;
      const width=Math.round(nav.offsetWidth/2),height=Math.round(nav.offsetHeight/2);
      const next=[width,height,material].join(':');
      if(next===key)return;
      key=next;
      const canvas=d.createElement('canvas');
      canvas.width=width;canvas.height=height;
      const ctx=canvas.getContext('2d');
      if(!ctx)return;
      const pixels=ctx.createImageData(width,height);
      const r=parseFloat(w.getComputedStyle(nav).borderRadius)/2;
      // Desvio progressivo perpendicular à borda, sem distorcer o texto.
      for(let y=0;y<height;y++)for(let x=0;x<width;x++){
        const i=(y*width+x)*4;
        const u=x-width/2,v=y-height/2;
        const dx=Math.max(0,Math.abs(u)-width/2+r),dy=Math.max(0,Math.abs(v)-height/2+r);
        const l=Math.sqrt(dx*dx+dy*dy);
        const a=Math.max(0,Math.min(1,(r-l)/12));
        const strength=(material==='c'?125:96)*(1-a)**2/(l||1);
        pixels.data[i]=128-Math.sign(u)*dx*strength;
        pixels.data[i+1]=128-Math.sign(v)*dy*strength;
        pixels.data[i+3]=255;
      }
      ctx.putImageData(pixels,0,0);
      map.setAttribute('href',canvas.toDataURL());
      html.classList.add('optics');
    }
    new w.ResizeObserver(bake).observe(nav);
    new w.MutationObserver(bake).observe(html,{attributes:true,attributeFilter:['data-lg']});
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
    optics(w,d,nav);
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

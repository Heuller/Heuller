/* Prisma P4: local didactic instruments. No API, persistence, personal data or model inference. */
(() => {
  "use strict";
  const q=(s,root=document)=>root.querySelector(s);
  const all=(s,root=document)=>[...root.querySelectorAll(s)];
  const decimal=(v,n=2)=>v.toFixed(n).replace(".",",");
  // OKLCH -> OKLab -> linear sRGB. Chroma reduction is a simple teaching approximation,
  // not a claim to reproduce the normative CSS gamut mapping algorithm.
  function linearRGB(L,C,H){
    const r=H*Math.PI/180,a=C*Math.cos(r),b=C*Math.sin(r);
    const l=(L+.3963377774*a+.2158037573*b)**3;
    const m=(L-.1055613458*a-.0638541728*b)**3;
    const s=(L-.0894841775*a-1.2914855480*b)**3;
    return [4.0767416621*l-3.3077115913*m+.2309699292*s,-1.2684380046*l+2.6097574011*m-.3413193965*s,-.0041960863*l-.7034186147*m+1.7076147010*s];
  }
  function inside(v){return v.every(x=>x>=-1e-7&&x<=1+1e-7);}
  function toHex(v){return "#"+v.map(x=>{x=Math.max(0,Math.min(1,x));const y=x<=.0031308?12.92*x:1.055*x**(1/2.4)-.055;return Math.round(y*255).toString(16).padStart(2,"0");}).join("").toUpperCase();}
  function color(L,C,H){
    let c=C,rgb=linearRGB(L,C,H);
    if(!inside(rgb)){let lo=0,hi=C;for(let i=0;i<24;i++){const mid=(lo+hi)/2;if(inside(linearRGB(L,mid,H)))lo=mid;else hi=mid;}c=lo;rgb=linearRGB(L,c,H);}
    return {hex:toHex(rgb),c,limited:C-c>.00001};
  }
  const lab=q("#laboratorio");
  if(lab){
    const controls=q("#lab-controls",lab),h=q("#lab-h",lab),c=q("#lab-c",lab),l=q("#lab-l",lab),ctx=q("#lab-context",lab),vis=q(".lab-visual",lab);
    const contexts={neutral:["#202a39","#f1e6c9"],warm:["#96533b","#354a71"],similar:["#476b53","#78577d"]};
    function update(){
      const H=Number(h.value),C=Number(c.value),L=Number(l.value)/100,result=color(L,C,H);
      q("#lab-h-value",lab).value=H+"°";q("#lab-c-value",lab).value=decimal(C);q("#lab-l-value",lab).value=Math.round(L*100)+"%";
      vis.style.setProperty("--lab-color",result.hex);
      const backgrounds=contexts[ctx.value]||contexts.neutral;
      vis.style.setProperty("--lab-bg1",backgrounds[0]);vis.style.setProperty("--lab-bg2",backgrounds[1]);
      q("#lab-hex",lab).textContent=result.hex;
      q("#lab-effective",lab).textContent="OKLCH: "+decimal(L*100,0)+"% / "+decimal(result.c,3)+" / "+H+"°";
      q("#lab-gamut",lab).textContent=result.limited?"Croma solicitado "+decimal(C,3)+"; exibido "+decimal(result.c,3)+" após ajuste à gama sRGB.":"Cor dentro da gama sRGB para estes parâmetros.";
      q(".lab-pair",lab).setAttribute("aria-label","Duas amostras idênticas "+result.hex+" sobre entornos "+backgrounds.join(" e "));
    }
    [h,c,l].forEach(el=>el.addEventListener("input",update));ctx.addEventListener("change",update);
    q("#lab-reset",lab).addEventListener("click",()=>{h.value=150;c.value=.12;l.value=65;ctx.value="neutral";update();});
    update();controls.hidden=false;
  }
  const atlas=q("#atlas-interativo");
  if(atlas){
    const controls=q("#atlas-controls",atlas),family=q("#atlas-family",atlas),search=q("#atlas-search",atlas),cards=all(".atlas-record",atlas);
    const norm=s=>s.normalize("NFD").replace(/[\u0300-\u036f]/g,"").toLowerCase().trim();
    let selected=cards[0];
    function choose(card){
      selected=card||null;
      for(const item of cards)item.setAttribute("aria-pressed",String(item===selected));
      const d=selected?.dataset;
      q("#atlas-detail-swatch",atlas).style.setProperty("--chip",d?.hex||"#777777");
      q("#atlas-detail-id",atlas).textContent=d?d.id+" / "+d.familyLabel:"SEM REGISTRO";
      q("#atlas-detail-name",atlas).textContent=d?d.name:"Nenhum resultado";
      q("#atlas-detail-hex",atlas).textContent=d?d.hex:"—";
      q("#atlas-detail-note",atlas).textContent=d?"Registro ilustrativo; sua identidade não representa uma recomendação pessoal.":"Altere a busca ou a família para consultar outra referência.";
    }
    function filter(){
      const term=norm(search.value),key=family.value,visible=[];
      for(const card of cards){
        const d=card.dataset,match=(key==="all"||d.family===key)&&norm([d.id,d.name,d.hex,d.familyLabel].join(" ")).includes(term);
        card.hidden=!match;if(match)visible.push(card);
      }
      q("#atlas-count",atlas).textContent=visible.length+" de "+cards.length+" registros demonstrativos";
      if(!visible.includes(selected))choose(visible[0]||null);
    }
    cards.forEach(card=>{card.disabled=false;card.addEventListener("click",()=>choose(card));});
    family.addEventListener("change",filter);search.addEventListener("input",filter);
    q("#atlas-clear",atlas).addEventListener("click",()=>{family.value="all";search.value="";filter();});
    choose(cards[0]);filter();controls.hidden=false;
  }
  const demo=q("#decisao-interativa");
  if(demo){
    const rules={
      botanica:{
        discreto:["Considere com ressalvas: a base escura é discreta, mas as flores claras criam pontos de atenção.","A base escura domina a composição.","O contraste dos motivos pode ser mais perceptível de perto.","Combine com uma peça lisa escura para não acrescentar estímulos concorrentes."],
        coordenado:["Boa candidata para retomar uma cor da estampa.","Folhas verde-sálvia e flores creme oferecem referências para outras peças.","Repetir todos os acentos pode tornar o conjunto visualmente disputado.","Escolha uma cor secundária da estampa para uma peça lisa."],
        impacto:["O impacto é distribuído pelos motivos, não concentrado em um bloco.","A diferença entre fundo e flores cria ritmo visual.","A escala dos motivos influencia a leitura à distância.","Deixe a estampa como protagonista; evite acrescentar outro padrão sem intenção."]
      },
      listras:{
        discreto:["Priorize neste cenário: os tons próximos criam uma leitura mais contida.","As listras permanecem em uma mesma região cromática, com diferenças moderadas.","A repetição pode ganhar destaque de perto.","Combine com um neutro de claridade semelhante."],
        coordenado:["Boa base para uma coordenação tonal.","Os azuis acinzentados permitem retomar uma nuance próxima.","Uma cor externa muito intensa muda o foco.","Escolha uma peça lisa azul ou grafite e compare as claridades."],
        impacto:["Menor prioridade se o objetivo for contraste cromático marcante.","O ritmo das listras oferece interesse mesmo sem cores muito distantes.","A semelhança dos tons reduz a separação cromática.","Acrescente um contraste deliberado em outra peça, se essa for a intenção."]
      },
      blocos:{
        discreto:["Menor prioridade neste cenário: os grandes blocos atraem atenção.","O fundo azul escuro ancora a composição.","O laranja e o creme criam áreas de forte presença visual.","Se desejar discrição, prefira uma versão com blocos menores ou tons próximos."],
        coordenado:["Funciona se a coordenação respeitar a hierarquia dos blocos.","O azul e o creme oferecem pontos de partida para peças lisas.","Repetir o laranja em outra grande área pode competir com a composição.","Retome o azul escuro ou o creme em uma peça complementar."],
        impacto:["Priorize neste cenário: a separação entre grandes áreas produz presença visual.","O contraste entre azul, laranja e creme estrutura o foco.","A posição de um bloco próximo ao rosto modifica a leitura.","Mantenha o restante do conjunto mais simples para preservar a hierarquia."]
      }
    };
    const names={botanica:"Botânica",listras:"Listras tonais",blocos:"Blocos de cor"},intents={discreto:"Discrição",coordenado:"Coordenação",impacto:"Impacto visual"};
    const choices=all(".pattern-choice",demo);let pattern="botanica";
    function update(){const intent=q("input[name=demo-intent]:checked",demo)?.value||"discreto",r=rules[pattern][intent];q("#decision-title",demo).textContent=names[pattern]+" · "+intents[intent];["summary","plus","minus","action"].forEach((id,i)=>q("#decision-"+id,demo).textContent=r[i]);for(const b of choices)b.setAttribute("aria-pressed",String(b.dataset.pattern===pattern));}
    choices.forEach(b=>{b.disabled=false;b.addEventListener("click",()=>{pattern=b.dataset.pattern;update();});});all("input[name=demo-intent]",demo).forEach(el=>el.addEventListener("change",update));
    update();q("#decision-controls",demo).hidden=false;
  }
})();
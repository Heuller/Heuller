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
      q("#lab-effective",lab).textContent="OKLCH · "+decimal(L*100,0)+"% / "+decimal(result.c,3)+" / "+H+"°";
      q("#lab-gamut",lab).textContent=result.limited?"Croma solicitado de "+decimal(C,3)+". A amostra usa "+decimal(result.c,3)+" para caber na gama sRGB.":"Esta cor está dentro da gama sRGB.";
      q(".lab-pair",lab).setAttribute("aria-label","Duas amostras da cor "+result.hex+" sobre os fundos "+backgrounds.join(" e ")+".");
    }
    [h,c,l].forEach(el=>el.addEventListener("input",update));ctx.addEventListener("change",update);
    q("#lab-reset",lab).addEventListener("click",()=>{h.value=150;c.value=.12;l.value=65;ctx.value="neutral";update();});
    const initialName=q(".lab-pair",lab).getAttribute("aria-label");
    update();
    if(+h.value===150 && +c.value===.12 && +l.value===65 && ctx.value==="neutral")
      q(".lab-pair",lab).setAttribute("aria-label",initialName);
    controls.hidden=false;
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
      q("#atlas-detail-id",atlas).textContent=d?d.id+" / "+d.familyLabel:"Sem registro";
      q("#atlas-detail-name",atlas).textContent=d?d.name:"Nenhum resultado";
      q("#atlas-detail-hex",atlas).textContent=d?d.hex:"—";
      q("#atlas-detail-note",atlas).textContent=d?"Cor de exemplo. Para escolher uma peça, considere também as outras cores do conjunto.":"Tente outro nome ou selecione “Limpar filtros”.";
    }
    function filter(){
      const term=norm(search.value),key=family.value,visible=[];
      for(const card of cards){
        const d=card.dataset,match=(key==="all"||d.family===key)&&norm([d.id,d.name,d.hex,d.familyLabel].join(" ")).includes(term);
        card.hidden=!match;if(match)visible.push(card);
      }
      q("#atlas-count",atlas).textContent=visible.length+" de "+cards.length+" registros de demonstração";
      if(!visible.includes(selected))choose(visible[0]||null);
    }
    cards.forEach(card=>{card.disabled=false;card.addEventListener("click",()=>choose(card));});
    family.addEventListener("change",filter);search.addEventListener("input",filter);
    q("#atlas-clear",atlas).addEventListener("click",()=>{family.value="all";search.value="";filter();});
    choose(cards[0]);if(search.value || family.value!=="all")filter();controls.hidden=false;
  }
  const demo=q("#decisao-interativa");
  if(demo){
    const rules={
      "botanica": {
            "discreto": [
                  "A camisa fica mais discreta com uma peça lisa.",
                  "O verde-escuro ocupa a maior parte da camisa.",
                  "As flores claras contrastam com o verde.",
                  "Combine a camisa com uma peça lisa no tom do fundo."
            ],
            "coordenado": [
                  "Uma das cores da estampa pode orientar a escolha das outras peças.",
                  "O verde-sálvia das folhas e o creme das flores oferecem duas opções.",
                  "Repetir todas as cores dificulta destacar uma delas.",
                  "Compare uma peça lisa creme com outra verde-sálvia."
            ],
            "impacto": [
                  "As flores claras atraem o olhar.",
                  "A repetição das flores cria um ritmo sobre o fundo escuro.",
                  "À distância, as flores menores podem perder definição.",
                  "Observe a camisa de perto e de longe ao lado de uma peça lisa."
            ]
      },
      "listras": {
            "discreto": [
                  "A proximidade dos tons de azul torna as listras discretas.",
                  "As faixas têm pouco contraste entre si.",
                  "De perto, a repetição fica mais evidente.",
                  "Compare a camisa com uma peça cinza de claridade semelhante."
            ],
            "coordenado": [
                  "Dois tons de azul podem ligar as peças do conjunto.",
                  "As listras oferecem três referências de azul acinzentado.",
                  "Uma cor muito intensa pode desviar a atenção das listras.",
                  "Coloque uma peça azul e outra grafite ao lado da camisa, uma de cada vez."
            ],
            "impacto": [
                  "O contraste pode vir de outra peça.",
                  "De perto, a repetição das faixas dá ritmo à estampa.",
                  "De longe, os três tons podem parecer um só.",
                  "Acrescente uma cor contrastante ao conjunto e observe o resultado à distância."
            ]
      },
      "blocos": {
            "discreto": [
                  "Os blocos grandes chamam a atenção.",
                  "O fundo azul-escuro oferece uma referência discreta.",
                  "O laranja e o creme ocupam áreas extensas.",
                  "Compare com uma versão de blocos menores ou tons mais próximos."
            ],
            "coordenado": [
                  "Uma das cores dos blocos pode se repetir em outra peça.",
                  "O azul e o creme combinam com peças lisas desses mesmos tons.",
                  "Uma segunda área grande de laranja pode disputar a atenção com a camisa.",
                  "Compare o conjunto com uma peça azul-escura e depois com uma peça creme."
            ],
            "impacto": [
                  "Os blocos de cores contrastantes atraem o olhar.",
                  "O laranja se destaca ao lado do azul.",
                  "Um bloco perto da gola pode atrair o olhar para o rosto.",
                  "Use uma peça lisa para manter o destaque na camisa."
            ]
      }
};
    const names={botanica:"Botânica",listras:"Listras tonais",blocos:"Blocos de cor"},intents={discreto:"Discrição",coordenado:"Coordenação",impacto:"Impacto visual"};
    const choices=all(".pattern-choice",demo);let pattern="botanica";
    function update(){const intent=q("input[name=demo-intent]:checked",demo)?.value||"discreto",r=rules[pattern][intent];q("#decision-title",demo).textContent=names[pattern]+" · "+intents[intent];["summary","plus","minus","action"].forEach((id,i)=>q("#decision-"+id,demo).textContent=r[i]);for(const b of choices)b.setAttribute("aria-pressed",String(b.dataset.pattern===pattern));}
    choices.forEach(b=>{b.disabled=false;b.addEventListener("click",()=>{pattern=b.dataset.pattern;update();});});all("input[name=demo-intent]",demo).forEach(el=>el.addEventListener("change",update));
    update();q("#decision-controls",demo).hidden=false;
  }
})();
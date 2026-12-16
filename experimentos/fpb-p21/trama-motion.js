/* P2.1: three material metaphors, generated from the approved vector.
   All geometry changes are confined to an expendable SVG instance. */
(()=>{
"use strict";
const NS="http://www.w3.org/2000/svg", E="cubic-bezier(.19,.75,.22,1)";
const q=(s,n)=>n.querySelector(s),all=(s,n)=>[...n.querySelectorAll(s)];
const make=(tag,attrs={})=>{let n=document.createElementNS(NS,tag);for(const [k,v] of Object.entries(attrs))n.setAttribute(k,v);return n};
const coords=n=>n.getAttribute("d").match(/-?\d+(?:\.\d+)?/g).map(Number);
const vertices=n=>{const a=coords(n);return [[a[0],a[1]],[a[2],a[3]],[a[4],a[5]]]};
const center=t=>[t.reduce((s,p)=>s+p[0],0)/3,t.reduce((s,p)=>s+p[1],0)/3];
const fade=(a,n,delay,dur=400)=>{if(n)a(n,[{opacity:0},{opacity:Number(getComputedStyle(n).opacity)}],dur,delay,E)};
const trace=(a,n,delay,dur,opacity=1)=>{const l=n.getTotalLength();a(n,[{strokeDasharray:l+" "+l,strokeDashoffset:l,opacity:0},{strokeDasharray:l+" "+l,strokeDashoffset:0,opacity}],dur,delay,E)};
function setup(svg,a,late=2600){
 const map=q('g[clip-path]',svg),base=map.firstElementChild,outline=q(".outline",svg),relief=q(".relief",svg),clip=q("clipPath path",svg);
 const raw=coords(clip),poly=[];for(let i=0;i<raw.length;i+=2)poly.push([raw[i],raw[i+1]]);
 const inside=(p,P)=>{let c=false;for(let i=0,j=P.length-1;i<P.length;j=i++){let x=P[i],y=P[j];if((x[1]>p[1])!==(y[1]>p[1])&&p[0]<(y[0]-x[0])*(p[1]-x[1])/(y[1]-x[1])+x[0])c=!c}return c};
 const cross=(a,b,c)=>(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]);
 const hit=(a,b,c,d)=>Math.max(Math.min(a[0],b[0]),Math.min(c[0],d[0]))<=Math.min(Math.max(a[0],b[0]),Math.max(c[0],d[0]))&&Math.max(Math.min(a[1],b[1]),Math.min(c[1],d[1]))<=Math.min(Math.max(a[1],b[1]),Math.max(c[1],d[1]))&&cross(a,b,c)*cross(a,b,d)<=0&&cross(c,d,a)*cross(c,d,b)<=0;
 const facets=all(".facet",map).filter(n=>{const t=vertices(n);return t.some(p=>inside(p,poly))||poly.some(p=>inside(p,t))||t.some((p,i)=>poly.some((v,j)=>hit(p,t[(i+1)%3],v,poly[(j+1)%poly.length])))});
 fade(a,base,late,550);fade(a,relief,late+120,480);fade(a,outline,late+80,560);
 all(".callout",svg).forEach((n,i)=>fade(a,n,late-180+i*95,480));
 const compass=q('g[transform="translate(705 81)"]',svg);fade(a,compass,late+100,480);
 return {map,base,outline,facets,clip,inside,poly};
}
function costura(svg,a){
 const {map,facets}=setup(svg,a,2560);
 const mesh=make("g",{"data-motion":"woven-threads",fill:"none"});map.after(mesh);
 const cp=map.getAttribute("clip-path"),threads=make("g",{"clip-path":cp});mesh.append(threads);
 // Actual triangular edges become three families of thread; each edge drawn once.
 const seen=new Set(),edges=[];
 for(const n of facets){
   const t=vertices(n),[x,y]=center(t);const rank=(y-70)*1.9+Math.abs(x-400)*.9;
   a(n,[{fillOpacity:0,strokeOpacity:0},{fillOpacity:1,strokeOpacity:.28}],680,1100+rank,E);
   for(let j=0;j<3;j++){
     const p=t[j],v=t[(j+1)%3],key=[p.join(","),v.join(",")].sort().join("|");if(seen.has(key))continue;seen.add(key);
     const angle=Math.atan2(v[1]-p[1],v[0]-p[0]),horizontal=Math.abs(Math.sin(angle))<.1;
     const d=horizontal?180+(p[1]-70)*2.4:450+(Math.min(p[1],v[1])-70)*2.2+Math.abs(p[0]-400)*.6;
     const edge=make("path",{d:"M"+p.join(" ")+"L"+v.join(" "),stroke:horizontal?"#f7e6ac":"#e8b525","stroke-width":horizontal?1.9:1.3,"stroke-linecap":"round"});threads.append(edge);
     trace(a,edge,Math.max(0,d),580,.92);edges.push(edge);
   }
 }
 // A single group fade is independent of each stitch's draw timeline.
 a(mesh,[{opacity:1},{opacity:0}],530,2690,E);
}
function dobradura(svg,a){
 const {map,facets}=setup(svg,a,2650);
 // Fold contiguous horizontal rows, not individual scattered tiles. The projected
 // vertical compression and shear create a concertina; no 3D renderer needed.
 const cp=map.getAttribute("clip-path"),bands=make("g",{"data-motion":"folded-sheets"});map.after(bands);
 const grouped=new Map();
 for(const n of facets){const y=Math.min(...vertices(n).map(p=>p[1]));if(!grouped.has(y))grouped.set(y,[]);grouped.get(y).push(n)}
 for(const [i,[y,list]] of [...grouped.entries()].sort((x,y)=>x[0]-y[0]).entries()){
   const shell=make("g"),cut=make("g",{"clip-path":cp});shell.append(cut);bands.append(shell);list.forEach(n=>cut.append(n));
   const dir=i%2===0?1:-1,hinge=y+24;
   const t=(sy,dx,skew)=>"translate("+dx+"px,"+hinge+"px) skewX("+skew+"deg) scaleY("+sy+") translate(0px,"+(-hinge)+"px)";
   a(shell,[{transform:t(.035,dir*112,dir*40),transformOrigin:"0px 0px",opacity:0},{transform:t(.33,dir*72,dir*24),transformOrigin:"0px 0px",opacity:1,offset:.25},{transform:t(1.045,-dir*4,-dir*2),transformOrigin:"0px 0px",opacity:1,offset:.83},{transform:t(1,0,0),transformOrigin:"0px 0px",opacity:1}],1200,250+i*185,E);
   const shade=make("rect",{x:100,y,width:600,height:48,fill:"#102e28","fill-opacity":".28"});cut.append(shade);
   a(shade,[{opacity:1},{opacity:.55,offset:.38},{opacity:0}],1150,300+i*185,E);
 }
}
function constelacao(svg,a){
 const {map,facets,inside,poly}=setup(svg,a,2750);
 const layer=make("g",{"data-motion":"relationship-field",fill:"none"});map.after(layer);
 const hub=[400,285],points=new Map(),edges=new Map();
 const origin=p=>{const dx=p[0]-hub[0],dy=p[1]-hub[1],ang=Math.atan2(dy,dx)+.38;const r=90+Math.hypot(dx,dy)*1.19;return [hub[0]+Math.cos(ang)*r,hub[1]+Math.sin(ang)*r]};
 for(const n of facets){
   const t=vertices(n),[x,y]=center(t),rank=Math.hypot(x-400,y-285);
   // Triangles grow about their own centers from a network already taking shape.
   a(n,[{transform:"translate("+x+"px,"+y+"px) scale(.02) translate("+(-x)+"px,"+(-y)+"px)",transformOrigin:"0px 0px",opacity:0},{transform:"translate("+x+"px,"+y+"px) scale(1.04) translate("+(-x)+"px,"+(-y)+"px)",transformOrigin:"0px 0px",opacity:1,offset:.84},{transform:"none",transformOrigin:"0px 0px",opacity:1}],820,1280+rank*2.4,E);
   for(let j=0;j<3;j++){const p=t[j],v=t[(j+1)%3];if(inside(p,poly))points.set(p.join(","),p);if(inside(p,poly)&&inside(v,poly))edges.set([p.join(","),v.join(",")].sort().join("|"),[p,v]);}
 }
 for(const [p,v] of edges.values()){
   const p0=origin(p),v0=origin(v),line=make("path",{d:"M"+p.join(" ")+"L"+v.join(" "),stroke:"#a7bd93","stroke-width":".8","stroke-opacity":".75"});layer.append(line);
   // SVG path data interpolation with identical command topology. Lines and points
   // move together from the outer field to the underlying triangular network.
   a(line,[{d:'path("M'+p0.join(" ")+'L'+v0.join(" ")+'")',opacity:0},{d:'path("M'+p0.join(" ")+'L'+v0.join(" ")+'")',opacity:.75,offset:.22},{d:'path("M'+p.join(" ")+'L'+v.join(" ")+'")',opacity:1}],1350,160,E);
 }
 for(const p of points.values()){
   const o=origin(p),dot=make("circle",{cx:p[0],cy:p[1],r:2.7,fill:"#f6df92"});layer.append(dot);
   a(dot,[{transform:"translate("+(o[0]-p[0])+"px,"+(o[1]-p[1])+"px)",opacity:0},{transform:"translate("+(o[0]-p[0])+"px,"+(o[1]-p[1])+"px)",opacity:1,offset:.22},{transform:"none",opacity:1}],1350,160,E);
 }
 a(layer,[{opacity:1},{opacity:0}],670,2410,E);
}
window.tramaMotions={costura,dobradura,constelacao};
})();
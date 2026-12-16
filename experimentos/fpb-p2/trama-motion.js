/* Trama P2: temporary motion layers. The approved source remains a static image.
   Three different mechanisms, one canonical rest state. No remote dependencies. */
(() => {
"use strict";
const NS="http://www.w3.org/2000/svg", ease="cubic-bezier(.2,.72,.2,1)";
const q=(s,n)=>n.querySelector(s), all=(s,n)=>[...n.querySelectorAll(s)];
const make=(tag,attrs={})=>{const n=document.createElementNS(NS,tag);for(const [k,v] of Object.entries(attrs))n.setAttribute(k,v);return n};
const fade=(animate,n,delay,duration=400)=>{if(n)animate(n,[{opacity:0},{opacity:Number(getComputedStyle(n).opacity)}],duration,delay,ease)};
function draw(animate,n,delay,duration){const length=n.getTotalLength(),dash=n.getAttribute("stroke-dasharray")||"none";animate(n,[{strokeDasharray:length+" "+length,strokeDashoffset:length,opacity:0},{strokeDasharray:length+" "+length,strokeDashoffset:0,opacity:Number(getComputedStyle(n).opacity)}],duration,delay,ease);if(dash!=="none")n.setAttribute("data-original-dash",dash)}
function pivot(x,y,dx,dy,ang,s){return "translate("+(x+dx)+"px,"+(y+dy)+"px) rotate("+ang+"deg) scale("+s+") translate("+(-x)+"px,"+(-y)+"px)"}
function common(svg,animate,kind){
  const map=q('g[clip-path]',svg),outline=q(".outline",svg),relief=q(".relief",svg),calls=all(".callout",svg),compass=q('g[transform="translate(705 81)"]',svg);
  const curves=all(':scope > path[stroke="#8ea78b"]',svg),rings=all(':scope > circle',svg);
  curves.forEach((n,i)=>fade(animate,n,i*22,500));rings.forEach((n,i)=>fade(animate,n,160+i*90,600));
  fade(animate,relief,kind==="encaixe"?2350:2050,500);
  calls.forEach((g,i)=>{const p=q("path",g);fade(animate,g,kind==="viva"?450+i*180:2150+i*110,420);if(p)draw(animate,p,kind==="viva"?500+i*180:2180+i*110,430)});
  const needle=compass&&q('path[fill="#e8b525"]',compass);
  fade(animate,compass,2180,440);
  if(needle)animate(needle,[{transform:"rotate(-38deg)",transformOrigin:"0px 0px"},{transform:"rotate(4deg)",transformOrigin:"0px 0px",offset:.82},{transform:"rotate(0deg)",transformOrigin:"0px 0px"}],690,2460,ease);
  return {map,outline,base:map.firstElementChild,facets:all(".facet",map)};
}
const nums=p=>p.getAttribute("d").match(/-?\d+(?:\.\d+)?/g).map(Number);
function center(p){let v=nums(p);return [(v[0]+v[2]+v[4])/3,(v[1]+v[3]+v[5])/3]}
function connection(svg,animate){
  const {map,outline,base,facets}=common(svg,animate,"conexao");
  fade(animate,base,1850,700);
  fade(animate,outline,2320,540);
  const clip=q("clipPath path",svg);
  const points=make("g",{class:"motion-points","aria-hidden":"true"});map.append(points);
  const seen=new Set();
  for(const p of facets){
    const v=nums(p),[x,y]=center(p),rank=Math.hypot(x-395,y-267),delay=270+rank*2.15;
    const len=p.getTotalLength();
    // Edge drawing and fill are independent, so the diagram visibly precedes the plane.
    animate(p,[{stroke:"#f4df91",strokeOpacity:0,strokeDasharray:len+" "+len,strokeDashoffset:len},{stroke:"#f4df91",strokeOpacity:.8,strokeDasharray:len+" "+len,strokeDashoffset:0,offset:.8},{stroke:"#173b2c",strokeOpacity:.28,strokeDasharray:"none",strokeDashoffset:0}],630,delay,ease);
    animate(p,[{fillOpacity:0},{fillOpacity:1}],700,delay+550,ease);
    for(let i=0;i<6;i+=2){
      const k=v[i]+","+v[i+1];if(seen.has(k))continue;seen.add(k);
      if(clip&&clip.isPointInFill&&!clip.isPointInFill(new DOMPoint(v[i],v[i+1])))continue;
      const n=make("circle",{cx:v[i],cy:v[i+1],r:2.3,fill:"#f1e8d1"});points.append(n);
      animate(n,[{opacity:0},{opacity:1,offset:.24},{opacity:.82,offset:.58},{opacity:0}],720,Math.max(80,delay-140),ease);
    }
  }
  // Temporary points are kept transparent after their timeline, before canonical image restoration.
}
function encaixe(svg,animate){
  const {map,outline,base,facets}=common(svg,animate,"encaixe");
  const cp=map.getAttribute("clip-path"),fragmentGroup=make("g",{class:"motion-fragments"});
  map.after(fragmentGroup);
  fade(animate,base,2060,560);fade(animate,outline,2450,460);
  const outlinePath=q("clipPath path",svg);
  // Use the polygon to avoid scheduling fragments entirely outside the silhouette.
  const coords=nums(outlinePath),poly=[];for(let i=0;i<coords.length;i+=2)poly.push([coords[i],coords[i+1]]);
  const inside=(pt,P)=>{let c=false;for(let i=0,j=P.length-1;i<P.length;j=i++){const a=P[i],b=P[j];if((a[1]>pt[1])!==(b[1]>pt[1])&&pt[0]<(b[0]-a[0])*(pt[1]-a[1])/(b[1]-a[1])+a[0])c=!c}return c};
  const cross=(a,b,c)=>(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]);
  const intersects=(a,b,c,d)=>Math.max(Math.min(a[0],b[0]),Math.min(c[0],d[0]))<=Math.min(Math.max(a[0],b[0]),Math.max(c[0],d[0]))&&Math.max(Math.min(a[1],b[1]),Math.min(c[1],d[1]))<=Math.min(Math.max(a[1],b[1]),Math.max(c[1],d[1]))&&cross(a,b,c)*cross(a,b,d)<=0&&cross(c,d,a)*cross(c,d,b)<=0;
  for(const p of facets){
    const v=nums(p),t=[[v[0],v[1]],[v[2],v[3]],[v[4],v[5]]];
    if(!t.some(x=>inside(x,poly))&&!poly.some(x=>inside(x,t))&&!t.some((x,i)=>poly.some((y,j)=>intersects(x,t[(i+1)%3],y,poly[(j+1)%poly.length])))){p.remove();continue}
    const [x,y]=center(p),angle=Math.atan2(y-280,x-400),rank=Math.hypot(x-400,y-280),dx=Math.cos(angle)*(75+rank*.35),dy=Math.sin(angle)*(65+rank*.22),spin=(Number(p.dataset.order)%2===0?-1:1)*(18+rank*.06);
    const shell=make("g",{class:"motion-piece"}),inner=make("g",{"clip-path":cp});
    inner.append(p);shell.append(inner);fragmentGroup.append(shell);
    // Transform the shell after clipping its actual fragment, not the fixed map silhouette.
    animate(shell,[{transform:pivot(x,y,dx,dy,spin,.83),transformOrigin:"0px 0px",opacity:0},{transform:pivot(x,y,dx*.64,dy*.64,spin*.5,.94),transformOrigin:"0px 0px",opacity:1,offset:.28},{transform:pivot(x,y,-dx*.025,-dy*.025,0,1),transformOrigin:"0px 0px",opacity:1,offset:.87},{transform:pivot(x,y,0,0,0,1),transformOrigin:"0px 0px",opacity:1}],960,420+rank*3.7,ease);
  }
}
function viva(svg,animate){
  const {map,outline}=common(svg,animate,"viva");
  const defs=q("defs",svg),mask=make("mask",{id:svg.dataset.prefix+"-sweep",maskUnits:"userSpaceOnUse",x:0,y:0,width:800,height:600});
  defs.append(mask);map.setAttribute("mask","url(#"+mask.id+")");
  // Three adjacent strips enter from opposing directions, evoking layers of reading.
  for(let i=0;i<3;i++){
    const y=55+i*158,fromRight=i%2===1,x=fromRight?800:0;
    const r=make("rect",{x:0,y,width:800,height:158.2,fill:"white"});mask.append(r);
    animate(r,[{transform:"translateX("+x+"px) scaleX(0)",transformOrigin:"0px 0px"},{transform:"translateX("+x+"px) scaleX("+ (fromRight?-1:1)+")",transformOrigin:"0px 0px"}],1250,550+i*480,"cubic-bezier(.36,.12,.24,1)");
  }
  draw(animate,outline,420,1840);
}
window.tramaMotions={conexao:connection,encaixe,viva};
})();
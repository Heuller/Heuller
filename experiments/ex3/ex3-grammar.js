/* EX3 — Fio / deterministic visual grammar. No dependencies. */
(()=>{"use strict";
const families=["cartografia","foliacao","nervuras"];
const palette={paper:"#eff3fc",ink:"#111628",blue:"#274cff",warm:"#e85420",dark:"#121728",light:"#f1f5ff",nightBlue:"#94adff"};
const clamp=(x,a,b)=>Math.max(a,Math.min(b,x));
function rng(seed){let n=(Number(seed)>>>0)||1;return()=>{n=(Math.imul(n,1664525)+1013904223)>>>0;return n/4294967296}}
const fmt=n=>Number(n.toFixed(2));
function make(family,seed,width=960,height=300){if(!families.includes(family))throw Error("family");const r=rng(seed),mid=height*.5,amp=height*.28,step=width/8,phase=r()*Math.PI*2;const dots=[],paths=[];let points=Array.from({length:9},(_,i)=>[i*step,mid+(i===0||i===8?0:Math.sin(i*.92+phase)*amp*(.55+r()*.45))]);
const curve=(pts)=>pts.map((p,i)=>i===0?"M"+fmt(p[0])+" "+fmt(p[1]):"Q"+fmt((pts[i-1][0]+p[0])/2)+" "+fmt(pts[i-1][1])+" "+fmt(p[0])+" "+fmt(p[1])).join(" ");
paths.push({d:curve(points),kind:"spine"});
if(family==="cartografia"){
 for(let i=1;i<8;i++){const [x,y]=points[i],dir=i%2?-1:1,tx=clamp(x+step*(r()-.5)*1.35,0,width),ty=clamp(y+dir*height*(.17+r()*.14),height*.06,height*.94);paths.push({d:"M"+fmt(x)+" "+fmt(y)+" Q"+fmt(x+step*.18)+" "+fmt(ty)+" "+fmt(tx)+" "+fmt(ty),kind:"branch"});dots.push({x:tx,y:ty,r:i%3===0?3.4:1.7,accent:i%3===0});}
 points.slice(1,-1).forEach(([x,y],i)=>dots.push({x,y,r:i%2?2.5:4,accent:i===3}));
}else if(family==="foliacao"){
 for(let k=1;k<=9;k++){const offset=(k-5)*height*.053;const q=points.map(([x,y],i)=>[x,y+Math.sin(i*Math.PI/8)*offset]);paths.push({d:curve(q),kind:k===5?"spine":"branch"});}
 dots.push({x:points[4][0],y:points[4][1],r:4,accent:true});
}else{
 for(let i=1;i<8;i++){const [x,y]=points[i];for(const side of [-1,1]){const tx=x+step*(.3+r()*.6),ty=clamp(y+side*height*(.13+r()*.23),height*.06,height*.94);paths.push({d:"M"+fmt(x)+" "+fmt(y)+" Q"+fmt(x+step*.17)+" "+fmt(y+side*height*.05)+" "+fmt(tx)+" "+fmt(ty),kind:"branch"});dots.push({x:tx,y:ty,r:1.6,accent:i===4});}}
 dots.push({x:points[4][0],y:points[4][1],r:4,accent:true});
}
return{family,seed,width,height,paths,dots}}
function markup(model,options={}){const {width:w,height:h,paths,dots}=model;const color=options.color||"currentColor",accent=options.accent||color;return paths.map(p=>'<path class="ex3-'+p.kind+'" pathLength="1" d="'+p.d+'" fill="none" stroke="'+color+'" stroke-width="'+(p.kind==="spine"?1.6:.8)+'" opacity="'+(p.kind==="spine"?1:.62)+'" vector-effect="non-scaling-stroke"/>').join("")+dots.map(p=>'<circle class="ex3-node" cx="'+fmt(p.x)+'" cy="'+fmt(p.y)+'" r="'+p.r+'" fill="'+(p.accent?accent:color)+'" opacity="'+(p.accent?1:.75)+'"/>').join("")}
function svg(model,opts={}){return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 '+model.width+' '+model.height+'" width="'+model.width+'" height="'+model.height+'" fill="none">'+markup(model,opts)+'</svg>'}
window.Ex3Grammar=Object.freeze({families,palette,make,markup,svg});
})();
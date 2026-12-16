/* FPB P2.2: three independently authored matrices and choreographies. */
(()=>{"use strict";
const all=(s,n)=>[...n.querySelectorAll(s)],q=(s,n)=>n.querySelector(s);
const ease="cubic-bezier(.19,.75,.22,1)";
const at=(x,y,dx,dy,s=1,r=0)=>"translate("+(x+dx)+"px,"+(y+dy)+"px) rotate("+r+"deg) scale("+s+") translate("+(-x)+"px,"+(-y)+"px)";
const fade=(a,n,delay,duration=420)=>{if(n)a(n,[{opacity:0},{opacity:Number(getComputedStyle(n).opacity)}],duration,delay,ease)};
function share(svg,a){
 const left=q(".panel-left",svg),right=q(".panel-right",svg);
 a(left,[{transform:"scaleX(1.2)",transformOrigin:"48px 86px"},{transform:"none",transformOrigin:"48px 86px"}],1250,170,ease);
 a(right,[{transform:"scaleX(.8566)",transformOrigin:"752px 86px"},{transform:"none",transformOrigin:"752px 86px"}],1250,170,ease);
 const empty=q(".plate.empty",svg),full=q(".plate.full",svg);
 a(empty,[{transform:at(197,304,65,0,1.2),opacity:0,transformOrigin:"0px 0px"},{transform:at(197,304,65,0,1.2),opacity:1,transformOrigin:"0px 0px",offset:.23},{transform:"none",opacity:1,transformOrigin:"0px 0px"}],1450,210,ease);
 a(full,[{transform:at(526,298,-65,0,.824),opacity:0,transformOrigin:"0px 0px"},{transform:at(526,298,-65,0,.824),opacity:1,transformOrigin:"0px 0px",offset:.23},{transform:"none",opacity:1,transformOrigin:"0px 0px"}],1450,210,ease);
 const pieces=all(".morsel",svg);fade(a,q(".food-bed",svg),1530,950);
 pieces.forEach((n,index)=>{
   const x=+n.dataset.x,y=+n.dataset.y,i=+n.dataset.i;const angle=i*2.39996323;
   const dx=400-x+Math.cos(angle)*(32+i%4*7),dy=298-y+Math.sin(angle)*(25+i%4*6);
   a(n,[{transform:at(x,y,dx,dy,.25,-45),opacity:0,transformOrigin:"0px 0px"},{transform:at(x,y,dx*.52,dy*.52,.8,12),opacity:1,transformOrigin:"0px 0px",offset:.42},{transform:"none",opacity:1,transformOrigin:"0px 0px"}],960,1050+index/Math.max(1,pieces.length-1)*1204,ease);
 });
 fade(a,q(".utensils",svg),1720,600);fade(a,q(".annotation",svg),2750,500);
}

window.partilhaMotion=share;
})();
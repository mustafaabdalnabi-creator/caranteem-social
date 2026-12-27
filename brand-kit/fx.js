// shared helpers for style_*.html templates. Each template defines SC=[[beats,fn(lt,t)],...] and BPM, then calls FX.run(...)
const R='#C8102E',R2='#E0153A',W='#FFFFFF',K='#0B0B0E',K2='#111114',G='#8E8E96',P='#F7F6F3';
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lerp=(a,b,p)=>a+(b-a)*p;
const ease=x=>1-Math.pow(1-cl(x),3),eio=x=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const back=x=>{x=cl(x);const c=2;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
// pseudo-random, stable per seed (for jitter / torn edges / doodle wobble)
const rnd=s=>{const x=Math.sin(s*12.9898+78.233)*43758.5453;return x-Math.floor(x)};
const FX={run(SC,BPM,{tag='svg',flash='#fff',tail=0.6}={}){const B=60/BPM;let acc=0;const ST=SC.map(s=>{const a=acc;acc+=s[0];return a});
 window.TOTAL=acc*B+tail;window.CUTS=ST.map(x=>x*B);window.BEATS=ST;window.B=B;
 window.frame=t=>{let i=SC.length-1;for(let k=0;k<SC.length;k++)if(t>=ST[k]*B)i=k;const lt=t-ST[i]*B;
  let s=SC[i][1](lt,t);if(i>0&&lt<0.08&&flash)s+=(tag=='svg'?`<rect width="1080" height="1920" fill="${flash}" opacity="${0.3*(1-lt/0.08)}"/>`:`<div style="position:absolute;inset:0;background:${flash};opacity:${0.3*(1-lt/0.08)}"></div>`);
  document.getElementById('st').innerHTML=(window.DEF||'')+s};window.frame(0)}};
// SVG text that pops in (RTL by default)
function txt(l,x,y,size,fg,lt,w=900,a='middle',dir='rtl'){if(lt<0)return '';const p=back(lt/0.28);
 return `<text x="${x}" y="${y}" text-anchor="${a}" direction="${dir}" font-size="${size}" font-weight="${w}" fill="${fg}" transform="translate(${x} ${y-size/3}) scale(${0.6+0.4*p}) translate(${-x} ${-(y-size/3)})" opacity="${cl(p*1.5)}">${l}</text>`}

const { chromium } = require('playwright');const fs=require('fs'),vm=require('vm');
const ctx=vm.createContext({});vm.runInContext(fs.readFileSync('signs.js','utf8')+';globalThis.S=S;globalThis.F=F;',ctx);const {S,F}=ctx;
// items: key, face (h/v), size
const L=[];for(const k in S){const s=S[k];if(s.h)L.push([k,'h',s.W||480,s.H||120,s.h]);if(s.v)L.push([k,'v',88,420,s.v]);}
// shelf packing, 4 px gutters
const W=2048,g=6;L.sort((a,b)=>b[3]-a[3]||b[2]-a[2]);let x=g,y=g,sh=0;const pos={};const shelves=[];
for(const i of L){let s=shelves.find(s=>s.h>=i[3]&&s.h<=i[3]*1.7&&s.x+i[2]+g<=W);if(!s){s={y,h:i[3],x:g};shelves.push(s);y+=i[3]+g;}pos[i[0]+'|'+i[1]]=[s.x,s.y,i[2],i[3]];s.x+=i[2]+g;}
console.log('items',L.length,'height',y);
(async()=>{const b=await chromium.launch();const H=Math.max(y,1024),p=await b.newPage({viewport:{width:W,height:H},deviceScaleFactor:2});
 const css=Object.entries(F).map(([k,f])=>`@font-face{font-family:${k};src:url("fonts/${f.replace(/%/g,'%25')}.ttf");font-weight:100 900}`).join('');
 p.on('console',m=>console.log(m.text().slice(0,200)));p.on('requestfailed',r=>console.log('NG',r.url().slice(-60)));
 await p.goto('file://'+__dirname+'/page.html');
 await p.evaluate(async([css,items,pos])=>{document.querySelector('#ff').textContent=css;const o=document.querySelector('#o');
  o.innerHTML=items.map(([k,f,w,h,[pn,body]])=>{const [x,y]=pos[k+'|'+f];return `<div class="s" data-k="${k}|${f}" style="left:${x}px;top:${y}px;width:${w}px;height:${h}px">${pn[0]}${body}${pn[1]?`<div class="${pn[1]}"></div>`:''}</div>`;}).join('');
  const fam=new Set();o.querySelectorAll('span,text').forEach(s=>fam.add((s.style.fontFamily||s.getAttribute('font-family'))+'~'+s.textContent));await Promise.all([...fam].map(q=>{const[f,t]=q.split('~');return document.fonts.load('100px '+f,t);}));await document.fonts.ready;
  const c=document.createElement('canvas'),cx=c.getContext('2d',{willReadFrequently:true});c.width=1800;c.height=1800;
  // fit by ink, not by line box
  o.querySelectorAll('.t').forEach(d=>{const s=d.firstElementChild,cs=getComputedStyle(s),v=d.classList.contains('v'),bw=d.clientWidth,bh=d.clientHeight,t=s.textContent;let k,dx=0,dy=0;const rc=s.getBoundingClientRect();
   if(v){const n=[...t].length;k=Math.min(bw/(rc.width*.98),bh/(rc.height*.97));}
   else{cx.font=`${cs.fontStyle} ${cs.fontWeight} 100px ${cs.fontFamily}`;cx.letterSpacing=cs.letterSpacing==='normal'?'0px':cs.letterSpacing;const m=cx.measureText(t),iw=m.actualBoundingBoxLeft+m.actualBoundingBoxRight,ih=m.actualBoundingBoxAscent+m.actualBoundingBoxDescent;k=Math.min(bw*.98/iw,bh*.92/ih);
     const f=m.fontBoundingBoxAscent,g=m.fontBoundingBoxDescent;const base=(100-(f+g))/2+f;const mid=base-(m.actualBoundingBoxAscent-m.actualBoundingBoxDescent)/2;dy=50-mid;dx=(rc.width/2)-((m.actualBoundingBoxRight-m.actualBoundingBoxLeft)/2);
     if(d.style.justifyContent==='flex-start'){s.style.transformOrigin='left center';dx=0;}if(d.style.justifyContent==='flex-end'){s.style.transformOrigin='right center';dx=0;}}
   s.style.transform=`scale(${k}) translate(${dx}px,${dy}px)`;if(d.style.justifyContent==='center'){d.style.justifyContent='flex-start';s.style.position='absolute';s.style.left=(bw/2-rc.width/2)+'px';s.style.top=(bh/2-rc.height/2)+'px';}});
 },[css,L,pos]);
 await p.waitForTimeout(500);await p.screenshot({path:'c.png',omitBackground:true});
 // emission picture
 await p.evaluate(()=>{document.body.classList.add('m');const gr=e=>`rgb(${Math.round(e*255)},${Math.round(e*255)},${Math.round(e*255)})`;
  document.querySelectorAll('.s').forEach(s=>{const pn=s.querySelector('.p');let pe=.95;if(pn){pe=pn.dataset.pem!==undefined?+pn.dataset.pem:.4;if(pn.classList.contains('spot')){pn.style.background='radial-gradient(ellipse 34% 90% at 22% 0,#a8a8a8,transparent),radial-gradient(ellipse 34% 90% at 78% 0,#a8a8a8,transparent),#383838';pe=null;}else if(pn.classList.contains('cloth')){pn.style.background='#202020';pe=.12;}else pn.style.background=gr(pe);}else pe=.9;
   s.querySelectorAll('[data-em]').forEach(e=>{const v=e.dataset.em;if(pe===null&&v===''){e.style.visibility='hidden';return;}const q=v===''?pe:+v;if(e.tagName==='SPAN'){e.style.color=gr(q);const ts=e.style.textShadow;if(ts&&/0px 0px 0\.[24]/.test(ts)||/0\.42em/.test(ts||''))e.style.textShadow=`0 0 .05em ${gr(.8)},0 0 .3em ${gr(.35)}`;else e.style.textShadow='none';}
     else if(e.tagName==='svg')e.style.filter=`brightness(0) invert(${q})`;else if(e.style.background&&e.style.background!=='transparent')e.style.background=gr(q);});
   s.querySelectorAll('.r:not([data-em])').forEach(e=>e.style.filter=`brightness(0) invert(${pe===null?.3:pe})`);});});
 await p.screenshot({path:'e.png',omitBackground:true});await b.close();
 const M={};for(const k in S){const s=S[k];M[k]={g:s.g,sd:s.side,ty:s.ty,h:pos[k+'|h'],v:pos[k+'|v']};}fs.writeFileSync('map.json',JSON.stringify({W,H:y,M}));})();

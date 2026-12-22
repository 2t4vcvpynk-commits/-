// the same shift, same seed, on a phone with the kit and on phones without it: every person, coin and random number must agree
const { chromium } = require('playwright');const three=__dirname+'/tools/node_modules/three/build/three.min.js',crypto=require('crypto');
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const R=[];
await Promise.all(['','__NOIZKIT','__NOPROPS'].map(async mode=>{const p=await b.newPage({viewport:{width:200,height:100}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.addInitScript(m=>{window.__TEST__=1;if(m)window[m]=1;},mode);await p.route('https://cdnjs.cloudflare.com/**',r=>r.abort());
 await p.route('**/onope/index.html',async r=>{const q=await r.fetch();let t=await q.text();t=t.replace('Object.assign(window.__G,{IZK,','Object.assign(window.__G,{seedR,get RS(){return RS},IZK,');await r.fulfill({response:q,body:t});});
 await p.route('**/three.min.js',r=>r.fulfill({path:three,contentType:'text/javascript'}));
 await p.goto('http://127.0.0.1:3411/onope/index.html');await p.waitForTimeout(1000);await p.evaluate(()=>setTimeout(()=>document.querySelector('#go').click(),0));
 await p.waitForFunction(m=>window.__G&&__G.W.home&&(m?1:__G.IZK.on)&&(m==='__NOPROPS'||__G.PROPS.ok),mode,{timeout:100000});
 const r=await p.evaluate(()=>{const G=window.__G,W=G.W;G.renderer.render=()=>{};G.startMulti(777);W.home=false;W.outside=false;W.commute=false;G.openGuestShop();W.guest=false;G.player.x=0;G.player.z=-1.95;G.seedR(12345);const T=[];const t0=performance.now();let i=0;
  for(;i<30*300&&performance.now()-t0<70000;i++){if(i===3000)G.startStudents(G.SLOTS.find(s=>s.kind==='table'&&!s.party));const a=i*.013;G.simStep(1/30,[{mx:0,mz:0,yaw:0,pitch:0,a:0,aid:0,atk:0,sh:0,ac:0},{mx:Math.sin(a),mz:Math.cos(a*.7),yaw:a*.5,pitch:-.3,a:i%45===0?1:0,aid:0,atk:0,sh:i%400===0?1:0,ac:0}]);
   if(i%150===0)T.push([i,G.hashState(),G.W.money,G.player.x.toFixed(5),G.player.z.toFixed(5),...G.regulars.concat(G.customers).map(c=>c.g?c.g.position.x.toFixed(4)+'/'+c.g.position.z.toFixed(4):'')].join());}return{n:i,T,m:W.money,rg:G.regulars.length};});
 R.push([mode||'kit',r]);console.log(mode||'kit',r.n,'money',r.m,'regulars',r.rg,crypto.createHash('md5').update(r.T.join('|')).digest('hex').slice(0,10),errs.slice(0,2));}));
 const n=Math.min(...R.map(r=>r[1].T.length));for(const r of R.slice(1)){let d=-1;for(let i=0;i<n;i++)if(r[1].T[i]!==R[0][1].T[i]){d=i;break;}console.log(R[0][0],'vs',r[0],d<0?'same for '+n+' samples':'differs at '+R[0][1].T[d].slice(0,200)+'\n   '+r[1].T[d].slice(0,200));}await b.close();})();

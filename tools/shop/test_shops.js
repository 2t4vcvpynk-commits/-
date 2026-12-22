// each shop: hit boxes, obstacles, aim blockers and random stream must be the same with and without its looks
const { chromium } = require('playwright');const three=__dirname+'/tools/node_modules/three/build/three.min.js',crypto=require('crypto');
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const R={};
await Promise.all(['','__NOSHOPKIT'].map(async mode=>{const p=await b.newPage({viewport:{width:420,height:200}});const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('response',r=>{if(r.status()>=400)errs.push(r.status()+' '+r.url());});
 await p.addInitScript(m=>{window.__TEST__=1;window.__NOPREBUILD=1;if(m)window[m]=1;},mode);await p.route('https://cdnjs.cloudflare.com/**',r=>r.abort());await p.route('**/three.min.js',r=>r.fulfill({path:three,contentType:'text/javascript'}));
 await p.goto('http://127.0.0.1:3411/onope/index.html');await p.waitForTimeout(1000);await p.evaluate(()=>setTimeout(()=>document.querySelector('#go').click(),0));
 await p.waitForFunction(()=>window.__G&&window.__G.W.home&&__G.PROPS.ok&&__G.VK.state!=='load',null,{timeout:80000});await p.evaluate(()=>{const G=window.__G;window.rr=G.renderer.render;G.renderer.render=()=>{};G.W.home=false;});
 for(const st of process.argv.slice(2)){await p.evaluate(s=>window.__G.enterStore(s),st);await p.waitForTimeout(mode?1500:7000);
 const r=await p.evaluate(st=>{const G=window.__G,S=G.STORES[st];S.scene.updateMatrixWorld(true);const oc=G.occluders?G.occluders(S.scene):[];
  return{kg:!!S.kg,n:S.hits.length,oc:oc.length,h:JSON.stringify(S.hits.map(h=>[h.userData.hid,h.userData.price,h.userData.cloth,h.userData.register,...h.matrixWorld.elements.map(v=>v.toFixed(3)),h.geometry.parameters.width,h.geometry.parameters.height,h.geometry.parameters.depth])),o:JSON.stringify(S.obst),occ:JSON.stringify(oc.map(o=>o.matrixWorld?o.matrixWorld.elements.map(v=>v.toFixed(3)):o)),r:G.R_&&G.R_.state};},st);
 const m=x=>crypto.createHash('md5').update(x||'').digest('hex').slice(0,8);console.log((mode||'kit').padEnd(12),st,r.kg,r.n,r.oc,m(r.h),m(r.o),m(r.occ),errs.slice(0,3));}}));await b.close();})();

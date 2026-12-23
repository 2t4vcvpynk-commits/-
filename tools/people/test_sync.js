// the people kit must not touch the simulation: random stream, hit targets, blockers, positions after a busy evening
const { chromium } = require('playwright');const crypto=require('crypto');const three=__dirname+'/tools/node_modules/three/build/three.min.js';const occ=JSON.parse(require('fs').readFileSync(__dirname+'/occ.json'))[0].js;
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
 for(const mode of['__NOPPL','__NOPPL','kit','kit']){const p=await b.newPage({viewport:{width:300,height:150}});const errs=[];p.on('pageerror',e=>errs.push(e.message+(e.stack||'').slice(0,300)));
 await p.addInitScript(m=>{window.__TEST__=1;window[m]=1;},mode);await p.route('https://cdnjs.cloudflare.com/**',r=>r.abort());await p.route('**/three.min.js',r=>r.fulfill({path:three,contentType:'text/javascript'}));await p.route('**/onope/index.html',r=>r.fulfill({body:require('fs').readFileSync(__dirname+'/../shop/index_p.html','utf8').replace('window.__G={','window.__G={X_:{MP,startMulti,det:detMath,hash:hashState,quant:quantize,persons},'),contentType:'text/html'}));
 await p.goto('http://127.0.0.1:3411/onope/index.html');await p.waitForTimeout(1000);await p.evaluate(()=>setTimeout(()=>document.querySelector('#go').click(),0));await p.waitForFunction(()=>window.__G&&__G.W.home&&__G.PROPS.ok&&__G.IZK.state!=='load',null,{timeout:100000});
 await p.waitForFunction(m=>m==='__NOPPL'||__G.PPL.state==='ready',mode,{timeout:60000});await p.waitForTimeout(3000);
 const r=await p.evaluate(()=>{const G=window.__G,X=G.X_;G.renderer.render=()=>{};window.requestAnimationFrame=()=>0;X.MP.role='host';X.startMulti(777);const W=G.W;
  const idle=()=>({mx:0,mz:0,yaw:0,pitch:0,a:0,aid:0,atk:0,sh:0,ac:0}),H=[];let kits=0,mx=0;X.MP.replay=true;
  X.det(true);try{W.home=false;W.outside=false;W.commute=false;G.openGuestShop();W.guest=false;const K=['pair','trio','trio','pair','company','company','company'];G.SLOTS.forEach((s,i)=>{if(i===0)G.startStudents(s);else G.spawnParty(K[i],s.kind==='table'?(i%2?4:3):6,s);});
   for(let t=0;t<30*150;t++){G.simStep(1/30,[idle(),idle()]);X.quant();if(t%60===0){H.push(X.hash());const P=X.persons();kits=Math.max(kits,P.filter(c=>c.rig&&c.rig.kit).length);mx=Math.max(mx,P.length);}}}finally{X.det(false);}
  G.mainScene.updateMatrixWorld(true);const O=G.occluders(G.mainScene).map(m=>m.type+m.matrixWorld.elements.map(v=>v.toFixed(3)).join());let hit=0;G.mainScene.traverse(o=>{if(o.isMesh&&o.userData.st)hit++;});
  return{H,kits,mx,h:O.length,O:O.join('|'),hit,run:W.running};});
 const h=s=>crypto.createHash('md5').update(s).digest('hex').slice(0,8);console.log(mode,'max people',r.mx,'kit',r.kits,'samples',r.H.length,'sync',h(r.H.join()),'occ',r.h,h(r.O),'hit',r.hit,r.run,errs.slice(0,3));if(global.A){const k=r.H.findIndex((v,i)=>v!==global.A[i]);console.log('first difference',k);}else global.A=r.H;await p.close();}
 await b.close();})();

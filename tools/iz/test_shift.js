// plays a whole shift at high speed: who walks where, does everything get served, any errors
const { chromium } = require('playwright');const three=__dirname+'/tools/node_modules/three/build/three.min.js';
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage({viewport:{width:320,height:160}});const errs=[];p.on('pageerror',e=>errs.push(e.message+(e.stack||'').slice(0,400)));
 await p.addInitScript(()=>{window.__TEST__=1;window.__NOIZKIT=1;window.__NOPROPS=0;});await p.route('https://cdnjs.cloudflare.com/**',r=>r.abort());await p.route('**/three.min.js',r=>r.fulfill({path:three,contentType:'text/javascript'}));
 await p.goto('http://127.0.0.1:3411/onope/index.html');await p.waitForTimeout(1200);await p.evaluate(()=>setTimeout(()=>document.querySelector('#go').click(),0));
 await p.waitForFunction(()=>window.__G&&window.__G.PROPS&&window.__G.PROPS.ok&&window.__G.W.home,null,{timeout:90000});await p.waitForTimeout(800);
 const mode=process.argv[2]||'work';
 const r=await p.evaluate(async mode=>{const G=window.__G,W=G.W,log=[];let now=0;const say=(...a)=>log.push(Math.round(now)+': '+a.join(' '));
  W.home=false;W.outside=false;W.commute=false;G.openGuestShop();if(mode==='work'){W.guest=false;}
  G.player.x=0;G.player.z=-1.95;const wrong={},seen=new Set();const maxWait={};let slotN=0;const stuck=new Map();
  const solid=(x,z)=>x>-4.55&&x<4.5&&z<-2.7&&z>-3.85||x>-4.5&&x<4.2&&z>-1.2&&z<-.5||x>7.1&&z>-7.3&&z<-7.1||x>5.35&&x<5.55&&z<-5.8||x<-7.05&&(z<-5.4||z>-4.4)||z<-10.35||(z<-7.12&&z>-7.25&&x>-4.6&&x<3.6)||[-4.625,-2.575,-.525,1.525,3.575].some(q=>Math.abs(x-q)<.04&&z<-5.9&&z>-7.1)||[-3.6,-1.55,.5,2.55].some(q=>Math.abs(x-q)<.3&&z<-5.95&&z>-7);
  const t0=performance.now();
  for(let i=0;i<30*60*14&&performance.now()-t0<40000;i++){now+=1/30;G.simStep(1/30,[{mx:0,mz:0,yaw:0,pitch:0,a:0,aid:0,atk:0,sh:0,ac:0}]);
   if(i%15===0){const L=[...G.persons(),...G.CREW_NOW];new Set(L).forEach(q=>{if(!q.g||!q.g.visible)return;const a=q.g.position;if(!isFinite(a.x+a.y+a.z)){wrong.nan=1;return;}const sit=q.state==='seated'||0;if(solid(a.x,a.z)){const k=[q.crew||q.state||q.st||'?',a.x.toFixed(1),a.z.toFixed(1)].join(' ');wrong[k]=(wrong[k]||0)+1;}});}
   if(mode==='stud'&&i===30*10){const sl=G.SLOTS.find(s=>s.kind==='table'&&!s.party);G.startStudents(sl);say('students at',sl.name);}
   if(mode==='stud'&&i===30*400){G.startClosing();say('closing');}
   if(i%900===0&&i){say('t',W.t.toFixed(0),'cust',G.customers.length,'reg',G.regulars.length,'part',G.PARTIES.map(P=>P.slot.name+':'+P.st+':'+P.members.length+':'+P.served).join(','),'money',W.money,'crew',G.CREW_NOW.map(q=>(q.crew||'').slice(0,2)+(q.job||'')+'@'+q.g.position.x.toFixed(1)+','+q.g.position.z.toFixed(1)).join(' '),'SG',G.SG.st||'',G.SG.members?G.SG.members.map(q=>q.g.position.x.toFixed(1)+','+q.g.position.z.toFixed(1)).join(' '):'','mk',G.MAKA.on||'');}
   if(i%3000===0)await new Promise(r=>setTimeout(r,0));}
  return{log,wrong,now};},mode);
 console.log(r.log.join('\n'));console.log('sim',r.now,'in solids:',JSON.stringify(r.wrong));console.log(errs.slice(0,4).join('\n')||'no errors');await b.close();})();

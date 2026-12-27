// two phones over the real server: make a room, join, play S seconds, optional cut. node net2.js html [secs] [cut]
const L_=require('./lib');const [,,html,S='40',cut]=process.argv;
(async()=>{const b=[await L_.launch(),await L_.launch()];const P=[];for(const x of b)P.push(await L_.open(x,html,{w:320,h:160,noppl:1,prebuild:1,lang:(process.env.LG||'ja,ja').split(',')[P.length]}));
for(const p of P)await p.ev(`window.HS={};{const h0=hashState;hashState=function(){const h=h0();if(MP.on&&!MP.replay)HS[MP.tick]=h;return h;};}0`).catch(e=>console.log('hook',e.message.slice(0,120)));
const st=p=>p.ev(`({t:MP.tick,on:MP.on,run:W.running,stall:+MP.stall.toFixed(2),D:MP.myD,room:!!MP.room,msg:$('#mpMsg').textContent,oops:OOPS})`);
await P[0].ev(`$('#mpBtn').click();$('#mpNm').value='あ';$('#mpNm').dispatchEvent(new Event('change'));$('#mkRoom').click();0`);await P[0].waitForTimeout(2500);const code=await P[0].ev('MP.code');console.log('room',code);
await P[1].ev(`$('#mpBtn').click();$('#mpNm').value='い';$('#mpNm').dispatchEvent(new Event('change'));$('#roomIn').value='${code}';$('#joinRoom').click();0`);await P[1].waitForTimeout(2500);
for(let k=0;k<4;k++){await P[0].waitForTimeout(3000);console.log(JSON.stringify([await st(P[0]),await st(P[1]),await P[0].ev('[MP.partner,MP.wready,MP.verOk,MP.pn]'),await P[1].ev('[MP.partner,MP.hostIn,MP.verOk,MP.code]')]));}
await P[0].waitForFunction(()=>!document.querySelector('#mpStart').hidden,null,{timeout:30000});await P[0].ev(`$('#mpStart').click();0`);
for(const p of P)await p.waitForFunction(()=>__G.ev_('MP.on&&W.running&&MP.tick>5'),null,{timeout:90000});
for(let i=0;i<+S/5;i++){for(const p of P)await p.ev(`stick.x=(Math.random()-.5);stick.y=-Math.random();view.yaw+=Math.random();0`).catch(()=>{});await P[0].waitForTimeout(5000);if(cut&&i===2){await P[1].ev(`window.__ws=1;0`);await P[1].context().setOffline(true);await P[1].waitForTimeout(6000);await P[1].context().setOffline(false);}}
const s=[await st(P[0]),await st(P[1])];const H=[await P[0].ev('HS'),await P[1].ev('HS')];const K=Object.keys(H[0]).filter(k=>k in H[1]);const bad=K.filter(k=>H[0][k]!==H[1][k]);
console.log(JSON.stringify(s));console.log('hashes',K.length,'different',bad.length,'errors',JSON.stringify([P[0].E,P[1].E]),K.length>3&&!bad.length?'PASS':'FAIL');for(const x of b)await x.close();})().catch(e=>{console.log('FAIL',e.message.slice(0,600));process.exit(1);});

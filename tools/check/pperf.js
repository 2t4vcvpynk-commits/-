// JS cost of the police at full level, solo, sim + draw side: node pperf.js html
const L_=require('./lib');const [,,html]=process.argv;(async()=>{const b=await L_.launch(),p=await L_.open(b,html,{w:300,h:150,noppl:1});await p.ev(L_.fs.readFileSync(__dirname+'/mfin.js','utf8'));await p.evaluate(()=>MF.start(0,5,2));
await p.ev(`MF.cmd([0,"out"]);MF.cmd([1,"out"]);W.commute=false;W.t=-300;withPlayer(0,()=>{player.x=-9;player.z=12;setHand({type:'weapon',w:'ak'});});withPlayer(1,()=>{player.x=70;player.z=-60;});
 window.C={};window.wrap=(n,g,s)=>{C[n]=[0,0,0];s((...a)=>{const t=performance.now(),r=g(...a),d=performance.now()-t;C[n][0]+=d;C[n][1]++;C[n][2]=Math.max(C[n][2],d);return r;});};
 {const f=peopleStep;wrap('people',f,v=>peopleStep=v);}{const f=trafficSim;wrap('traffic',f,v=>trafficSim=v);}
 try{const f=plcSim;wrap('plcSim',f,v=>plcSim=v);const g=plcOut;wrap('plcOut',g,v=>plcOut=v);const h=pfMake;wrap('pfMake',h,v=>pfMake=v);}catch(e){}
 window.run=(n)=>{for(let k=0;k<n;k++){players[0].P.hp=100;const a={...IDLE(),yaw:view.yaw,pitch:view.pitch};MF.step([enc(a),enc(IDLE())],1);}const o={};for(const k in C){o[k]=[+(C[k][0]/(C[k][1]||1)).toFixed(3),C[k][1],+C[k][2].toFixed(2)];C[k]=[0,0,0];}return JSON.stringify(o);};0`);
await p.ev('run(150)');console.log('calm ',await p.ev('run(300)'));
await p.ev(`typeof crime==='function'?withPlayer(0,()=>crime(400)):0;0`);for(let i=0;i<4;i++)console.log('lvl5 ',await p.ev('run(250)'));
console.log(await p.ev(`typeof PLC==='undefined'?'-':PLC.U.map(u=>u.st).join()`),JSON.stringify([await p.evaluate(()=>[__G.OOPS,MF.err]),p.E]));await b.close();})().catch(e=>{console.log('FAIL',e.message.slice(0,500));process.exit(1);});

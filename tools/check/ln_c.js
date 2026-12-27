// random play in another language; prints every Japanese string that reached the page untranslated. node ln_c.js html lang seed day ticks
const L_=require('./lib');const [,,html,lang,seed,day,T]=process.argv;(async()=>{const b=await L_.launch(),p=await L_.open(b,html,{w:300,h:150,noppl:1,lang});await p.ev(L_.fs.readFileSync('mfin.js','utf8'));await p.evaluate(([s,d])=>MF.start(0,s,d),[+seed,+day]);await p.evaluate(()=>{LN.miss=new Set();MF.pal=1;});
await p.ev(`window.__run=n=>{for(let k=0;k<n;k++){if(MF.t%200===1){const pl=['shop','shop','out',...Object.keys(STORES)],w=pl[MF.rnd()*pl.length|0];detMath(true);try{MF.cmd([0,w]);MF.cmd([1,w]);}finally{detMath(false);}}if(MF.t%400===300&&MF.rnd()<.5){detMath(true);try{MF.cmd([0,'t']);}finally{detMath(false);}}if(!MF.step([MF.gen(0),MF.gen(1)],k%4===0))return 0;
 try{LNT(promptView?($('#prompt').textContent):'');}catch(e){}window.LN.flush();}
 for(const L of [hits,OUT.hits,HOME.hits,...Object.values(STORES).map(s=>s.hits)])(L||[]).forEach(h=>{const s=h.userData.st;if(s&&s.prompt)try{const t=vis(()=>s.prompt());if(t)promptView(String(t));}catch(e){}});
 window.LN.flush();return 1;};0`);
let t=0;const t0=Date.now();while(t<+T&&Date.now()-t0<45000){if(!await p.evaluate(()=>__run(60)))break;t+=60;}
const m=await p.evaluate(()=>[[...LN.miss],__G.OOPS,MF.err]);console.log(lang,seed,'ticks',t,JSON.stringify(m[1]).slice(0,300),JSON.stringify(m[2]).slice(0,300),p.E);console.log(m[0].map(x=>'M '+x).join('\n'));await b.close();})().catch(e=>{console.log('FAIL',e.message.slice(0,600));process.exit(1);});

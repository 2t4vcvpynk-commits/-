// title and its panels in each language. node ln_a.js html dpr langs
const L_=require('./lib');(async()=>{const b=await L_.launch();for(const lang of (process.argv[4]||'ja,en,zh,ko').split(',')){const p=await L_.open(b,process.argv[2],{lang,fonts:1,dpr:+(process.argv[3]||1)});
await p.evaluate(()=>{if(window.LN)LN.miss=new Set();});await p.waitForTimeout(5500);await p.screenshot({path:`t/la_${lang}_0.png`});
let i=1;for(const s of ['#soBtn','#mpBtn','#howBtn']){await p.ev(`$('${s}').click();0`);await p.waitForTimeout(900);await p.screenshot({path:`t/la_${lang}_${i++}.png`});await p.ev(`pnOpen(null);0`);await p.waitForTimeout(500);}
await p.ev(`$('#pfChip').click();0`);await p.waitForTimeout(2500);await p.screenshot({path:`t/la_${lang}_${i++}.png`});await p.ev(`$('#kdTabs button:nth-child(3)').click();0`);await p.waitForTimeout(400);await p.screenshot({path:`t/la_${lang}_${i++}.png`});
console.log(lang,JSON.stringify([p.E,await p.evaluate(()=>[[...LN.miss||[]],__G.OOPS])]));await p.close();}await b.close();})().catch(e=>{console.log('FAIL',e.message.slice(0,600));process.exit(1);});

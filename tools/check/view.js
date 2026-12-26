// node view.js html shots.js out [every=1|3] [dpr] : renders shots through the lockstep. shot=[name,code,ticks,input0,input1,repeats]
const L_=require('./lib');const [,,html,set,out,every='3',dpr='1']=process.argv;const L=require('./'+set);
(async()=>{const b=await L_.launch(),p=await L_.open(b,html,{dpr:+dpr});await p.ev(L_.fs.readFileSync(__dirname+'/mfin.js','utf8').replace('renderer.render=()=>{};',`renderer.setPixelRatio(${dpr});`));await p.evaluate(()=>MF.start(0,5,2));
await p.addStyleTag({content:'body>*:not(canvas):not(#game):not(.lb){visibility:hidden}canvas{visibility:visible}'});
await p.ev(`window.__SV=(n,A,B)=>{for(let k=0;k<n;k++){const a={...IDLE(),yaw:view.yaw,pitch:view.pitch,...A},b={...IDLE(),...B};MF.step([enc(a),enc(b)],0);MP.acc=TICK;if(k>n-14||k%${every}===0){viewUpdate(.033);const r=renderer.render;if(k<n-1){renderer.render=()=>{};render(.033);renderer.render=r;}else{TL.sd=null;if(typeof FLR!=='undefined')FLR.sc=null;render(.033);}}}};0`);
for(let i=0;i<L.length;i++){const[n,pre,ticks,I0,I1,wait]=L[i];await p.ev('LOG=0;'+pre);for(let k=0;k<(wait||1);k++){await p.ev(`__SV(${ticks||10},${I0||'{}'},${I1||'{}'})`);if(wait)await p.waitForTimeout(400);}const v=await p.ev('LOG||""');if(v)console.log(n,v);await p.screenshot({path:`t/${out}_${i}.png`});}
console.log('done',L.length,JSON.stringify([await p.evaluate(()=>[__G.OOPS,MF.err]),p.E]));await b.close();
require('child_process').execFileSync('python3',['-c',`
from PIL import Image
n=${L.length};c=min(n,2);W=${844*dpr};H=${390*dpr};o=Image.new('RGB',(W*c,H*((n+c-1)//c)))
for i in range(n):o.paste(Image.open('t/${out}_%d.png'%i).convert('RGB'),((i%c)*W,(i//c)*H))
o.save('t/${out}.png')`]);})().catch(e=>{console.log('FAIL',e.message.slice(0,700));process.exit(1);});

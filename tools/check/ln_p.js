// the screens of play in one language. node ln_p.js html lang part dpr -> t/lp_<lang>_<part>.png (2 across)
const L_=require('./lib');const [,,html,lang,part='a',dpr='1']=process.argv;
const S={a:[
 ['work',`player.x=-1;player.z=-4.1;view.yaw=2.6;view.pitch=-.12;`,1100],
 ['slips',`odAll.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,cancelable:true}));`,6],
 ['menu',`odB.hidden=true;openMenu(true);renderMenu(true);`,6],
 ['voice',`openMenu(false);sub('一人飲みのおじさん','すみません、唐揚げおかわりお願いします','');toast('お知らせ|10月21日は18時で閉館');aimSet=1;`,6],
 ['copask',`openCopAsk();`,6],
 ['sleep',`$('#copAsk').hidden=true;openSleepAsk();`,6]],
b:[['home',`P.phone=true;phoneTab='home';$('#toast').style.display='none';`,40],['chats',`phoneTab='line';phoneChat=null;renderPhone();`,8],['chat',`phoneChat=lineThreads()[0].id;renderPhone();`,8],['map',`phoneTab='map';mapZoom=false;phoneChat=null;renderPhone();`,8],['bank',`phoneTab='bank';renderPhone();`,8],['health',`phoneTab='health';renderPhone();`,8],['ton',`phoneTab='tonkichi';renderPhone();`,8],['chat2',`phoneTab='line';phoneChat=lineThreads()[1].id;renderPhone();`,8]],
c:[['shift',`W.t=-300;DAY.n=3;PCV.on=false;W.home=true;W.outside=false;if(!HOME.built)buildHome();player.x=HX;player.z=0;DAY.shift=[null,null];openShiftUI();`,30],['look',`pcClose(true);openLookUI('closet');`,10],['hair',`$('#lookUI').hidden=true;openLookUI('salon');`,10],['gym',`$('#lookUI').hidden=true;openGymUI();`,10],
 ['slip',`$('#gymUI').hidden=true;W.t=W.dur;W.money=48200;W.happy=9;W.conf=2;W.vomit=1;W.wage=5200;endGame({});`,-1],['arrest',`$('#result').hidden=true;W.running=true;endGame({arrest:'傷害',rank:'罰金30,000円'});`,-1]],
e:[['main',`openMenu(true);$('#actMenu').classList.add('show');`,3],['emote',`WHEEL='emote';renderMenu(true);`,3],['arms',`OWN.arms=[...WKEYS];W.outside=true;WHEEL='arms';renderMenu(true);`,1],['pc',`openMenu(false);W.outside=false;sub('権田','昨日の締め、ゴミ出しがそのままだったよ…頼むね','');`,4],
 ['car',`OWN.arms=0;MF.cmd([0,'out']);CAR.inCar=true;CAR.cam=true;CAR.engine=true;`,30],['crash',`W.running=true;CAR.inCar=false;endGame({crash:['事故','時速62kmで建物に衝突']});`,-1]],
d:[['dayend',`W.slept=true;DAY.choosing=true;dayEndView();`,40]]}[part];
(async()=>{const b=await L_.launch(),p=await L_.open(b,html,{lang,fonts:1,dpr:+dpr,noppl:part!=='a'});await p.ev(L_.fs.readFileSync('mfin.js','utf8').replace('renderer.render=()=>{};',`renderer.setPixelRatio(${dpr});`));await p.evaluate(()=>MF.start(0,3,4));await p.evaluate(()=>{if(window.LN)LN.miss=new Set();});
await p.ev(`W.t=5;W.commute=true;MF.cmd([0,'shop']);MF.cmd([1,'shop']);window.__R=n=>{const r=renderer.render;renderer.render=()=>{};for(let k=0;k<n;k++){MF.step([enc({...IDLE(),yaw:view.yaw,pitch:view.pitch}),enc(IDLE())],0);if(n<100||k%8===0||k>n-10){viewUpdate(.033);if(k===n-1){renderer.render=r;TL.sd=null;}if(n<100||k>n-10)render(.033);}}renderer.render=r;};0`);
let i=0;for(const[n,c,t]of S){try{await p.ev(`{${c}}0`);if(t>0)await p.ev(`__R(${t});0`);}catch(e){console.log(n,e.message.slice(0,200));}await p.waitForTimeout(t<0?1800:700);await p.screenshot({path:`t/lp_${lang}_${part}_${i++}.png`});}
console.log(lang,part,JSON.stringify([p.E,await p.evaluate(()=>[[...LN.miss||[]],__G.OOPS,MF.err])]));
// text wider than the box it sits in
console.log(await p.evaluate(()=>[...document.querySelectorAll('button,.pill,.am *,.ph-in *')].filter(e=>e.offsetParent&&e.scrollWidth>e.clientWidth+2&&e.clientWidth>0&&!e.childElementCount).slice(0,12).map(e=>e.className+':'+e.textContent.slice(0,40)).join(' | ')));
await b.close();require('child_process').execFileSync('python3',['-c',`
from PIL import Image
n=${S.length};W=${844*dpr};H=${390*dpr};o=Image.new('RGB',(W*2,H*((n+1)//2)))
for i in range(n):o.paste(Image.open('t/lp_${lang}_${part}_%d.png'%i).convert('RGB'),((i%2)*W,(i//2)*H))
o.save('t/lp_${lang}_${part}.png')`]);})().catch(e=>{console.log('FAIL',e.message.slice(0,600));process.exit(1);});

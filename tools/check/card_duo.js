// two phones in one room: partner's card, both together, saved picture
const L_=require('./lib');const html=process.argv[2];(async()=>{const b=[await L_.launch(),await L_.launch()];const P=await Promise.all(b.map(x=>L_.open(x,html,{dpr:1})));const S=[["たくみ",0,{b:3,p:2,t:-1,x:3,l:0,f:0,w:5,v:2,m:'一杯目は任せて',g:1},{h:0,c:0}],["ゆい",7,{b:7,p:6,t:3,l:1,f:1,w:7,v:10,m:'ラストまでいます',g:3,s:3},{h:7,c:2}]];
for(const i of[0,1])await P[i].ev(`PROF.nm='${S[i][0]}';PROF.col=${S[i][1]};PROF.cd=cdOk(${JSON.stringify(S[i][2])});PROF.look=${JSON.stringify(S[i][3])};PROF.d=${12-i*5};PROF.b=${58200-i*9000};0`);
await P[0].ev(`$('#mpBtn').click();$('#mkRoom').click();0`);await P[0].waitForTimeout(1800);const code=await P[0].ev('MP.code');await P[1].ev(`$('#mpBtn').click();$('#roomIn').value='${code}';$('#joinRoom').click();0`);
await P[0].waitForFunction(()=>!document.querySelector('#mpDuo').hidden,null,{timeout:30000});await P[1].waitForFunction(()=>!document.querySelector('#mpDuo').hidden,null,{timeout:30000});await P[0].waitForTimeout(4000);await P[0].screenshot({path:'t/duo_0.png'});
const w=p=>p.waitForFunction(()=>__G.ev_('KD.on&&KD.e>=1&&KD.A.every(a=>a.ok&&a.v>=1)'),null,{timeout:40000}).catch(()=>console.log('slow'));
await Promise.all([P[0].click('#mpDuo').then(()=>w(P[0])),P[1].click('#mpWho [data-kd="1"]').then(()=>w(P[1]))]);await P[0].waitForTimeout(500);await P[0].screenshot({path:'t/duo_1.png'});await P[1].screenshot({path:'t/duo_2.png'});
console.log('sv',await P[0].ev(`{const c=kdShot();window.__u=c.toDataURL('image/jpeg',.9);[c.width,c.height,__u.length]}`));L_.fs.writeFileSync('t/duo_s.jpg',Buffer.from((await P[0].evaluate(()=>window.__u)).split(',')[1],'base64'));
await P[1].click('#kdX');await P[1].waitForTimeout(500);await P[1].screenshot({path:'t/duo_3.png'});await P[0].click('#kdX');await P[0].click('#mpStart');await P[0].waitForFunction(()=>__G.ev_('MP.on&&W.running&&MP.tick>5'),null,{timeout:60000});console.log('started',JSON.stringify(P.map(p=>p.E)),await P[0].ev('JSON.stringify([OOPS,KD.on,renderer.getPixelRatio()])'),await P[1].ev('JSON.stringify([OOPS,KD.on])'));for(const x of b)await x.close();
require('child_process').execFileSync('python3',['-c',`
from PIL import Image
o=Image.new('RGB',(1688,780+475))
for i in range(4):o.paste(Image.open('t/duo_%d.png'%i).convert('RGB'),(i%2*844,i//2*390))
o.paste(Image.open('t/duo_s.jpg').resize((844,475)),(0,780));o.save('t/duo.png')`]);})().catch(e=>{console.log('FAIL',e.message.slice(0,600));process.exit(1);});

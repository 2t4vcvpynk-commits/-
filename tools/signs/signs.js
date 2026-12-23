// every sign of the town, drawn one by one. T = fitted text, panels by material
const F={bo:'YujiBoku-Regular',sy:'YujiSyuku-Regular',mai:'YujiMai-Regular',reg:'ReggaeOne-Regular',rok:'RocknRollOne-Regular',ram:'RampartOne-Regular',dot:'DotGothic16-Regular',pot:'PottaOne-Regular',yus:'YuseiMagic-Regular',dec:'KaiseiDecol-Bold',tok:'KaiseiTokumin-ExtraBold',opt:'KaiseiOpti-Bold',har:'KaiseiHarunoUmi-Bold',ant:'ZenAntique-Regular',mar:'ZenMaruGothic-Bold',marb:'ZenMaruGothic-Black',kak:'ZenKakuGothicNew-Bold',kakb:'ZenKakuGothicNew-Black',kur:'ZenKurenaido-Regular',min:'ZenOldMincho-Black',shi:'ShipporiMincho-ExtraBold',san:'ShipporiAntique-Regular',teg:'NewTegomin-Regular',del:'DelaGothicOne-Regular',tra:'TrainOne-Regular',moc:'MochiyPopOne-Regular',kiw:'KiwiMaru-Medium',rou:'MPLUSRounded1c-ExtraBold',roub:'MPLUSRounded1c-Black',ud:'BIZUDPGothic-Bold',sti:'Stick-Regular',dar:'DarumadropOne-Regular',neo:'TiltNeon%5BXROT,YROT%5D',mon:'Monoton-Regular',beb:'BebasNeue-Regular',sac:'Sacramento-Regular',pac:'Pacifico-Regular',ole:'OleoScript-Bold',jos:'JosefinSans%5Bwght%5D',pla:'PlayfairDisplay%5Bwght%5D',mont:'Montserrat%5Bwght%5D',bar:'BarlowCondensed-Bold',bas:'Barlow-SemiBold',not:'NotoSansJP%5Bwght%5D',lim:'Limelight-Regular',rye:'Rye-Regular',rub:'Rubik%5Bwght%5D'};
// x y w h in percent of the panel
const T=(t,f,x,y,w,h,c,o={})=>`<div class="t ${o.v?'v':''}" style="left:${x}%;top:${y}%;width:${w}%;height:${h}%;justify-content:${o.a||'center'}"><span data-em="${o.em==null?'':o.em}" style="font-family:${f};color:${c};${o.ls?`letter-spacing:${o.ls}em;`:''}${o.wt?`font-weight:${o.wt};`:''}${o.s||''}">${t}</span></div>`;
const R=(x,y,w,h,c,o={})=>`<div class="r" data-em="${o.em==null?'':o.em}" style="left:${x}%;top:${y}%;width:${w}%;height:${h}%;background:${c};${o.s||''}"></div>`;
const G=(svg,x,y,w,h,o={})=>`<svg class="g" data-em="${o.em==null?'':o.em}" viewBox="${o.vb||'0 0 100 100'}" style="left:${x}%;top:${y}%;width:${w}%;height:${h}%;${o.s||''}">${svg}</svg>`;
const P={ // panels: [html, emission of the panel, emission of the letters]
 box:(bg,em=.95)=>[`<div class="p" data-pem="${em}" style="background:${bg}"></div><div class="tube"></div><div class="gls"></div>`,'dirt'],
 wood:(tone,img='wood')=>[`<div class="p spot" style="background:linear-gradient(${tone},${tone}),url(${img}.jpg) center/140% auto;background-blend-mode:multiply"></div><div class="edge"></div>`,''],
 tin:(bg)=>[`<div class="p spot" style="background:${bg}"></div><div class="edge"></div>`,'rust'+(P.n=(P.n||0)+1)%4],
 dark:(bg)=>[`<div class="p" data-pem=".12" style="background:${bg}"></div>`,'dirt'],
 cut:()=>['','']};
const sh='text-shadow:0 .02em .03em rgba(0,0,0,.55);',cv='text-shadow:0 -.018em .02em rgba(0,0,0,.65),0 .02em .015em rgba(255,255,255,.25);';
const nz=c=>`color:#fff;text-shadow:0 0 .03em #fff,0 0 .09em ${c},0 0 .2em ${c},0 0 .42em ${c};`;
const ch3=c=>`text-shadow:.008em .012em 0 ${c},.016em .024em 0 ${c},.024em .036em 0 ${c},.032em .048em 0 ${c};`;
const sq=(c,t,f='bo',tc='#fff')=>`<rect x="6" y="6" width="88" height="88" rx="9" fill="${c}"/><text x="50" y="${[...t].length>1?46:74}" font-family="${F[f]?f:f}" font-size="${[...t].length>1?40:66}" text-anchor="middle" fill="${tc}">${t[0]}</text>${t[1]?`<text x="50" y="86" font-family="${f}" font-size="40" text-anchor="middle" fill="${tc}">${t[1]}</text>`:''}`;
const I={
 bird:c=>`<path d="M14 66c10 14 34 18 50 6 8-6 12-16 11-26l13-6-13-4c-3-9-14-14-23-9-7 4-9 11-8 18C34 52 22 52 6 46c0 8 3 15 8 20z" fill="${c}"/>`,
 wheat:c=>`<g fill="${c}"><rect x="48" y="30" width="4" height="66"/>${[0,1,2,3].map(i=>`<ellipse cx="36" cy="${30+i*15}" rx="8" ry="13" transform="rotate(-38 36 ${30+i*15})"/><ellipse cx="64" cy="${30+i*15}" rx="8" ry="13" transform="rotate(38 64 ${30+i*15})"/>`).join('')}<ellipse cx="50" cy="14" rx="8" ry="14"/></g>`,
 cup:c=>`<g fill="none" stroke="${c}" stroke-width="7" stroke-linecap="round"><path d="M18 46h54v16c0 14-10 22-27 22S18 76 18 62z" fill="${c}"/><path d="M72 50c18-2 18 24-2 24"/><path d="M34 34c-6-8 6-12 0-22M54 34c-6-8 6-12 0-22"/></g>`,
 moon:c=>`<path d="M64 8A44 44 0 1 0 92 70 36 36 0 1 1 64 8z" fill="${c}"/>`,
 flame:c=>`<path d="M52 4c6 22 30 30 30 58 0 20-14 34-32 34S18 82 18 62c0-14 8-20 12-32 8 6 10 12 10 20 10-10 14-26 12-46z" fill="${c}"/>`,
 wave:c=>`<g fill="none" stroke="${c}" stroke-width="9" stroke-linecap="round"><path d="M6 34c15-16 29-16 44 0s29 16 44 0M6 58c15-16 29-16 44 0s29 16 44 0M6 82c15-16 29-16 44 0s29 16 44 0"/></g>`,
 leaf:c=>`<path d="M88 10C40 8 10 30 14 72l-6 16 9 4 6-15C66 84 92 56 88 10z" fill="${c}"/>`,
 fish:c=>`<path d="M4 50c18-26 46-28 66-6l22-18c-4 16-4 32 0 48L70 56C50 78 22 76 4 50z" fill="${c}"/><circle cx="24" cy="46" r="4" fill="#fff"/>`,
 owl:c=>`<g fill="${c}"><path d="M14 14c14 6 58 6 72 0v44c0 24-16 38-36 38S14 82 14 58z"/><circle cx="34" cy="42" r="15" fill="#f4ead0"/><circle cx="66" cy="42" r="15" fill="#f4ead0"/><circle cx="35" cy="43" r="7"/><circle cx="65" cy="43" r="7"/><path d="M44 54h12l-6 11z" fill="#d8902a"/></g>`,
 book:c=>`<g fill="${c}"><path d="M6 20c16-6 30-5 41 4v58c-12-8-26-9-41-4zM94 20c-16-6-30-5-41 4v58c12-8 26-9 41-4z"/></g>`,
 mic:c=>`<g fill="${c}"><rect x="34" y="4" width="32" height="54" rx="16"/><path d="M20 42h9c0 14 8 24 21 24s21-10 21-24h9c0 18-10 30-25 33v12h16v9H29v-9h16V75C30 72 20 60 20 42z"/></g>`,
 flower:c=>`<g fill="${c}">${[0,72,144,216,288].map(a=>`<ellipse cx="50" cy="26" rx="15" ry="22" transform="rotate(${a} 50 50)"/>`).join('')}</g><circle cx="50" cy="50" r="10" fill="#fff6d8"/>`,
 drop:c=>`<path d="M50 4c16 26 32 40 32 60a32 32 0 0 1-64 0C18 44 34 30 50 4z" fill="${c}"/>`,
 swirl:(a,b)=>`<circle cx="50" cy="50" r="46" fill="${a}"/><path d="M50 50c0-8 12-8 12 2 0 14-24 14-24-3 0-22 36-22 36 3 0 28-50 30-50-4" fill="none" stroke="${b}" stroke-width="7" stroke-linecap="round"/>`,
 glass:c=>`<path d="M24 6h52c4 28-4 42-21 46v32h15v9H30v-9h15V52C28 48 20 34 24 6z" fill="${c}"/>`,
 dice:c=>`<rect x="14" y="6" width="72" height="88" rx="10" fill="#fbf8ee" stroke="${c}" stroke-width="5"/>`,
 stripe:cs=>cs.map((c,i)=>`<rect x="0" y="${i*100/cs.length}" width="100" height="${100/cs.length+.5}" fill="${c}"/>`).join(''),
};
const S={},def=(k,o)=>S[k]=o;
/* ---------- under the tracks ---------- */
def('CLUB Lune',{ty:'dark',g:'#7ad0ff',side:'#0a0d16',
 h:[P.dark('linear-gradient(#0a0e1a,#141a2c)'),T('Lune','sac',20,0,50,106,'#fff',{s:nz('#38b8ff'),em:1})+G(I.moon('#fff6d0'),78,18,9,46,{em:1,s:'filter:drop-shadow(0 0 6px #ffd860)'})+T('C L U B','jos',8,40,13,16,'#fff',{s:nz('#ff4aa8'),em:1,wt:600})+T('MEMBERS BAR','jos',77,72,18,11,'#cfe8ff',{em:.8,wt:600,ls:.18})],
 v:[P.dark('linear-gradient(#0a0e1a,#141a2c)'),G(I.moon('#fff6d0'),24,4,52,12,{em:1,s:'filter:drop-shadow(0 0 6px #ffd860)'})+T('LUNE','lim',18,20,64,62,'#fff',{v:1,s:nz('#38b8ff')+'text-orientation:upright;',em:1})+T('CLUB','jos',14,88,72,6,'#fff',{s:nz('#ff4aa8'),em:1,wt:600})]});
def('やきとり鳥八',{ty:'wood',g:'#ff9040',side:'#4a2e18',
 h:[P.wood('#d8b080','hino'),T('鳥八','bo',34,-2,44,104,'#17100a',{s:cv,ls:.08})+T('炭火','sy',9,14,20,34,'#8c1c10',{s:cv})+T('やきとり','sy',7,52,24,34,'#17100a',{s:cv})+G(sq('#a8200f','炭火','sy'),84,20,11,46)],
 v:[P.box('linear-gradient(#fffdf4,#f6ecd4)'),T('やきとり','bo',12,3,76,46,'#a81a10',{v:1})+T('鳥八','bo',6,51,88,34,'#17100a',{v:1})+G(I.bird('#a81a10'),20,87,60,11)]});
def('ラーメン豚吉',{ty:'box',g:'#ffb050',side:'#1c1410',
 h:[P.box('linear-gradient(#17120f,#2a1c14)',.25),T('豚吉','reg',36,-2,42,104,'#fff6e0',{em:1})+R(4,12,26,76,'#c0200e',{em:.8,s:'border-radius:4px'})+T('らーめん','pot',5.5,20,23,34,'#fff',{em:1})+T('濃厚豚骨','kakb',5.5,58,23,20,'#ffd34a',{em:1,ls:.1})+T('深夜二時まで','kak',80,38,17,14,'#ffd34a',{em:1})+T('TONKOTSU','bar',80,56,17,14,'#d8b8a0',{em:.8,ls:.1})],
 v:[P.box('linear-gradient(90deg,#c8230f,#de3a1c 50%,#c0200e)'),T('らーめん','pot',14,3,72,56,'#fff',{v:1})+R(0,62,100,38,'#17120f',{em:.2})+T('豚吉','reg',12,64,76,32,'#ffd34a',{v:1,em:1})]});
def('カラオケひばり',{ty:'box',g:'#ff70b0',side:'#d8dce0',
 h:[P.box('#fdfdfb'),G(I.mic('#e8247c'),4,14,12,70)+T('カラオケ','roub',17,8,40,44,'#23272e')+T('HIBARI','rub',17,50,58,46,'#e8247c',{wt:800,ls:.02})+R(80,0,20,33.4,'#ffc21a')+R(80,33.3,20,33.4,'#18b2c8')+R(80,66.6,20,33.4,'#e8247c')+T('24H','rub',81,4,18,26,'#23272e',{wt:800})+T('飲み放題','kakb',81.5,39,17,21,'#fff')+T('60室','roub',82,71,16,25,'#fff')],
 v:[P.box('linear-gradient(#e8247c,#f0489a)'),G(I.mic('#fff'),24,3,52,13)+T('カラオケ','roub',14,18,72,54,'#fff',{v:1})+R(0,76,100,24,'#fdfdfb')+T('HIBARI','rub',6,78,88,9,'#e8247c',{wt:800})+T('24H','rub',18,88,64,9,'#23272e',{wt:800})]});
def('焼肉 炎家',{ty:'wood',g:'#ff6a30',side:'#141010',
 h:[P.wood('#3a3230','wood'),T('炎家','bo',33,-6,42,112,'#e2401a',{s:'text-shadow:0 0 .06em rgba(255,140,40,.55),0 .02em .02em #000;',em:.95})+T('炭火焼肉','shi',7,34,22,32,'#f2e6cc',{em:.8,ls:.08})+T('黒毛和牛','shi',80,28,14,20,'#d8b468',{em:.7})+T('一頭買い','shi',80,52,14,20,'#d8b468',{em:.7})],
 v:[P.box('linear-gradient(#141010,#241814)',.18),G(I.flame('#ee4a1c'),24,2,52,13,{em:1})+T('炭火焼肉','shi',22,17,56,38,'#f6ead0',{v:1,em:1})+T('炎家','bo',4,57,92,38,'#ee4a1c',{v:1,em:1})]});
const MINA=(x=0,w=100)=>R(x,0,w,14,'#0f8f96')+R(x,14,w,7,'#f49a1f')+R(x,79,w,7,'#f49a1f')+R(x,86,w,14,'#0f8f96');
def('MINAMO',{ty:'box',g:'#a0f0f0',side:'#e8ecec',
 h:[P.box('#fbfdfc'),MINA()+G(I.wave('#0f8f96'),18,27,11,46)+T('minamo','rub',31,17,52,62,'#0c5f66',{wt:700,ls:-.03})],
 v:[P.box('#fbfdfc'),R(0,0,100,9,'#0f8f96')+R(0,9,100,3.4,'#f49a1f')+G(I.wave('#0f8f96'),18,16,64,14)+T('minamo','rub',6,32,88,16,'#0c5f66',{wt:700,ls:-.03})+T('酒','ud',20,52,60,13,'#c8281c')+T('たばこ','ud',12,67,76,9,'#1a3a8a')+T('ATM','rub',14,78,72,9,'#0c5f66',{wt:700})+R(0,91,100,9,'#0f8f96')]});
def('焼きたてパン こむぎ堂',{ty:'wood',g:'#ffd890',side:'#c8b48c',
 h:[P.tin('linear-gradient(#f3ead4,#eadfc4)'),G(I.wheat('#a8702a'),6,12,11,76)+T('こむぎ堂','dec',20,8,54,66,'#5a3418',{s:sh})+T('BOULANGERIE KOMUGIDO','jos',21,75,52,11,'#a8702a',{wt:600,ls:.16})+T('焼きたて','kiw',78,22,16,22,'#a8481c')+T('石窯パン','kiw',78,50,16,22,'#a8481c')]});
def('喫茶 ホーム',{ty:'tin',g:'#ffcf80',side:'#1c3a2c',
 h:[P.tin('linear-gradient(#1f4a38,#173a2c)'),R(1.5,6,97,88,'transparent',{s:'border:2px solid #d8b46a;border-radius:6px'})+G(I.cup('#f0dca8'),6,18,12,62)+T('ホーム','ram',33,2,50,92,'#f6e6bc',{s:sh})+T('珈琲と','san',20,18,12,26,'#f0dca8')+T('軽食','san',20,50,12,26,'#f0dca8')+T('SINCE 1968','ole',84,40,12,18,'#d8b46a')]});
/* ---------- the lane ---------- */
def('やきとり まる',{ty:'wood',g:'#ff8a40',side:'#3a2414',
 h:[P.wood('#c89a68','hino'),`<div class="r" style="left:41%;top:6%;width:21%;height:88%;border:7px solid #a41c0e;border-radius:50%"></div>`+T('まる','bo',42,14,20,70,'#a41c0e',{s:cv})+T('やきとり','bo',6,16,32,66,'#1a110a',{s:cv})+T('一本百円より','sy',66,24,28,22,'#1a110a',{s:cv})+T('備長炭','sy',70,54,20,24,'#a41c0e',{s:cv})],
 v:[P.box('linear-gradient(90deg,#c8200e,#e23a20,#c8200e)'),T('やきとり','bo',12,3,76,60,'#fff',{v:1})+`<div class="r" style="left:11%;top:67%;width:78%;height:17%;border:5px solid #fff;border-radius:50%"></div>`+T('まる','bo',20,69,60,13,'#fff')+T('炭火','sy',22,87,56,10,'#ffe08a')]});
def('スナック 茜',{ty:'box',g:'#ff7aa0',side:'#5a1c34',
 h:[P.box('linear-gradient(100deg,#8c1c40,#c03a5e 55%,#e0785a)'),T('茜','mai',50,-8,22,116,'#fff4e4')+T('スナック','kiw',16,28,30,44,'#ffe0c8')+T('Akane','sac',72,34,22,60,'#ffe0a0')],
 v:[P.box('linear-gradient(#8c1c40,#c03a5e 55%,#e0785a)'),T('スナック','kiw',20,4,60,46,'#ffe0c8',{v:1})+T('茜','mai',4,52,92,24,'#fff4e4')+T('Akane','sac',6,78,88,14,'#ffe0a0')]});
def('立呑み 五郎',{ty:'wood',g:'#ffb060',side:'#20304c',
 h:[P.tin('linear-gradient(#22365c,#1a2a4a)'),T('五郎','reg',40,-2,34,104,'#f8efd6',{s:sh})+T('立呑み','del',8,24,28,52,'#ffc23a',{s:sh})+T('せんべろ','dar',77,14,18,36,'#ff8a5a')+T('千円','del',78,52,16,34,'#f8efd6')],
 v:[P.box('#fffaf0'),R(0,0,100,46,'#1c2c50',{em:.5})+T('立呑み','del',14,3,72,40,'#ffc23a',{v:1,em:1})+T('五郎','reg',10,49,80,36,'#1c2c50',{v:1})+T('昼から','yus',14,88,72,8,'#c8301c')]});
def('BAR 夜汽車',{ty:'dark',g:'#ffc070',side:'#101012',
 h:[P.dark('linear-gradient(#121214,#1c1a18)'),T('夜汽車','min',34,16,46,68,'#e8c884',{em:.9,ls:.12,s:sh})+T('BAR','lim',10,28,18,44,'#e8c884',{em:.9})+R(31,20,.4,60,'#e8c884',{em:.6})+T('NIGHT TRAIN','jos',83,45,13,10,'#a88a5a',{em:.6,wt:600})],
 v:[P.dark('linear-gradient(#121214,#1c1a18)'),T('BAR','lim',14,4,72,12,'#e8c884',{em:1})+R(46,19,8,.4,'#e8c884',{em:.6})+T('夜汽車','min',16,22,68,62,'#f2dca8',{v:1,em:1})+T('B1F','jos',28,89,44,6,'#a88a5a',{em:.8,wt:600})]});
def('おでん たぬき',{ty:'wood',g:'#ffb868',side:'#5a4020',
 h:[P.wood('#e8cc9c','hino'),T('おでん','teg',8,8,42,84,'#241408',{s:cv})+T('たぬき','dar',54,14,32,74,'#7a3a14',{s:cv})+G('<circle cx="50" cy="56" r="40" fill="#6a4020"/><circle cx="20" cy="20" r="14" fill="#6a4020"/><circle cx="80" cy="20" r="14" fill="#6a4020"/><ellipse cx="34" cy="50" rx="15" ry="18" fill="#2a1608"/><ellipse cx="66" cy="50" rx="15" ry="18" fill="#2a1608"/><circle cx="35" cy="50" r="6" fill="#fff"/><circle cx="65" cy="50" r="6" fill="#fff"/><ellipse cx="50" cy="70" rx="15" ry="11" fill="#e8d0a0"/><circle cx="50" cy="65" r="5" fill="#2a1608"/>',87,20,10,56)],
 v:[P.box('linear-gradient(#fff6de,#f4e2b8)'),T('おでん','teg',8,3,84,48,'#3a1a08',{v:1})+T('たぬき','dar',14,54,72,36,'#b8541c',{v:1})]});
def('ホルモン 鉄',{ty:'tin',g:'#ff5a30',side:'#1c1c1e',
 h:[P.tin('linear-gradient(#2b2b2d,#1c1b1c)'),T('鉄','reg',58,-6,24,112,'#f4f0e8',{s:sh})+T('ホルモン','reg',7,14,46,72,'#e8391c',{s:sh})+T('七輪焼','kakb',85,24,11,20,'#ffc23a')+T('朝まで','kakb',85,50,11,20,'#ffc23a')],
 v:[P.box('linear-gradient(90deg,#141214,#241c1c,#141214)',.2),T('ホルモン','reg',12,3,76,62,'#ff4a24',{v:1,em:1})+T('鉄','reg',4,68,92,26,'#fff',{em:1})]});
def('寿司 小浜',{ty:'wood',g:'#ffe0b0',side:'#b89868',
 h:[P.wood('#f2e2c4','hino'),T('小浜','sy',44,0,38,100,'#1a1410',{s:cv,ls:.08})+T('鮨','bo',14,-4,24,108,'#1a1410',{s:cv})+G(sq('#a82018','地魚','sy'),86,24,9,42)],
 v:[P.box('linear-gradient(#fffef8,#f4ecdc)'),T('鮨','bo',2,3,96,25,'#1a3a6a')+T('小浜','sy',12,31,76,40,'#1a1410',{v:1})+G(I.fish('#1a3a6a'),16,78,68,14)]});
def('居酒屋 みちくさ',{ty:'wood',g:'#ffc070',side:'#2e3a22',
 h:[P.wood('#7a5a3c','wood'),T('みちくさ','dar',30,8,54,82,'#f6ecd0',{s:cv,em:.6})+T('居酒屋','kiw',9,36,18,30,'#d8e0a0',{em:.6})+G(I.leaf('#a8c060'),87,20,9,42)],
 v:[P.box('linear-gradient(#35542c,#284424)'),T('居酒屋','kiw',22,4,56,28,'#e8f0b8',{v:1})+T('みちくさ','dar',12,34,76,52,'#fffbe8',{v:1})+G(I.leaf('#c8dc70'),28,88,44,9)]});
def('スナック すみれ',{ty:'box',g:'#b89aff',side:'#3a2a5a',
 h:[P.box('linear-gradient(#f6f0ff,#e4d6fa)'),G(I.flower('#7a4ac0'),7,16,14,62)+T('すみれ','har',42,8,46,82,'#5a2e9c')+T('スナック','mar',23,36,17,28,'#7a4ac0')],
 v:[P.box('linear-gradient(#6a3eb0,#8a5ed0)'),G(I.flower('#ffd8f4'),20,3,60,13)+T('スナック','mar',24,18,52,32,'#f0e4ff',{v:1})+T('すみれ','har',8,52,84,44,'#fff',{v:1})]});
def('餃子 ラーメン福',{ty:'box',g:'#ffd060',side:'#a82010',
 h:[P.box('linear-gradient(#ffd21c,#ffc400)'),T('餃子','del',5,8,28,84,'#c81c0e')+T('ラーメン','rok',36,8,34,46,'#c81c0e')+T('手包み・自家製麺','kakb',36,60,34,22,'#5a1408')+`<div class="r" style="left:74%;top:7%;width:21.5%;height:86%;background:#c81c0e;border-radius:50%"></div>`+T('福','bo',76,10,17.5,78,'#ffe45a')],
 v:[P.box('linear-gradient(#d8240f,#c81c0e)'),T('餃子','del',10,3,80,34,'#ffe45a',{v:1})+T('ラーメン','rok',20,39,60,34,'#fff',{v:1})+`<div class="r" style="left:10%;top:77%;width:80%;height:16.8%;background:#ffe45a;border-radius:50%"></div>`+T('福','bo',18,78,64,14.5,'#c81c0e')]});
def('串カツ 二代目',{ty:'tin',g:'#ffb050',side:'#6a3a10',
 h:[P.tin('linear-gradient(#e8a21c,#d88a10)'),T('串カツ','reg',6,2,46,94,'#1c0e06',{s:sh})+T('二代目','bo',56,10,26,76,'#a81a0c')+R(84,8,12,84,'#1c0e06')+T('二度漬け','kakb',85,16,10,24,'#ffd34a')+T('お断り','kakb',85,46,10,24,'#fff')],
 v:[P.box('linear-gradient(#ffb020,#f49a10)'),T('串カツ','reg',8,3,84,52,'#1c0e06',{v:1})+T('二代目','bo',16,58,68,36,'#b01c0c',{v:1})]});
def('BAR 灯',{ty:'wood',g:'#ffb060',side:'#1c120c',
 h:[P.wood('#4a3424','wood'),T('灯','kur',52,-4,22,104,'#ffd8a0',{s:'text-shadow:0 0 .1em rgba(255,170,70,.8);',em:1})+T('BAR','pla',24,30,22,42,'#e8c8a0',{em:.8,wt:600,ls:.1})+T('Akari','sac',74,38,16,50,'#c89a6a',{em:.6})],
 v:[P.dark('linear-gradient(#20140c,#2c1c10)'),T('Bar','pla',18,6,64,12,'#e8c8a0',{em:1,wt:600})+T('灯','kur',6,24,88,26,'#ffd8a0',{s:'text-shadow:0 0 .12em rgba(255,170,70,.9);',em:1})+G(I.glass('#c89a6a'),32,62,36,16,{em:.8})]});
/* ---------- the shopping street ---------- */
def('スナック 彩',{ty:'dark',g:'#ff60c0',side:'#1a0c1c',
 h:[P.dark('linear-gradient(#1a0c1c,#2a1230)'),T('彩','mai',44,-6,24,110,'#fff',{s:nz('#ff3aa8'),em:1})+T('スナック','neo',12,32,28,38,'#fff',{s:nz('#40d8ff'),em:1})+T('Aya','sac',70,20,20,70,'#fff',{s:nz('#ffb040'),em:1})],
 v:[P.box('linear-gradient(#e0389a,#8a3ac8)'),T('スナック','rou',22,4,56,40,'#ffe8f6',{v:1})+T('彩','mai',2,46,96,28,'#fff')+T('Aya','sac',10,76,80,18,'#ffe89a')]});
def('麻雀 白',{ty:'box',g:'#80ffb0',side:'#e8e8e0',
 h:[P.box('linear-gradient(#0c5a3c,#0a4a30)'),T('麻雀','min',12,8,38,84,'#fff')+G(I.dice('#c8d0c8'),58,8,12,84)+T('白','shi',74,18,10,60,'#fff')+T('健康麻雀・貸卓','kak',86,44,11,12,'#c8f0d8')],
 v:[P.box('linear-gradient(#0c5a3c,#0a4a30)'),T('麻雀','min',8,4,84,42,'#fff',{v:1})+G(I.dice('#c8d0c8'),18,52,64,20)+T('白','shi',26,74,48,11,'#fff')+T('2F','rub',26,88,48,8,'#ffd34a',{wt:700})]});
def('BAR 月光',{ty:'dark',g:'#ffe090',side:'#121418',
 h:[P.dark('linear-gradient(#101318,#1a1e26)'),G(I.moon('#f6dc90'),16,20,11,56,{em:1,s:'filter:drop-shadow(0 0 7px #ffd24a)'})+T('月光','har',34,12,34,74,'#f8ecc8',{em:1,ls:.1})+T('SHOT BAR','bas',71,42,18,16,'#a8a088',{em:.7,ls:.2})],
 v:[P.dark('linear-gradient(#101318,#1a1e26)'),G(I.moon('#f6dc90'),16,5,68,16,{em:1,s:'filter:drop-shadow(0 0 7px #ffd24a)'})+T('月光','har',12,27,76,44,'#f8ecc8',{v:1,em:1})+T('SHOT','bas',18,80,64,6,'#c8b888',{em:.9})+T('BAR','bas',24,87,52,6,'#c8b888',{em:.9})]});
def('串カツ 天満',{ty:'box',g:'#ffb050',side:'#a83010',
 h:[P.box('linear-gradient(#fffaf0,#fff0d4)'),R(0,0,100,10,'#d8301a')+R(0,90,100,10,'#d8301a')+T('串カツ','pot',5,14,40,72,'#d8301a')+T('天満','bo',49,10,32,80,'#1c100a')+T('大阪新世界仕込み','kakb',83,43,14,14,'#d8301a')],
 v:[P.box('linear-gradient(#e8401c,#d8301a)'),T('串カツ','pot',10,3,80,50,'#fff',{v:1})+T('天満','bo',10,56,80,38,'#ffe04a',{v:1})]});
def('寿司 一心',{ty:'wood',g:'#ffe0b0',side:'#20242c',
 h:[P.wood('#e4d0ac','hino'),T('一心','bo',44,-8,34,114,'#161210',{s:cv})+T('寿司','sy',14,16,24,66,'#9c1c12',{s:cv})+T('握り','shi',82,20,9,26,'#161210')+T('一貫','shi',82,52,9,26,'#161210')],
 v:[P.box('linear-gradient(#1e3a6a,#162c54)'),T('寿司','sy',8,4,84,40,'#fff',{v:1})+T('一心','bo',8,48,84,40,'#f8e8b8',{v:1})]});
def('ホルモン一番',{ty:'tin',g:'#ff6a40',side:'#6a1410',
 h:[P.tin('linear-gradient(#b82218,#98180f)'),T('ホルモン','del',6,16,52,66,'#fff',{s:ch3('#4a0a06')})+T('一番','reg',62,2,30,94,'#ffd428',{s:ch3('#4a0a06')})],
 v:[P.box('linear-gradient(#fff,#fbeee0)'),T('ホルモン','del',14,3,72,60,'#b81c10',{v:1})+R(0,66,100,34,'#b81c10')+T('一番','reg',12,68,76,29,'#ffd428',{v:1})]});
def('24H ランドリー',{ty:'box',g:'#a0d8ff',side:'#d8e4ec',
 h:[P.box('linear-gradient(#f4fbff,#e0f2fc)'),G(I.swirl('#1c8ac8','#fff'),5,14,15,70)+T('コインランドリー','rou',23,14,60,46,'#14507a')+T('COIN LAUNDRY','rub',23,64,60,20,'#1c8ac8',{wt:600,ls:.12})+T('24','rub',85,16,12,46,'#f07a1c',{wt:800})+T('HOURS','rub',85,64,12,16,'#f07a1c',{wt:700})],
 v:[P.box('linear-gradient(#1c8ac8,#1470a8)'),G(I.swirl('#fff','#1c8ac8'),14,3,72,17)+T('ランドリー','rou',20,23,60,56,'#fff',{v:1})+T('24H','rub',12,84,76,11,'#ffe04a',{wt:800})]});
def('居酒屋 みなと',{ty:'wood',g:'#ffb060',side:'#30200f',
 h:[P.wood('#8a6444','wood'),T('みなと','bo',36,-2,44,104,'#fff2d4',{s:cv,em:.6})+T('大衆','sy',10,14,20,34,'#ffcf6a',{em:.6})+T('酒場','sy',10,52,20,34,'#ffcf6a',{em:.6})+G(I.wave('#ffcf6a'),84,26,11,46)],
 v:[P.box('linear-gradient(#fffaf0,#f8ecd0)'),R(0,0,100,38,'#1c4a3c',{em:.6})+T('大衆酒場','sy',20,2,60,34,'#fff2d4',{v:1,em:1})+T('みなと','bo',6,40,88,56,'#1c4a3c',{v:1})]});
def('ネットカフェ',{ty:'box',g:'#80a0ff',side:'#1a2038',
 h:[P.box('linear-gradient(90deg,#1c2a5c,#2c4a9c)'),T('CUBE','rub',6,10,34,60,'#fff',{wt:800,ls:.04})+T('INTERNET & COMICS','bas',6,72,34,14,'#8ad8ff',{ls:.1})+T('ネットカフェ','kakb',44,14,40,36,'#fff')+T('完全個室・シャワー・24h','kak',44,58,40,20,'#8ad8ff')+T('3F','rub',87,24,10,48,'#ffd34a',{wt:800})],
 v:[P.box('linear-gradient(#1c2a5c,#2c4a9c)'),T('CUBE','rub',8,4,84,9,'#fff',{wt:800})+T('ネットカフェ','kakb',18,16,64,58,'#fff',{v:1})+T('個室','kakb',18,77,64,8,'#8ad8ff')+T('24H','rub',14,87,72,9,'#ffd34a',{wt:800})]});
def('ラーメン',{ty:'box',g:'#ff8050',side:'#8a1c10',
 h:[P.box('linear-gradient(#fdf8ec,#f6ecd2)'),T('中華そば','ram',8,2,54,92,'#c0200e')+T('来々','bo',68,8,16,40,'#1a120c')+T('亭','bo',68,50,16,40,'#1a120c')+G(I.swirl('#fff','#e8407a'),87,28,9,40)],
 v:[P.box('linear-gradient(#d02412,#b81c0c)'),T('ラーメン','ram',4,2,92,66,'#fff',{v:1})+T('来々亭','bo',24,70,52,27,'#ffe04a',{v:1})]});
def('喫茶 純',{ty:'tin',g:'#ffc880',side:'#3a1c10',
 h:[P.tin('linear-gradient(#5a2a1c,#46200f)'),R(1.5,6,97,88,'transparent',{s:'border:2px solid #d8a860;border-radius:40px'})+T('純','san',48,2,18,92,'#f8e4b4',{s:sh})+T('喫茶','san',22,20,22,58,'#f8e4b4',{s:sh})+G(I.cup('#f8e4b4'),7,24,11,52)+T('自家焙煎','san',70,24,20,22,'#d8a860')+T('モーニング','san',70,52,20,22,'#d8a860')]});
def('メゾン山田',{ty:'cut',g:'#fff0d0',side:'#2a2420',h:[P.cut(),T('メゾン山田','tok',2,12,96,76,'#3a3028',{s:ch3('#1a1410'),em:.5})]});
/* ---------- the university ---------- */
def('コピー 早稲屋',{ty:'box',g:'#ffe060',side:'#1a2a6a',
 h:[P.box('linear-gradient(#ffd91c,#ffcc00)'),T('コピー','del',5,10,34,60,'#14286a')+T('早稲屋','kakb',42,14,32,54,'#14286a')+R(77,0,23,100,'#14286a',{em:.5})+T('1枚','kakb',78,18,7,24,'#fff',{em:1})+T('5円','del',86,12,12.5,50,'#ffd91c',{em:1})+T('製本・卒論・ポスター印刷','kakb',5,74,69,17,'#14286a')+T('学生証提示','kak',79,72,19,14,'#fff',{em:1})],
 v:[P.box('linear-gradient(#ffd91c,#ffcc00)'),T('コピー','del',12,3,76,42,'#14286a',{v:1})+T('早稲屋','kakb',18,47,64,32,'#14286a',{v:1})+R(0,82,100,18,'#14286a',{em:.5})+T('5円','del',10,84,80,13,'#ffd91c',{em:1})]});
def('ラーメン 学府',{ty:'box',g:'#ffc050',side:'#141210',
 h:[P.box('linear-gradient(#151210,#221a14)',.2),T('学府','bo',44,-6,36,112,'#fff4dc',{em:1})+T('らぁめん','teg',8,24,32,50,'#ffc23a',{em:1})+T('大盛無料','kakb',83,40,13,20,'#ff6a3a',{em:1})],
 v:[P.box('linear-gradient(#ffc62a,#ffb400)'),T('らぁめん','teg',14,3,72,52,'#1a1410',{v:1})+T('学府','bo',8,57,84,38,'#b01c0c',{v:1})]});
def('古本 みみずく',{ty:'wood',g:'#ffe0a0',side:'#22382a',
 h:[P.tin('linear-gradient(#2c4c38,#223c2c)'),G(I.owl('#7a5230'),6,12,13,76)+T('みみずく','kiw',38,10,42,56,'#f6ecd0',{s:sh})+T('古本','san',22,20,14,44,'#e8c878')+T('文庫・画集・学術書 高価買取','kak',22,72,58,14,'#c8d8b8')+T('書房','san',83,24,12,40,'#f6ecd0')],
 v:[P.box('linear-gradient(#f8f0d8,#efe4c4)'),G(I.owl('#5a4028'),16,3,68,17)+T('古本','san',12,23,76,30,'#2c4c38',{v:1})+T('みみずく','kiw',20,55,60,40,'#5a4028',{v:1})]});
def('COFFEE 学舎',{ty:'wood',g:'#ffd8a0',side:'#2c1a10',
 h:[P.wood('#5c4230','wood'),G(I.cup('#f2dfc0'),8,20,12,58)+T('MANABIYA','mont',24,14,54,42,'#f6e8cc',{wt:700,ls:.1,em:.6})+T('COFFEE ROASTERS & STUDY','bas',24,62,54,17,'#c8a478',{ls:.14,em:.5})+T('学舎','shi',82,22,13,54,'#f6e8cc',{em:.6})]});
def('BOOKS 大学堂',{ty:'cut',g:'#fff0d0',side:'#1a2c4a',
 h:[P.box('linear-gradient(#fdfcf8,#f4f0e6)'),G(I.book('#1a3a7a'),6,18,12,62)+T('大学堂書店','shi',21,10,56,62,'#1a2c4a',{ls:.04})+T('DAIGAKUDO BOOKS','jos',21,74,56,12,'#1a3a7a',{wt:600,ls:.2})+T('教科書','kakb',81,22,15,22,'#c8301c')+T('取扱店','kakb',81,50,15,22,'#c8301c')]});
def('定食 めしや本舗',{ty:'box',g:'#ffb080',side:'#7a1c10',
 h:[P.box('linear-gradient(#fffdf6,#f8f0dc)'),`<div class="r" style="left:4%;top:9%;width:20.5%;height:82%;background:#c8261a;border-radius:50%"></div>`+T('めし','bo',5.5,16,17.5,64,'#fff')+T('めしや本舗','tok',28,8,46,58,'#241812')+T('ごはん・味噌汁おかわり自由','kakb',28,70,46,17,'#c8261a')+T('学生','kakb',79,12,17,34,'#1c5a3a')+T('応援価格','kakb',78,54,19,26,'#1c5a3a')]});
def('カラオケ キャンパス',{ty:'box',g:'#70ffd0',side:'#0a3a5a',
 h:[P.box('linear-gradient(100deg,#0c9a8a,#1c70c8)'),G(I.mic('#fff'),5,14,10,70)+T('CAMPUS','rub',17,8,46,56,'#fff',{wt:800})+T('カラオケ','roub',17,64,30,26,'#ffe04a')+T('学割 30分 80円','kakb',66,16,30,30,'#ffe04a')+T('2F・3F・4F','rub',66,56,30,26,'#fff',{wt:600})]});
def('BAR 高架',{ty:'tin',g:'#ffb060',side:'#2a2420',
 h:[P.tin('linear-gradient(#3a3430,#2a2522)'),T('高架','reg',42,2,34,94,'#f0e2c8',{s:sh})+T('BAR','rye',10,20,26,56,'#ff9a3a')+T('UNDER THE TRACKS','bas',78,44,19,11,'#c8a888')],
 v:[P.dark('linear-gradient(#241e1a,#302822)'),T('BAR','rye',8,4,84,14,'#ff9a3a',{em:1})+T('高架','reg',8,24,84,44,'#f6e8cc',{v:1,em:1})+G(I.glass('#ff9a3a'),28,76,44,17,{em:1})]});
def('寿司 東',{ty:'wood',g:'#ffe0b0',side:'#141414',
 h:[P.wood('#2c2624','wood'),T('東','bo',54,-8,20,114,'#f4e8cc',{em:.7})+T('鮨','sy',28,2,20,94,'#f4e8cc',{em:.7})+T('AZUMA','jos',76,42,14,14,'#c8a868',{em:.7,wt:600,ls:.2})],
 v:[P.box('linear-gradient(#faf6ec,#efe8d6)'),T('鮨','sy',4,4,92,28,'#1a1614')+T('東','bo',4,36,92,28,'#1a1614')+G(sq('#a82018','江戸','sy'),22,74,56,16)]});
def('Fleur EST',{ty:'cut',g:'#fff0e0',side:'#e8e0d4',
 h:[P.tin('linear-gradient(#f4efe6,#e8e0d2)'),G(I.flower('#c07a8a'),8,22,11,56)+T('Fleur Est','pla',24,8,54,66,'#3a4a34',{wt:600})+T('FLOWERS & GREEN','jos',26,74,50,12,'#8a8a70',{wt:600,ls:.24})]});
def('Enoteca 港',{ty:'tin',g:'#ffc8a0',side:'#3a1018',
 h:[P.tin('linear-gradient(#4a1420,#380e18)'),G(I.glass('#e8cc98'),8,14,9,70)+T('Enoteca Porto','pla',21,12,58,60,'#f0dcae',{wt:600,s:'font-style:italic;'+sh})+T('WINE & DELI','jos',34,74,32,12,'#d0a878',{wt:600,ls:.3})+T('ワイン','san',83,34,13,30,'#e8cc98')]});
/* ---------- the big ones ---------- */
def('居酒屋呑兵衛',{ty:'box',g:'#ff9a50',side:'#2a1a12',
 v:[P.box('linear-gradient(90deg,#f8efda,#fffaf0,#f4e8cc)'),T('居酒屋','sy',22,2.5,56,26,'#8c1c10',{v:1})+T('呑兵衛','bo',4,30,92,56,'#17100a',{v:1})+G(sq('#a8200f','高架','sy'),26,87.5,48,11)]});
def('SHIOMI',{ty:'cut',W:960,H:180,g:'#c0ffd0',side:'#e8efe8',
 h:[P.cut(),G(I.leaf('#f08a1c')+'<path d="M20 86C30 56 52 34 80 18" stroke="#fff" stroke-width="5" fill="none"/>',1,8,14,76,{em:1})+T('SHIOMI','mont',17,2,56,66,'#fdfefc',{wt:800,ls:.02,em:1,s:ch3('#8a9a90')})+T('食品館しおみ','rou',18,72,54,24,'#fdfefc',{em:1,ls:.18})+T('9:00 ― 20:00','rub',78,74,21,20,'#ffd8a0',{em:1,wt:600})]});
def('SHIOMIp',{ty:'box',W:240,H:480,g:'#c0ffd0',side:'#e8efe8',
 h:[P.box('linear-gradient(#0c7a4c,#0a6a42)'),G(I.leaf('#ff9a2c')+'<path d="M20 86C30 56 52 34 80 18" stroke="#fff" stroke-width="5" fill="none"/>',30,5,40,20)+T('SHIOMI','mont',8,28,84,13,'#fff',{wt:800})+T('食品館しおみ','rou',10,42,80,7,'#d8f4e0')+R(0,54,100,46,'#fdfefc')+T('営業時間','kakb',12,58,40,6,'#0c5a3a',{a:'flex-start'})+T('9:00―20:00','rub',10,65,80,11,'#0c5a3a',{wt:700})+T('P','rub',10,80,18,14,'#1c5ac0',{wt:800})+T('駐車場 この先','kakb',32,83,58,8,'#0c5a3a')]});
def('ARENA',{ty:'cut',W:960,H:150,g:'#ffffff',side:'#c8ccd0',
 h:[P.cut(),T('みなと市民体育館','kakb',1,2,98,62,'#33383e',{ls:.06,em:.9,s:ch3('#14181c')})+T('MINATO CITY ARENA','bas',1,72,98,22,'#33383e',{ls:.42,em:.9})]});
def('MINAMOf',{ty:'box',W:1200,H:96,g:'#a0f0f0',side:'#e8ecec',
 h:[P.box('#fbfdfc'),MINA()+G(I.wave('#0f8f96'),35.5,25,4.6,50)+T('minamo','rub',41,14,22,66,'#0c5f66',{wt:700,ls:-.03})+T('酒・たばこ・ATM','ud',3,32,13,34,'#4a5a5c')+T('24h','rub',90,28,7,42,'#0f8f96',{wt:700})]});
/* ---------- proper shop fronts (facade): 6:1 ---------- */
const FW=600,FH=100,fd=(k,o)=>def(k,{W:FW,H:FH,...o});
fd('みなと警察署',{ty:'cut',g:'#ffffff',side:'#b8a868',h:[P.cut(),G('<path d="M50 4l10 28 30-2-24 18 10 30-26-18-26 18 10-30L10 30l30 2z" fill="#c8a848"/>',1,14,12,70)+T('みなと警察署','shi',16,4,68,62,'#c8b06a',{s:ch3('#5a4a20'),ls:.06})+T('MINATO POLICE STATION','jos',16,72,68,18,'#c8b06a',{wt:600,ls:.2})]});
fd('Lumière',{ty:'cut',g:'#fff0d8',side:'#8a6a4a',h:[P.cut(),T('Lumière','pla',20,-6,60,84,'#f8f0e0',{s:'font-style:italic;'+ch3('#8a7050'),em:1,wt:500})+T('HAIR & SPA','jos',34,78,32,15,'#e8d8b8',{wt:600,ls:.4,em:.8})]});
fd('NOIR',{ty:'cut',g:'#ffffff',side:'#101010',h:[P.cut(),T('N O I R','jos',18,4,64,64,'#fbfaf6',{wt:300,em:1})+T('SELECT STORE','jos',34,78,32,13,'#c8c4bc',{wt:500,ls:.5,em:.8})]});
fd('みなと大学病院',{ty:'cut',g:'#e0fff0',side:'#1a8a5a',h:[P.cut(),G('<path d="M36 6h28v30h30v28H64v30H36V64H6V36h30z" fill="#1a9a68"/>',1,14,12,70,{em:.9})+T('みなと大学病院','kakb',16,4,83,58,'#2a4a42',{em:.6,ls:.04,s:ch3('#12241e')})+T('MINATO UNIVERSITY HOSPITAL','bas',16,72,83,18,'#1a9a68',{ls:.14,em:.6})]});
fd('Boulangerie Lune',{ty:'cut',g:'#ffe8c0',side:'#6a4a2a',h:[P.cut(),T('Boulangerie Lune','pla',2,4,96,68,'#f4e4c0',{wt:600,em:.9,s:ch3('#6a5030')})+T('pain · café · tartine','sac',30,70,40,30,'#e8c890',{em:.7})]});
fd('CAFE marée',{ty:'cut',g:'#ffe8c0',side:'#2a4a3a',h:[P.cut(),G(I.wave('#f4ecd8'),4,18,11,64,{em:.9})+T('café marée','jos',19,0,78,76,'#f4ecd8',{wt:400,em:.9,s:ch3('#4a5a4a')})+T('COFFEE & SWEETS','jos',30,80,56,13,'#d8ccb0',{wt:600,ls:.36,em:.7})]});
fd('BOOKS 港',{ty:'cut',g:'#fff0d8',side:'#2a2a2a',h:[P.cut(),G(I.book('#e8dcc4'),4,18,11,64,{em:.8})+T('港文庫','shi',20,4,44,84,'#f4ecdc',{em:.9,ls:.12,s:ch3('#4a4438')})+T('BOOKS','jos',68,18,28,34,'#e8dcc4',{wt:600,em:.8,ls:.1})+T('& COFFEE','jos',68,56,28,24,'#e8dcc4',{wt:400,em:.8,ls:.1})]});
fd('Vin Rouge',{ty:'cut',g:'#ff9080',side:'#3a1018',h:[P.cut(),T('Vin Rouge','sac',10,-14,80,120,'#fff',{s:nz('#ff3a4a'),em:1})]});
fd('Fleur',{ty:'cut',g:'#fff0e8',side:'#e8e0d4',h:[P.cut(),G(I.flower('#e8a0b0'),14,16,11,66,{em:.8})+T('Fleur','pla',30,-2,46,86,'#fbf8f0',{wt:500,em:.9,s:'font-style:italic;'+ch3('#6a705a')})+T('fresh flowers','jos',36,80,34,16,'#d8dcc4',{wt:400,ls:.24,em:.7})]});
fd('GARDEN TOWER',{ty:'cut',g:'#ffe8c0',side:'#8a7040',h:[P.cut(),T('THE GARDEN TOWER','jos',2,8,96,52,'#e8d4a0',{wt:400,ls:.16,em:.9,s:ch3('#6a5428')})+T('東みなと ガーデンタワー','shi',24,70,52,22,'#e8d4a0',{ls:.2,em:.7})]});
fd('GALLERY 白',{ty:'cut',g:'#ffffff',side:'#e8e8e8',h:[P.cut(),T('白','shi',12,0,16,96,'#2a2a2c')+T('SHIRO','jos',32,8,56,48,'#2a2a2c',{wt:300,ls:.3})+T('CONTEMPORARY ART GALLERY','jos',32,70,56,15,'#5a5a5c',{wt:500,ls:.22})]});
fd('atelier',{ty:'cut',g:'#fff0e0',side:'#5a4a3a',h:[P.cut(),T('atelier','mont',22,-4,56,84,'#fbf6ea',{wt:300,em:.9})+T('SELECT & VINTAGE','jos',32,80,36,14,'#e0d4bc',{wt:600,ls:.4,em:.7})]});
fd('Pâtisserie Sucre',{ty:'cut',g:'#ffe0e8',side:'#c86a8a',h:[P.cut(),T('Pâtisserie Sucre','pac',4,-4,92,92,'#fff4f2',{em:.9,s:ch3('#b86a80')})]});
fd('Trattoria Porto',{ty:'cut',g:'#ffe0b0',side:'#1a3a1a',h:[P.cut(),T('Trattoria Porto','ole',4,0,92,78,'#fbeed0',{em:.9,s:ch3('#5a4a28')})+R(34,84,10.6,7,'#1f8a4a',{em:.7})+R(44.6,84,10.6,7,'#fbfaf4',{em:.7})+R(55.2,84,10.6,7,'#c8322a',{em:.7})]});
fd('THE RESIDENCE',{ty:'cut',g:'#ffe8c0',side:'#8a7040',h:[P.cut(),T('THE RESIDENCE','pla',4,6,92,56,'#e8d4a0',{wt:500,ls:.14,em:.9,s:ch3('#6a5428')})+T('東みなとレジデンス','shi',28,72,44,20,'#e8d4a0',{ls:.24,em:.7})]});
/* ---------- tenant tiles 240 x 160 ---------- */
const tn=(k,p,h,e=.95)=>def('t:'+k,{W:240,H:160,ty:'box',g:'#fff',side:'#24262a',h:[P.box(p,e),h]});
tn('0','#f8fbf8',R(0,0,30,100,'#1c8a68')+T('整体','kakb',2,24,26,50,'#fff',{v:1})+T('もみの木','mar',33,16,64,40,'#1c4a3a')+T('肩こり・腰痛','kak',33,62,64,20,'#1c8a68'));
tn('1','linear-gradient(#0c5a3c,#0a4a30)',T('麻雀','min',6,8,88,58,'#fff')+T('東風荘 4F','kakb',12,70,76,20,'#ffd34a'));
tn('2','linear-gradient(#7a1f5a,#a83a7a)',T('Lounge','sac',6,-4,88,56,'#ffe0f0')+T('ラウンジ 雅','har',10,54,80,36,'#fff'));
tn('3','#fbfaf4',T('司法書士','shi',8,12,84,38,'#1c2430')+T('港南事務所','shi',8,56,84,28,'#1c2430'));
tn('4','linear-gradient(#141416,#201c18)',T('七','bo',4,4,34,90,'#e8c878',{em:1})+T('BAR','lim',42,18,52,36,'#e8c878',{em:1})+T('seven','sac',42,48,52,46,'#c8a868',{em:1}),.2);
tn('5','#ffffff',R(0,0,100,34,'#1c4aa8')+T('みなと進学塾','kakb',5,5,90,24,'#fff')+T('小中高','kakb',6,42,54,46,'#e0401c')+T('個別','kakb',64,44,32,22,'#1c4aa8')+T('指導','kakb',64,68,32,22,'#1c4aa8'));
tn('6','#f4f7f9',T('貸会議室','kakb',6,12,88,42,'#22384a')+T('ROOM PLUS','bas',12,62,76,22,'#4a90b8',{ls:.14}));
tn('7','linear-gradient(#fdeef0,#f8dce2)',T('nail','pla',8,-4,84,66,'#a8486a',{wt:500,s:'font-style:italic;'})+T('ネイルサロン リリ','mar',6,68,88,20,'#a8486a'));
tn('8','#f6f1e2',T('田所','sy',8,6,84,48,'#2a2018')+T('税理士事務所','shi',6,62,88,26,'#2a2018'));
tn('9','linear-gradient(#0c1420,#16243a)',G('<circle cx="50" cy="50" r="46" fill="#e8e8e0"/><circle cx="50" cy="50" r="35" fill="#1a1a1a"/><circle cx="50" cy="50" r="24" fill="#d8301c"/><circle cx="50" cy="50" r="10" fill="#2a9a4a"/>',4,14,36,70,{em:1})+T('DARTS','rub',44,18,52,34,'#fff',{wt:800,em:1})+T('& BAR 5F','rub',44,56,52,24,'#3ad8ff',{wt:600,em:1}),.2);
tn('10','#fcfeff',G('<path d="M22 14c12-8 18 2 28 2s16-10 28-2c16 12 8 34 4 46-3 12-5 32-13 32-9 0-6-30-19-30S40 92 31 92c-8 0-10-20-13-32-4-12-12-34 4-46z" fill="#2aa8d0"/>',4,16,30,66)+T('はまだ','mar',38,10,58,38,'#1a5a78')+T('歯科','kakb',38,52,58,38,'#2aa8d0'));
tn('11','linear-gradient(#b8200f,#d0301a)',T('焼鳥','bo',4,2,64,92,'#fff')+T('地下一階','sy',70,8,24,84,'#ffe08a',{v:1}));
tn('12','#d01c14',`<div class="r" style="left:18%;top:4%;width:62%;height:92%;background:#fff;border-radius:50%"></div>`+T('質','shi',26,8,46,82,'#d01c14'));
tn('13','linear-gradient(#0c3a8a,#1450b0)',T('English','ole',6,2,88,56,'#fff')+T('英会話 無料体験','kakb',6,64,88,22,'#ffe04a'));
tn('14','#33503a',T('VINTAGE','rye',6,8,88,46,'#f4e8c8')+T('古着 倉庫','san',14,60,72,30,'#f4e8c8'),.6);
tn('15','#f6f2e6',G(I.leaf('#5a8a4a'),4,20,26,56)+T('鍼灸院','shi',34,8,62,46,'#2e4a30')+T('かえで','kiw',38,58,54,30,'#5a8a4a'));
/* ---------- cloth and board things ---------- */
const nr=(k,bg,h)=>def('n:'+k,{W:256,H:100,ty:'cloth',g:'#fff',h:[[`<div class="p cloth" style="background:${bg}"></div>`,'cl'],h]});
nr('izakaya','#1d2c56',T('居','bo',3,8,28,76,'#f4ead0')+T('酒','bo',36,8,28,76,'#f4ead0')+T('屋','bo',69,8,28,76,'#f4ead0'));
nr('やきとり','#1d2c56',T('や','bo',2,10,24,72,'#f4ead0')+T('き','bo',26,10,24,72,'#f4ead0')+T('と','bo',50,10,24,72,'#f4ead0')+T('り','bo',74,10,24,72,'#f4ead0'));
nr('yakiniku','#1a1614',T('炭火','bo',4,8,44,78,'#e84a20')+T('焼肉','bo',52,8,44,78,'#f4ead0'));
nr('ホルモン','#a81c10',T('ホルモン','reg',5,12,90,68,'#fff4dc'));
nr('ramen','#b0200f',T('らーめん','pot',5,12,90,66,'#fff4dc'));
nr('sushi','#f6f0e0',T('鮨','bo',35,2,30,90,'#1c3a6a')+G(I.wave('#1c3a6a'),6,24,20,44)+G(I.wave('#1c3a6a'),74,24,20,44));
nr('串カツ','#d88a10',T('串カツ','reg',8,8,84,76,'#1c0e06'));
nr('おでん','#6a3a1c',T('おでん','teg',10,6,80,80,'#f8e8c0'));
const nb=(k,bg,h)=>def('b:'+k,{W:100,H:400,ty:'cloth',h:[[`<div class="p cloth" style="background:${bg}"></div>`,'cl'],h]});
nb('0','linear-gradient(#e0247c,#b81868)',T('カラオケ','roub',12,3,76,60,'#fff',{v:1})+R(0,68,100,32,'#ffd21c')+T('フリータイム','kakb',22,70,56,28,'#b81868',{v:1}));
nb('1','linear-gradient(#17a0b0,#0f7f90)',T('室料','roub',14,4,72,30,'#fff',{v:1})+T('半額','roub',4,37,92,46,'#ffe04a',{v:1})+T('学割','kakb',20,87,60,9,'#fff'));
nb('2','linear-gradient(#0c7a4c,#0a6a42)',T('朝どれ','reg',12,3,76,40,'#fff',{v:1})+T('野菜市','reg',12,46,76,42,'#ffd84a',{v:1})+G(I.leaf('#ffb04a'),28,90,44,9));
const bd=(k,h)=>def('a:'+k,{W:170,H:260,ty:'tin',h:[[`<div class="p" data-pem=".15" style="background:radial-gradient(#26302a,#1b231f)"></div><div class="chalk"></div>`,''],h]});
bd('izakaya',T('本日の','yus',8,4,38,9,'#ffd98a')+T('おすすめ','yus',46,4,46,9,'#ffd98a')+[['生さんま刺身','680'],['あん肝ポン酢','580'],['里芋の唐揚げ','450'],['牛すじ煮込み','520'],['土鍋ごはん','780']].map(([a,b],i)=>T(a,'yus',7,18+i*13,60,8.5,'#f4f2e8',{a:'flex-start'})+T(b,'yus',72,18+i*13,22,8.5,'#ffb48a',{a:'flex-end'})).join('')+T('生ビール','yus',7,86,42,8,'#a8e0ff')+T('299円','yus',52,84,42,11,'#ffe45a'));
bd('ramen',T('お品書き','yus',18,4,64,10,'#ffd98a')+[['濃厚らーめん','820'],['味玉らーめん','920'],['チャーシュー','1080'],['焼き餃子','380'],['替玉','120']].map(([a,b],i)=>T(a,'yus',7,20+i*13,60,8.5,'#f4f2e8',{a:'flex-start'})+T(b,'yus',70,20+i*13,24,8.5,'#ffb48a',{a:'flex-end'})).join('')+T('学生 大盛無料','yus',10,87,80,8,'#ffe45a'));
def('NB',{W:400,H:250,ty:'tin',h:[[`<div class="p" data-pem=".5" style="background:linear-gradient(#d0a878,#d0a878),url(hino.jpg);background-blend-mode:multiply"></div>`,''],
 `<div class="r" style="left:4%;top:7%;width:28%;height:84%;background:#fff;box-shadow:0 1px 3px #0006"></div>`+R(4,7,28,20,'#1c5ac0')+T('個人開放','kakb',6,10,24,13,'#fff')+T('9:00―22:00','bas',6,30,24,12,'#1c2430')+T('バスケ 火・金','kak',6,46,24,8,'#1c2430')+T('バレー 水・土','kak',6,57,24,8,'#1c2430')+T('卓球 毎日','kak',6,68,24,8,'#1c2430')+
 `<div class="r" style="left:36%;top:5%;width:30%;height:58%;background:linear-gradient(150deg,#ff8a1c,#e8401c);box-shadow:0 1px 3px #0006"></div>`+T('DODGE','rub',38,9,26,14,'#fff',{wt:800})+T('BALL CUP','rub',38,24,26,12,'#ffe04a',{wt:800})+T('参加チーム募集','kakb',38,42,26,8,'#fff')+T('11.3 祝','rub',38,52,26,8,'#fff',{wt:700})+
 `<div class="r" style="left:37%;top:68%;width:28%;height:25%;background:#fff6c8;box-shadow:0 1px 3px #0006"></div>`+T('館内は上履きで','kakb',39,72,24,8,'#c8301c')+T('お願いします','kakb',39,83,24,7,'#c8301c')+
 `<div class="r" style="left:70%;top:8%;width:26%;height:50%;background:#e8f4ec;box-shadow:0 1px 3px #0006"></div>`+T('ヨガ教室','mar',72,13,22,12,'#1c6a4a')+G(I.leaf('#5ab07a'),77,28,12,18)+T('月曜 10時','kak',72,48,22,7,'#1c6a4a')+
 `<div class="r" style="left:71%;top:63%;width:25%;height:30%;background:#fff;box-shadow:0 1px 3px #0006"></div>`+T('休館日','kakb',73,67,21,9,'#c8301c')+T('毎月 第3月曜','kak',73,80,21,8,'#1c2430')]});
/* ---------- small blade signs 150 x 200, the lane's arch, lanterns ---------- */
const bl=(k,bg,h,fr='#0000')=>def('bl:'+k,{W:150,H:200,ty:'box',g:'#ffe8c0',side:'#1a1a1c',h:[P.box(bg,.8),R(5,4,90,92,'transparent',{s:`border:3px solid ${fr}`})+h]});
bl('美容院','linear-gradient(#f6f0e6,#ebe2d2)',T('L','pla',22,10,56,48,'#5a3a24',{wt:500,s:'font-style:italic;'})+T('cut color spa','jos',14,68,72,9,'#8a6a4a',{wt:600,ls:.1})+T('2F 個室あり','san',18,80,64,9,'#8a6a4a'));
bl('服屋','linear-gradient(#141416,#1d1d20)',T('N','jos',24,12,52,44,'#f8f6f0',{wt:300})+R(20,64,60,.7,'#f8f6f0')+T('NOIR','jos',22,72,56,12,'#f8f6f0',{wt:400,ls:.3}));
bl('パン','linear-gradient(#26483a,#1e3a2e)',G(I.wheat('#f0dcae'),26,8,48,46)+T('パン','dec',20,62,60,24,'#f8eccc'),'#f0dcae55');
bl('カフェ','linear-gradient(#f2ebdc,#e6dcc6)',G(I.cup('#2a5a3a'),20,12,60,48)+T('café','jos',22,68,56,20,'#2a5a3a',{wt:500}));
bl('本屋','linear-gradient(#26241f,#1a1916)',G(I.book('#e8dcc4'),18,14,64,44)+T('本','shi',30,62,40,30,'#e8dcc4'));
bl('ワイン','linear-gradient(#4a1420,#380e18)',G(I.glass('#e8cc98'),26,8,48,56)+T('wine','sac',16,66,68,28,'#e8cc98'));
bl('花屋','linear-gradient(#f8f4ee,#eee6da)',G(I.flower('#d8849a'),18,8,64,50)+T('花','har',28,60,44,34,'#4a5a3a'));
bl('セレクト','linear-gradient(#e8e0d2,#dcd2c0)',T('a.','mont',22,14,56,46,'#2a2a2e',{wt:300})+T('古着と革','kur',18,70,64,16,'#4a4238'));
bl('ケーキ','linear-gradient(#fdeef2,#f8dce4)',G('<path d="M10 58c0-22 18-40 40-40s40 18 40 40z" fill="#c86a8a"/><path d="M16 62h68l-8 30H24z" fill="#e8a8bc"/><circle cx="50" cy="14" r="9" fill="#c8202e"/>',22,8,56,50)+T('sucre','pac',14,64,72,28,'#b85878'));
bl('イタリアン','linear-gradient(#f8f0e0,#efe4cc)',R(0,0,33,14,'#1f8a4a')+R(33,0,34,14,'#fbfaf4')+R(67,0,33,14,'#c8322a')+T('Porto','ole',12,28,76,30,'#1a3a1a')+T('pizza','sac',18,60,64,30,'#c8322a'));
def('ARCH',{W:780,H:96,ty:'tin',g:'#ffb060',side:'#5a1a12',h:[P.tin('linear-gradient(#a8241a,#8a1a12)'),R(.6,6,98.8,88,'transparent',{s:'border:2px solid #f0c878'})+T('みなと横丁','bo',26,2,48,96,'#fff2d4',{em:.9,s:sh,ls:.06})+T('高架下','reg',5,18,17,64,'#f0c878',{em:.8,s:sh})+T('飲み屋街','reg',78,18,17,64,'#f0c878',{em:.8,s:sh})]});
const ln=(k,bg,h)=>def('l:'+k,{W:240,H:160,ty:'cloth',g:'#ff8040',h:[[`<div class="p" data-pem=".85" style="background:${bg}"></div><div class="rib"></div>`,''],h]});
ln('酒',"linear-gradient(#b81c0c,#e83c1c 30%,#f04a24 60%,#b81c0c)",T('酒場','bo',9,6,32,88,'#160806',{v:1})+T('酒場','bo',59,6,32,88,'#160806',{v:1}));
ln('ら',"linear-gradient(#b81c0c,#e83c1c 30%,#f04a24 60%,#b81c0c)",T('らーめん','bo',14,3,22,94,'#fff4dc',{v:1})+T('らーめん','bo',64,3,22,94,'#fff4dc',{v:1}));
ln('や',"linear-gradient(#d8c8a4,#fbf2dc 30%,#fff8e8 60%,#d8c8a4)",T('やきとり','bo',14,3,22,94,'#a81a10',{v:1})+T('やきとり','bo',64,3,22,94,'#a81a10',{v:1}));

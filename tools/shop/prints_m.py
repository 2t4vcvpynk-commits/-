# the dealer's den under the railway: crate stencils, labels, maps, cards (every name and mark is made up)
from pl import *
SC[0]=1.95
RED='#b02a2a';INK='#24262a';WH='#ffffff';YE='#f2c62c';PA='#efe6cf';GR='#1f6a48'
r=random.Random(31)
def wear(im,bg,k=.7,s=7,q0=.72):
    a=np.asarray(im.convert('RGB')).astype('f4');rs=np.random.RandomState(s+im.width);q=rs.rand(max(2,im.height//7),max(2,im.width//7)).astype('f4');q=np.asarray(Image.fromarray(np.uint8(q*255)).resize(im.size,Image.BICUBIC))/255.;f=rs.rand(im.height,im.width);m=np.clip((q*.7+f*.45-q0)*5,0,1)[...,None]*k;return Image.fromarray(np.uint8(np.clip(a*(1-m)+np.array(hx(bg),'f4')*m,0,255)))
def sg(n,w,h,bg,rows,b=None,wr=None):
    im,d=new(w,h,bg);b and R(d,4,4,w-4,h-4,None,4,b,2.2);[fitT(d,w/2,h*y,t,f,s,c,w-18) for y,t,s,c,f in rows];im=noise(im,2.5,len(n)+w,1);put(n,wear(im,wr,.6) if wr else im)
# stencils on wood (the board's own colour behind them)
W1='#7d6a45';W2='#4a5238'
for n,bg,L in(('st0',W1,('港倉 07','精密部品','取扱注意')),('st1',W2,('甲-3','12 / 40','天地無用')),('st2',W1,('機械部品','B-17','水濡厳禁')),('st3',W2,('重量物','38 kg','二人で運ぶこと')),('st4',W1,('東湊商会','第四便','検品済'))):
    im,d=new(210,130,bg);c='#1c1a14' if bg==W1 else '#d8cfa8';fitT(d,105,30,L[0],'dela',30,c,190);fitT(d,105,72,L[1],'dela',32,c,190);fitT(d,105,110,L[2],'dela',17,c,190);R(d,8,8,202,122,None,0,c,2);put(n,wear(noise(im,5,3,2),bg,.85,len(n),.66))
sg('frag',150,60,'#c8a050',((.5,'ワレモノ',30,RED,'dela'),),RED,'#8a7040')
# cartons of the shelves
for i,(c,a,b) in enumerate((('#a83a24','九粍','50'),('#2f4a66','三八','25'),('#c8a02c','大口径','20'),('#3a5a3a','散弾','10'),('#d8d2c0','練習用','100'),('#5a2f4a','徹甲','20'))):
    im,d=new(120,64,c);ik=INK if i in(2,4) else '#f2ead2';R(d,0,0,120,12,mix(c,'#000000',.35));T(d,44,38,a,'dela',22,ik);R(d,84,20,114,56,ik,3);fitT(d,99,38,b,'dela',17,c,25);put('am%d'%i,noise(im,2,i))
# the wall: rules of the house, a calendar, wanted-looking notes, a map of the harbour
sg('rule',150,200,PA,((.10,'掟',34,RED,'boku'),(.28,'一、値切らない',17,INK,'fude'),(.41,'二、名を訊かない',17,INK,'fude'),(.54,'三、撃つ前に呑む',17,INK,'fude'),(.67,'四、呑んだら撃たない',16,INK,'fude'),(.88,'店主',15,RED,'fude')),None,'#c8bb98')
sg('smk',150,60,'#e8e4d8',((.5,'火気厳禁',34,RED,'dela'),),RED,'#a8a490')
sg('lane',150,60,YE,((.36,'射場  LANE 1',22,INK,'dela'),(.76,'耳当てを着けること',13,INK,'maru')),INK,'#8a7a3a')
sg('kab',240,80,'#3a2a1c',((.42,'古道具 ねこまた',34,'#e8d8a8','boku'),(.82,'本日休業',13,'#b8a880','fude')),'#6a5030','#2a1e14')
sg('volt',110,110,YE,((.40,'高電圧',26,INK,'dela'),(.75,'触るな',22,RED,'dela')),INK)
im,d=new(130,170,'#f2efe6');R(d,0,0,130,60,'#8a2a22');T(d,65,30,'十二','boku',30,'#f2e6c0')
for i in range(35):x=12+(i%7)*17.6;y=78+i//7*18;T(d,x,y,str(i+1) if i<31 else '','maru',9,RED if i%7==0 else INK);i in(6,13,20) and E(d,x,y,8,8,None,RED,1.4)
put('cal',noise(im,2,8))
im,d=new(520,330,'#cfc4a2')   # harbour chart
R(d,0,190,520,330,'#8fb0b4')
for i in range(16):y=8+i*12;d.line([(6*Q,y*Q),(514*Q,(y+r.uniform(-9,9))*Q)],fill=hx('#a8997a'),width=2)
for i in range(30):x=8+i*17.5;d.line([(x*Q,6*Q),((x+r.uniform(-9,9))*Q,186*Q)],fill=hx('#a8997a'),width=2)
for i in range(60):x=r.uniform(8,490);y=r.uniform(8,170);R(d,x,y,x+r.uniform(5,16),y+r.uniform(5,10),mix('#b7a884','#8a7a5a',r.random()))
for x,w,h in((30,60,60),(120,34,90),(190,80,40),(310,30,96),(370,90,50)):R(d,x,186,x+w,186+h,'#c2b691',0,'#8a7a5a',1.4)
d.line([(0,120*Q),(170*Q,132*Q),(330*Q,104*Q),(520*Q,116*Q)],fill=hx('#6a4a3a'),width=9)
for i in range(9):T(d,40+i*56,230+r.uniform(0,80),str(r.randrange(4,28)),'maru',9,'#4a6a72')
T(d,430,300,'東湊港 泊地図','fude',20,'#2a3a40');pt=[(96,64),(214,120),(330,84),(214,206),(432,210)]
d.line([(x*Q,y*Q) for x,y in pt],fill=hx(RED),width=3);[(E(d,x,y,7,7,None,RED,2),E(d,x,y,2.6,2.6,RED)) for x,y in pt];T(d,330,60,'呑兵衛','pen',15,RED);T(d,440,190,'荷','pen',17,RED);T(d,96,42,'×','pen',22,RED)
put('chart',noise(im,4,5,2))
for i,(t,c) in enumerate((('済','#1f6a48'),('明日 廿時','#24262a'),('三番席','#b02a2a'))):   # memos
    im,d=new(76,76,('#f6e27a','#f2f0e6','#f4c8b8')[i]);fitT(d,38,26,t,'pen',19,c,64);[R(d,12,46+j*9,12+r.uniform(26,50),48+j*9,'#8a8c90') for j in range(3)];put('mm%d'%i,noise(im,2,i))
for i in range(2):    # photographs of the harbour at night, taped up
    im,d=new(110,80,'#0e141c','#2a2a30');[E(d,r.uniform(4,106),r.uniform(20,50),1.6,1.6,r.choice(('#ffd890','#fff4d8','#ff9a5a'))) for _ in range(34)];R(d,0,56,110,80,'#10161e');[R(d,x,24+r.uniform(0,20),x+r.uniform(9,18),56,'#151a22') for x in range(4,100,17)];R(d,1,1,109,79,None,0,'#eeeae0',4);put('ph%d'%i,noise(im,4,i))
# desk: ledger, notes, a card with a cat
im,d=new(230,150,'#efe8d2');d.line([(115*Q,0),(115*Q,150*Q)],fill=hx('#b8a888'),width=6)
for s in(0,1):
    for i in range(12):y=16+i*11;d.line([((s*115+8)*Q,y*Q),((s*115+107)*Q,y*Q)],fill=hx('#b8c4c8'),width=1);T(d,s*115+30,y-5,r.choice(('甲三 二','九粍 百','望遠 一','革 二','港 済','油 四')),'fude',8,INK);T(d,s*115+88,y-5,'%d,%d00'%(r.randrange(8,240),r.randrange(0,9)),'pen',8,RED if r.random()<.25 else INK)
put('ledg',noise(im,2,2))
im,d=new(150,66,'#d9cfb2');R(d,4,4,146,62,None,2,'#8a7a52',1.2);R(d,4,4,146,62,None,8,'#6a7a5a',.8);E(d,112,33,20,24,'#c4b88f','#7a6a42',1);[E(d,112,33,18-k*2.6,22-k*3,None,'#8a7a52',.6) for k in range(6)];T(d,42,30,'壱','anti',26,'#5a4a2a');T(d,42,52,'ねこまた札','fude',8,'#5a4a2a');[d.arc(((8+k*7)*Q,8*Q,(40+k*7)*Q,58*Q),0,360,fill=hx('#b0a478'),width=1) for k in range(8)];put('note',noise(im,2,4))
im,d=new(120,72,'#17181b')   # visiting card: a cat, nothing else
E(d,60,40,17,15,'#c9a45c');[d.polygon([(x*Q,30*Q),((x+s*2)*Q,14*Q),((x+s*13)*Q,28*Q)],fill=hx('#c9a45c')) for x,s in((47,.6),(73,-.6))];[E(d,60+s*7,38,2.6,3.6,'#17181b') for s in(-1,1)];put('card',im)
# targets
im,d=new(150,220,'#e8e0c8');d.rounded_rectangle((48*Q,24*Q,102*Q,84*Q),26*Q,fill=hx('#2a2a2c'));d.rounded_rectangle((22*Q,78*Q,128*Q,214*Q),24*Q,fill=hx('#2a2a2c'));[E(d,75,136,k*9,k*10.5,None,'#d8d2c0',1.1) for k in range(1,6)];E(d,75,136,4,5,RED);E(d,75,54,8,10,None,'#d8d2c0',1.1)
for _ in range(17):x=r.gauss(75,17);y=r.gauss(132,24);E(d,x,y,3.4,3.4,'#8a8672');E(d,x,y,2.2,2.2,'#0c0c0c')
put('tgt',noise(im,3,6))
# rug
im,d=new(300,200,'#5a1f1c');R(d,6,6,294,194,None,0,'#c8a868',2);R(d,14,14,286,186,'#24304a');R(d,30,30,270,170,'#6e2420',0,'#c8a868',1.6)
for i in range(22):
    for j in(22,178):x=26+i*11.8;d.polygon([(x*Q,(j-5)*Q),((x+4)*Q,j*Q),(x*Q,(j+5)*Q),((x-4)*Q,j*Q)],fill=hx('#c8a868'))
for i in range(13):
    for j in(22,278):y=34+i*11;d.polygon([(j*Q,(y-5)*Q),((j+4)*Q,y*Q),(j*Q,(y+5)*Q),((j-4)*Q,y*Q)],fill=hx('#c8a868'))
for k,c in((64,'#24304a'),(52,'#c8a868'),(48,'#7e2a24'),(30,'#24304a'),(16,'#c8a868')):d.polygon([(150*Q,(100-k)*Q),((150+k*1.6)*Q,100*Q),(150*Q,(100+k)*Q),((150-k*1.6)*Q,100*Q)],fill=hx(c))
for _ in range(120):x=r.uniform(38,262);y=r.uniform(38,162);(abs(x-150)/105+abs(y-100)/66>1) and E(d,x,y,2.6,2.6,r.choice(('#c8a868','#24304a','#8a5a3a')))
put('rug',noise(im,9,7,1))
# case lining with two shapes cut out; dials; back of a radio
im,d=new(210,140,'#1b1c1e');[E(d,r.uniform(0,210),r.uniform(0,140),1.4,1.4,'#26282b') for _ in range(900)];put('foam',noise(im,3,9))
im,d=new(150,70,'#23262a');[(E(d,x,30,14,14,'#d8d4c4','#0c0c0c',2),d.line([(x*Q,30*Q),((x+a)*Q,20*Q)],fill=hx(RED),width=3)) for x,a in((28,6),(68,-4))];[E(d,104+i%2*22,18+i//2*20,5,5,'#8a8c90') for i in range(4)];[R(d,10+i*13,54,18+i*13,60,r.choice(('#40c070','#d8a030','#404448'))) for i in range(10)];put('rad',im)
im,d=new(90,120,'#0c1013');[R(d,6,6+i*9,6+r.uniform(20,76),10+i*9,'#3a8a66') for i in range(12)];put('trm',im)
sg('exit',150,56,'#1f7a48',((.5,'出口',34,WH,'dela'),))
[sg('tag%d'%i,62,34,'#efe8d2',((.52,t,17,INK if i%2 else RED,'pen'),),None) for i,t in enumerate(('九八〇〇','四八〇〇〇','六八〇〇〇','一二八〇〇〇','売約済','応相談'))]
sg('whk',60,80,'#e8dcb8',((.28,'古酒',20,INK,'boku'),(.62,'十八年',13,RED,'fude')),'#8a7a52')
pack('m',2048)

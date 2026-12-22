# salon, clothes shop and ramen shop: labels, menus, posters, pictures (all made up)
from pl import *
SC[0]=1.10
RED='#b81c14';WH='#ffffff';INK='#1a1614';CR='#f3ead6'
def paper(w,h,c,am=5,seed=1):im,_=new(w,h,c);im=noise(noise(im,am,seed,3),am*.5,seed+1,1);return im,ImageDraw.Draw(im)
def wood(w,h,c,seed=0,vert=1):
    W,H=w*Q,h*Q;r=np.random.default_rng(seed);n=(W if vert else H);a=np.cumsum(r.normal(size=n+40));a=np.convolve(a,np.ones(9)/9,'same')[20:n+20];a=(a-a.min())/(np.ptp(a)+1e-6);b=r.normal(size=n)*.10;g=.80+.30*a+b*.5
    y,x=np.mgrid[0:H,0:W];k=(x if vert else y);l=(y if vert else x);idx=np.clip(k+3*np.sin(l/90.+seed)+0*k,0,n-1).astype(int);v=g[idx][...,None];im=Image.fromarray(np.uint8(np.clip(np.array(hx(c))*v,0,255)));return im,ImageDraw.Draw(im)
def bowl(im,x,y,r,kind=0,seed=1):
    """a bowl of ramen from above"""
    d=ImageDraw.Draw(im);E(d,x,y,r,r,['#a81810','#1c1a1a','#f0ece2'][kind%3]);E(d,x,y,r*.93,r*.93,['#e8dcc4','#a02018','#dcd4c4'][kind%3]);E(d,x,y,r*.88,r*.88,['#d2a468','#a8642c','#c08a44','#b43818'][kind]);
    m=Image.new('L',im.size,0);ImageDraw.Draw(m).ellipse(((x-r*.86)*Q,(y-r*.86)*Q,(x+r*.86)*Q,(y+r*.86)*Q),fill=255);b=im.copy();q=random.Random(seed)
    noodles(b,x,y+r*.1,r*.8,r*.7,(236,204,120),int(70),seed);dd=ImageDraw.Draw(b)
    for i in range(26):a=q.uniform(0,6.28);l=q.uniform(.2,.85)*r;s=q.uniform(2,6);E(dd,x+math.cos(a)*l,y+math.sin(a)*l,s,s*.8,None,(250,220,150),.8)
    for i in range(3):lump(b,x-r*.42+i*r*.16,y-r*.30+i*r*.22,r*.31,r*.27,'#b87a5a',.4,.08,seed+i,.1,.6,.05);lump(b,x-r*.42+i*r*.16+2,y-r*.30+i*r*.22,r*.15,r*.10,'#e8c0a4',.6,.05,seed+i,.1,.8)
    E(dd,x+r*.36,y-r*.38,r*.20,r*.23,'#f8f0e0');E(dd,x+r*.37,y-r*.36,r*.12,r*.13,'#f09010')
    for i in range(34):a=q.gauss(.9,.5);l=q.uniform(.2,.6)*r;E(dd,x+math.cos(a)*l,y+math.sin(a)*l,2.6,2.6,None,q.choice(['#5aa038','#8ac850','#3a7a28']),1.4)
    R(dd,x-r*.80,y+r*.02,x-r*.45,y+r*.62,'#18241a',2)
    for i in range(14):lump(b,x-r*.1+q.uniform(-.2,.2)*r,y+r*.55+q.uniform(-.12,.12)*r,3,8,'#c89858',q.uniform(0,3),.05,i)
    im.paste(b,(0,0),m);return im
# ================================================================ ramen
RM=[('ラーメン','850',0),('大ラーメン','1000',0),('味玉ラーメン','970',0),('チャーシュー麺','1150',0),('辛みそ','950',3),('つけ麺','980',1)]
for i,(t,p,k) in enumerate(RM):   # photographs of the bowls with the price: over the counter and on the ticket machine
    im,d=new(200,150,'#2a1408','#6a3010',.3);bowl(im,100,74,62,k,i+3);d=ImageDraw.Draw(im);R(d,0,118,200,150,'#f2c21b');fitT(d,72,134,t,'dela',21,INK,128);fitT(d,168,134,p,'dela',20,RED,56);put(f'men{i}',im)
im=Image.new('RGB',(900*Q,150*Q));im,_=wood(900,150,'#8a5c34',4,0);d=ImageDraw.Draw(im);d.rectangle((0,0,900*Q-1,150*Q-1),outline=hx('#3a2212'),width=5*Q);T(d,450,72,'ラーメン 豚吉','fude',96,'#1a0f08');put('kanban',im)
for i,(t,p) in enumerate([('味玉','120'),('チャーシュー','300'),('替玉','150'),('ライス','100'),('焼餃子','350'),('瓶ビール','600'),('メンマ','150'),('のり','100'),('半チャーハン','400'),('ねぎ増し','120')]):
    im,d=wood(54,190,'#c89a62',i+11);V(d,27,10,138,t,'boku',30,INK);T(d,27,162,p,'boku',24,RED);put(f'fuda{i}',im)
im,d=paper(110,330,'#f6f0e0');R(d,5,5,105,325,None,0,RED,3);V(d,55,18,312,'ラーメンは命','fude',56,INK);put('inochi',im)
def rposter(n,bg0,bg1,L,f=None,w=160,h=226):
    im,d=new(w,h,bg0,bg1);f and f(im,d);d=ImageDraw.Draw(im)
    for x,y,t,fn,sz,c in L:fitT(d,x,y,t,fn,sz,c,w-14)
    put(n,noise(im,3,len(n),2))
rposter('r_nin','#f2c21b','#e08a10',[(80,34,'ニンニク','dela',40,RED),(80,72,'無料・入れ放題','maru',20,INK),(80,206,'お声がけください','maru',15,INK)],lambda im,d:[lump(im,80+math.cos(a)*26*q,132+math.sin(a)*18*q,19,24,'#f0e8d4',a,.03,int(a*9),.5,.62,.05) for q in(1,) for a in(0,1.3,2.6,3.9,5.2)])
rposter('r_beer','#0e2a4a','#1c5a88',[(80,30,'冷えてます','fude',30,WH),(80,206,'生ビール 550円','dela',18,'#ffd840')],lambda im,d:(R(d,48,66,108,180,'#e8a81c',6),R(d,48,58,108,88,'#fffaf0',8),[E(d,54+i*9,60,9,8,'#fffaf0') for i in range(6)],R(d,108,96,128,150,None,8,'#d8e4e8',6),[E(d,56+i*13%48,100+i*17%72,1.6,1.6,'#ffd870') for i in range(18)]))
rposter('r_gyoza','#1a1a1a','#5a1008',[(80,30,'自家製','fude',28,'#ffd840'),(80,64,'焼餃子','dela',40,WH),(80,208,'六個 350円','maru',20,'#ffd840')],lambda im,d:(E(d,80,142,68,44,'#ece6da'),[lump(im,40+i*16,140,11,30,'#d89a4a',.15,.10,i,.35,.55,.04) for i in range(6)]))
rposter('r_maki','#f8f4ea','#e8dcc0',[(80,28,'本日のスープ','boku',26,INK),(80,206,'炊き出し十八時間','boku',18,RED)],lambda im,d:bowl(im,80,116,60,0,9))
rposter('r_fes','#14204a','#5a2a6a',[(80,34,'みなと町','maru',20,WH),(80,72,'夏まつり','reg',38,'#ffd840'),(80,206,'八月十五日 駅前広場','maru',14,WH)],lambda im,d:[(d.line([((80+math.cos(a)*8+o)*Q,(140+math.sin(a)*8+y)*Q),((80+math.cos(a)*r+o)*Q,(140+math.sin(a)*r+y)*Q)],fill=hx(c),width=2*Q)) for o,y,r,c in((-26,-16,40,'#ff8a4a'),(30,8,34,'#6ad0ff'),(-6,32,26,'#ffe070')) for a in np.arange(0,6.28,.4)])
rnds=random.Random(8)
for i in range(6):   # signed cards
    im,d=paper(96,106,'#f6f2e6',4,i);d.rectangle((0,0,96*Q-1,106*Q-1),outline=hx('#c8a848'),width=3*Q);P_=[(rnds.uniform(14,84),rnds.uniform(16,74)) for _ in range(11)];pts=[]
    for a,b,c_ in zip(P_,P_[1:],P_[2:]):
        for t in np.linspace(0,1,10):pts.append((((a[0]+b[0])/2*(1-t)**2+2*b[0]*t*(1-t)+(b[0]+c_[0])/2*t*t)*Q,((a[1]+b[1])/2*(1-t)**2+2*b[1]*t*(1-t)+(b[1]+c_[1])/2*t*t)*Q))
    d.line(pts,fill=hx(INK),width=int(2.6*Q),joint='curve');T(d,26,92,'豚吉さん江','pen',9,INK);put(f'shiki{i}',im)
im,d=new(230,330,'#d8dadb','#b8bbbd');R(d,10,8,220,44,'#1c1c1e',4);T(d,115,26,'食券販売機','dela',22,'#ffd840')   # ticket machine front
IT=[('ラーメン','850'),('大ラーメン','1000'),('味玉麺','970'),('叉焼麺','1150'),('辛みそ','950'),('つけ麺','980'),('替玉','150'),('味玉','120'),('ライス','100'),('餃子','350'),('ビール','600'),('チャーハン','400')]
for i,(t,p) in enumerate(IT):
    big=i<2;x=12+(i*104 if big else (i-2)%5*42);y=52 if big else 128+(i-2)//5*66;w,h=(100,68) if big else (38,58);R(d,x,y,x+w,y+h,'#f2c21b' if i==0 else '#e8601a' if i==1 else '#fbf8ee',3,'#6a6a6a',1);fitT(d,x+w/2,y+h*.36,t,'dela' if big else 'maru',22 if big else 13,INK,w-6);fitT(d,x+w/2,y+h*.74,p,'dela',18 if big else 11,RED,w-8)
R(d,14,266,96,320,'#2a2c2e',4);R(d,24,280,86,284,'#0a0a0a');T(d,55,304,'紙幣','maru',11,WH);R(d,108,266,216,292,'#0c1a10',3);T(d,162,279,'¥ 0','dela',16,'#50f080');E(d,130,308,9,9,'#8a8c8e');R(d,150,300,212,318,'#b81c14',3);T(d,181,309,'返却','maru',11,WH);put('kenbai',im)
im,d=paper(120,88,'#fbf8ec');T(d,60,15,'お願い','maru',15,RED);[T(d,60,34+j*14,t,'maru',9.5,INK) for j,t in enumerate(('食券を先にお求めください','丼はカウンターの上へ','混雑時は席をお詰めください','店内禁煙'))];put('onegai',im)
im,d=paper(110,150,'#fffdf6');R(d,0,0,110,40,'#2a6a4a');T(d,55,20,'八月','boku',24,WH);[T(d,14+j%7*13.6,54+j//7*15,str(j-1),'maru',9,RED if j%7==0 else INK) for j in range(2,33)];put('cal',im)
im,d=paper(130,92,'#fdfbf2');d.rectangle((4*Q,4*Q,126*Q,88*Q),outline=hx('#a89048'),width=2*Q);T(d,65,20,'食品衛生責任者','boku',13,INK);[d.line((20*Q,(38+i*12)*Q,(110 if i<3 else 70)*Q,(38+i*12)*Q),fill=(90,90,90),width=Q) for i in range(4)];R(d,96,66,114,84,'#c83020',2);put('cert',im)
for i,(t,a,c) in enumerate([('しょうゆ','#8a1c10',WH),('お酢','#d8e0b0','#2a5a1c'),('ラー油','#c82c10','#ffe040'),('こしょう','#e8dcc0',RED),('一味','#d83018',WH),('にんにく','#f4ecd8',INK)]):im,d=new(100,60,a);R(d,0,4,100,8,mix(a,WH,.4));R(d,0,52,100,56,mix(a,WH,.4));fitT(d,50,30,t,'boku',22,c,60);put(f'cond{i}',im)
im,d=new(260,130,'#d8a01c','#b87c10');T(d,130,44,'業務用 ラード','dela',30,'#7a1408');T(d,130,88,'純正 15kg','maru',22,INK);R(d,0,112,260,130,'#7a1408');put('lard',im)
im,d=new(260,130,'#c82018','#981008');T(d,130,54,'濃口醤油','boku',46,WH);T(d,130,100,'18L 業務用','maru',18,'#ffd840');put('kan',im)
im,d=paper(200,120,'#c8a070',6);T(d,100,42,'中華麺','dela',34,'#a01c10');T(d,100,84,'太麺 100玉','maru',20,INK);put('hako0',im)
im,d=paper(200,120,'#c49a68',6);T(d,100,42,'青ねぎ','dela',34,'#1c6a2a');T(d,100,84,'産地直送 5kg','maru',18,INK);put('hako1',im)
im,d=new(300,150,'#1c2747');im=noise(im,6,3,2);d=ImageDraw.Draw(im);T(d,75,82,'豚','fude',104,'#efe9da');T(d,225,82,'吉','fude',104,'#efe9da');put('noren',im)
for i in range(6):   # comics: spines
    im,d=new(150,120,'#2a2018');q=random.Random(i);x=2
    while x<146:w=q.uniform(9,13);c=q.choice(['#d83020','#f0c020','#2a5aa8','#e8e4d8','#1c1c1e','#3a8a4a','#e07028','#8a4a98']);R(d,x,q.uniform(4,12),min(149,x+w-.6),120,c);V(d,x+w/2,22,84,q.choice(['拳王伝','鉄の海','麺道','星の駅','番長街','龍と猫','港町刑事']),'dela',8,WH if c not in('#f0c020','#e8e4d8') else INK);T(d,x+w/2,102,str(q.randint(1,42)),'maru',7,WH if c not in('#f0c020','#e8e4d8') else INK);x+=w
    put(f'manga{i}',im)
# ================================================================ salon
GOLD='#a8864c'
im,d=new(520,120,'#f4f0e8');T(d,260,52,'Lumière','anti',74,'#2a2622');T(d,260,104,'HAIR  SALON','anti',17,GOLD);put('lum',im)
im,d=new(520,120,'#1c1a19');T(d,260,52,'Lumière','anti',74,'#d8c49a');T(d,260,104,'HAIR  SALON','anti',17,'#a8946c');put('lumd',im)
for i,(t,s,a,c) in enumerate([('SHAMPOO','moist','#f2efe8','#3a342c'),('TREATMENT','repair','#2c2a29','#d8c8a0'),('OIL','argan','#b8762c','#fff4dc'),('SHAMPOO','scalp','#b8c8b8','#22382c'),('MASK','silk','#d8b8b0','#5a2c2c'),('SPRAY','hold','#6a7f92','#f4f6f8'),('MILK','curl','#efe0c4','#6a4a22'),('WAX','matte','#18181a','#c0c0c0')]):
    im,d=new(150,110,a);fitT(d,75,34,'Lumière','anti',25,c,72);d.line((52*Q,52*Q,98*Q,52*Q),fill=hx(c),width=Q);fitT(d,75,66,t,'anti',14,c,70);T(d,75,84,s,'anti',11,c);put(f'cos{i}',im)
for i,(h0,h1,wv) in enumerate([('#1c0f0a','#a8744a',.5),('#5a3412','#f0cc8c',.9),('#0c0a0a','#5a4a46',.25),('#3a100a','#c8683a',1.1)]):   # hair, very close: long strands falling in waves
    W,H=200*Q,280*Q;y,x=np.mgrid[0:H,0:W]/H;r=np.random.default_rng(i+5);p=r.uniform(0,6.28,6)
    u=x*1.15+wv*(.085*np.sin(y*5.2+p[0]+x*2.2)+.035*np.sin(y*11+p[1]-x*3))+.30*y;st=np.zeros_like(u)
    for n,a in((90,.30),(260,.38),(620,.32)):t=r.random(2400);k=u*n+3;f=k-np.floor(k);b=np.floor(k).astype(int);st+=a*(t[b%2400]*(1-f)+t[(b+1)%2400]*f)
    sl=np.cos(y*5.2+p[0]+x*2.2+.5)*wv*.5+.35*np.cos(y*3.1+p[2]+u*2.5);sh=np.clip(.5+.42*sl,0,1)**1.6;lk=.55+.45*np.sin(u*34+p[3])*np.sin(u*13+p[4]);v=np.clip(.10+.62*sh*(.45+.75*st)+.16*lk*st-.12,0,1)[...,None];im=Image.fromarray(np.uint8(np.array(hx(h0))*(1-v)+np.array(hx(h1))*v))
    im=im.filter(ImageFilter.GaussianBlur(.7));d=ImageDraw.Draw(im);T(d,100,150,'Lumière','anti',34,WH);put(f'hair{i}',im)
im,d=paper(220,310,'#f7f3ea',2);T(d,110,30,'MENU','anti',30,'#2a2622')
for j,(a,b) in enumerate([('カット','4,400'),('カット＋カラー','8,800'),('デジタルパーマ','12,100'),('ストレート','13,200'),('トリートメント','3,300'),('ヘッドスパ','4,950'),('前髪カット','880'),('学割 U24','-20%')]):T(d,18,72+j*28,a,'maru',14,'#3a342c','lm');T(d,202,72+j*28,b,'anti',15,'#3a342c','rm');d.line((18*Q,(86+j*28)*Q,202*Q,(86+j*28)*Q),fill=hx('#d8ccb4'),width=Q)
put('smenu',im)
im,d=new(260,170,'#101418','#1c2a34');T(d,130,20,'本日のご予約','maru',14,WH)
for j in range(5):R(d,12,36+j*26,248,58+j*26,'#22303a',3);T(d,20,47+j*26,'%d:%02d'%(10+j*2,(j%2)*30),'maru',12,'#8ad0e0','lm');T(d,80,47+j*26,['カット','カラー','パーマ','カット＋カラー','ヘッドスパ'][j],'maru',12,WH,'lm')
put('yoyaku',im)
# ================================================================ clothes shop
im,d=new(420,110,'#121212');T(d,210,46,'NOIR','anti',76,'#e8dcc0');T(d,210,98,'SELECT  SHOP','anti',14,'#b09a6c');put('noir',im)
im,d=new(300,110,'#efe9de');T(d,150,46,'NOIR','anti',70,'#1a1814');T(d,150,96,'since 2009','anti',14,'#6a5a3c');put('noirl',im)
for i,(a,b) in enumerate([('#d8cbb8','#8a7458'),('#20242a','#5a6470'),('#c85a34','#3a1c14'),('#e8e2d4','#a8b0a4')]):   # abstract prints
    im,d=new(200,260,a,b,.5);q=random.Random(i+20)
    if i==0:[lump(im,q.uniform(20,180),q.uniform(150,250),q.uniform(40,90),q.uniform(20,46),q.choice(['#a88a62','#c8b08a','#7a6244']),q.uniform(-.3,.3),.03,j,0,.7,.05) for j in range(9)];E(ImageDraw.Draw(im),140,66,26,26,'#f2ead8')
    if i==1:
        for j in range(16):x=8+j*12;hh=q.uniform(50,190);R(d,x,260-hh,x+11,260,mix('#0c0e12','#48525e',q.random()*.6));[R(d,x+2+a_*4,260-hh+8+b_*9,x+4+a_*4,260-hh+12+b_*9,'#e8c878') for a_ in range(2) for b_ in range(int(hh/9)-1) if q.random()<.3]
    if i==2:[E(d,q.uniform(30,170),q.uniform(40,220),r_,r_,None,mix('#f4d8a0','#c84a24',q.random()),q.uniform(2,8)) for r_ in range(10,110,9)]
    if i==3:[lump(im,100+math.sin(j*.7)*30,250-j*17,46-j*2.2,12,q.choice(['#4a6a4a','#6a8a5e','#34523a']),math.sin(j)*.6,.05,j,.1,.5,.05) for j in range(13)]
    im=noise(im,5,i,2);put(f'art{i}',im)
im,d=paper(200,270,'#e2dccf',3);T(d,100,46,'AUTUMN','anti',32,INK);T(d,100,76,'COLLECTION','anti',20,INK);lump(im,100,170,46,70,'#3a4a3c',0,.05,2,0,.5,.03);d=ImageDraw.Draw(im);[d.line(((100+s*8)*Q,104*Q,(100+s*42)*Q,(128)*Q,(100+s*58)*Q,206*Q),fill=hx('#33423a'),width=17*Q,joint='curve') for s in(-1,1)];d.line((100*Q,108*Q,100*Q,236*Q),fill=hx('#1c241e'),width=2*Q);[E(d,104,124+j*20,2,2,'#c8b890') for j in range(5)];put('autumn',im)
for i,(a,c) in enumerate([('#1a1a1a','#d8c8a0'),('#c8b490','#2a2018'),('#e8e4dc','#1a1a1a')]):im,d=new(160,60,a);T(d,80,30,'NOIR','anti',28,c);put(f'sbox{i}',im)
im,d=paper(60,90,'#f4eee0',2);E(d,30,12,4,4,'#4a4238');T(d,30,40,'NOIR','anti',15,INK);T(d,30,66,'¥','anti',14,INK);put('tag',im)
im,d=new(260,170,'#f4f2ee');T(d,130,26,'NOIR','anti',24,INK);T(d,130,80,'¥ 12,800','anti',38,INK);R(d,60,120,200,150,INK,4);T(d,130,135,'お支払い','maru',15,WH);put('npos',im)
# ================================================================ shared: magazines, screens, signs
exec(open('mag.inc').read())
for i in range(5):   # books, spines
    im,d=new(150,110,'#201a16');q=random.Random(i+70);x=1
    while x<148:w=q.uniform(8,20);c=q.choice(['#e8e2d6','#c8b898','#2a2a2c','#8a3a2c','#3a4a5a','#b8a48a','#5a6a58','#f4f2ee','#d8a868']);R(d,x,q.uniform(2,26),min(149,x+w-.5),110,c);V(d,x+w/2,36,92,q.choice(['MODE','STYLE','ART','FORM','PARIS','COLOR','LINE']),'anti',8,INK if sum(hx(c))>330 else WH);x+=w
    put(f'book{i}',im)
im,d=new(120,44,'#0c7a40');T(d,60,22,'非常口','maru',26,WH);put('exit',im)
im,d=new(80,80,'#3a3632');E(d,28,20,7,7,WH);R(d,20,30,36,62,WH,4);E(d,54,20,7,7,WH);d.polygon([(54*Q,28*Q),(66*Q,58*Q),(42*Q,58*Q)],fill=(255,255,255));put('wc',im)
im,d=new(140,140,'#f6f4ee');E(d,70,70,68,68,'#fbfaf6','#2a2622',4);[d.line(((70+math.sin(a)*54)*Q,(70-math.cos(a)*54)*Q,(70+math.sin(a)*62)*Q,(70-math.cos(a)*62)*Q),fill=hx(INK),width=(4 if j%3==0 else 2)*Q) for j,a in enumerate(np.arange(12)*math.pi/6)];put('clkf',im)
im,d=new(24,24,WH);put('white',im)
pack('b')

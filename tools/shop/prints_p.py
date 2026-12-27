# the airport: way-finding, the airline's counters and screens, security, travel posters, duty free, everything printed in the cabin (all made up)
import os
_s=open('prints_c.py').read();exec(_s[:_s.index("sg('s_gate'")]);exec(_s[_s.index("def take("):_s.index("take('a'")])
KB='#0b3f78';KS='#2f9fd8';KL='#dff0fa';AY='#ffcf1a';AK='#17191c'
def poly(d,P,c):d.polygon([(a*Q,b*Q) for a,b in P],fill=hx(c))
def gull(d,x,y,s,c):   # the mark: a gull made of two strokes
    def wing(k):
        A=[];n=22
        for i in range(n+1):t=i/n;A.append((x+k*s*1.05*t,y-s*(.62*math.sin(t*2.3)-.05*t)))
        for i in range(n,-1,-1):t=i/n;A.append((x+k*s*1.05*t,y-s*(.62*math.sin(t*2.3)-.05*t)+s*(.26*(1-t)**.7+.015)))
        poly(d,A,c)
    wing(1);wing(-1);poly(d,[(x-s*.10,y-s*.02),(x+s*.10,y-s*.02),(x+s*.03,y+s*.42),(x-s*.03,y+s*.42)],c)
def plane(d,x,y,s,c,ro=0):   # pictogram, nose up, turned by ro
    P=[(0,-1),(.10,-.82),(.12,-.35),(.95,.25),(.95,.42),(.12,.10),(.09,.62),(.34,.84),(.34,.96),(0,.84)];P=P+[(-a,b) for a,b in P[::-1]];cr,sr=math.cos(ro),math.sin(ro);poly(d,[(x+s*(a*cr-b*sr),y+s*(a*sr+b*cr)) for a,b in P],c)
def ws(n,w,h,bg,fg,jp,en,ic=None,ar=None,ax=0,no=None,size=.46):   # a way-finding board
    im,d=new(w,h,bg);x=h*.2
    if ar is not None and not ax:arrow(d,x+h*.32,h/2,h*.30,ar,fg);x+=h*.86
    if ic:
        R(d,x,h*.13,x+h*.74,h*.87,fg,h*.09);cx,cy=x+h*.37,h*.5
        if ic=='dep':plane(d,cx,cy-h*.03,h*.30,bg,.95);R(d,cx-h*.28,cy+h*.27,cx+h*.28,cy+h*.31,bg)
        elif ic=='gate':plane(d,cx,cy,h*.31,bg,0)
        elif ic=='sec':E(d,cx,cy-h*.17,h*.09,h*.09,bg);R(d,cx-h*.12,cy-h*.06,cx+h*.12,cy+h*.30,bg,h*.04);[R(d,cx+k*h*.25-h*.025,cy-h*.31,cx+k*h*.25+h*.025,cy+h*.31,bg) for k in(-1,1)]
        elif ic=='pas':R(d,cx-h*.19,cy-h*.28,cx+h*.19,cy+h*.28,bg,h*.04);E(d,cx,cy-h*.06,h*.12,h*.12,None,fg,h*.03);R(d,cx-h*.11,cy+h*.14,cx+h*.11,cy+h*.18,fg)
        elif ic=='ck':R(d,cx-h*.27,cy-h*.02,cx+h*.27,cy+h*.28,bg,h*.03);E(d,cx-h*.02,cy-h*.18,h*.10,h*.10,bg)
        elif ic=='train':train(d,cx,cy-h*.03,h*.27,bg,fg)
        elif ic=='bag':R(d,cx-h*.24,cy-h*.10,cx+h*.24,cy+h*.26,bg,h*.04);R(d,cx-h*.11,cy-h*.25,cx+h*.11,cy-h*.06,None,h*.03,bg,h*.05)
        elif ic=='i':T(d,cx,cy,'i','enc',h*.62,bg)
        elif ic=='wc':man(d,cx-h*.17,cy,h*.56,bg);man(d,cx+h*.17,cy,h*.56,bg,1)
        elif ic=='arr':plane(d,cx,cy-h*.03,h*.30,bg,2.2);R(d,cx-h*.28,cy+h*.27,cx+h*.28,cy+h*.31,bg)
        x+=h*.90
    if no:
        r=w-(h*.95 if ax else h*.25);T(d,r,h*.52,no,'enc',h*.70,fg,'rm');w2=r-F('enc',h*.70*Q).getlength(no)/Q
    else:w2=w-(h*.95 if ax else h*.2)
    L=F('zb',h*size*Q).getlength(jp)/Q;s=min(1,(w2-x)/L);T(d,x,h*.37,jp,'zb',h*size*s,fg,'lm');T(d,x+h*.01,h*.78,en,'en',h*.235,fg,'lm')
    if ax:arrow(d,w-h*.5,h/2,h*.30,ar,fg)
    put(n,im)
ws('w_ck',560,96,AK,AY,'国際線チェックイン','International Check-in','ck',no='A')
ws('w_sec',600,96,AY,AK,'国際線出発・保安検査場','Departures / Security Check','dep',1,1,size=.40)
ws('w_sec2',440,96,AY,AK,'保安検査場','Security Check','sec')
ws('w_train',460,96,AK,WH,'みなと線 のりば','Railway','train',2)
ws('w_info',330,84,WH,KB,'総合案内','Information','i')
ws('w_wc',330,84,AK,AY,'お手洗い','Toilets','wc',1,1)
ws('w_imm',470,96,AY,AK,'出国審査','Passport Control','pas')
ws('w_gate',470,96,AY,AK,'搭乗口','Boarding Gates','gate',1,no='1-3')
ws('w_arr',470,84,AK,AY,'到着・税関','Arrivals / Customs','arr')
ws('w_out',420,84,AK,WH,'一般エリアへ戻る','Return to public area','i',3,size=.38)
ws('w_tray',470,84,WH,AK,'お荷物はトレーへ','Place items in the tray','bag',size=.42)
for i in(1,2,3):
    im,d=new(210,210,AY);T(d,105,100,str(i),'enc',190,AK);plane(d,176,176,20,AK,.8);put(f'gn{i}',im)
im,d=new(900,96,'#eef2f5');T(d,20,40,'みなと国際空港','zb',50,KB,'lm');T(d,22,80,'MINATO INTERNATIONAL AIRPORT','en',17,'#4a6a88','lm');plane(d,860,48,30,KS,1.0);put('apn',im)
# ---- the airline
im,d=new(900,190,KB,'#0a2f60');gull(d,120,96,72,WH);T(d,230,78,'KAMOME AIR','enc',92,WH,'lm');T(d,234,146,'かもめ航空','zb',34,'#9fd4f2','lm');R(d,0,182,900,190,KS);put('kml',im)
im,d=new(150,150,KB);gull(d,75,78,56,WH);put('mark',im)
im,d=new(360,60,WH);gull(d,34,32,22,KB);T(d,66,31,'KAMOME AIR','enc',36,KB,'lm');T(d,348,32,'かもめ航空','zb',18,KS,'rm');put('kms',im)
for i,(a,b,c,k) in enumerate((('手荷物のお預け','Baggage Drop','オンラインチェックイン済の方',KS),('エコノミークラス','Economy Class','KME 国際線 全便',KB),('エコノミークラス','Economy Class','KME 国際線 全便',KB),('ビジネスクラス','Business Class','上級会員のお客様','#7a5a1c'))):
    im,d=new(330,110,WH);R(d,0,0,330,30,k);gull(d,20,17,11,WH);T(d,38,15,'KAMOME AIR','enc',19,WH,'lm');T(d,318,15,'A%d'%(i+1),'enc',22,WH,'rm');T(d,165,56,a,'zb',30,k);T(d,165,83,b,'en',17,'#445');T(d,165,101,c,'zk',11,'#778');put(f'ck{i}',im)
im,d=new(300,230,KL);R(d,0,0,300,38,KB);gull(d,24,21,14,WH);T(d,46,19,'自動チェックイン','zb',19,WH,'lm');T(d,150,62,'ご搭乗手続きを始めます','zb',19,KB)
R(d,40,82,260,142,'#f08a1c',9);T(d,150,104,'国際線','zb',24,WH);T(d,150,128,'International','en',14,WH);R(d,40,152,260,196,'#b8c6d0',9);T(d,150,174,'国内線(運休中)','zb',17,WH);T(d,150,214,'日本語  English  中文  More','zk',11,'#456');put('kio',im)
im,d=new(300,64,KB);gull(d,34,34,21,WH);T(d,64,24,'自動チェックイン機','zb',22,WH,'lm');T(d,64,48,'Self Check-in','en',15,'#9fd4f2','lm');put('kioh',im)
im,d=new(220,150,'#10141a');R(d,0,0,220,26,KB);T(d,110,13,'KME018  みなと周遊','zb',13,WH);T(d,110,64,'ご搭乗券を','zb',22,'#8fe0ff');T(d,110,94,'かざしてください','zb',22,'#8fe0ff');T(d,110,126,'SCAN YOUR PASS','enc',18,'#4a90b8');put('brd',im)
# ---- security and passport control
def item(d,k,x,y,s,c):
    if k==0:poly(d,[(x-s*.9,y+s*.1),(x+s*.5,y-s*.35),(x+s*.6,y-s*.05),(x-s*.2,y+s*.25)],c);R(d,x+s*.45,y-s*.32,x+s*.95,y-s*.02,c,2)
    if k==1:R(d,x-s*.8,y-s*.45,x+s*.7,y-s*.12,c,2);poly(d,[(x+s*.25,y-s*.2),(x+s*.7,y-s*.2),(x+s*.9,y+s*.6),(x+s*.5,y+s*.6)],c);E(d,x+s*.12,y,s*.17,s*.17,None,c,s*.07)
    if k==2:R(d,x-s*.35,y-s*.35,x+s*.35,y+s*.75,c,s*.12);R(d,x-s*.15,y-s*.75,x+s*.15,y-s*.35,c,2)
    if k==3:R(d,x-s*.55,y-s*.25,x+s*.1,y+s*.7,c,2);E(d,x-s*.22,y-s*.5,s*.14,s*.24,c);R(d,x+s*.3,y-s*.6,x+s*.44,y+s*.7,c)
    if k==4:[E(d,x+a*s*.42,y+b*s*.25,s*.34,s*.34,c) for a,b in((-1,.6),(1,.6),(0,-.6))]
    if k==5:R(d,x-s*.4,y-s*.3,x+s*.4,y+s*.7,c,s*.1);R(d,x-s*.15,y-s*.55,x+s*.15,y-s*.3,c);d.line([(x-s*.15)*Q,(y-s*.7)*Q,(x-s*.6)*Q,(y-s*.85)*Q],fill=hx(c),width=int(s*.1*Q))
im,d=new(300,420,WH);R(d,0,0,300,70,RED);T(d,150,27,'機内持込禁止','zb',34,WH);T(d,150,54,'Prohibited Items','en',17,WH)
for i,(a,b) in enumerate((('刃物','Knives'),('銃・模造品','Weapons'),('飲みかけの飲料','Open drinks'),('ライター複数','Lighters'),('花火・火薬','Fireworks'),('スプレー','Sprays'))):
    x=80+(i%2)*140;y=126+(i//2)*98;E(d,x,y,36,36,'#fdf3f1',RED,5);item(d,i,x,y,24,AK);d.line([(x-25)*Q,(y-25)*Q,(x+25)*Q,(y+25)*Q],fill=hx(RED),width=5*Q);T(d,x,y+48,a,'zb',14,AK);T(d,x,y+61,b,'en',9.5,'#667')
T(d,150,398,'お持ちの方は係員へ','zb',19,RED);put('nog',im)
im,d=new(300,420,'#0e5f96');T(d,150,38,'トレーに入れるもの','zb',25,WH);T(d,150,66,'In the tray','en',17,'#a8d8f4')
for i,(a,b) in enumerate((('スマートフォン','Phone'),('ベルト','Belt'),('コイン・鍵','Coins, keys'))):
    y=94+i*96;R(d,20,y,280,y+84,WH,10);x=66;cy=y+42
    if i==0:R(d,x-15,cy-29,x+15,cy+29,AK,5);R(d,x-12,cy-23,x+12,cy+20,'#7cc4ee',2)
    if i==1:E(d,x,cy,33,24,None,'#6a4424',9);R(d,x-12,cy+12,x+12,cy+32,None,2,'#c9a24a',5)
    if i==2:[E(d,x+a_,cy+b_,12,12,'#e0b040','#a87a20',2) for a_,b_ in((-14,8),(6,14))];E(d,x+8,cy-14,9,9,None,'#667',4);R(d,x+15,cy-16,x+34,cy-12,'#667')
    T(d,120,cy-10,a,'zb',22,AK,'lm');T(d,120,cy+17,b,'en',16,'#567','lm')
T(d,150,400,'ゲートは 1人ずつ','zb',20,AY);put('trp',im)
im,d=new(280,200,'#f4f6f2');rr=random.Random(4)   # what the machine sees
R(d,34,46,246,170,'#f0b878',18);R(d,44,56,236,160,'#f6cf9c',14);R(d,104,30,176,50,None,8,'#4a78a8',6);R(d,70,74,140,140,'#9ac08a',4);R(d,150,80,210,112,'#e89a50',8);E(d,182,136,20,16,'#e8a860');[R(d,156+i*9,84,160+i*9,108,'#4a78a8') for i in range(5)];R(d,78,84,132,94,'#3a6a4a');R(d,78,104,104,132,'#5a9a6a');R(d,0,0,280,18,'#223');T(d,8,9,'X-RAY 02   LINE A','enc',12,'#8fe0a8','lm');put('xr',im)
im,d=new(180,250,'#0d2f4c');T(d,90,24,'顔認証ゲート','zb',20,WH);T(d,90,44,'Face Recognition','en',12,'#9fd4f2');E(d,90,120,44,56,None,'#58e0ff',4);E(d,90,110,24,30,'#2f6a90');R(d,58,146,122,174,'#2f6a90',14);T(d,90,200,'カメラを見て','zb',17,WH);T(d,90,222,'2秒 止まってください','zb',14,'#ffe27a');put('fac',im)
im,d=new(520,70,'#12304a');T(d,18,26,'出国審査','zb',28,WH,'lm');T(d,18,54,'PASSPORT CONTROL','en',15,'#9fd4f2','lm');T(d,502,35,'撮影・携帯電話 禁止','zb',17,AY,'rm');put('immb',im)
im,d=new(260,90,WH);T(d,130,28,'撮影・通話はご遠慮ください','zb',16,RED);T(d,130,52,'No photos or phone calls','en',14,'#445');T(d,130,73,'みなと入国管理事務所','zk',12,'#667');put('noph',im)
im,d=new(130,170,'#eef3f6');R(d,0,0,130,34,GR);T(d,65,17,'液体回収','zb',17,WH);R(d,50,62,80,130,'#6ab8e0',7);R(d,57,46,73,64,'#3a7aa0',2);T(d,65,150,'Liquids','en',14,AK);put('liq',im)
im,d=new(130,50,AY);T(d,65,18,'お忘れ物に','zb',14,AK);T(d,65,35,'ご注意ください','zb',14,AK);put('wsr',im)
# ---- posters: places the airline will fly to one day
def sky(a,b,w=300,h=420):return new(w,h,a,b)
im,d=sky('#1a1238','#c0502a');[E(d,rr.uniform(0,300),rr.uniform(0,180),1.2,1.2,'#ffe8c0') for _ in range(40)];E(d,226,78,34,34,'#ffe9b0')
for i in range(7):x=-10+i*48;h=rr.uniform(70,150);R(d,x,330-h,x+46,330,mix('#241636','#4a1c30',rr.random()));[R(d,x+6+(j%3)*13,336-h+(j//3)*17,x+14+(j%3)*13,345-h+(j//3)*17,'#ffca6a') for j in range(12) if rr.random()<.6]
for j in range(3):
    for i in range(11):x=10+i*29;y=212+j*30+math.sin(i*.9+j)*8;E(d,x,y,9,11,'#e8321c');E(d,x,y,4,9,'#ff9a50')
[ (R(d,14+i*72,310,76+i*72,356,['#c8281c','#e0a020','#1c7a5a','#c8281c'][i]),R(d,14+i*72,356,76+i*72,372,'#2a1410')) for i in range(4)];R(d,0,372,300,420,'#120a1c');T(d,150,392,'月下の夜市','boku',30,'#ffe0a0');T(d,150,412,'NIGHT MARKET CITY  近日就航','zk',11,'#e0b080');put('tv0',im)
im,d=sky('#2aa0dc','#bfeaf2');E(d,70,84,26,26,'#fff6d0');R(d,0,214,300,300,'#12a5b4');R(d,0,232,300,300,'#2fc6c4');poly(d,[(0,300),(80,268),(210,276),(300,250),(300,372),(0,372)],'#f4e2b8')
for x,y,s in((226,262,1),(256,268,.8)):
    d.line([(x*Q,y*Q),((x-10*s)*Q,(y-50*s)*Q),((x-26*s)*Q,(y-96*s)*Q)],fill=hx('#6a4a2a'),width=int(6*s*Q));[poly(d,[(x-26*s,y-96*s),(x-26*s+math.cos(a)*34*s,y-96*s+math.sin(a)*22*s-10*s),(x-26*s+math.cos(a)*60*s,y-96*s+math.sin(a)*30*s+12*s),(x-26*s+math.cos(a)*30*s,y-96*s+math.sin(a)*20*s)],'#1c7a4a') for a in np.arange(7)*.9]
R(d,40,316,120,322,'#c04a2a');R(d,44,322,48,340,'#8a5a30');R(d,112,322,116,340,'#8a5a30');R(d,0,372,300,420,'#0a5a78');T(d,150,392,'青の環礁','boku',30,WH);T(d,150,412,'LAGOON ISLANDS  近日就航','zk',11,'#a8e0ea');put('tv1',im)
im,d=sky('#0c1a3c','#5a86b8');[E(d,rr.uniform(0,300),rr.uniform(0,300),1.6,1.6,WH) for _ in range(110)];poly(d,[(0,250),(70,150),(120,214),(180,120),(260,220),(300,180),(300,372),(0,372)],'#dfe9f4');poly(d,[(180,120),(210,158),(188,166),(170,152),(158,156)],WH)
for i in range(6):x=16+i*47;h=60+(i%3)*18;R(d,x,350-h,x+40,350,['#8a3a30','#c8a050','#3a5a7a'][i%3]);poly(d,[(x-3,350-h),(x+20,326-h),(x+43,350-h)],WH);[R(d,x+7+(j%2)*16,360-h+(j//2)*20,x+17+(j%2)*16,371-h+(j//2)*20,'#ffd98a') for j in range(4)]
R(d,0,350,300,372,WH);R(d,0,372,300,420,'#14264a');T(d,150,392,'雪の旧市街','boku',30,WH);T(d,150,412,'SNOWY OLD TOWN  近日就航','zk',11,'#b8cce8');put('tv2',im)
im,d=sky('#8fd0f0','#eaf6fb');[E(d,rr.uniform(-20,320),rr.uniform(150,330),rr.uniform(26,60),rr.uniform(12,24),WH) for _ in range(26)];plane(d,150,130,74,WH,.7);plane(d,150,130,70,KB,.7);R(d,0,330,300,420,KB);gull(d,40,378,22,WH);T(d,76,360,'みなと周遊フライト','zb',23,WH,'lm');T(d,76,384,'45分の空の旅  ¥12,800','zb',16,AY,'lm');T(d,76,404,'KME018ほか 毎時30分発','zk',13,'#cfe6f6','lm');put('tv3',im)
# ---- duty free
im,d=new(620,84,'#15110c');T(d,26,42,'SORA UMI DUTY FREE','pf',42,'#e2c07a','lm');T(d,600,42,'免税店','old',28,'#e2c07a','rm');put('dfs',im)
for i,(a,b,c,f) in enumerate((('#0e2a4a','#e2c07a','NAMI','pf'),('#e8b8c4','#6a2036','sakura','pf'),('#16181a','#d8dcde','KURO','enc'),('#dfe8e2','#2a5a48','mori','pf'),('#7a1c26','#f0d8a0','ROUGE','pf'),('#f2ede2','#8a6a30','LUNA','pf'))):
    im,d=new(84,120,a);R(d,5,5,79,115,None,0,b,1.5);fitT(d,42,50,c,f,24,b,66);T(d,42,72,'EAU DE PARFUM','en',7,b);T(d,42,104,'50 ml','en',9,b);put(f'pf{i}',im)
for i,(a,b,c,e) in enumerate((('#f6efe0','#8a2a1c','みなと饅頭','12個入'),('#0b3f78','#ffffff','かもめサブレ','16枚入'),('#2a4a34','#f0dca0','抹茶ガレット','10枚入'),('#c8321e','#ffe9b0','海老せんべい','24枚入'),('#f4c0cc','#7a1c3c','いちごクランチ','12個入'),('#1c1814','#d8b060','生チョコレート','20粒入'))):
    im,d=new(170,110,a);R(d,6,6,164,104,None,3,b,1.5);fitT(d,85,48,c,'boku' if i%2==0 else 'zb',28,b,140);T(d,85,82,e,'zk',12,b);put(f'om{i}',im)
for i,(a,c,t) in enumerate((('#e9d9ac','#3a2410','潮風 十二年'),('#1a1a1c','#d8b060','MINATO SINGLE MALT'),('#f4f4f0','#1c3a6a','純米大吟醸 沖つ風'))):
    im,d=new(100,130,a);R(d,4,4,96,126,None,0,c,1.5)
    if i==1:T(d,50,46,'MINATO','pf',20,c);T(d,50,70,'SINGLE MALT','en',10,c);T(d,50,108,'700ml 43%','en',10,c)
    else:V(d,50,12,96,t.split()[0]+t.split()[1],'boku',17,c);T(d,50,112,'720ml','en',10,c)
    put(f'wl{i}',im)
# ---- the cabin
im,d=new(170,250,WH);R(d,0,0,170,44,KB);gull(d,22,25,13,WH);T(d,96,22,'安全のしおり','zb',18,WH);T(d,85,56,'SAFETY INSTRUCTIONS','en',10,'#456')
for i in range(6):
    x=12+(i%2)*77;y=68+(i//2)*56;R(d,x,y,x+69,y+48,KL,3,'#8ab',1);cx=x+34
    if i==0:R(d,x+8,y+20,x+30,y+28,'#456',2);R(d,x+32,y+18,x+58,y+30,None,2,'#c03020',3)
    if i==1:E(d,cx,y+18,8,9,'#e8b890');poly(d,[(cx-9,y+20),(cx+9,y+20),(cx+5,y+34),(cx-5,y+34)],AY)
    if i==2:E(d,cx,y+13,7,7,'#e8b890');R(d,cx-14,y+21,cx+14,y+42,'#ff8a1c',4)
    if i==3:R(d,cx-20,y+8,cx-4,y+40,None,3,'#456',3);arrow(d,cx+12,y+24,11,1,GR)
    if i==4:E(d,cx,y+24,16,16,None,RED,4);R(d,cx-7,y+22,cx+9,y+26,'#456')
    if i==5:plane(d,cx,y+24,19,'#456',0)
T(d,85,242,'KME-R78','enc',12,'#667');put('sfc',im)
im,d=new(150,206,'#2a86c0','#d8eef6');[E(d,rr.uniform(0,150),rr.uniform(120,206),rr.uniform(16,34),rr.uniform(8,14),WH) for _ in range(12)];gull(d,75,112,40,WH);T(d,75,24,'つばさ','boku',36,WH);T(d,75,50,'KAMOME INFLIGHT MAGAZINE','en',8.5,WH);T(d,75,176,'特集  港町の朝ごはん','zb',12,KB);put('mgz',im)
for i in range(1,13):
    im,d=new(96,30,'#dfe3e6');T(d,48,15,str(i),'enc',24,AK);T(d,16,15,'A','enc',18,'#567');T(d,80,15,'C','enc',18,'#567');put(f'rl{i}',im);im,d=new(96,30,'#dfe3e6');T(d,48,15,str(i),'enc',24,AK);T(d,16,15,'D','enc',18,'#567');T(d,80,15,'F','enc',18,'#567');put(f'rr{i}',im)
im,d=new(140,46,'#1c2024');E(d,24,23,16,16,None,'#e8e4da',2);R(d,14,20,30,26,'#e8e4da');R(d,28,21,34,25,'#c86a30');d.line([(13*Q,12*Q),(35*Q,34*Q)],fill=hx('#e03020'),width=3*Q);R(d,62,16,92,30,None,3,'#e8e4da',2.5);R(d,96,14,122,32,None,3,'#e8e4da',2.5);R(d,86,20,102,26,'#e8e4da');put('psu',im)
im,d=new(180,54,'#0a7a48');T(d,58,27,'EXIT','enc',38,WH);T(d,134,27,'非常口','zb',20,WH);put('exc',im)
im,d=new(150,60,'#e8ebed');T(d,75,20,'化粧室','zb',20,AK);T(d,75,44,'Lavatory','en',15,'#456');put('lav',im)
im,d=new(150,84,WH);T(d,75,20,'DOOR 1L','enc',20,RED);T(d,75,42,'ARMED / DISARMED','en',10,AK);T(d,75,62,'乗務員が操作します','zk',12,AK);put('drp',im)
im,d=new(280,180,'#dfeef8','#9cc8e8');gull(d,140,74,46,KB);T(d,140,132,'ようこそ かもめ航空へ','zb',20,KB);T(d,140,156,'Welcome aboard','en',15,'#3a6a94');put('ifw',im)
im,d=new(170,60,WH);T(d,85,20,'座席の下は','zk',14,AK);T(d,85,42,'ライフベスト','zb',17,RED);put('lfv',im)
take('c',['tac_d','tac_l','exit','ic','nt0','nt1','s_wc','dig1','menu'],1);take('d',['vh0','vh1','vpay','rail'],.8);take('d',[f'can{i}' for i in range(16)]+[f'pet{i}' for i in range(14)],.75)
pack('p')

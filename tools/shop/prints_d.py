# station platforms: signs, screen-door plates, line map, vending fronts (all made up) + posters and goods from the other sheets
import os
_s=open('prints_c.py').read();exec(_s[:_s.index("sg('s_gate'")]);exec(_s[_s.index("def take("):_s.index("take('a'")])
NM=dict(stA=('みなと町','Minato-machi','01',BL),stU=('みなと大学前','Minato Daigaku-mae','02','#1f6a44'),stE=('東みなと','Higashi-Minato','03','#9a7638'),stK=('みなと空港','Minato Airport','04','#0a86b4'))
EXTRA={}   # what goes into the gaps of the finished sheet, so nothing else moves
for n in(1,2):
    for k,(t,e,_,c) in NM.items():
        if k=='stK':continue
        if k=='stE':t,e=NM['stK'][:2]   # the line now ends at the airport
        im,d=new(560,92,D0:='#1b1e22');R(d,0,84,560,92,BL);E(d,50,43,33,33,None,WH,5);T(d,50,43,str(n),'enc',50,WH);T(d,98,31,t+' 方面','zb',38 if k!='stU' else 34,WH,'lm');T(d,99,65,'for '+e,'en',19,'#c8d0da','lm');T(d,540,43,'みなと線','zk',18,'#9fc4f0','rm');put(f'ban{n}_{k}',im)
sg('deguchi',620,92,YE,INK,'改札口・出口','Ticket gates & Exit',ar=2,size=.48)
sg('noexit',470,84,WH,RED,'関係者以外立入禁止','No entry',size=.42)
for k,(t,e,no,c) in NM.items():   # station name board
    im,d=new(620,200,WH);R(d,0,146,620,168,c);xs=200 if k!='stU' else 190;R(d,310-46,140,310+46,174,c);R(d,26,28,98,100,WH,12,c,8);T(d,62,50,'MN','enc',25,INK);T(d,62,78,no,'enc',31,INK)
    T(d,330,56,t,'zb',72 if k!='stU' else 60,INK);T(d,330,104,dict(stA='みなとまち',stU='みなとだいがくまえ',stE='ひがしみなと',stK='みなとくうこう')[k],'zk',18,'#444');T(d,330,127,e,'en',20,INK)
    nb=dict(stA=(None,'stU'),stU=('stA','stE'),stE=('stU','stK'),stK=('stE',None))[k]
    if nb[0]:T(d,20,184,'◀ '+NM[nb[0]][0]+'  '+NM[nb[0]][1],'zk',15,INK,'lm')
    if nb[1]:T(d,600,184,NM[nb[1]][1]+'  '+NM[nb[1]][0]+' ▶','zk',15,INK,'rm')
    put('nb_'+k,im) if k!='stK' else EXTRA.update(nb_stK=im)
im,d=new(700,270,WH);R(d,0,0,700,42,NAVY);T(d,18,21,'みなと線 路線図','zb',23,WH,'lm');T(d,216,22,'Minato Line','en',17,'#b8c8e0','lm');R(d,90,112,610,124,BL)
for x,k in((80,'stA'),(258,'stU'),(436,'stE'),(614,'stK')):
    t,e,no,c=NM[k];R(d,x-26,92,x+26,144,WH,10,c,6);T(d,x,108,'MN','enc',17,INK);T(d,x,127,no,'enc',22,INK);T(d,x,168,t,'zb',24,INK);T(d,x,190,e,'en',14,'#555')
    T(d,x,222,dict(stA='銀座商店街・港町公園',stU='大学・横丁・病院',stE='タワー広場・美術館',stK='空港ターミナル直結')[k],'zk',14,'#3a4a5c')
[T(d,x,78,'約3分','zk',14,'#666') for x in(169,347)];T(d,525,78,'約4分','zk',14,'#666');R(d,0,246,700,270,'#eef1f4');T(d,16,258,'運転間隔 約8分   初電 5:12   終電 23:48','zk',12,'#444','lm');put('rosen',im)
for i in range(1,7):
    im,d=new(70,110,BL);T(d,35,14,'乗車口','zk',11,WH);T(d,35,54,str(i),'enc',62,WH);T(d,35,98,'Door','en',13,'#cfe0f8');put(f'door{i}',im)
im,d=new(190,72,YE);d.polygon([(int(a*Q),int(b*Q)) for a,b in((34,10),(60,58),(8,58))],fill=hx(INK));T(d,34,44,'!','enc',34,YE);T(d,72,24,'よりかからない','zb',16,INK,'lm');T(d,72,46,'でください','zb',16,INK,'lm');T(d,72,62,'Do not lean','en',9,INK,'lm');put('lean',im)
im,d=new(190,72,WH);R(d,0,0,190,20,RED);T(d,95,10,'ドアが閉まります','zb',12,WH);T(d,95,38,'かけこみ乗車はおやめください','zk',12.4,INK);T(d,95,57,'Please do not rush','en',11,'#555');put('rush',im)
im,d=new(150,210,RED);T(d,75,28,'非常停止','zb',28,WH);T(d,75,56,'ボタン','zb',24,WH);E(d,75,116,40,40,'#f4f4f0');E(d,75,116,31,31,'#ff3a28');T(d,75,116,'強く押す','zb',13,WH);T(d,75,176,'EMERGENCY','enc',21,WH);T(d,75,196,'STOP','enc',18,WH);put('emg',im)
for n,t,e,c in(('bin0','かん・びん','Cans & Bottles',BL),('bin1','ペットボトル','Plastic bottles','#e07a10'),('bin2','もえるゴミ','Burnable',GR)):
    im,d=new(150,60,c);T(d,75,23,t,'zb',22,WH);T(d,75,46,e,'en',13,WH);put(n,im)
for i,(a,b,t,s) in enumerate((('#0c3f8f','#0a2c66','minamo','DRINK'),('#c22318','#8c140c','港の自販機','つめた〜い あったか〜い'))):
    im,d=new(300,64,a,b);T(d,18,32,t,'zb' if i else 'maru',22 if i else 30,WH,'lm');T(d,284,33,s,'zk' if i else 'enc',11 if i else 24,'#e8eef8','rm');put(f'vh{i}',im)
im,d=new(240,150,'#1a1c20');R(d,8,8,70,142,'#2a2d33',5);[R(d,16,16+i*20,62,30+i*20,'#0c0d0f',2) for i in range(3)];T(d,39,96,'¥','enc',34,'#8a8f96');R(d,84,14,230,64,'#0a1a24',4);T(d,157,30,'¥0','dot',22,'#58e0ff');T(d,157,52,'タッチしてください','zk',9,'#8ac8dc');R(d,84,76,230,142,WH,8);T(d,157,98,'IC','enc',34,BL);T(d,157,126,'交通系・電子マネー','zk',10,INK);put('vpay',im)
im,d=new(520,60,'#121417',);T(d,260,30,'終点  ここから先に線路はありません','zb',24,YE);put('owari',im)
im,d=new(320,60,YE);[d.polygon([(int((x+a)*Q),int(b*Q)) for a,b in((0,0),(20,0),(0,60),(-20,60))],fill=hx(INK)) for x in range(-20,360,40)];put('tora',im)
im,d=new(210,300,'#0d0f12');T(d,105,26,'つぎの電車','zk',15,'#9aa4b0');T(d,105,64,'ご案内','zb',24,WH);R(d,16,92,194,96,BL);[T(d,105,124+i*34,t,'zk',13,c) for i,(t,c) in enumerate((('黄色い点字ブロックの',WH),('内側でお待ちください',WH),('お年寄りや体の不自由な方に','#9fd0ff'),('席をおゆずりください','#9fd0ff'),('Please stand behind the line','#8a949e')))];put('mon',im)
take('c',[f'po{i}' for i in range(8)]+['tac_d','tac_l','exit','dig0','dig1','nt0','nt1','ic'],.9);take('a',[f'pet{i}' for i in range(14)]+[f'can{i}' for i in range(16)]+['rail'],.8)
# ---- inside the train
AD=Image.open('../ads/ads.png').convert('RGB')
for i in range(12):x,y=(i%4)*512,(i//4)*384;P[f'nk{i}']=AD.crop((x,y+10,x+512,y+374)).resize((250,178),Image.LANCZOS)
im,d=new(460,84,WH);R(d,0,0,460,22,NAVY);T(d,10,11,'みなと線','zb',13,WH,'lm');T(d,78,12,'Minato Line','en',11,'#b8c8e0','lm');R(d,60,38,400,45,BL)
for x,k in((60,'stA'),(173,'stU'),(287,'stE'),(400,'stK')):R(d,x-11,30,x+11,53,WH,5,NM[k][3],3);T(d,x,42,NM[k][2],'enc',12,INK);T(d,x,64,NM[k][0],'zb',12.5,INK);T(d,x,77,NM[k][1],'en',9,'#555')
put('lmap',im)
im,d=new(300,96,'#e8622a');T(d,150,34,'優先席','zb',36,WH);T(d,150,70,'Priority Seat','en',20,WH);put('pri',im)
im,d=new(110,150,RED);T(d,55,30,'SOS','enc',40,WH);T(d,55,62,'非常通報器','zb',15,WH);R(d,16,78,94,136,WH,8);E(d,55,107,17,17,RED);put('sos',im)
im,d=new(150,190,WH);R(d,0,0,150,54,YE);T(d,75,27,'ドアに注意','zb',20,INK);R(d,34,68,116,166,None,5,INK,4);d.line([(75*Q,68*Q),(75*Q,166*Q)],fill=hx(INK),width=4*Q);R(d,58,104,92,120,RED,6);T(d,75,179,'Watch your fingers','en',11,'#555');put('dst',im)
im,d=new(170,70,WH);T(d,85,24,'1号車','zb',28,INK);T(d,85,52,'Car No. 1','en',15,'#555');put('car1',im)
im,d=new(170,70,WH);T(d,85,24,'2号車','zb',28,INK);T(d,85,52,'Car No. 2','en',15,'#555');put('car2',im)
im,d=new(240,60,'#c9ccce');T(d,120,30,'MN 201','enc',38,'#1d3f78');put('mnno',im)
pack('d');P.clear();P.update({k:v.resize((round(v.width*.93/Q),round(v.height*.93/Q)),Image.LANCZOS) for k,v in EXTRA.items()});fillin('d')
# the train's posters: taken over as they stand in the published sheet (their originals are pages, tools/signs/ads.html)
_p='/home/user/-/public/onope/shop/prt_d.webp'
if os.path.exists(_p):
    A=Image.open('tx/prt_d.png');W=Image.open(_p).convert('RGB');R_=json.load(open('tx/prt_d.json'))
    for k,(a,b,c,d_,_) in R_.items():
        if k.startswith('nk'):q=(round(a*2048)-3,round((1-d_)*2048)-3,round(c*2048)+3,round((1-b)*2048)+3);A.paste(W.crop(q),q[:2])
    A.save('tx/prt_d.png')

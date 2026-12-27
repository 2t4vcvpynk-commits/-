# places to sleep in Hanul: the sauna hall with its price list, how to fold a sheep's head, menus; the rooftop hostel with its house rules and postcards. Every name is invented
_q=open('prints_q.py').read();exec(_q[:_q.index("def front(")])
SC[0]=1.0;CLY='#a8441c';CRMs='#fbf1dc'
def steam(d,x,y,s,c,w=3):E(d,x,y+s*.45,s,s*.52,c);[d.line([((x+(i-1)*s*.5+math.sin(t*1.5)*s*.13)*Q,(y-t*s*.2)*Q) for t in range(7)],fill=hx(c),width=int(w*Q)) for i in range(3)]
def sheep(d,x,y,s,sk='#f6d2b4',tw='#ffffff',ey='#2a1a14'):   # a head with a towel rolled up on both sides
    E(d,x,y,s*.74,s*.82,sk);poly(d,[(x-s*.80,y-s*.10),(x-s*.70,y-s*.72),(x,y-s*.98),(x+s*.70,y-s*.72),(x+s*.80,y-s*.10),(x,y-s*.34)],tw)
    for k in(-1,1):
        E(d,x+k*s*.94,y-s*.22,s*.38,s*.38,tw,'#c8bcae',1.2);[d.arc(((x+k*s*.94-s*r)*Q,(y-s*.22-s*r)*Q,(x+k*s*.94+s*r)*Q,(y-s*.22+s*r)*Q),20,330,fill=hx('#c8bcae'),width=int(1.4*Q)) for r in(.24,.12)]
        d.arc(((x+k*s*.30-s*.12)*Q,(y+s*.02)*Q,(x+k*s*.30+s*.12)*Q,(y+s*.22)*Q),190,350,fill=hx(ey),width=int(2*Q));E(d,x+k*s*.46,y+s*.34,s*.12,s*.08,'#f2a090')
    d.arc(((x-s*.16)*Q,(y+s*.22)*Q,(x+s*.16)*Q,(y+s*.46)*Q),20,160,fill=hx(ey),width=int(2*Q))
im,d=new(480,100,'#8a3414','#6a2408');steam(d,52,52,26,'#ffd98a',4);T(d,98,40,'별빛찜질방','kb',50,'#fff2d8','lm');T(d,100,80,'ビョルピッ・チムジルバン  Jjimjilbang','kr',14,'#ffca8a','lm');T(d,440,48,'24','enc',58,'#ffd98a');T(d,440,86,'HOURS','en',13,'#ffd98a');put('j0',im)
im,d=new(230,300,CRMs);R(d,0,0,230,50,CLY);T(d,115,26,'이용요금','kb',30,'#fff2d8')
for i,(a,j,p) in enumerate((('성인','大人','₩15,000'),('어린이','こども','₩9,000'),('찜질복','館内着','포함'),('수건 2장','タオル2枚','포함'),('밤샘','お泊まり','OK!'))):y=76+i*34;R(d,12,y+15,218,y+16.4,'#dcc8a4');T(d,18,y,a,'kj',20,'#4a2a18','lm');T(d,98,y+2,j,'zb',11,'#a08468','lm');T(d,212,y,p,'kn',18,'#c8401a','rm')
T(d,115,262,'나가실 때 옷은 바구니에','kp',18,'#7a5a40');T(d,115,284,'館内着は出口のかごへ','zb',10,'#a08468');put('j1',im)
def room(n,bg,bg2,kr,jp,deg,fg,c2):im,d=new(210,110,bg,bg2);R(d,5,5,205,105,None,6,c2,2);T(d,18,38,kr,'kb',34,fg,'lm');T(d,20,80,jp,'zb',14,c2,'lm');T(d,194,80,deg,'enc',36,fg,'rm');put(n,im)
room('r0','#8a3a18','#5a2008','황토 불가마','黄土の窯','68°','#ffe2b0','#ffb060');room('r1','#f6b8a0','#e88a78','소금방','塩の部屋','45°','#6a2418','#ffffff')
for n,c,k,j in(('c0','#24508a','남탕','男湯'),('c1','#b83048','여탕','女湯')):
    im,d=new(200,190,c);[R(d,x,0,x+1.2,190,mix(c,'#000000',.3)) for x in(66,133)];T(d,100,72,k,'kb',62,WH);T(d,100,138,j,'boku',34,'#ffffff');put(n,im)
im,d=new(220,280,'#2a1c14');R(d,8,8,212,272,None,4,'#c89a5a',2);T(d,110,36,'매점','kb',30,'#ffd98a')
for i,(a,j,p) in enumerate((('맥반석 계란','ゆでたまご','2,000'),('식혜','シッケ','3,000'),('미역국','わかめスープ','6,000'),('컵라면','カップ麺','2,500'),('구운 오징어','スルメ','5,000'))):y=78+i*36;T(d,20,y,a,'kp',23,WH,'lm');T(d,21,y+17,j,'zb',9.5,'#c8a888','lm');T(d,200,y+2,p,'en',19,'#ffd98a','rm')
T(d,110,262,'이모를 불러 주세요','kp',16,'#c8a888');put('j2',im)
im,d=new(230,300,'#fff8e8');R(d,0,0,230,44,'#4a9a8a');T(d,115,23,'양머리 만들기','kj',25,WH);T(d,115,58,'羊巻きのつくりかた','zb',12,'#4a7a70')
for i in range(3):
    y=74+i*46;E(d,24,y+20,12,12,'#4a9a8a');T(d,24,y+20,str(i+1),'enc',17,WH)
    if i==0:R(d,50,y+4,150,y+36,WH,2,'#b8c8c0',1.4);[d.line([(50*Q,(y+4+k*10.6)*Q),(150*Q,(y+4+k*10.6)*Q)],fill=hx('#b8c8c0'),width=Q) for k in(1,2)]
    if i==1:R(d,62,y+13,138,y+27,WH,2,'#b8c8c0',1.4);[E(d,x,y+20,12,12,WH,'#b8c8c0',1.4) for x in(56,144)]
    if i==2:[E(d,x,y+20,14,14,WH,'#b8c8c0',1.4) for x in(56,144)];R(d,66,y+10,134,y+30,WH,6,'#b8c8c0',1.4)
    T(d,166,y+20,('셋으로 접기','양끝 돌돌','머리에 쏙!')[i],'kp',14,'#3a4a44','lm')
sheep(d,115,254,34);put('j3',im)
im,d=new(150,110,'#e8f0f0');T(d,75,34,'쉿!','kb',36,'#2a5a6a');T(d,75,68,'주무시는 분이 계세요','kp',14,'#3a4a50');T(d,75,90,'寝ている方がいます','zb',10.5,'#6a8a90');put('j4',im)
im,d=new(320,184,'#241a30','#5a3a4a');grad=lambda *a:None;E(d,238,44,24,24,'#fff0c8');R(d,0,140,320,184,'#120c18')   # a drama on the television: two people under a street lamp
for x,c,h in((130,'#e8dcd0','#2a1a16'),(186,'#3a4a6a','#1a1412')):R(d,x-24,96,x+24,184,c,14);E(d,x,72,19,23,'#f0c8a8');poly(d,[(x-21,76),(x-20,52),(x,44),(x+20,52),(x+21,76),(x+12,58),(x-10,58)],h)
R(d,60,152,260,172,'#000000',3);T(d,160,162,'「…왜 이제 왔어」','kr',13,WH);T(d,304,14,'KBN 2','en',12,WH,'rm');put('tv',im)
im,d=new(120,70,'#fffdf4');T(d,60,22,'맥반석 계란','kj',18,'#6a3a1a');T(d,60,50,'3개 ₩2,000','kn',16,'#c8401a');put('j5',im)
im,d=new(90,70,'#f2e2b0');T(d,45,26,'식혜','kp',30,'#6a4a1a');T(d,45,54,'시원해요','kp',15,'#8a6a3a');put('j6',im)
im,d=new(130,130,'#fffdf6');E(d,65,65,62,62,'#fffdf6','#6a4a30',4);[d.line(((65+math.sin(a)*52)*Q,(65-math.cos(a)*52)*Q,(65+math.sin(a)*57)*Q,(65-math.cos(a)*57)*Q),fill=hx('#4a3424'),width=3*Q) for a in np.arange(0,6.28,.5236)];[T(d,65+math.sin(k*.5236)*42,65-math.cos(k*.5236)*42,str(k),'en',14,'#3a2a20') for k in range(1,13)];put('clk',im)
r=random.Random(4)
for i in range(8):
    c=r.choice(['#e8b83a','#d8503a','#3a6ab0','#4a9a6a','#8a4a9a','#e88aa0','#f0ece0','#2a2a30']);im,d=new(20,110,c);V(d,10,10,80,['별밤순정','철권남','달빛기사','라면왕','고양이섬','야구소년','만화왕','비밀정원'][i],'kj',14,INK if c in('#e8b83a','#f0ece0','#e88aa0') else WH);T(d,10,96,str(i*3+1),'enc',12,INK if c in('#e8b83a','#f0ece0','#e88aa0') else WH);put(f'bk{i}',im)
# ---------------------------------------------------------------- the hostel on the roof
im,d=new(420,120,'#1c1226');T(d,160,44,'노을','kd',62,'#ff9a6a');T(d,290,44,'하우스','kd',42,'#ffd27a');T(d,210,94,'NOEUL ROOFTOP HOSTEL','en',19,'#ff8ab0');im=glow(im,6,.8);put('g0',im)
im,d=new(220,290,'#20302e');T(d,110,28,'HOUSE RULES','enc',28,'#ffd98a')
for i,(a,b) in enumerate((('체크인  15:00','チェックイン'),('옥상 음악  22시까지','屋上の音楽は22時まで'),('신발은 여기','靴はここで'),('라면은 자유','ラーメンはご自由に'),('별 보기  무료','星を見るのは無料'))):y=68+i*42;T(d,18,y,'·','kn',22,'#ff9a6a','lm');T(d,32,y,a,'kp',20,WH,'lm');T(d,32,y+18,b,'zb',10,'#9ab8b0','lm')
T(d,196,274,'— 준호','kp',18,'#ffd98a','rm');put('g1',im)
im,d=new(150,90,WH);T(d,75,24,'Wi-Fi','enc',26,INK);T(d,75,52,'noeul_rooftop','en',16,'#3a6a8a');T(d,75,74,'pw: ramyeon24','en',15,'#c8502a');put('g2',im)
im,d=new(240,170,'#e8dcc0');[d.line([(x0*Q,y0*Q),(x1*Q,y1*Q)],fill=hx(c),width=int(w*Q)) for x0,y0,x1,y1,c,w in((0,60,240,90,'#ffffff',9),(90,0,70,170,'#ffffff',7),(170,0,190,170,'#ffffff',6),(0,130,240,120,'#8ab8d8',12))];[(E(d,x,y,6,6,c),T(d,x+10,y,t,'kp',14,INK,'lm')) for x,y,c,t in((82,72,'#d8402a','여기!'),(150,46,'#e8a020','호떡'),(186,20,'#4a8a4a','노을언덕'),(30,40,'#3a6ab0','지하철'))];T(d,120,156,'동네 지도 · 近所の地図','kp',14,'#6a5030');put('g3',im)
PCs=[('#7ac0e8','#f0d8a0','부산'),('#ff9a6a','#4a3264','노을'),('#2a3a6a','#ffd84a','서쪽바다'),('#8ac08a','#e8f0d0','차밭'),('#f0b8c8','#c84a6a','벚꽃'),('#c8d8e8','#ffffff','첫눈')]
for i,(a,b,t) in enumerate(PCs):
    im,d=new(110,76,WH);R(d,5,5,105,71,a);poly(d,[(5,71),(5,50),(34,36),(60,54),(84,40),(105,52),(105,71)],b);E(d,80,22,9,9,'#fff4d0');T(d,28,18,['항구','노을','등대','차밭','벚꽃','첫눈'][i],'kp',17,WH);put(f'pc{i}',im)
im,d=new(110,130,'#d8281a','#a8140c');T(d,55,30,'얼큰라면','kb',22,'#ffe04a');E(d,55,80,40,24,'#fff4e0');E(d,55,78,34,18,'#d84a1a');noodles(im,55,77,28,14,'#f4c860',36,3);d=ImageDraw.Draw(im);E(d,64,74,8,6,'#ffffff');E(d,64,74,4,3.4,'#ffb020');T(d,55,118,'셀프 ₩3,000','kn',13,WH);put('g4',im)
im,d=new(150,56,'#f4ead0');T(d,75,20,'라면 끓여 드세요','kp',18,'#c8401a');T(d,75,42,'ラーメン 300円(箱へ)','zb',11,'#6a4a30');put('g5',im)
for i,c in enumerate(('#e86a4a','#3a8a8a')):im,d=new(120,46,c);T(d,60,24,f'BED {i+1}','enc',26,WH);put(f'bd{i}',im)
if __name__=='__main__':pack('s',1024)

# railway station: way-finding, machines, posters (all made up) + goods of the kiosk taken over from the other sheets
from pl import *
import pl
for k,v in dict(ud='BIZUDPGothic-Bold',zk='ZenKakuGothicNew-Bold',zb='ZenKakuGothicNew-Black',en='Barlow-SemiBold',enc='BarlowCondensed-Bold',min='ShipporiMincho-ExtraBold',old='ZenOldMincho-Black',opti='KaiseiOpti-Bold',dot='DotGothic16-Regular').items():FN[k]='../../sgn/fonts/'+v
FN['pf']='../../sgn/fonts/PlayfairDisplay%5Bwght%5D'
INK='#15181c';WH='#ffffff';YE='#f5c400';BL='#1a5fc0';GR='#0b8a4a';RED='#d0281e';NAVY='#12233f'
def arrow(d,x,y,s,dr,c):   # dr: 0 up 1 right 2 down 3 left
    P=[(0,-1),(.82,-.12),(.42,-.12),(.42,-.0),(.16,-.36),(.16,1),(-.16,1),(-.16,-.36),(-.42,0),(-.82,-.12)]
    P=[(0,-1),(.8,-.2),(.56,.03),(.17,-.36),(.17,1),(-.17,1),(-.17,-.36),(-.56,.03),(-.8,-.2)]
    for _ in range(dr):P=[(-b,a) for a,b in P]
    d.polygon([((x+a*s)*Q,(y+b*s)*Q) for a,b in P],fill=hx(c))
def man(d,x,y,h,c,fem=0):
    r=h*.095;E(d,x,y-h*.40,r,r,c)
    if fem:d.polygon([((x+a*h)*Q,(y+b*h)*Q) for a,b in((-.09,-.27),(.09,-.27),(.2,.16),(-.2,.16))],fill=hx(c));R(d,x-h*.075,y+h*.1,x-h*.015,y+h*.5,c);R(d,x+h*.015,y+h*.1,x+h*.075,y+h*.5,c)
    else:R(d,x-h*.115,y-h*.28,x+h*.115,y+h*.12,c,h*.04);R(d,x-h*.095,y+h*.05,x-h*.012,y+h*.5,c);R(d,x+h*.012,y+h*.05,x+h*.095,y+h*.5,c)
    for s in(-1,1):R(d,x+s*h*.165-h*.03,y-h*.26,x+s*h*.165+h*.03,y+h*.1,c,h*.03)
def train(d,x,y,s,c,b):
    R(d,x-s*.62,y-s*.85,x+s*.62,y+s*.55,c,s*.2);R(d,x-s*.46,y-s*.58,x+s*.46,y-s*.05,b,s*.08);[E(d,x+t*s*.34,y+s*.24,s*.11,s*.11,b) for t in(-1,1)];d.line([(x-s*.5)*Q,(y+s*.95)*Q,(x-s*.28)*Q,(y+s*.55)*Q],fill=hx(c),width=int(s*.13*Q));d.line([(x+s*.5)*Q,(y+s*.95)*Q,(x+s*.28)*Q,(y+s*.55)*Q],fill=hx(c),width=int(s*.13*Q))
def tick(d,x,y,s,c,b):R(d,x-s*.85,y-s*.5,x+s*.85,y+s*.5,c,s*.12);[E(d,x+t*s*.85,y,s*.16,s*.16,b) for t in(-1,1)];[R(d,x-s*.5,y+v*s-s*.05,x+s*(.5-abs(v)),y+v*s+s*.05,b) for v in(-.2,.02,.24)]
def sg(n,w,h,bg,fg,jp,en,icon=None,ar=None,arx=0,num=None,size=.5):
    """hanging sign: arrow, pictogram, Japanese over English"""
    im,d=new(w,h,bg);x=h*.18
    if ar is not None and not arx:arrow(d,x+h*.32,h/2,h*.31,ar,fg);x+=h*.80
    if num:
        for q in num:E(d,x+h*.32,h/2,h*.32,h*.32,None,fg,h*.05);T(d,x+h*.32,h*.5,q,'enc',h*.52,fg);x+=h*.74
    if icon=='train':R(d,x,h*.14,x+h*.72,h*.86,fg,h*.08);train(d,x+h*.36,h*.47,h*.27,bg,fg);x+=h*.86
    if icon=='wc':R(d,x,h*.14,x+h*.86,h*.86,WH if bg!=WH else NAVY,h*.08);c0=NAVY if bg!=WH else WH;man(d,x+h*.24,h*.5,h*.54,'#1a5fc0' if bg!=WH else WH);man(d,x+h*.62,h*.5,h*.54,'#d0281e' if bg!=WH else WH,1);x+=h*1.0
    if icon=='tick':R(d,x,h*.14,x+h*.72,h*.86,fg,h*.08);tick(d,x+h*.36,h*.5,h*.29,bg,fg);x+=h*.86
    if icon=='key':R(d,x,h*.14,x+h*.72,h*.86,fg,h*.08);E(d,x+h*.24,h*.5,h*.12,h*.12,None,bg,h*.05);R(d,x+h*.34,h*.47,x+h*.62,h*.53,bg);R(d,x+h*.54,h*.5,x+h*.59,h*.62,bg);x+=h*.86
    if icon=='info':E(d,x+h*.34,h*.5,h*.34,h*.34,fg);T(d,x+h*.34,h*.5,'i','en',h*.56,bg);x+=h*.84
    rest=w-x-(h*.9 if arx else h*.2);L=F('zb',h*size*Q).getlength(jp)/Q;s=min(1,rest/L);T(d,x,h*.36,jp,'zb',h*size*s,fg,'lm');T(d,x+h*.01,h*.77,en,'en',h*.235,fg,'lm')
    if arx:arrow(d,w-h*.5,h/2,h*.31,ar,fg)
    put(n,im)
D0='#1b1e22';EXTRA={}
sg('s_gate',620,92,D0,WH,'改札口','Ticket gates',icon='tick')
sg('s_plat',640,92,D0,WH,'のりば','Platforms',icon='train',num='12',ar=0)
sg('s_exit',420,92,YE,INK,'出口','Exit',ar=0)
sg('s_wc',380,92,D0,WH,'お手洗い','Toilets',icon='wc',ar=1,arx=1)
sg('s_kippu',470,84,GR,WH,'きっぷうりば','Tickets',icon='tick')
sg('s_seisan',470,84,YE,INK,'のりこし精算','Fare adjustment',icon='tick')
sg('s_mado',400,84,WH,INK,'改札窓口','Station staff',icon='info')
sg('s_lock',420,84,D0,WH,'コインロッカー','Lockers',icon='key')
for k,t,e,c in(('stA','みなと町','Minato-machi',BL),('stU','みなと大学前','Minato Daigaku-mae','#1f6a44'),('stE','東みなと','Higashi-Minato','#9a7638'),('stK','みなと空港','Minato Airport','#0a86b4')):
    im,d=new(600,150,WH);R(d,0,112,600,126,c);R(d,250 if k=='stU' else 260,108,350 if k=='stU' else 340,130,c);R(d,26,26,86,86,WH,10,c,7);T(d,56,45,'MN','enc',22,INK);T(d,56,68,dict(stA='01',stU='02',stE='03',stK='04')[k],'enc',26,INK)
    T(d,322,48,t,'zb',58 if k!='stU' else 52,INK);T(d,322,90,e,'en',21,INK);nb=dict(stA=(None,'みなと大学前'),stU=('みなと町','東みなと'),stE=('みなと大学前','みなと空港'),stK=('東みなと',None))[k]
    if nb[0]:T(d,16,140,'◀ '+nb[0],'zk',14,INK,'lm')
    if nb[1]:T(d,584,140,nb[1]+' ▶','zk',14,INK,'rm')
    PUT=put if k!='stK' else (lambda n,i:EXTRA.update({n:i}));PUT('name_'+k,im)
    sg('out_'+k,560,84,YE,INK,dict(stA='出口 みなと銀座・港町公園',stU='出口 みなと大学 東門',stE='出口 タワー広場・美術館通り',stK='出口 空港ターミナル')[k],dict(stA='Exit for Minato-Ginza, Harbour Park',stU='Exit for Minato University East Gate',stE='Exit for Tower Plaza, Museum Street',stK='Exit to Airport Terminal')[k],size=.42)
    if k=='stK':EXTRA['out_stK']=P.pop('out_stK').resize((560*Q,84*Q))
# fare chart
im,d=new(860,250,'#f7f8f6');R(d,0,0,860,40,NAVY);T(d,18,20,'きっぷ運賃表','zb',22,WH,'lm');T(d,170,21,'Fare Chart','en',16,'#b8c8e0','lm');T(d,842,20,'おとな / こども(半額)','zk',14,WH,'rm')
d.line([(70*Q),(140*Q),(790*Q),(140*Q)],fill=hx(BL),width=12*Q)
for x,t,e,n in((90,'みなと町','Minato-machi','01'),(317,'みなと大学前','Minato Daigaku-mae','02'),(543,'東みなと','Higashi-Minato','03'),(770,'みなと空港','Minato Airport','04')):
    R(d,x-22,118,x+22,162,WH,9,BL,5);T(d,x,132,'MN','enc',15,INK);T(d,x,149,n,'enc',18,INK);T(d,x,86,t,'zb',26,INK);T(d,x,106,e,'en',13,'#555');R(d,x-52,176,x+52,222,WH,6,'#c4c8cc',1.5);T(d,x-12,192,'180','enc',24,RED);T(d,x+22,194,'円','zk',13,RED);T(d,x-10,211,'90','enc',15,'#444');T(d,x+12,212,'円','zk',10,'#444')
put('fare',im)
# ticket machine: screen, header, small plates
im,d=new(230,176,'#dfe9f2');R(d,0,0,230,26,NAVY);T(d,10,13,'ご希望のボタンを押してください','zk',10.5,WH,'lm');T(d,222,13,'18:24','en',11,WH,'rm')
for i,(t,e,c) in enumerate((('きっぷ','Ticket','#1c8a4c'),('チャージ','Top-up','#e07a10'),('定期券','Pass','#7a3aa0'),('履歴・残高','Balance','#2a6ab8'))):
    x,y=8+(i%2)*108,34+(i//2)*54;R(d,x,y,x+104,y+48,c,6);R(d,x,y,x+104,y+22,mix(c,WH,.16),6);T(d,x+52,y+20,t,'zb',18,WH);T(d,x+52,y+38,e,'en',10,WH)
for i,t in enumerate(('日本語','English','中文','한국어')):R(d,8+i*54,146,58+i*54,168,WH,4,'#8a9aa8',1);T(d,33+i*54,157,t if i<3 else 'More','zk',9,INK)
put('tvm',im)
im,d=new(230,176,'#f4efe0');R(d,0,0,230,30,'#c98a00');T(d,115,15,'のりこし精算','zb',17,WH);T(d,115,58,'きっぷ または ICカードを','zk',13,INK);T(d,115,76,'入れてください','zk',13,INK);R(d,30,92,110,150,WH,6,'#c98a00',2);R(d,120,92,200,150,WH,6,'#c98a00',2);tick(d,70,114,20,'#e8b020',WH);T(d,70,140,'きっぷ','zk',11,INK);R(d,138,102,182,128,BL,5);T(d,160,115,'IC','enc',15,WH);T(d,160,140,'カード','zk',11,INK);put('seis',im)
for n,t,c in(('hd_ok','発売中  きっぷ・ICチャージ',GR),('hd_ic','ICチャージ専用',BL),('hd_se','精算機','#c98a00')):im,d=new(230,34,'#07130c');fitT(d,115,18,t,'dot',21,dict(hd_ok='#5cff9a',hd_ic='#7ac4ff',hd_se='#ffd24a')[n],210);put(n,im)
im,d=new(230,60,'#c9cdd0');R(d,8,8,70,52,'#1a1c1e',4);R(d,16,28,62,32,'#6a7076');T(d,39,18,'紙幣','zk',9,WH);R(d,80,8,132,52,'#e4e7e9',4,'#8a9096',1);T(d,106,18,'硬貨','zk',9,INK);R(d,101,25,111,46,'#111');R(d,142,8,222,52,'#e4e7e9',4,'#8a9096',1);T(d,182,18,'カード・きっぷ','zk',9,INK);R(d,152,30,212,36,'#111');R(d,152,42,212,45,'#e07a10');put('slots',im)
im,d=new(230,34,'#eceeef');T(d,8,17,'おつり・きっぷ・カードの取り忘れにご注意ください','zk',8.4,'#b01c14','lm');put('note',im)
# gate: IC target, ticket slot, end displays, lane arrows
im,d=new(120,120,'#0c1a30');E(d,60,60,54,54,'#1450b0');E(d,60,60,46,46,'#0d2f70',WH,2.5);[d.arc(((60-r)*Q,(52-r)*Q,(60+r)*Q,(52+r)*Q),215,325,fill=hx(WH),width=int(3.4*Q)) for r in(12,20,28)];T(d,60,66,'IC','enc',30,WH);T(d,60,87,'タッチ','zb',12,WH);put('ic',im)
im,d=new(120,120,'#06140c');arrow(d,60,60,42,0,'#35ff8a');put('ar_g',im)
im,d=new(120,120,'#180605');R(d,18,46,102,74,'#ff3a2a');put('ar_r',im)
im,d=new(150,70,'#c9cdd0');R(d,4,4,146,66,'#dfe2e4',5);R(d,18,26,132,36,'#0c0d0e');T(d,75,16,'きっぷ TICKET','zk',10,INK);arrow(d,75,51,9,0,GR);put('slot',im)
im,d=new(110,170,'#8f8d88');im=noise(im,3,3);d=ImageDraw.Draw(im);R(d,3,3,107,167,'#1450b0',12);arrow(d,55,66,44,0,WH);T(d,55,134,'IC専用','zb',22,WH);T(d,55,155,'IC card only','en',11,WH);put('fl_ic',im)
im,d=new(170,30,'#d0281e');T(d,85,15,'無理な通行はおやめください','zk',11,WH);put('gwarn',im)
# tactile paving
for n in('tac_d','tac_l'):
    im,d=new(110,110,'#e2ae1a');im=noise(im,4,2);d=ImageDraw.Draw(im)
    if n=='tac_d':
        for i in range(5):
            for j in range(5):x,y=11+i*22,11+j*22;E(d,x+1.6,y+2.2,7.6,7.6,'#a87a0a');E(d,x,y,7,7,'#f4c632');E(d,x-1.4,y-1.8,3.4,3,'#ffe27a')
    else:
        for i in range(4):x=13.75+i*27.5;R(d,x-6.5,7,x+9,106,'#a87a0a',6);R(d,x-7,4,x+6.6,103,'#f4c632',6);R(d,x-4.5,8,x-.5,99,'#ffe27a',2)
    put(n,im)
# posters
def sky(w,h,a,b,m=None,c=None):
    im,d=new(w,h,a,b);return im,d
W_,H_=226,320
im,d=new(W_,H_,'#f4b27a','#2a5a8a');[E(d,113,150,44-i*0,44-i*0,'#ffe2a8') for i in range(1)]
r=random.Random(3)
for k in range(5):
    y=176+k*22;PO=[(0,y)]
    for i in range(24):PO.append((i*W_/23,y+math.sin(i*.55+k*2)*7+r.uniform(-3,3)))
    PO+=[(W_,H_),(0,H_)];d.polygon([(a*Q,b*Q) for a,b in PO],fill=hx(mix('#2a6a9a','#0c2038',k/4)))
V(d,190,16,150,'港の夕景','old',30,WH);V(d,160,18,120,'そうだ、海へ','min',14,WH);T(d,14,300,'みなと線  1日乗車券 500円','zb',12,WH,'lm');put('po0',im)
im,d=new(W_,H_,'#fbf7ec');R(d,0,0,W_,206,'#c23a20');[lump(im,x,y,rr,rr*.8,c,0,.08,i) for i,(x,y,rr,c) in enumerate(((70,120,34,'#e8b070'),(120,104,30,'#c86a2a'),(160,134,28,'#7a3a18'),(104,150,22,'#5a9a3a'),(58,160,18,'#f0e0b0')))];T(d,113,44,'みなと銀座','opti',34,WH);T(d,113,72,'春の食べ歩きまつり','zb',16,'#ffe2a0');T(d,113,232,'4月12日(土)・13日(日)','zb',19,INK);T(d,113,258,'参加42店  スタンプ3つで1杯無料','zb',12,INK);R(d,14,276,212,304,INK,4);T(d,113,290,'みなと町駅 徒歩1分','zb',14,WH);put('po1',im)
im,d=new(W_,H_,'#0f4a34','#0a2a20');T(d,113,40,'MINATO UNIVERSITY','en',14,'#c8d8a0');T(d,113,84,'問いは、','min',34,WH);T(d,113,124,'海の向こうへ。','min',26,WH);[d.polygon([((60+i*26)*Q,250*Q),((60+i*26)*Q,(178-(i%3)*14)*Q),((72+i*26)*Q,(166-(i%3)*14)*Q),((84+i*26)*Q,(178-(i%3)*14)*Q),((84+i*26)*Q,250*Q)],fill=hx(mix('#d8c890','#5a7a50',i/5))) for i in range(5)];R(d,0,250,W_,H_,'#f2ecd8');T(d,113,272,'オープンキャンパス 予約受付中','zb',13,'#0f4a34');T(d,113,296,'みなと大学','zb',20,'#0f4a34');put('po2',im)
im,d=new(W_,H_,'#f6d22c');T(d,113,44,'駆け込み乗車は','zb',24,INK);T(d,113,76,'おやめください','zb',24,INK);man(d,86,176,150,INK);R(d,140,104,206,252,'#e8eef2',6,INK,4);d.line([173*Q,104*Q,173*Q,252*Q],fill=hx(INK),width=4*Q);[d.line([(20+i*3)*Q,(140+i*26)*Q,(50+i*3)*Q,(140+i*26)*Q],fill=hx(INK),width=5*Q) for i in range(4)];R(d,0,272,W_,H_,INK);T(d,113,296,'次の電車は すぐ来ます','zb',16,YE);put('po3',im)
im,d=new(W_,H_,'#101a34','#2a1a4a');r=random.Random(8)
for q in range(4):
    cx,cy,rr,c=[(70,90,54,'#ff9a5a'),(160,70,40,'#7ad0ff'),(130,150,60,'#ffd86a'),(50,170,34,'#ff7ab0')][q]
    for i in range(46):a=i*6.283/46;[E(d,cx+math.cos(a)*rr*t,cy+math.sin(a)*rr*t,1.6*t,1.6*t,mix(c,WH,.5-t*.4)) for t in(.35,.55,.75,.92,1)]
T(d,113,236,'みなと花火','boku',42,WH);T(d,113,268,'8月2日(土) 19:30 打上げ','zb',14,'#ffd86a');T(d,113,296,'臨時列車を運転します','zb',13,WH);put('po4',im)
im,d=new(W_,H_,'#eae4d8');R(d,22,24,204,206,'#c8bca4');E(d,113,115,58,70,'#8a7a62');E(d,113,115,30,60,'#d8ccb4');R(d,86,180,140,206,'#4a4238');T(d,113,236,'土と火のかたち','old',22,INK);T(d,113,262,'港町現代美術館','zb',13,INK);T(d,113,284,'3.1 — 5.18   10:00–18:00','en',14,'#6a6258');T(d,113,304,'東みなと駅 徒歩3分','zk',11,'#6a6258');put('po5',im)
im,d=new(W_,H_,'#dff0f4');R(d,0,0,W_,70,'#0a6a9a');T(d,113,36,'ザ・みなとタワー','zb',22,WH);[R(d,80+i*0,96+i*0,146,264,'#7a96a8') for i in(0,)];[R(d,84+(k%4)*15,102+(k//4)*13,95+(k%4)*15,110+(k//4)*13,'#dff2fa' if (k*7)%5 else '#ffd88a') for k in range(48)];R(d,0,264,W_,H_,WH);T(d,113,282,'海まで、徒歩0分。','zb',16,'#0a4a6a');T(d,113,304,'モデルルーム公開中','zk',12,'#0a4a6a');put('po6',im)
im,d=new(W_,H_,'#fff8ec');R(d,0,0,W_,150,'#f0a830');lump(im,113,96,62,50,'#e8c89a',0,.06,2,.5,.6,.04);d=ImageDraw.Draw(im);E(d,113,80,40,14,'#5a2c14');T(d,113,184,'朝の一杯、','opti',26,'#5a2c14');T(d,113,214,'焼きたてと。','opti',26,'#5a2c14');T(d,113,254,'モーニング 480円','zb',18,RED);T(d,113,290,'喫茶ホーム  改札出てすぐ左','zb',12,'#5a2c14');put('po7',im)
# area map, notices, standing signage
im,d=new(400,270,'#f2efe6');R(d,0,0,400,34,NAVY);T(d,12,17,'駅周辺案内図','zb',18,WH,'lm');T(d,140,18,'Area Map','en',13,'#b8c8e0','lm')
[R(d,*q,'#ffffff') for q in((0,130,400,152),(180,34,204,270),(300,34,314,270),(0,212,400,222))];[R(d,*q,c,3) for q,c in(((12,46,168,120),'#cfe0c4'),((216,46,290,120),'#dcd4c4'),((326,46,390,120),'#cfdbe8'),((12,162,168,204),'#e8dcc8'),((216,162,290,204),'#e8dcc8'),((326,162,390,204),'#dcd4c4'),((12,230,168,262),'#dcd4c4'),((216,230,390,262),'#cfe0f0'))]
[T(d,x,y,t,'zk',12,INK) for x,y,t in((90,84,'港町公園'),(252,84,'体育館'),(358,84,'大学'),(90,184,'みなと銀座'),(252,184,'市場'),(358,184,'病院'),(90,247,'タワー広場'),(302,247,'みなと湾'))];R(d,150,132,234,150,BL,3);T(d,192,141,'みなと線','zb',11,WH);E(d,192,176,9,9,RED,WH,3);R(d,166,188,218,204,RED,3);T(d,192,196,'現在地','zb',11,WH);put('amap',im)
im,d=new(150,212,WH,None);R(d,0,0,150,26,RED);T(d,75,13,'お知らせ','zb',14,WH);[R(d,12,40+i*13,138-(i*37)%50,45+i*13,'#8a9096') for i in range(12)];put('nt0',im)
im,d=new(150,212,'#fffbe8');T(d,75,24,'落とし物は','zb',18,INK);T(d,75,48,'改札窓口へ','zb',18,INK);R(d,40,74,110,130,'#6a4a30',10);d.arc((55*Q,56*Q,95*Q,96*Q),180,360,fill=hx('#6a4a30'),width=6*Q);[R(d,16,150+i*14,134-(i*23)%40,155+i*14,'#8a8a80') for i in range(4)];put('nt1',im)
im,d=new(200,360,'#0c2a4a','#1a78a8');[d.arc(((100-i*14)*Q,(250-i*14)*Q,(100+i*14)*Q,(250+i*14)*Q),180,360,fill=hx(mix('#8ad8f0','#1a78a8',i/12)),width=3*Q) for i in range(3,12)];T(d,100,46,'WELCOME','enc',34,WH);T(d,100,82,'みなと町','zb',26,WH);T(d,100,112,'へ ようこそ','zb',18,WH);R(d,0,286,200,360,'#f4f8fa');T(d,100,308,'みなと銀座 飲食店 120軒','zb',12,NAVY);T(d,100,334,'↓ 出口すぐ','zb',18,RED);put('dig0',im)
im,d=new(200,360,'#1a1712');T(d,100,60,'marée','pf',46,'#d8b878');T(d,100,96,'HIGASHI-MINATO','en',13,'#c8b898');E(d,100,196,56,56,'#f4efe6');E(d,100,196,44,44,'#5a3018');E(d,100,196,38,38,'#8a5228');[E(d,100,184+i*8,20-i*5,7,'#ecd8b4') for i in range(4)];T(d,100,290,'本日の珈琲','min',18,'#f4efe6');T(d,100,320,'¥420','pf',28,'#d8b878');put('dig1',im)
for n,t,e,bg,fg,f in(('kio_stA','みなと売店','MINATO KIOSK','#0b5aa8',WH,'zb'),('kio_stU','港大ブックス&珈琲','','#1f4a36','#f0e6cc','opti'),('kio_stE','marée','CAFÉ STAND','#171614','#d8b878','pf'),('kio_stK','そらうみ売店','SORA UMI SHOP','#0a5f86',WH,'zb')):
    im,d=new(460,72,bg);L=F(f,40*Q).getlength(t)/Q;T(d,22,37,t,f,40,fg,'lm');T(d,46+L,41,e,'en',17,fg,'lm');put(n,im)
im,d=new(230,250,'#1c1a18');T(d,115,26,'MENU','enc',22,'#d8b878')
for i,(a,b) in enumerate((('ブレンド','380'),('カフェラテ','450'),('カフェモカ','480'),('抹茶ラテ','480'),('クロワッサン','260'),('レモンタルト','420'),('本日のサンド','540'))):T(d,20,58+i*27,a,'zk',15,'#f0eade','lm');T(d,210,58+i*27,b,'en',16,'#d8b878','rm')
put('menu',im)
im,d=new(96,96,'#c9ced2');R(d,2,2,94,94,'#d9dde0',3,'#9aa0a5',1);R(d,66,34,84,62,'#2a6ab8',3);E(d,75,44,4,4,'#101418');T(d,16,20,'','en',12,INK);R(d,10,12,34,26,WH,2);R(d,68,72,82,78,'#38d070',2);put('lockr',im)
im,d=new(230,150,'#e6eef6');R(d,0,0,230,26,NAVY);T(d,115,13,'ロッカー 空き状況','zb',13,WH);[R(d,10+(i%8)*27,36+(i//8)*26,33+(i%8)*27,58+(i//8)*26,'#38b86a' if (i*5)%7 else '#c8ccd0',3) for i in range(32)];put('lockp',im)
r=random.Random(5);im,d=new(420,130,'#2a1c12');x=3
while x<414:w=r.uniform(6,15);h=r.uniform(96,122);c=r.choice(['#8a2a22','#2a4a78','#d8caa4','#3a6a48','#c8a040','#5a3a68','#e8e2d2','#1c1c20','#c86a3a']);R(d,x,130-h,x+w,130,c,1);R(d,x+w*.25,130-h*.85,x+w*.75,130-h*.45,mix(c,WH,.5));x+=w+1
put('books',im)
im,d=new(330,46,'#0b5aa8');T(d,165,23,'無断転載・立入禁止' if 0 else '係員におたずねください','zb',18,WH);put('ask',im)
im,d=new(260,60,'#103a24');T(d,130,30,'非常口  EXIT','zb',24,'#dfffe8');put('exit',im)
# goods from the other two sheets
def take(sh,names,s=1):
    A=Image.open(f'tx/prt_{sh}.png').convert('RGB');J=json.load(open(f'tx/prt_{sh}.json'));S=A.width
    for n in names:
        u=J[n];c=A.crop((round(u[0]*S),round((1-u[3])*S),round(u[2]*S),round((1-u[1])*S)));P[n]=c if s==1 else c.resize((max(8,round(c.width*s)),max(8,round(c.height*s))),Image.LANCZOS)
take('a',[f'pet{i}' for i in range(14)]+[f'can{i}' for i in range(16)]+[f'bag{i}' for i in range(16)]+[f'oni{i}' for i in range(8)]+[f'snd{i}' for i in range(4)]+[f'bx{i}' for i in range(18)]+['rail'],.72)
take('b',[k for k in json.load(open('tx/prt_b.json')) if k.startswith('mag')][:10],.8)
EXTRA['kio_stK']=P.pop('kio_stK').resize((460*Q,72*Q));
pack('c');P.clear();P.update({k:v.resize((round(v.width/Q),round(v.height/Q)),Image.LANCZOS) for k,v in EXTRA.items()});fillin('c')


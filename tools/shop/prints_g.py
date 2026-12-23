# the interview room of the police station: boards, notices, forms (all made up)
from pl import *
SC[0]=1.6
RED='#b02a2a';INK='#24262a';WH='#ffffff';BL='#22508a'
r=random.Random(3)
im,d=new(300,180,'#f3f4f2')
for i in range(30):x,y=r.uniform(0,260),r.uniform(0,170);R(d,x,y,x+r.uniform(14,50),y+r.uniform(3,9),mix('#f3f4f2','#8a98a8',r.uniform(.03,.10)),2)
T(d,14,17,'当直・巡回予定','pen',17,BL,'lm')
for q in range(6):d.line([(12*Q,(34+q*26)*Q),(186*Q,(34+q*26+.6)*Q)],fill=hx('#5a6470'),width=2)
for x in(12,58,186):d.line([(x*Q,34*Q),(x*Q,164*Q)],fill=hx('#5a6470'),width=2)
for i,(a,t) in enumerate((('9:00','駅前 巡回'),('13:00','商店街 巡回'),('16:00','交通指導'),('18:00','落とし物 整理'),('22:00','夜間 当直'))):T(d,35,47+i*26,a,'pen',14,INK);T(d,64,47+i*26,t,'pen',15,INK,'lm')
R(d,196,34,290,82,None,3,RED,1.6);T(d,243,48,'自転車の盗難','pen',14,RED);T(d,243,67,'増加中!','pen',17,RED);T(d,243,106,'報告書は','pen',14,BL);T(d,243,124,'当日中に','pen',14,BL)
put('wb',im)
def nt(n,t,s,a,c,w=100,h=141,f=None):
    im,d=new(w,h,a,mix(a,WH,.25));fitT(d,w/2,h*.15,t,'dela',21,c,w-12);f and f(im,d);d=ImageDraw.Draw(im);fitT(d,w/2,h*.90,s,'maru',11,INK,w-10);put(n,noise(im,3,len(t),2))
nt('g0','詐欺に注意','その電話、本当に家族?','#fbe39a',RED,f=lambda im,d:(R(d,34,44,66,106,'#2a2c30',5),R(d,37,50,63,96,'#8ac0e0',1),T(d,50,73,'?','dela',26,WH)))
nt('g1','二重ロック','自転車の盗難を防ごう','#d8ecf6',BL,f=lambda im,d:[(E(d,x,82,17,17,None,'#30343a',3),E(d,x,82,2,2,'#30343a')) for x in(30,72)]+[d.line([(30*Q,82*Q),(44*Q,58*Q),(64*Q,58*Q),(72*Q,82*Q),(50*Q,82*Q),(30*Q,82*Q)],fill=hx(RED),width=3*Q)])
nt('g2','110番','あわてず 落ち着いて','#f7ded8','#1c3a6a',f=lambda im,d:T(d,50,76,'110','dela',44,RED))
nt('g3','飲酒運転','しない・させない','#1c3a6a','#ffe14a',f=lambda im,d:(E(d,50,76,28,28,None,RED,6),R(d,42,60,58,92,'#e8b030',3),d.line([(31*Q,57*Q),(69*Q,95*Q)],fill=hx(RED),width=6*Q)))
im,d=new(150,106,'#fdfdfa');T(d,75,12,'お知らせ','maru',13,INK);[R(d,12,26+i*9,12+r.uniform(70,126),28+i*9,'#9a9ca0') for i in range(8)];put('g4',im)
im,d=new(140,196,'#fbfaf5');T(d,70,20,'供述調書','reg',19,INK);[d.line([(12*Q,(42+i*13)*Q),(128*Q,(42+i*13)*Q)],fill=hx('#a8b0b8'),width=2) for i in range(11)];[T(d,14,36+i*13,s,'pen',10,'#1c2a5a','lm') for i,s in enumerate(('本籍','住居','職業','氏名','右の者は','本日当署において','任意次のとおり供述した'))];R(d,108,168,126,186,None,9,RED,1.4);put('form',im)
im,d=new(120,120,'#f7f7f3');cx=60
for i in range(60):a=i*pi/30 if (pi:=math.pi) else 0;l=(46 if i%5 else 42);d.line([((cx+math.sin(a)*l)*Q,(cx-math.cos(a)*l)*Q),((cx+math.sin(a)*51)*Q,(cx-math.cos(a)*51)*Q)],fill=hx(INK),width=(2 if i%5 else 5))
[T(d,cx+math.sin(i*pi/6)*34,cx-math.cos(i*pi/6)*34,str(i or 12),'maru',13,INK) for i in range(12)]
for a,l,w in((7.1*pi/6,24,8),(.9*pi*2*.6,38,5)):d.line([((cx-math.sin(a)*6)*Q,(cx+math.cos(a)*6)*Q),((cx+math.sin(a)*l)*Q,(cx-math.cos(a)*l)*Q)],fill=hx('#101010'),width=w)
E(d,60,60,3,3,'#101010');put('clk',im)
im,d=new(150,40,'#fbfbf8');R(d,0,0,150,40,None,0,'#8a8c90',1.5);T(d,75,20,'第 1 取調室','reg',20,INK);put('rm',im)
im,d=new(170,190,'#fdfdfb');T(d,85,18,'十二月','reg',19,INK)
for j in range(5):
    for i in range(7):k=j*7+i-1;(1<=k<=31) and T(d,16+i*23,60+j*27,str(k),'maru',13,RED if i==0 else BL if i==6 else INK)
[T(d,16+i*23,38,'日月火水木金土'[i],'maru',10,RED if i==0 else BL if i==6 else INK) for i in range(7)];put('cal',im)
im,d=new(120,64,'#fdfdfb');T(d,60,20,'机上整理','reg',17,INK);T(d,60,45,'火気の始末','reg',17,INK);put('kaki',im)
im,d=new(150,150,'#d8dcdc');R(d,0,0,150,20,'#8ab0c8');[R(d,6,28+i*9,6+r.uniform(30,130),31+i*9,'#5a626a') for i in range(12)];put('pc',im)
pack('g',1024)

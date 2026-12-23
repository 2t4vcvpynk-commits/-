# the supermarket: its goods (from prints_a) and everything written on the shop floor: price cards, boards, banners, cartons (all made up)
import re as _re
from math import pi
_s=open('prints_a.py').read();exec(_s[:_s.index("pack('a')")].replace('SC[0]=.83','SC[0]=.75'))
KEEP=_re.compile(r"^(ctn|swt|meat|soz|fish|tin|pet|can|ben|bowl|snd|oni|bag|bx|cup|lid|sau|dly|brd|kome|ais|no)\d*$|^(rail|white|p_off|q_\w+|pos|reji|mylogo|wc|dclk)$")
for k in [k for k in P if not KEEP.match(k)]:del P[k]
SC[0]=.78
# ---- price cards, felt pen on yellow or white board
C=[('りんご','1個','128'),('みかん','1袋','398'),('バナナ','1房','158'),('レモン','1個','98'),('完熟トマト','1パック','298'),('アボカド','1個','128'),('パプリカ','1個','158'),('キャベツ','1玉','178'),('レタス','1玉','148'),('にんじん','3本','128'),('新玉ねぎ','3個','198'),('じゃがいも','1袋','248'),('長なす','3本','198'),('きゅうり','3本','128'),('大根','1本','138'),('ほうれん草','1束','158'),
 ('若鶏もも肉','100g','98'),('豚こま切れ','100g','118'),('牛切り落とし','100g','298'),('合挽き肉','100g','108'),('本日のお刺身','1パック','498'),('銀鮭 切身','2切','398'),('活〆 真あじ','1尾','128'),('コロッケ','1個','60'),('鶏の唐揚げ','100g','158'),('えび天ぷら','1本','120'),('絹とうふ','1丁','48'),('納豆 3パック','','78'),('たまご 10個','','198'),('牛乳 1L','','188')]
for i,(t,u,p) in enumerate(C):
    y=i%3!=1;im,d=new(168,112,'#ffe92e' if y else '#fffdf4');R(d,2,2,166,110,None,3,RED if i%4 else '#157a35',4)
    if i%5==0:d.polygon([(6*Q,6*Q),(58*Q,6*Q),(46*Q,24*Q),(6*Q,24*Q)],fill=hx(RED));T(d,27,15,'お買得','maru',12,WH)
    fitT(d,84,32 if i%5==0 else 25,t,'pen',27,INK,146);T(d,13,54,u,'pen',14,INK,'lm') if u else 0;T(d,144,75,p,'dela',45,RED,'rm',o=1.2,oc=WH);T(d,145,86,'円','pen',16,RED,'lm');T(d,13,102,'税込%d円'%int(int(p)*1.08),'maru',10,INK,'lm');d.line([(20*Q,42*Q if i%5 else 47*Q),(148*Q,(41 if i%5 else 46)*Q)],fill=hx(RED),width=3) if i%2 else 0;put(f'h{i}',im)
# ---- boards over the departments
def board(n,t,s,a,b,ink,fn,f='boku',o=0,oc=WH):
    im,d=new(560,128,a,b);fn(im,d);d=ImageDraw.Draw(im);T(d,30,52,t,f,78,ink,'lm',o,oc);fitT(d,34,110,s,'maru',17,ink,250,'lm');put(n,im)
def veg(im,d):
    r=random.Random(2);leaf(im,300,20,556,112,70,3)
    for j in range(17):x=320+j%6*42+r.uniform(-8,8);y=38+j//6*28+r.uniform(-5,5);lump(im,x,y,19,17,['#e03a20','#f0902c','#6aa83c','#7a3a8a','#f6d23a','#c8242a','#f0e8d0'][j%7],r.uniform(0,3),.05,j,.45,.55,.06)
def sea(im,d):
    for y in range(6):
        for x in range(16):
            cx,cy=x*38+(y%2)*19,30+y*22
            for q in(20,14,8):E(d,cx,cy,q,q,mix('#17508e','#0d3767',y/6) if q!=14 else '#17508e','#4f88c4',1.2)
    for j,c in enumerate(('#e86a58','#a9bccb')):lump(im,420,40+j*40,92,18,c,-.05+j*.1,.04,j,.6,.5,.02);dd=ImageDraw.Draw(im);yy=40+j*40;dd.polygon([(q[0]*Q,q[1]*Q) for q in((506,yy),(540,yy-20),(530,yy),(540,yy+20))],fill=hx(mix(c,(0,0,0),.15)));E(dd,346,yy-3,4.5,4.5,WH);E(dd,346,yy-3,2.4,2.4,INK)
def beef(im,d):
    for j in range(7):lump(im,316+j*34,60,23,44,'#c03a3a',.2,.06,j,.2,.72,.05);[lump(im,316+j*34+random.uniform(-14,14),60+random.uniform(-32,32),random.uniform(4,10),1.6,'#f4dcd4',random.uniform(0,3),0,k,0,.95) for k in range(10)];lump(im,302+j*34,60,4,42,'#f8ece0',.2,.03,j,.1,.85)
def fry(im,d):
    r=random.Random(4)
    for j in range(16):lump(im,316+j%6*42+r.uniform(-6,6),34+j//6*32,24,17,r.choice(['#b8722c','#a8601f','#d09040']),r.uniform(0,3),.2,j,.2,.42,.2)
def milk(im,d):
    for j in range(5):x=330+j*46;R(d,x-17,34,x+17,112,WH,3);d.polygon([(q[0]*Q,q[1]*Q) for q in((x-17,34),(x+17,34),(x+7,16),(x-7,16))],fill=hx('#e4eef6'));R(d,x-17,62,x+17,88,['#2f78c0','#d8486a','#3a9a5a','#e0a020','#2f78c0'][j]);T(d,x,75,['牛乳','いちご','豆乳','コーヒー','低脂肪'][j],'maru',10,WH)
def drk(im,d):
    for j in range(8):x=318+j*30;c=['#3a7a34','#c88a30','#e0eef4','#f08a18','#7a3a1c','#d8b040','#3a7a34','#8a1010'][j];R(d,x-10,36,x+10,114,c,6);R(d,x-5,20,x+5,38,mix(c,WH,.3),2);R(d,x-6,14,x+6,24,WH,2);R(d,x-10,62,x+10,86,mix(c,WH,.75))
def bun(im,d):
    for j in range(8):lump(im,322+j%4*62,42+j//4*44,27,19,['#d89a4c','#b87434','#e8c878','#a8622c'][j%4],0,.06,j,.45,.5,.05)
board('k_veg','青果','地元の畑から毎朝とどきます','#eef6dc','#d2e8b0','#1f5a22',veg);board('k_fish','鮮魚','みなと市場 直送','#17508e','#0d3767',WH,sea,o=2,oc='#0d3767');board('k_meat','精肉','国産牛・豚・鶏','#f9efe6','#f0d8c8','#8c1418',beef);board('k_deli','惣菜','お店で揚げています','#fff0cc','#f6cf80','#7a2c0c',fry)
board('k_dairy','日配','牛乳・たまご・豆腐・納豆','#e6f2fb','#bcdcf2','#1c4a86',milk);board('k_drink','飲料 酒','よく冷えています','#dff0f4','#a4d2de','#14505e',drk);board('k_bread','パン','毎朝入荷','#fdf2dc','#f0d6a0','#6a3410',bun)
# ---- hanging banners
for i,(t,a,b,c) in enumerate((('大売出し','#d3201a','#b01010',WH),('鮮度一番','#14509a','#0c3468',WH),('旬の味覚','#fff6dc','#f8dc98','#8c1c14'),('お買得市','#ffe21e','#ffcc00','#c01818'),('産地直送','#1f7a38','#125226',WH))):
    im,d=new(112,380,a,b);R(d,6,6,106,374,None,0,c,2.2);V(d,56,40,330,t,'boku' if i!=3 else 'dela',74,c);T(d,56,352,'しおみ','maru',16,c);put(f'v{i}',im)
# ---- cartons of the growers, paper packs, eggs, tofu, natto
for i,(t,s,c,k) in enumerate((('みかん','みなと農協  10kg','#e06a10','#f08a1c'),('りんご','ふじ  特選 36玉','#c02020','#c83028'),('キャベツ','高原野菜  8玉','#1c7a34','#7ab040'),('玉ねぎ','北の大地  20kg','#8a4a14','#c08040'))):
    im,d=new(230,136,'#b99b76','#a98a64');R(d,8,8,222,128,None,0,c,2.4);fitT(d,140,54,t,'dela',42,c,150);T(d,140,96,s,'maru',14,c);[lump(im,38+(j%2)*14,48+j*22,15,13,k,0,.05,j,.35,.6,.04) for j in range(3)];im=noise(im,3,i);put(f'dan{i}',im)
for i,(t,a,c) in enumerate((('純米 みなと','#f6f2e6','#1c2c5a'),('本醸造 汐','#1c3a6a','#f0e2b0'),('麦焼酎 灯','#b8862a','#2a1608'),('梅酒','#e6ecc4','#4a6a1c'))):im,d=new(84,190,a,mix(a,(0,0,0),.1));R(d,0,0,84,16,c);V(d,42,28,150,t.replace(' ',''),'boku',30,c);T(d,42,170,'1.8L','maru',14,c);put(f'sk{i}',im)
im,d=new(230,96,'#eef2f0');[lump(im,26+j%5*44.5,27+j//5*43,20,20,'#e6b892' if j%7 else '#eac4a2',0,.02,j,.5,.62,.01) for j in range(10)];R(d,60,34,170,62,'#fff8e0',2);T(d,115,48,'たまご 10個','dela',15,'#c02020');put('egg',im)
im,d=new(130,130,'#f3f1e6','#e4e0cc');R(d,8,8,122,48,'#2a6ab0',4);T(d,65,28,'きぬ豆腐','boku',24,WH);T(d,65,82,'絹','boku',56,'#2a6ab0');T(d,65,118,'300g','maru',11,INK);put('tofu',im)
im,d=new(130,130,'#f8e9c0','#e8c880');T(d,65,40,'小粒','boku',26,'#7a3410');T(d,65,84,'納豆','boku',50,'#7a1c10');R(d,0,112,130,130,'#1c6a38');T(d,65,121,'3パック','maru',12,WH);put('natto',im)
# ---- the cloth over the hot food, the leaflet, notices
im,d=new(620,110,'#1d2f5c');[T(d,78+i*155,54,t,'boku',66,'#f2ead6') for i,t in enumerate('手作惣菜')];[d.line([(x*Q,18*Q),(x*Q,110*Q)],fill=hx('#0c1630'),width=5) for x in(155,310,465)];im=noise(im,3,5);put('noren',im)
im,d=new(250,350,'#fff7d8');R(d,0,0,250,52,RED);T(d,125,27,'水曜日はしおみの日','dela',21,'#ffe83a');r=random.Random(8)
for j in range(12):
    x,y=8+j%3*80,60+j//3*72;R(d,x,y,x+74,y+66,WH,0,'#d8c890',1);lump(im,x+24,y+26,17,14,['#e03a20','#b83030','#7ab040','#f0902c','#8aa0b0','#e8b888','#a8601f','#f0d090'][j%8],0,.06,j,.35,.55);d=ImageDraw.Draw(im);T(d,x+72,y+44,str(r.choice([78,98,128,158,198,298,398])),'dela',24,RED,'rm');T(d,x+4,y+59,r.choice(['国産','特選','数量限定','お一人様2点']),'maru',9,INK,'lm')
put('flyer',im)
im,d=new(250,86,'#fffdf4');R(d,2,2,248,84,None,4,'#157a35',3);T(d,125,28,'ご自由にお使いください','maru',18,INK);T(d,125,60,'空き箱','dela',28,'#157a35');put('hako',im)
im,d=new(200,70,'#157a35');T(d,100,24,'レジ袋 1枚 3円','maru',20,WH);T(d,100,50,'マイバッグにご協力ください','maru',11,'#ffe92e');put('fukuro',im)
im,d=new(120,120,'#ffe21e');d.polygon([((60+math.cos(a*pi/16)*(58 if a%2 else 48))*Q,(60+math.sin(a*pi/16)*(58 if a%2 else 48))*Q) for a in range(32)],fill=hx(RED));T(d,60,42,'広告の','dela',24,WH);T(d,60,74,'品','dela',38,'#ffe21e');put('koukoku',im)
pack('f')

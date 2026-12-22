# everything printed or written in the shop (made-up brands), packed into one 2048 atlas. tx/prt.png + tx/prt.json
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np,json,random
rnd=random.Random(3);F=lambda n,s:ImageFont.truetype('fonts/'+{'fude':'YujiSyuku-Regular','boku':'YujiBoku-Regular','pen':'YuseiMagic-Regular','dela':'DelaGothicOne-Regular','reg':'ReggaeOne-Regular','anti':'ZenAntique-Regular','klee':'KleeOne-SemiBold','maru':'ZenMaruGothic-Bold'}[n]+'.ttf',s)
P={}
def new(name,w,h,bg):
    im=Image.new('RGB',(w,h),bg);P[name]=im;return im,ImageDraw.Draw(im)
def T(d,x,y,s,f,sz,c,a='mm'):d.text((x,y),s,font=F(f,sz),fill=c,anchor=a)
def V(d,x,y0,y1,s,f,sz,c,jit=0):
    s=s.replace('ー','｜') if f!='x' else s;st=min(sz*1.04,(y1-y0)/len(s))
    for i,ch in enumerate(s):T(d,x+rnd.uniform(-jit,jit),y0+st*(i+.5),ch,f,sz,c)
def paper(im,am=6,seed=1,warm=0,stain=0):
    a=np.asarray(im).astype(float);h,w=a.shape[:2];r=np.random.default_rng(seed);n=r.normal(size=(h,w,1))*am*.35+np.asarray(Image.fromarray(np.uint8(np.clip(r.normal(size=(max(2,h//24),max(2,w//24)))*24+128,0,255))).resize((w,h),Image.BICUBIC)).astype(float)[...,None]/255*am*2-am
    a+=n;
    if stain:
        y,x=np.mgrid[0:h,0:w];e=np.minimum(np.minimum(x,w-x)/w,np.minimum(y,h-y)/h);a-=np.clip(.06-e,0,1)[...,None]/.06*stain*np.array([.5,.8,1.6])
    im.paste(Image.fromarray(np.uint8(np.clip(a,0,255))))
INK=(28,22,20);RED=(176,34,26)
M=[('生ビール','五五〇円'),('ハイボール','四五〇円'),('レモンサワー','四五〇円'),('唐揚げ','五八〇円'),('とんかつ','七八〇円'),('エビフライ','六八〇円'),('枝豆','三〇〇円'),('焼き鳥盛り','七八〇円'),('冷奴','二八〇円'),('だし巻き玉子','四八〇円'),('もつ煮込み','四八〇円'),('ポテサラ','三八〇円'),('肉じゃが','四二〇円'),('おでん','一五〇円'),('ほっけ焼き','六五〇円'),('かつおたたき','七八〇円'),('梅水晶','四二〇円'),('えいひれ','四五〇円'),('お茶漬け','四〇〇円'),('焼きおにぎり','三〇〇円')]
for i,(a,b) in enumerate(M):   # paper strips, brush
    im,d=new(f'tz{i}',68,330,rnd.choice([(244,234,208),(240,226,192),(247,240,222),(238,221,184)]));paper(im,5,i,0,10);d.rectangle((3,3,64,10),fill=RED);V(d,34,18,226,a,'fude',44 if len(a)<6 else 38,INK,.8);V(d,34,232,324,b,'fude',26,RED if i%4==0 else INK,.5)
for i,(a,b) in enumerate(M[:18]):   # wooden plaques over the pass
    im,d=new(f'kf{i}',72,226,(206,170,118));r=np.random.default_rng(i);a_=np.asarray(im).astype(float);g=np.cumsum(r.normal(size=(1,72,1))*3,1);g-=g.mean();a_+=g+r.normal(size=(1,72,1))*4;im.paste(Image.fromarray(np.uint8(np.clip(a_,0,255))));V(d,46,10,214,a,'boku',38 if len(a)<5 else 33,INK,.4);V(d,15,100,218,b.replace('円',''),'boku',19,INK)
im,d=new('kokuban',560,360,(38,48,44));paper(im,9,3)
rr=np.random.default_rng(4)
for _ in range(26):x,y=rr.integers(0,560),rr.integers(0,360);d.line((x,y,x+rr.integers(40,160),y+rr.integers(-30,30)),fill=(50,61,56),width=int(rr.integers(6,20)))
im.paste(im.filter(ImageFilter.GaussianBlur(5)));CH=(236,234,224);T(d,280,42,'本日のおすすめ','pen',44,(250,214,120));d.line((60,76,500,79),fill=CH,width=3)
for i,(a,b) in enumerate([('かつおのたたき','780'),('ほっけ塩焼き','650'),('もつ煮込み','480'),('秋なす揚げ浸し','420'),('〆のお茶漬け','400')]):T(d,40,112+i*49,'・'+a,'pen',34,[CH,CH,(250,190,170),CH,(180,220,240)][i],'lm');T(d,520,112+i*49,b,'pen',36,CH,'rm')
def poster(name,w,h,c0,c1):
    im,d=new(name,w,h,c0);y=np.linspace(0,1,h)[:,None,None];im.paste(Image.fromarray(np.uint8(np.tile(np.array(c0)*(1-y)+np.array(c1)*y,(1,w,1)))));return im,d
def mugpic(d,x,y,s,liq,foam=True):
    W=s*.62;d.rounded_rectangle((x+W*.42,y-s*.28,x+W*.86,y+s*.28),int(s*.14),outline=(225,235,238),width=max(3,int(s*.07)));d.rounded_rectangle((x-W/2,y-s/2,x+W/2,y+s/2),int(s*.07),fill=(214,226,230));d.rounded_rectangle((x-W*.43,y-s*.42,x+W*.43,y+s*.42),int(s*.05),fill=liq)
    for k in(-.26,-.02,.22):d.rounded_rectangle((x+W*k-2,y-s*.3,x+W*k+s*.05,y+s*.36),4,fill=tuple(min(255,int(c*1.18+14)) for c in liq))
    if foam:
        for i in range(9):r=s*(.09+.03*((i*7)%3));cx=x-W*.42+W*.84*i/8;d.ellipse((cx-r,y-s*.5-r*.7,cx+r,y-s*.5+r),fill=(252,248,236))
im,d=poster('po_beer',300,420,(236,170,44),(176,84,20));mugpic(d,140,240,210,(238,168,32));T(d,150,62,'生','boku',104,(255,252,240));T(d,150,392,'キンキンに冷えてます','maru',25,(255,250,232));paper(im,4,1)
im,d=poster('po_hi',250,350,(18,40,70),(8,16,32));mugpic(d,116,200,150,(214,158,70),False);[d.rounded_rectangle((80+(i%2)*36,140+i*26,112+(i%2)*36,170+i*26),6,fill=(232,214,176)) for i in range(4)];T(d,125,46,'ハイボール','reg',42,(246,222,150));T(d,125,322,'すっきり、一杯目。','maru',22,(240,236,220));paper(im,4,2)
im,d=poster('po_nabe',300,420,(120,24,20),(60,10,12));d.ellipse((30,170,270,350),fill=(40,34,32));d.ellipse((46,176,254,316),fill=(206,140,70))
for i in range(40):x=60+rr.integers(0,170);y=192+rr.integers(0,94);c=[(236,224,190),(120,160,70),(226,120,50),(244,240,230),(190,84,60)][i%5];r=rr.integers(8,20);d.ellipse((x,y,x+r*1.5,y+r),fill=c)
T(d,150,58,'冬の鍋','boku',84,(250,236,200));T(d,150,122,'二人前から承ります','maru',24,(250,220,170));T(d,150,386,'一人前 一、四八〇円','klee',27,(250,236,200));paper(im,4,3)
im,d=new('po_en',220,310,(250,246,232));d.rectangle((0,0,220,54),fill=RED);T(d,110,27,'宴会承ります','dela',28,(255,250,240));T(d,110,96,'飲み放題','reg',44,RED);T(d,110,142,'二時間','klee',26,INK);T(d,110,190,'1,980円','dela',42,INK);T(d,110,244,'四名様より','klee',24,INK);T(d,110,284,'ご予約は店員まで','maru',18,(90,80,70));paper(im,4,5,0,6)
im,d=new('no20',170,240,(253,251,240));d.rectangle((0,0,170,42),fill=RED);T(d,85,21,'お願い','maru',25,(255,255,255));[T(d,85,76+i*30,t,'maru',18,INK) for i,t in enumerate(['お酒は二十歳に','なってから','飲酒運転は','絶対にやめましょう'])];paper(im,3,6,0,5)
im,d=new('hinomoto',200,100,(252,236,120));T(d,100,36,'火の元注意','dela',32,(196,24,20));T(d,100,76,'油から離れるな','maru',21,INK);paper(im,5,7,0,14)
im,d=new('mori',470,200,(253,251,242));d.rectangle((3,3,466,196),outline=(120,120,120),width=3);T(d,235,28,'盛り付け','maru',26,RED);[T(d,18,66+i*32,t,'klee',22,INK,'lm') for i,t in enumerate(['唐揚げ　キャベツ・レモン・マヨ','とんかつ　キャベツ・からし','海老フライ　キャベツ・タルタル・レモン','※ソース・七味・塩は卓上'])];paper(im,3,8,0,8)
im,d=new('tearai',220,150,(240,248,250));T(d,110,26,'手洗い 30秒','maru',26,(24,90,160));[d.ellipse((18+i*66,52,72+i*66,106),outline=(24,90,160),width=4) for i in range(3)];[T(d,45+i*66,79,t,'maru',24,(24,90,160)) for i,t in enumerate('甲爪首')];T(d,110,128,'調理の前・トイレの後','maru',17,INK)
im,d=new('kirei',190,130,(254,252,244));[T(d,95,34+i*31,t,'klee',17,INK) for i,t in enumerate(['いつもきれいに','ご利用いただき','ありがとうございます'])];paper(im,3,9)
im,d=new('shift',420,260,(250,250,247));T(d,14,22,'10月 シフト表','maru',24,INK,'lm')
for i,t in enumerate('月火水木金土日'):T(d,124+i*42,56,t,'maru',18,(40,80,170) if i==5 else RED if i==6 else INK)
for j,nm in enumerate(['店長','あなた','みさき','たける','(募集中)']):
    T(d,12,88+j*32,nm,'klee',18,INK,'lm')
    for i in range(7):
        d.rectangle((104+i*42,73+j*32,144+i*42,103+j*32),outline=(170,170,170));q=(i*5+j*3)%4
        if j<4 and q:T(d,124+i*42,88+j*32,'○早遅'[q-1] if q<3 else '休','pen',17,(40,70,170) if q<3 else RED)
T(d,14,244,'※変更は前日までに店長へ!!','pen',16,RED,'lm');paper(im,3,10)
im,d=new('cal',210,290,(250,249,244));d.rectangle((0,0,210,62),fill=(30,80,140));T(d,46,31,'10','dela',42,(255,255,255));T(d,150,32,'港町酒販','maru',21,(230,238,250))
for i,s in enumerate('日月火水木金土'):T(d,21+i*28,82,s,'maru',14,RED if i==0 else INK)
for n in range(1,32):q=n+1;T(d,21+q%7*28,108+q//7*34,str(n),'maru',17,RED if q%7==0 else INK)
im,d=new('toi',150,150,(246,241,228));d.ellipse((30,20,56,46),fill=(28,60,130));d.rounded_rectangle((27,50,59,106),8,fill=(28,60,130));d.ellipse((94,20,120,46),fill=(196,36,36));d.polygon([(107,46),(128,106),(86,106)],fill=(196,36,36));T(d,75,130,'お手洗い','klee',23,INK)
im,d=new('staff',150,150,(246,241,228));d.rectangle((0,0,150,48),fill=RED);T(d,75,24,'STAFF ONLY','maru',22,(255,255,255));T(d,75,80,'関係者以外','klee',24,INK);T(d,75,114,'立入禁止','klee',26,RED)
im,d=new('clock',256,256,(244,243,236))
for i in range(60):a=i/60*2*np.pi;r1=.46*256;r0=r1-(12 if i%5==0 else 5);d.line((128+np.sin(a)*r0,128-np.cos(a)*r0,128+np.sin(a)*r1,128-np.cos(a)*r1),fill=(40,40,40),width=4 if i%5==0 else 2)
for i in range(1,13):a=i/6*np.pi;T(d,128+np.sin(a)*84,128-np.cos(a)*84,str(i),'maru',30,(30,30,30))
# bottle labels: each wraps the front of a bottle
SK=[('港桜','純米吟醸',(246,240,226),INK),('潮風','辛口 本醸造',(24,40,84),(244,236,214)),('月見坂','純米',(250,248,240),(150,30,26)),('白波山','大吟醸',(206,214,220),(20,40,90)),('雁渡','特別純米',(232,216,176),INK),('鬼ころり','超辛口',(168,28,24),(250,240,214)),('花筏','生酛',(238,206,214),(90,20,50)),('呑兵衛','別誂え',(30,28,28),(226,186,92))]
for i,(a,b,bg,fg) in enumerate(SK):
    im,d=new(f'sk{i}',128,176,bg);d.rectangle((5,5,122,170),outline=fg,width=2);V(d,64,14,124,a,'boku',50 if len(a)<4 else 30,fg,.5);T(d,64,146,b,'klee',17,fg);paper(im,5,20+i)
SC=[('黒霧笛','芋',(20,20,24),(222,182,84)),('いも太郎','芋',(236,218,176),INK),('麦の風','麦',(240,232,196),(120,70,20)),('島灯り','黒糖',(40,70,100),(240,232,210)),('梅日和','梅酒',(230,236,210),(120,40,60)),('二八そば','蕎麦',(246,244,236),(60,80,60))]
for i,(a,b,bg,fg) in enumerate(SC):
    im,d=new(f'sc{i}',128,128,bg);d.line((0,8,128,8),fill=fg,width=3);d.line((0,119,128,119),fill=fg,width=3);T(d,64,56,a,'boku',38 if len(a)<4 else 29,fg);T(d,64,98,b+'焼酎' if b!='梅酒' else b,'klee',18,fg);paper(im,5,40+i)
im,d=new('wh',120,120,(238,224,190));d.rectangle((6,6,113,113),outline=(120,70,20),width=3);T(d,60,36,'GOLD','anti',28,(120,60,20));T(d,60,66,'HARBOR','anti',22,(120,60,20));T(d,60,96,'WHISKY','anti',18,INK);paper(im,5,50)
for i,(t,bg,fg) in enumerate([('港生',(236,200,96),(150,30,24)),('潮麦',(232,236,238),(20,60,130))]):im,d=new(f'be{i}',120,90,bg);d.ellipse((24,4,96,76),outline=fg,width=4);T(d,60,40,t,'boku',34,fg);T(d,60,82,'LAGER','anti',11,fg)
im,d=new('soda',110,90,(40,120,190));T(d,55,36,'炭酸水','dela',30,(255,255,255));T(d,55,70,'つよめ','maru',20,(210,236,250))
im,d=new('cola',110,90,(40,130,60));T(d,55,44,'烏龍茶','boku',34,(250,246,220))
im,d=new('fridge',400,90,(28,64,120));T(d,200,45,'炭酸・ソフトドリンク','maru',34,(248,250,252))
im,d=new('drink',400,100,(30,42,82));T(d,200,50,'ドリンク場','dela',52,(238,228,204));paper(im,5,60)
im,d=new('keep',400,80,(56,34,20));T(d,200,40,'ボトルキープ','boku',48,(240,214,140));paper(im,5,61)
for i,n in enumerate(['山田','佐藤','鈴木','田中','高橋','伊藤','渡辺','中村','小林','加藤','吉田','山本','松本','常連会','三丁目']):
    im,d=new(f'tag{i}',44,74,(252,249,238));d.rectangle((2,2,41,71),outline=(190,40,34),width=2);V(d,22,8,66,n,'pen',24 if len(n)<3 else 19,INK,1)
for i,(t,bg,fg) in enumerate([('大入',RED,(250,226,150)),('千客',(244,234,210),INK),('萬来',(244,234,210),INK),('酒',(28,42,90),(244,236,214)),('祭',(232,208,160),RED),('福',(244,234,210),RED)]):im,d=new(f'sen{i}',52,130,bg);V(d,26,14,118,t,'boku',44,fg);paper(im,5,70+i,0,6)
im,d=new('menu',150,210,(70,24,22));d.rectangle((9,9,140,200),outline=(206,170,96),width=2);V(d,75,40,170,'お品書き','boku',36,(236,206,130));paper(im,5,80)
im,d=new('stand',140,190,(250,242,222));T(d,70,26,'〆の一品','boku',29,RED);[T(d,70,66+i*28,t,'klee',15,INK) for i,t in enumerate(['お茶漬け 四〇〇','焼おにぎり 三〇〇','ざるうどん 五五〇','アイス 三〇〇'])];paper(im,4,81,0,6)
im,d=new('kuma',150,90,(232,184,50));d.rectangle((5,5,144,84),outline=RED,width=4);T(d,75,45,'商売繁盛','boku',33,RED)
im,d=new('exit',220,80,(20,140,76));d.rectangle((6,6,72,73),fill=(246,250,246));d.ellipse((38,14,50,26),fill=(20,140,76));d.line((42,28,34,48),fill=(20,140,76),width=9);d.line((34,48,46,66),fill=(20,140,76),width=6);d.line((34,48,18,60),fill=(20,140,76),width=6);T(d,146,41,'非常口','maru',38,(250,252,250))
im,d=new('ret',256,96,(30,92,50));T(d,104,48,'返却口','maru',52,(250,252,248));T(d,222,48,'↓','maru',44,(250,252,248))
im,d=new('ext',90,130,(250,250,246));d.rectangle((0,0,90,34),fill=RED);T(d,45,17,'消火器','maru',22,(255,255,255));[d.rectangle((10,46+i*26,80,64+i*26),fill=(210,212,216)) for i in range(3)]
im,d=new('crate',200,130,(222,164,30));d.rounded_rectangle((8,8,191,121),10,outline=(170,116,14),width=5);T(d,100,62,'港麦酒','boku',52,(196,30,24));paper(im,5,82)
im,d=new('dan',220,150,(188,146,96));T(d,110,50,'国産鶏もも','klee',32,(90,40,30));T(d,110,96,'2kg×6 要冷蔵','maru',22,(60,40,30));paper(im,6,83)
im,d=new('oil',140,170,(236,214,90));d.rectangle((0,50,140,120),fill=(196,40,30));T(d,70,84,'白絞油','boku',42,(255,248,224));T(d,70,146,'16.5kg','maru',22,INK);T(d,70,26,'業務用','maru',24,INK)
im,d=new('pos',230,170,(24,40,56));d.rectangle((0,0,230,28),fill=(40,110,160));T(d,8,14,'呑兵衛 レジ1','maru',16,(255,255,255),'lm')
for i in range(12):d.rounded_rectangle((8+i%4*36,36+i//4*42,40+i%4*36,72+i//4*42),4,fill=[(230,160,60),(90,170,110),(90,140,210),(210,90,90)][(i*5)%4]);T(d,24+i%4*36,54+i//4*42,['生','ハイ','酎','肴'][(i*5)%4],'maru',14,(255,255,255))
d.rectangle((156,36,224,120),fill=(240,242,244));T(d,190,140,'¥0','maru',28,(120,240,170))
im,d=new('news',210,280,(226,222,208));T(d,105,24,'みなと日報','anti',30,INK);d.rectangle((14,46,120,120),fill=(120,120,118));[d.line((14+(k%2)*96,132+k//2*9,104+(k%2)*96,132+k//2*9),fill=(120,118,110),width=3) for k in range(32)];[d.line((130,52+k*10,198,52+k*10),fill=(110,108,102),width=3) for k in range(7)]
im,d=new('bin',150,60,(250,250,246));T(d,75,30,'生ゴミ専用','maru',25,(40,100,50))
im,d=new('sofu',140,90,(248,250,252));d.rectangle((0,0,140,26),fill=(230,90,120));T(d,70,56,'ハンドソープ','maru',19,(60,60,90))
im,d=new('mark',120,120,(38,56,104));T(d,60,60,'呑','boku',92,(240,232,212));paper(im,5,90)
im,d=new('choA',256,150,(190,38,24));y=np.arange(150)[:,None,None];a=np.tile(np.array([200,44,28.])*(.86+.16*np.abs(np.sin(y/150*np.pi*13))),(1,256,1));im.paste(Image.fromarray(np.uint8(a)));T(d,64,75,'酒','boku',84,(24,10,8));T(d,192,75,'酒','boku',84,(24,10,8))
im,d=new('choB',256,150,(190,38,24));im.paste(Image.fromarray(np.uint8(a)));T(d,64,75,'呑','boku',84,(24,10,8));T(d,192,75,'呑','boku',84,(24,10,8))
im,d=new('choC',256,110,(226,214,184));y=np.arange(110)[:,None,None];im.paste(Image.fromarray(np.uint8(np.tile(np.array([234,220,188.])*(.84+.17*np.abs(np.sin(y/110*np.pi*10))),(1,256,1)))))
im,d=new('washi',200,200,(242,234,214));a=np.asarray(im).astype(float);r=np.random.default_rng(5);im.paste(Image.fromarray(np.uint8(np.clip(a+r.normal(size=(200,200,1))*2.5,0,255))));[d.line((x,y,x+rr.integers(-22,22),y+rr.integers(-22,22)),fill=(232,222,198),width=1) for x,y in rr.integers(0,200,(160,2))]
im,d=new('someA',220,220,(240,238,230));[d.ellipse((r_,r_,220-r_,220-r_),outline=(40,70,140),width=w_) for r_,w_ in((4,5),(14,2),(66,2))]
for i in range(16):a=i/16*6.283;x=110+np.cos(a)*76;y=110+np.sin(a)*76;d.arc((x-13,y-13,x+13,y+13),0,300,fill=(40,70,140),width=3)
T(d,110,110,'寿','boku',46,(40,70,140))
im,d=new('white',24,24,(255,255,255));im,d=new('tv',256,150,(20,60,30));d.rectangle((0,0,256,60),fill=(36,48,60));d.polygon([(0,150),(80,60),(176,60),(256,150)],fill=(60,130,62));d.polygon([(128,70),(200,112),(128,150),(56,112)],fill=(166,116,74));d.rectangle((0,124,256,150),fill=(12,20,40));T(d,128,138,'7回裏  港 3 - 2 東','maru',17,(255,255,255))
im,d=new('tp',150,90,(250,250,248));T(d,75,45,'ペーパー\n補充は棚','maru',18,(80,80,80))
# the street behind the lattice door at night: only soft lights
im=Image.new('RGB',(200,240),(13,14,20));d=ImageDraw.Draw(im);d.rectangle((0,150,200,240),fill=(24,22,24))
for x,y_,r_,c in((40,70,9,(255,210,140)),(150,60,8,(255,200,130)),(96,96,5,(120,190,255)),(170,110,6,(255,90,60)),(20,120,7,(250,240,210)),(120,120,12,(230,200,150)),(70,128,5,(90,220,140)),(60,190,14,(70,58,46)),(140,200,16,(60,46,40))):d.ellipse((x-r_,y_-r_,x+r_,y_+r_),fill=c)
P['street']=im.filter(ImageFilter.GaussianBlur(3.2))
# pack (shelves), 3 texel gutter filled by repeating the edge
S=2048;A=Image.new('RGB',(S,S),(128,128,128));R={};x=y=rh=0;g=3
for k,im in sorted(P.items(),key=lambda e:-e[1].size[1]):
    w,h=im.size
    if x+w+2*g>S:x=0;y+=rh;rh=0
    big=Image.fromarray(np.pad(np.asarray(im),((g,g),(g,g),(0,0)),'edge'));A.paste(big,(x,y));R[k]=[(x+g)/S,1-(y+g+h)/S,(x+g+w)/S,1-(y+g)/S,w/h];x+=w+2*g;rh=max(rh,h+2*g)
print(len(P),'rows used',y+rh);assert y+rh<=S
A.save('tx/prt.png');json.dump(R,open('tx/prt.json','w'))

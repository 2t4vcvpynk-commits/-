# convenience store and supermarket: goods, signs, posters
from pl import *
SC[0]=.83
RED='#c8241c';WH='#ffffff';INK='#1c1a1a'
# ---------------- crisps and sweets in bags
C=[('うすしお','ポテトチップス','#f2c21b','#e08a10',RED,'chip'),('のり塩','ポテトチップス','#2f9a4a','#12602c',WH,'chip'),('コンソメ','ポテトチップス','#e8651c','#a82c10',WH,'chip'),('激辛','チリチップス','#1c1a1c','#5a0c0c','#ff5030','chip'),('チーズ','コーンスナック','#ffd23a','#f09a18','#b01c1c','puff'),('えびチップ','サクサク','#f47a5a','#c83a3a',WH,'ring'),('サワークリーム','厚切りポテト','#58b0d8','#1c6aa8',WH,'chip'),('わさび','柿の種','#e8f0d8','#a8c878','#2a5a1c','kaki'),('黒糖','かりんとう','#6a3a1c','#2c160c','#f4d890','stick'),('グミ ぶどう','果汁たっぷり','#8a4ab8','#4c1c78',WH,'gummy'),('グミ もも','果汁たっぷり','#ffb0c0','#f0708c',WH,'gummyp'),('のど飴','ハーブ15種','#d8f0e0','#4ab088','#0c4a34','gummyg'),('焼きいか','おつまみ','#f4ece0','#c8a070','#8a1c14','stick'),('ミックスナッツ','素焼き','#28423c','#12221e','#f0d8a0','nut'),('チョコクッキー','ひとくち','#5a2c1a','#2a120a','#ffe0b0','cookie'),('しょうゆせん','手焼き風','#c83a1c','#7a1c0c','#fff0d0','sen')]
for i,(t,s,a,b,c,k) in enumerate(C):
    w,h=140,190;im,d=new(w,h,a,b);r=random.Random(i)
    for q in range(5):d.line((0,(30+q*42)*Q,w*Q,(6+q*42)*Q),fill=mix(a,WH,.18),width=5*Q)
    E(d,70,140,66,48,mix(b,(0,0,0),.25))
    for j in range(16 if k!='ring' else 11):
        x=70+r.uniform(-46,46);y=142+r.uniform(-28,30);z=r.randrange(999)
        if k=='chip':lump(im,x,y,17,12,'#f0c050' if i!=3 else '#e87830',r.uniform(0,3),.05,z,.25,.62)
        elif k=='puff':lump(im,x,y,12,7,'#f0a828',r.uniform(0,3),.08,z,.2,.55)
        elif k=='ring':lump(im,x,y,15,13,'#f4b890',r.uniform(0,3),.05,z,.2,.6);lump(im,x,y,6,5,'#8a3a28',0,.02,z,0,.6)
        elif k in('stick','kaki'):lump(im,x,y,15,4,'#a85a28' if k=='kaki' else '#5a2c14' if i==8 else '#d8a870',r.uniform(0,3),.08,z,.35,.5)
        elif k[:5]=='gummy':lump(im,x,y,10,9,{'gummy':'#6a2a98','gummyp':'#ff8a90','gummyg':'#48b080'}[k],0,.01,z,.8,.55,.05)
        elif k=='nut':lump(im,x,y,11,7,r.choice(['#b8763a','#e0b878','#8a4a22']),r.uniform(0,3),.06,z,.3,.5)
        elif k=='cookie':lump(im,x,y,14,13,'#a86830',0,.1,z,.1,.6);[lump(im,x+r.uniform(-7,7),y+r.uniform(-7,7),2.6,2.4,'#2c140a',0,0,z,.2) for _ in range(4)]
        else:lump(im,x,y,16,15,'#a8602c',0,.1,z,.4,.55)
    d.polygon([(0,20*Q),(w*Q,12*Q),(w*Q,24*Q),(0,32*Q)],fill=hx(mix(b,(0,0,0),.1)));fitT(d,70,22,s,'maru',13,WH,120);fitT(d,70,60,t,'dela',40,c,124,o=2.2,oc=WH if c!=WH else mix(b,(0,0,0),.35))
    R(d,8,168,50,182,RED,3);T(d,29,175,'新作' if i%3 else '増量','maru',10,WH);T(d,132,178,'%dg'%r.choice([55,60,80,110]),'maru',10,WH,'rm');put(f'bag{i}',im)
# ---------------- boxes
C=[('ミルクチョコ','#5a1c14','#8a3020','#f4d8a0'),('きのこショコラ','#2a6a3a','#1c4a28','#fff'),('アーモンド','#8a1c1c','#5c0c10','#f0d080'),('抹茶ビスケット','#5a7a2a','#38541a','#fff8d8'),('プレッツェル','#d8261c','#a01410','#fff'),('いちごスティック','#f48aa0','#d84a6c','#fff'),('ビタミンバー','#ffd000','#f0a000','#1c3a7a'),('カカオ72%','#1c1614','#3a2820','#c8a060'),('ラムレーズン','#4a2a5a','#2c143a','#f0d8a0'),('バタークッキー','#e8d8a8','#c8a868','#5a2c10'),('キャラメル','#f4c040','#d08a18','#6a2c0c'),('ミントガム','#1c8a9a','#0c5a70','#fff'),('カレー中辛','#c83a14','#7a1c0a','#ffe08a'),('ハヤシ','#6a1c1c','#3a0c10','#ffe8c0'),('クリームシチュー','#f0ead8','#a8c0d8','#1c4a7a'),('パスタソース','#b81c18','#7c0e10','#fff'),('ティッシュ','#d8ecf4','#a8d0e4','#2c6a9a'),('だしの素','#c89a4a','#9a6a24','#3a1c0c')]
for i,(t,a,b,c) in enumerate(C):
    w,h=156,100;im,d=new(w,h,a,b,.8);r=random.Random(i+40);d.polygon([(90*Q,0),(w*Q,0),(w*Q,h*Q),(66*Q,h*Q)],fill=hx(mix(b,WH,.12)))
    if i in(12,13,14,15):
        E(d,112,62,40,24,WH);E(d,112,60,34,18,mix('#8a4a14' if i<14 else '#f0e4c0' if i==14 else '#c83018',(0,0,0),.05));[lump(im,112+r.uniform(-24,24),60+r.uniform(-10,10),6,4.5,r.choice(['#e07a28','#e8d080','#6a8a34','#8a4a2a']),r.uniform(0,3),.08,j) for j in range(12)]
    elif i==16:[E(d,60+j*30,64,20,14,WH) for j in range(3)]
    else:[lump(im,104+r.uniform(-26,34),60+r.uniform(-20,24),15,10 if i!=4 else 4,['#4a2012','#6a3a1c','#7a3a1c','#8aa048','#c88848','#f090a0','#e8b050','#24120c','#5a2a20','#e0b060','#d89030','#60c0c0','#fff','#fff','#fff','#fff','#fff','#d8b070'][i],r.uniform(-.6,.6),.04,j,.45,.55,.06) for j in range(7)]
    fitT(d,78,24,t,'dela' if i%3 else 'reg',28,c,142,o=1.6,oc=mix(b,(0,0,0),.4) if hx(c)[0]>120 else WH);R(d,8,74,56,90,c,8);fitT(d,32,82,r.choice(['限定','12枚入','ひとくち','濃厚','徳用']),'maru',11,a,40);put(f'bx{i}',im)
# ---------------- cup noodles: wrap (two fronts) and lids
C=[('しょうゆ','#e8dcc0',RED,'#c88a40'),('シーフード','#dcecf4','#1c5aa8','#e8e0c8'),('カレー','#f0c040','#7a2c0c','#b86a18'),('みそ','#c87a30','#fff4d8','#a85a20'),('豚骨','#f4eee0','#1c1a1a','#e8dcc0'),('激辛担々','#a81410','#ffe060','#c83010'),('きつねうどん','#c83224','#fff','#d8a850'),('天ぷらそば','#2a7a48','#fff','#8a6a40'),('ソース焼そば','#f4d020','#b01410','#7a4018'),('塩','#e4f0ec','#1c7a70','#e8e4c8')]
for i,(t,a,c,s) in enumerate(C):
    w,h=300,96;im,d=new(w,h,a,mix(a,(0,0,0),.12))
    for o in(0,150):
        R(d,o,0,o+150,12,c);R(d,o,84,o+150,96,c);E(d,o+112,58,30,20,WH);E(d,o+112,56,25,15,s);noodles(im,o+112,56,24,14,'#f0d080',16,i);[lump(im,o+112+math.cos(j*1.6)*14,56+math.sin(j*1.6)*7,5,4,['#f0a0a0','#5a9a3a','#f8e060','#b8743a'][j%4],0,.06,j) for j in range(6)]
        fitT(d,o+54,46,t,'boku' if i in(4,6,7) else 'dela',30,c if hx(c)!=hx(a) else INK,92,o=1.4,oc=WH if sum(hx(c))<420 else mix(a,(0,0,0),.5));T(d,o+54,74,'大盛' if i%3==1 else '麺づくり','maru',11,c)
    put(f'cup{i}',im);im,d=new(84,84,a);E(d,42,42,41,41,a,c,3);fitT(d,42,36,t,'dela',20,c,66);T(d,42,56,'熱湯3分' if i<6 else '熱湯5分','maru',10,INK if sum(hx(a))>300 else WH);put(f'lid{i}',im)
# ---------------- drinks: labels for bottles (two fronts), wraps for cans, cartons
C=[('みどり茶','#2f7a34','#e8f0c0','#fff'),('深蒸し','#123c1c','#c8a848','#f4ecd0'),('むぎちゃ','#c88a30','#5a2c0c','#fff8e0'),('ほうじ茶','#7a3a1c','#e8c888','#fff'),('天然の水','#d8f0fa','#2a8ac8','#1c5a98'),('炭酸水 強','#e4ecf0','#1c2c3c','#c8241c'),('レモンティー','#f8d840','#a83a10','#7a1c08'),('ミルクティー','#f0dcc0','#8a5a34','#5a2c14'),('スポーツ','#2a7ad8','#fff','#fff'),('オレンジ100','#f48a18','#2f8a34','#fff'),('コーラ','#8a1010','#fff','#fff'),('ぶどうソーダ','#6a2a98','#e8c8ff','#fff'),('白ぶどう','#c8e080','#3a7a2a','#2a5a1c'),('山のしずく','#c8e8d8','#2a9a7a','#0c5a48')]
for i,(t,a,b,c) in enumerate(C):
    w,h=256,84;im,d=new(w,h,a,mix(a,(0,0,0),.18))
    for o in(0,128):
        if i in(0,1,3):[d.polygon([((o+r_x)*Q,y*Q),((o+r_x+16)*Q,(y-9)*Q),((o+r_x+24)*Q,(y+2)*Q),((o+r_x+10)*Q,(y+6)*Q)],fill=hx(mix(a,b,.45))) for r_x,y in((6,70),(84,22),(96,74),(22,20))]
        elif i in(4,5,13):[E(d,o+rx,y,r_,r_,None,mix(a,b,.6),1.2) for rx,y,r_ in((14,18,7),(108,64,10),(24,66,5),(98,20,5))]
        elif i in(6,9,11,12):[lump(im,o+x,y,13,13,{6:'#ffe030',9:'#ff9a18',11:'#5a1c88',12:'#b0d860'}[i],0,.03,j,.5) for j,(x,y) in enumerate(((14,66),(112,20),(104,70)))]
        else:d.polygon([(o*Q,60*Q),((o+128)*Q,34*Q),((o+128)*Q,46*Q),(o*Q,74*Q)],fill=hx(b))
        fitT(d,o+64,40,t,'boku' if i<4 else 'dela',36,c,112,o=1.5,oc=mix(a,(0,0,0),.45) if sum(hx(c))>420 else WH);T(d,o+64,68,'%dml'%[600,525,650,500][i%4],'maru',10,c)
    R(d,0,0,w,4,b);put(f'pet{i}',im)
C=[('生ビール','#e8e4d8','#b8862a','#1c2c5a','beer'),('辛口生','#c8ccd0','#1c1c1c','#b8242a','beer'),('プレミアム','#1c2c5a','#d8b860','#f0d890','beer'),('黒ラガー','#1c1814','#b88a40','#e8c888','beer'),('糖質オフ','#d8f0e8','#1c8a5a','#1c6a48','beer'),('レモン ストロング','#f8e020','#1c1c1c','#1c1c1c','lem'),('グレフル','#ffc890','#e85a30','#a82c18','lem'),('ぶどうサワー','#7a3aa8','#e8c0ff','#fff','lem'),('ハイボール','#f0c850','#1c1c1c','#8a1c14','hi'),('エナジー','#101418','#48e060','#60ff70','en'),('エナジー赤','#14181c','#e82c2c','#ff5040','en'),('無糖ブラック','#141414','#c8a060','#f0e0c0','cof'),('微糖','#b8242a','#f0d8a0','#fff','cof'),('カフェオレ','#e8c890','#6a3a1c','#5a2c10','cof'),('コーンポタージュ','#f8d850','#3a7a2a','#b83010','cof'),('うめ酒ソーダ','#a8c858','#5a7a1c','#38541a','lem')]
for i,(t,a,b,c,k) in enumerate(C):
    w,h=220,116;im,d=new(w,h,a,mix(a,(0,0,0),.1));R(d,0,0,w,7,(196,198,200));R(d,0,109,w,h,(180,182,184))
    for o in(0,110):
        if k=='beer':E(d,o+55,50,36,30,None,b,2);R(d,o+10,84,o+100,98,b);[d.line(((o+18)*Q,(30+j*5)*Q,(o+92)*Q,(30+j*5)*Q),fill=mix(a,b,.12),width=Q) for j in range(8)];T(d,o+55,91,'BEER 350ml','maru',9,a)
        elif k=='lem':[lump(im,o+x,y,15,15,mix(b if i!=5 else '#ffe860',WH,.2),0,.03,j,.6) for j,(x,y) in enumerate(((22,86),(90,82),(56,92)))];T(d,o+55,20,'ALC 9%' if i==5 else 'ALC 5%','dela',11,c)
        elif k=='en':d.polygon([((o+x)*Q,y*Q) for x,y in((66,12),(34,62),(54,62),(42,104),(80,48),(58,48))],fill=hx(b))
        else:R(d,o+14,16,o+96,26,b);E(d,o+55,88,20,12,b)
        fitT(d,o+55,56,t,'dela' if k!='beer' else 'boku',30,c,94,o=1.6,oc=a if k!='en' else (0,0,0))
    put(f'can{i}',im)
C=[('牛乳','#e8f4fc','#2a6ac8'),('低脂肪','#d8f0e0','#2a9a6a'),('コーヒー牛乳','#e8c898','#6a3414'),('いちごミルク','#fcd0d8','#d83a5c'),('野菜ジュース','#f07828','#2a7a2a'),('りんご100','#e8442c','#fff4d0'),('飲むヨーグルト','#f4f4fc','#3a5ab8'),('豆乳','#dce8c0','#4a7a2a')]
for i,(t,a,b) in enumerate(C):
    im,d=new(76,140,a,mix(a,WH,.4));R(d,0,0,76,22,b);R(d,0,122,76,140,b);V(d,38,28,28+min(90,len(t)*26),t,'dela',25,b if sum(hx(b))<600 else INK,1.2,WH);T(d,38,131,'1000ml' if i<2 or i==7 else '500ml','maru',10,a);put(f'ctn{i}',im)
# ---------------- chilled: rice balls, sandwiches, box meals seen from above
C=[('鮭','#f07848'),('ツナマヨ','#2a7ad0'),('明太子','#d83040'),('昆布','#4a6a2a'),('梅','#c82c5c'),('おかか','#a8702c'),('焼たらこ','#f0683c'),('五目','#e8a020')]
for i,(t,c) in enumerate(C):
    w,h=126,112;im,d=new(w,h,(30,36,30));rice(im,0,0,w,54,420,i);R(d,0,46,w,h,(24,31,26));im=noise(im,3,i,2);d=ImageDraw.Draw(im);d.polygon([(40*Q,0),(86*Q,0),(98*Q,h*Q),(28*Q,h*Q)],fill=hx(c));fitT(d,63,50,t,'dela',26,WH,52);T(d,63,76,'手巻','maru',13,WH);R(d,44,88,82,102,WH,3);T(d,63,95,'¥%d'%[158,148,168,138,138,128,158,148][i],'maru',10,RED);put(f'oni{i}',im)
def egg(im,x,y,s=1,z=0):lump(im,x,y,12*s,10*s,'#fdfbf4',0,.02,z,.3,.8);lump(im,x,y,6*s,5.6*s,'#f49a18',0,.02,z,.6,.7,.03)
C=['たまご','ミックス','カツ','フルーツ']
for i,t in enumerate(C):
    w,h=140,112;im,d=new(w,h,'#f4e8cc')
    for k in range(2):
        y=14+k*46;R(d,0,y,w,y+30,{0:'#f8dc60',1:'#e8f0d0',2:'#8a4a1c',3:'#fffdf8'}[i])
        r=random.Random(i*9+k)
        for j in range(26):
            x=r.uniform(4,136);yy=y+r.uniform(5,26)
            if i==0:lump(im,x,yy,7,5,r.choice(['#f8d850','#fffae8']),0,.05,j,.1,.75)
            elif i==1:lump(im,x,yy,10,4,r.choice(['#7ab83a','#f08a78','#e83c2c','#f8e060']),r.uniform(-.2,.2),.08,j,.2,.65)
            elif i==2:lump(im,x,yy,12,6,r.choice(['#e8c8a0','#a85a24','#c87a38']),0,.1,j,.1,.6)
            elif j<9:lump(im,x,yy,9,9,r.choice(['#e8283a','#78c030','#f8a020']),0,.03,j,.5,.6)
    im=im.filter(ImageFilter.GaussianBlur(.8));d=ImageDraw.Draw(im);R(d,78,70,w,h,WH);T(d,109,84,t,'dela',16,['#c87a10','#2a7a34','#8a3010','#d83a5c'][i]);T(d,109,102,'¥%d'%[258,298,398,378][i],'maru',13,RED);put(f'snd{i}',im)
def lbl(d,x,y,t,p,w=78):R(d,x,y,x+w,y+26,WH,2);fitT(d,x+w/2,y+8,t,'maru',11,INK,w-6);T(d,x+w/2,y+19,p,'dela',10,RED)
def tray(w,h,c=(24,22,22)):
    im,d=new(w,h,c);R(d,3,3,w-3,h-3,mix(c,WH,.08),8);return im,d
for i,(t,p) in enumerate([('幕の内','¥598'),('唐揚げ弁当','¥548'),('のり弁当','¥498'),('焼肉弁当','¥648'),('とんかつ弁当','¥598'),('三色そぼろ','¥548')]):
    w,h=196,136;im,d=tray(w,h);r=random.Random(i);rice(im,8,8,104,128,520,i)
    if i==2:R(d,10,12,102,124,(22,30,24),4);lump(im,56,60,40,13,'#e8b468',.5,.08,2)
    if i==5:[lump(im,8+r.uniform(2,30),r.uniform(12,124),4,3.4,'#8a5228',0,.1,j,.1) for j in range(150)];[lump(im,42+r.uniform(0,28),r.uniform(12,124),4,3.4,'#f8d040',0,.08,j,.1,.7) for j in range(150)];[lump(im,74+r.uniform(0,28),r.uniform(12,124),4,3,'#5a9a2c',0,.1,j,.1) for j in range(120)]
    if i==3:[lump(im,r.uniform(20,96),r.uniform(20,116),17,9,r.choice(['#7a4020','#94552a','#5c2c14']),r.uniform(0,3),.12,j,.35,.5,.25) for j in range(34)];[lump(im,r.uniform(20,96),r.uniform(20,116),2,1.4,'#f8f0d8',r.uniform(0,3),0,j,0,.9) for j in range(40)]
    if i<2:lump(im,56,68,8,8,'#c82838',0,.05,3,.5)
    R(d,110,8,188,70,(38,34,32),4);R(d,110,76,188,128,(38,34,32),4);leaf(im,116,14,182,64,30,i)
    if i in(0,1):[lump(im,124+j%3*24,24+j//3*24,15,12,'#b06a2c',r.uniform(0,3),.16,j,.2,.45,.25) for j in range(6 if i else 3)]
    if i==4:[lump(im,148,18+j*11,34,6.5,'#c8843c',.05,.18,j,.1,.6) for j in range(5)]
    if i in(2,3,5,0):lump(im,150,48,30,12,'#f0885a',.15,.08,5,.25,.65)
    [lump(im,122+j*14,102,9,16,'#f4cc48',.1,.03,j,.2,.75) for j in range(2)];lump(im,158,96,12,10,'#e07a28',0,.05,9);lump(im,176,112,9,10,'#4a8a2c',0,.2,8,.1);noodles(im,164,116,14,8,'#c89048',10,i)
    lbl(d,6,106,t,p,92);put(f'ben{i}',im)
for i,(t,p) in enumerate([('ナポリタン','¥498'),('カルボナーラ','¥528'),('冷し中華','¥548'),('ドリア','¥468'),('とろろそば','¥448'),('親子丼','¥528')]):
    w=h=124;im,d=new(w,h,(20,19,20));E(d,62,62,58,58,(44,42,42));E(d,62,62,53,53,['#c8501c','#f0e0b0','#c89040','#e8c070','#5a4030','#f0c860'][i])
    r=random.Random(i)
    if i in(0,1,2,4):noodles(im,62,62,50,50,['#e87028','#f4e0a0','#f4d060','','#8a6a4c'][i],90,i)
    if i==5 or i==3:rice(im,20,20,104,104,300,i,(248,236,200));[lump(im,62+r.uniform(-34,34),62+r.uniform(-34,34),13,9,r.choice(['#f8d048','#e8a83c','#f4e4b0','#c8803c']),r.uniform(0,3),.08,j,.25,.65,.25) for j in range(26)]
    if i==2:[lump(im,34+j%2*26,30+j*13,18,5,['#e83c2c','#7ab83a','#f8d850','#f0a0a0','#5a9a2c'][j],.5,.06,j) for j in range(5)]
    [lump(im,62+r.uniform(-30,30),62+r.uniform(-30,30),7,5,[['#4a8a2c','#d84a30'],['#f0a0a0','#3a6a2a'],['#e83c2c','#f8d850'],['#c87a28','#4a8a2c'],['#f4f0e0','#6a9a3a'],['#5a9a2c','#d8602c']][i][j%2],r.uniform(0,3),.1,j) for j in range(9)]
    if i in(1,4,5):egg(im,62,60,1.1)
    lbl(d,24,92,t,p,76);put(f'bowl{i}',im)
for i,t in enumerate(['プリン','いちごパフェ','ティラミス','チーズケーキ','シュークリーム','抹茶ぜんざい']):
    im,d=new(84,84,['#f4d890','#fbe4e8','#6a4028','#f8ecc8','#f0d8a8','#7a9a48'][i]);r=random.Random(i);E(d,42,42,40,40,mix(['#f4d890','#fbe4e8','#6a4028','#f8ecc8','#f0d8a8','#7a9a48'][i],WH,.25))
    [lump(im,42+math.cos(j*1.05)*20,42+math.sin(j*1.05)*20,11,10,['#c87818','#e83048','#4a2814','#f8e4a0','#fffaf0','#4a2820'][i],0,.05,j,.5,.65,.05) for j in range(6)];lump(im,42,42,14,13,'#fffdf6',0,.03,i,.2,.85);R(d,6,60,78,80,WH,2);fitT(d,42,70,t,'maru',13,'#5a2c14',68);put(f'swt{i}',im)
for i,(t,c) in enumerate([('メロンパン','#e8d878'),('あんぱん','#a8622c'),('カレーパン','#b86a24'),('クリームパン','#d89a4c'),('チョココロネ','#a85c28'),('ソーセージパン','#c8843c'),('食パン 6枚','#f0dcb0'),('蒸しパン','#f4e0a0')]):
    w,h=140,104;im,d=new(w,h,mix(c,WH,.72));lump(im,70,46,52 if i!=6 else 58,34 if i!=6 else 38,c,0,.05,i,.3,.62,.05 if i!=4 else .15)
    if i==0:[d.line(((24+k*13)*Q,16*Q,(40+k*13)*Q,76*Q),fill=mix(c,(120,80,20),.35),width=Q) for k in range(7)]
    if i==5:lump(im,70,44,46,9,'#a83a20',.05,.05,3,.6)
    if i==4:[d.arc(((22+k*14)*Q,14*Q,(46+k*14)*Q,78*Q),80,280,fill=mix(c,(60,24,8),.5),width=2*Q) for k in range(5)]
    d.polygon([(0,74*Q),(w*Q,66*Q),(w*Q,h*Q),(0,h*Q)],fill=hx([ '#4a9a3a',RED,'#e89018','#f0c030','#5a2c14','#d84a20','#2a6ab0','#e8a030'][i]));fitT(d,70,88,t,'maru',24,WH,124,o=.8,oc=(60,30,20));put(f'brd{i}',im)
# ---------------- magazines, cigarettes, ices, household
r=random.Random(77)
for i,(t,a,b) in enumerate([('みなと散歩','#58a8d8','#f4f0e0'),('車と旅','#1c1c20','#8a8a90'),('CUTE','#f8a8c0','#fff0f4'),('週刊みなと','#f4e020','#e83020'),('釣り日和','#1c6a98','#a8d8e8'),('男の台所','#5a2c14','#c89a58'),('MODE','#e8e4e0','#b8b0a8'),('ねこ通信','#f0d8b0','#c89048'),('月刊ゲーム','#2c1c5a','#8a4ad8'),('山と空','#7ab8e0','#f0f4f0'),('住まい','#d8e0c8','#7a9a6a'),('競馬みなと','#1c5a2c','#c8d8a0')]):
    w,h=138,184;im,d=new(w,h,a,b);
    if i in(0,9,4):d.polygon([(0,150*Q),(40*Q,96*Q),(74*Q,132*Q),(104*Q,86*Q),(w*Q,128*Q),(w*Q,h*Q),(0,h*Q)],fill=hx(['#3a7a48','#1c4a68','#4a6a5a'][[0,4,9].index(i)]));E(d,104,62,14,14,'#fff8d8')
    elif i in(1,11):d.rounded_rectangle((18*Q,104*Q,122*Q,140*Q),14*Q,fill=hx('#c8241c' if i==1 else '#6a3a1c'));d.rounded_rectangle((40*Q,86*Q,100*Q,116*Q),12*Q,fill=hx('#28303a'));E(d,42,140,11,11,'#101010');E(d,98,140,11,11,'#101010')
    elif i in(5,):[lump(im,70+r.uniform(-34,34),112+r.uniform(-20,24),16,11,r.choice(['#b86a2c','#e8b040','#5a8a2c','#d84a28']),r.uniform(0,3),.1,j) for j in range(16)]
    elif i==7:lump(im,70,118,34,28,'#c88038',0,.06,1,.2,.6,.03);d.polygon([(42*Q,102*Q),(46*Q,74*Q),(64*Q,92*Q)],fill=hx('#b87030'));d.polygon([(98*Q,102*Q),(94*Q,74*Q),(76*Q,92*Q)],fill=hx('#b87030'));E(d,57,114,5,6,INK);E(d,83,114,5,6,INK);E(d,70,124,3,2,'#e87a7a')
    elif i==10:R(d,24,92,116,150,WH);d.polygon([(16*Q,94*Q),(70*Q,58*Q),(124*Q,94*Q)],fill=hx('#a85a3a'));[R(d,x,106,x+18,128,'#8ac0d8') for x in(34,62,90)]
    else:
        for j in range(9):x,y,s=r.uniform(10,120),r.uniform(56,160),r.uniform(10,30);d.polygon([(x*Q,(y-s)*Q),((x+s)*Q,y*Q),(x*Q,(y+s)*Q),((x-s)*Q,y*Q)],fill=hx(r.choice([a,b,WH,'#1c1c1c','#e8304c'])))
    fitT(d,69,26,t,'dela' if i%2 else 'anti',44,WH if sum(hx(a))<480 else INK,126,o=1.2,oc=INK if sum(hx(a))<480 else WH);
    for j,(s,y) in enumerate(zip(r.sample(['特集 春の新店','別冊付録つき','保存版100選','読者プレゼント','今月の主役','達人に聞く','大人の休日','徹底比較','最新情報'],3),(58,164,176))):fitT(d,8 if j%2 else 130,y,s,'maru',11,'#ffe840' if sum(hx(a))<480 else RED,110,'lm' if j%2 else 'rm',.8,INK if sum(hx(a))<480 else WH)
    put(f'mag{i}',im)
for i in range(14):
    a,b=[(WH,RED),(WH,'#1c4a98'),('#1c2c5a','#c8a848'),(WH,'#2a8a5a'),('#1c1c1c','#c8c8c8'),('#c8a868','#4a2814'),(WH,'#8a4aa8'),('#8a1c1c','#f0e0c0'),('#d8e8f0','#2a7ab8'),(WH,INK),('#0c5a48','#e0d8a0'),('#e8e0d0','#a82c20'),('#28a0c0',WH),('#585c60','#e8a020')][i]
    im,d=new(52,80,a);R(d,0,0,52,14,mix(a,(0,0,0),.12));(E(d,26,34,16,16,b) if i%3==0 else d.polygon([(0,46*Q),(26*Q,20*Q),(52*Q,46*Q),(52*Q,54*Q),(26*Q,30*Q),(0,54*Q)],fill=hx(b)) if i%3==1 else R(d,8,22,44,48,b));R(d,0,56,52,80,WH);T(d,26,68,['NORTH','HARBOR','MINATO','GREEN'][i%4],'maru',9,INK);put(f'cig{i}',im)
for i,(t,a,c) in enumerate([('バニラ','#f8f0d8','#c8902c'),('チョコバー','#5a2814','#f8d890'),('ソーダ','#48b0e8','#fff'),('あずき','#8a3040','#fff'),('抹茶もなか','#6a9a3a','#fff'),('いちご練乳','#f890a8','#fff'),('クッキー&クリーム','#e8eef4','#283848'),('マンゴー','#f8b020','#a83010')]):
    im,d=new(120,76,a,mix(a,WH,.25));[lump(im,92+j*10,26+j*18,17,13,mix(a,c,.3),.3,.04,j,.4) for j in range(3)];fitT(d,50,38,t,'dela',24,c,88,o=1.2,oc=mix(a,(0,0,0),.4) if sum(hx(c))>450 else WH);put(f'ice{i}',im)
for i,(t,a,c) in enumerate([('シャンプー','#e8d8f0','#6a3a98'),('洗剤','#2a8ad8','#fff'),('柔軟剤','#f8c8d8','#c83a6c'),('台所用','#c8e840','#2a6a1c'),('ハンドソープ','#d8f0f0','#1c8a8a'),('歯みがき','#fff','#1c5ab8'),('マスク 7枚','#d8ecfc','#1c5a98'),('絆創膏','#f8e0c8','#b8582c'),('電池 単3','#1c1c1c','#f0a820'),('傘 60cm','#f0f4f8','#3a5a7a')]):
    im,d=new(92,124,a,mix(a,WH,.3));R(d,0,86,92,96,c);E(d,46,106,10,8,mix(a,c,.5));V(d,46,8,84,t.split()[0],'maru',20,c,1,WH if sum(hx(c))<450 else mix(a,(0,0,0),.4));put(f'dly{i}',im)
C=[('ツナ','#f4e8c0','#1c5a98'),('さば味噌','#c8a040','#7a1c10'),('コーン','#f8d020','#2a7a2a'),('トマト','#d82818','#fff'),('みかん','#f8a020','#fff'),('やきとり','#a83018','#f8e0a0'),('スープの素','#e8d8a8','#8a3a14'),('ホールコーン','#4a9a30','#fff8c0')]
for i,(t,a,c) in enumerate(C):
    im,d=new(200,70,a);[(R(d,o,0,o+100,9,c),R(d,o,61,o+100,70,c),fitT(d,o+50,36,t,'dela',26,c,88,o=1.2,oc=WH if sum(hx(c))<450 else mix(a,(0,0,0),.4))) for o in(0,100)];put(f'tin{i}',im)
C=[('濃口しょうゆ','#c83020','#fff'),('みりん','#f0dca8','#8a5a1c'),('料理酒','#f4f0e0','#1c4a8a'),('お酢','#e8f0c0','#3a7a2a'),('ごま油','#c88a28','#4a1c0c'),('ソース','#1c3a7a','#fff'),('ケチャップ','#e02818','#fff'),('ポン酢','#a8c838','#28481c')]
for i,(t,a,c) in enumerate(C):
    im,d=new(150,92,a,mix(a,(0,0,0),.1));R(d,4,4,146,88,None,2,c,1.5);fitT(d,75,46,t,'boku',44,c,134);put(f'sau{i}',im)
for i,(t,c) in enumerate([('みなと米 こしひかり','#2a8a3a'),('ゆめの粒','#c8241c'),('無洗米','#2a6ac8')]):
    im,d=new(120,164,'#f4f2ea');R(d,0,0,120,24,c);R(d,0,132,120,164,c);V(d,60,28,130,t.split()[-1],'boku',40,INK);T(d,60,148,'5kg','dela',20,WH);T(d,60,12,'新米','maru',14,WH);put(f'kome{i}',im)
# ---------------- meat, fish, cooked food in trays
rr=random.Random(8)
def film(im):
    a=np.asarray(im).astype(float);h,w=a.shape[:2];y,x=np.mgrid[0:h,0:w];s=np.clip(1-np.abs((x+y*.6)/w-.35)/.035,0,1)*46+np.clip(1-np.abs((x+y*.5)/w-1.05)/.05,0,1)*30;return Image.fromarray(np.uint8(np.clip(a+s[...,None],0,255)))
for i,(t,p) in enumerate([('国産牛こま','¥598'),('豚ロース','¥428'),('鶏もも','¥368'),('合挽ミンチ','¥298'),('牛ステーキ','¥980'),('手羽先','¥258')]):
    w,h=164,118;im,d=new(w,h,'#f8f8f8');R(d,4,4,160,114,'#ececec',8);r=random.Random(i)
    for j in range({0:26,1:6,2:4,3:110,4:2,5:8}[i]):
        if i==0:lump(im,r.uniform(24,140),r.uniform(20,98),22,8,r.choice(['#b83030','#c84840','#e8a8a0','#a02428']),r.uniform(-.8,.8),.12,j,.15,.65,.3)
        elif i==1:x=30+j*20;lump(im,x,58,16,42,'#e88a88',.15,.05,j,.15,.75);lump(im,x-9,58,4,40,'#f8ece4',.15,.03,j,.1,.8)
        elif i==2:lump(im,46+j%2*70,36+j//2*46,38,24,'#f0a898',r.uniform(-.4,.4),.06,j,.35,.7,.2);lump(im,40+j%2*70,28+j//2*46,18,9,'#f8e0b8',.3,.04,j,.3,.8,.3)
        elif i==3:lump(im,r.uniform(14,150),r.uniform(14,104),7,4,r.choice(['#c84a44','#d86860','#e89a90','#b03834']),r.uniform(0,3),.06,j,.12,.65)
        elif i==4:lump(im,48+j*66,58,31,44,'#a82028',.1,.05,j,.2,.75,.1);[lump(im,48+j*66+r.uniform(-20,20),58+r.uniform(-32,32),r.uniform(3,10),1.3,'#f0d0c8',r.uniform(0,3),0,k,0,.95) for k in range(24)];lump(im,24+j*66,58,5,42,'#f8ece0',.1,.03,j,.1,.8)
        else:lump(im,28+j%4*36,36+j//4*46,13,24,'#f0c0a0',r.uniform(-.3,.3),.05,j,.35,.7,.15)
    im=film(im);d=ImageDraw.Draw(im);lbl(d,78,82,t,p,78);put(f'meat{i}',im)
for i,(t,p) in enumerate([('まぐろ刺身','¥698'),('サーモン','¥498'),('盛り合わせ','¥980'),('真あじ','¥298'),('銀鮭 切身','¥398'),('海老','¥598')]):
    w,h=164,118;im,d=new(w,h,'#20242a' if i<3 else '#f4f8fa');R(d,4,4,160,114,'#2c3038' if i<3 else '#e4eef2',8);r=random.Random(i+9)
    if i<3:[d.line((r.uniform(10,154)*Q,r.uniform(8,30)*Q,r.uniform(10,154)*Q,r.uniform(8,40)*Q),fill=(240,244,240),width=Q) for _ in range(90)];leaf(im,16,14,40,30,8,i)
    if i<3:
        for k in range(3 if i==2 else 2):
            for j in range(7):lump(im,24+j*20,42+k*(26 if i==2 else 38),8,13 if i==2 else 18,(['#b01c28','#f8864c','#f4e4dc'][k] if i==2 else ['#a81824','#f8844a'][i]),.25,.04,j,.35,.75,.05)
    elif i==3:
        for j in range(3):lump(im,82,30+j*28,64,11,'#8aa0b0',.03,.05,j,.6,.45,.02);d.polygon([(142*Q,(30+j*28)*Q),(158*Q,(20+j*28)*Q),(158*Q,(40+j*28)*Q)],fill=hx('#6a7a88'));E(d,30,28+j*28,3,3,WH);E(d,30,28+j*28,1.6,1.6,INK)
    elif i==4:
        for j in range(3):lump(im,36+j*46,56,20,40,'#f07a48',.2,.04,j,.2,.75,.1);[d.arc(((20+j*46)*Q,(24+k*9)*Q,(54+j*46)*Q,(40+k*9)*Q),200,340,fill=hx('#f8c0a0'),width=Q) for k in range(7)]
    else:[lump(im,28+j%4*36,36+j//4*44,17,9,'#f0a088',r.uniform(-.5,.5),.05,j,.4,.65,.2) for j in range(8)]
    im=film(im);d=ImageDraw.Draw(im);lbl(d,78,84,t,p,78);put(f'fish{i}',im)
for i,(t,p) in enumerate([('若鶏唐揚げ','¥398'),('コロッケ','¥298'),('天ぷら盛合せ','¥498'),('ポテサラ','¥248'),('焼きそば','¥298'),('寿司 八貫','¥798'),('餃子','¥258'),('煮物','¥298')]):
    w,h=164,118;im,d=tray(w,h,(26,24,24) if i!=3 else (236,236,232));r=random.Random(i+20)
    if i==0:[lump(im,28+j%4*36+r.uniform(-4,4),30+j//4*28,19,15,r.choice(['#a8601f','#c07a30','#8c4a18']),r.uniform(0,3),.2,j,.2,.4,.25) for j in range(12)]
    if i==1:[lump(im,44+j%2*76,36+j//2*46,34,20,'#b8722c',.1,.2,j,.1,.55,.04) for j in range(4)]
    if i==2:[lump(im,30+j*20,56+r.uniform(-8,8),9,42,r.choice(['#e8c070','#f0d090','#d8a850']),r.uniform(-.2,.2),.2,j,.15,.55,.15) for j in range(6)]
    if i==3:[lump(im,r.uniform(20,144),r.uniform(20,98),14,10,r.choice(['#f8ecb8','#f4e0a0','#fdf6d8','#f08838','#7ab848']),r.uniform(0,3),.05,j,.15,.75) for j in range(70)]
    if i==4:R(d,8,8,156,110,'#8a4c1c',6);noodles(im,82,58,70,46,'#b87030',150,3);[lump(im,r.uniform(20,140),r.uniform(16,100),9,5,r.choice(['#a8c860','#d89a80','#c8302c','#e87a28']),r.uniform(0,3),.1,j) for j in range(20)]
    if i==5:
        for j in range(8):x,y=26+j%4*37,34+j//4*48;lump(im,x,y+6,15,17,'#fbf8ee',0,.06,j,.1,.85,.03);lump(im,x,y,14,17,['#b81c28','#f8844a','#f4ece4','#f8d048','#e87050','#c02030','#f0a890','#f8844a'][j],.1,.04,j,.4,.75,.03)
    if i==6:[lump(im,24+j%6*23,36+j//6*44,10,21,'#e8c890',.1,.06,j,.25,.6,.05) or lump(im,24+j%6*23,42+j//6*44,8,12,'#a8602a',.1,.1,j,.1,.7) for j in range(12)]
    if i==7:[lump(im,r.uniform(24,140),r.uniform(20,96),14,11,r.choice(['#e8782c','#c8a870','#6a4a2c','#8a9a4a','#f0e0b8','#5a3a28']),r.uniform(0,3),.07,j,.35,.6) for j in range(34)]
    im=film(im);d=ImageDraw.Draw(im);lbl(d,78,84,t,p,78);put(f'soz{i}',im)
# ---------------- signs, common
im,d=new(700,26,'#f4f4f0')
for i in range(14):
    x=8+i*50;R(d,x,2,x+38,24,'#fffef4' if i%5!=2 else '#ffe840',1);T(d,x+19,16,'¥'+str([128,98,158,215,178,108,138,298,88,168,198,148,118,248][i]),'dela',11,RED if i%5==2 else INK);R(d,x+3,4,x+30,7,(150,150,150))
put('rail',im)
im,d=new(24,24,WH);put('white',im)
# convenience store
im,d=new(700,56,WH);R(d,0,0,700,12,'#0a7f86');R(d,0,14,700,17,'#7fd8d2');R(d,0,48,700,56,'#0a7f86');[T(d,120+i*230,33,'minamo','maru',20,'#0a6f76') for i in range(3)];put('dmband',im)
im,d=new(300,74,'#0a8f96','#07747a');R(d,0,68,300,74,'#8fe0da');T(d,150,33,'minamo','maru',46,WH);put('dmlogo',im)
for n,t,s,a in(('s_bento','お弁当・おにぎり','LUNCH BOX & RICE BALL','#c84a1c'),('s_drink','ドリンク','SOFT DRINK','#1c6ab8'),('s_alc','お酒','BEER & LIQUOR','#7a5a1c'),('s_dess','デザート','CHILLED DESSERT','#c83a6c'),('s_bread','パン','BAKERY','#a86a24'),('s_ice','アイス','ICE CREAM','#2a8ac8'),('s_daily','日用品','DAILY GOODS','#4a6a7a'),('s_snack','お菓子','SNACKS','#d89010'),('s_noodle','カップ麺','INSTANT NOODLES','#b82c1c')):
    im,d=new(300,50,a,mix(a,(0,0,0),.12));T(d,14,24,t,'maru',26,WH,'lm');T(d,290,38,s.split('&')[0].strip() if len(t)>8 else s,'maru',10,mix(a,WH,.8),'rm');put(n,im)
im,d=new(300,120,'#28160c');T(d,150,30,'揚げたて・店内調理','maru',22,'#f8c860');
for i,(t,p) in enumerate([('からあげ','¥250'),('チキン','¥230'),('コロッケ','¥120'),('アメリカン','¥160')]):x=38+i*75;lump(im,x,68,25,17,['#a8601f','#c8803a','#b8722c','#c87a38'][i],.2,.2,i,.2,.45,.12);T(d,x,94,t,'maru',13,WH);T(d,x,109,p,'dela',12,'#f8d030')
put('hot',im)
im,d=new(200,150,'#1c1412');E(d,54,78,34,34,'#e8dcc8');E(d,54,78,26,26,'#3a1c0c');E(d,54,78,19,19,'#5a2c14');T(d,100,22,'CAFÉ MINATO','anti',22,'#e8c890');T(d,146,64,'ホット','maru',17,WH);T(d,146,84,'R¥120 L¥180','maru',12,'#e8c890');T(d,146,108,'アイス','maru',17,'#a8d8f0');T(d,146,128,'R¥120 L¥180','maru',12,'#e8c890');put('cafe',im)
im,d=new(130,90,'#e8f4f8','#a8d4e4');T(d,65,14,'カップを置いてください','maru',10,INK);[(R(d,8+i%2*59,24+i//2*32,63+i%2*59,52+i//2*32,['#7a3a1c','#5a2814','#2a7ab8','#1c5a98'][i],4),T(d,35+i%2*59,38+i//2*32,['HOT R','HOT L','ICE R','ICE L'][i],'maru',13,WH)) for i in range(4)];put('cafpan',im)
im,d=new(170,130,'#0c4a98','#0a3570');T(d,85,16,'いらっしゃいませ','maru',14,WH);[(R(d,8+i%2*79,30+i//2*32,83+i%2*79,58+i//2*32,'#f4f8fc',4),T(d,45+i%2*79,44+i//2*32,t,'maru',13,'#0c4a98')) for i,t in enumerate(['お引出し','お預入れ','残高照会','お振込み','通帳記入','その他'])];put('atm',im)
im,d=new(150,60,'#0c4a98');T(d,75,30,'ATM','dela',40,WH);put('atmh',im)
im,d=new(170,110,'#f4f8fc','#c8dcec');T(d,85,14,'マルチコピー機','maru',14,'#1c4a7a');[(R(d,8+i%3*54,26+i//3*40,58+i%3*54,62+i//3*40,['#2a8ac8','#48a858','#e87a28','#8a5ab8','#d84a6c','#58646c'][i],4),T(d,33+i%3*54,44+i//3*40,t,'maru',10,WH)) for i,t in enumerate(['コピー','写真','チケット','証明書','スキャン','FAX'])];put('copy',im)
im,d=new(170,110,'#f0f2f4');R(d,0,0,170,18,'#0a7f86');T(d,85,9,'minamo レジ','maru',11,WH);[T(d,10,30+i*14,t,'maru',10,INK,'lm') or T(d,160,30+i*14,p,'maru',10,INK,'rm') for i,(t,p) in enumerate([('おにぎり 鮭','158'),('みどり茶','138'),('からあげ','250')])];R(d,0,78,170,110,'#1c2c3c');T(d,10,94,'合計','maru',14,WH,'lm');T(d,160,94,'¥546','dela',20,'#60f080','rm');put('pos',im)
def poster(n,w,h,a,b,L,pic=None):
    im,d=new(w,h,a,b,.4)
    if pic:pic(im,d)
    for (x,y,t,f,s,c,o,oc) in L:fitT(d,x,y,t,f,s,c,w-10,o=o,oc=oc)
    put(n,im)
def oden(im,d):E(d,80,142,70,42,'#3a2414');E(d,80,138,62,35,'#c88a40');[lump(im,40+j*27,130+(j%2)*18,16,13,['#f0dca8','#a8703a','#f8f0e0','#6a5a4c'][j],0,.05,j,.4) for j in range(4)]
poster('p_oden',160,226,'#7a1c10','#3a0c08',[(80,34,'おでん','boku',56,'#ffe8b8',0,WH),(80,70,'はじめました','maru',19,WH,0,WH),(80,206,'全品 ¥100〜','dela',19,'#f8d030',0,WH)],oden)
def tea(im,d):
    leaf(im,10,100,150,196,46,3,('#3a8a2a','#78c040','#2a6a20'));R(d,62,74,98,190,'#4a8a34',10);R(d,70,60,90,78,WH,3);R(d,62,104,98,156,'#f4f0d8');T(d,80,130,'茶','boku',34,'#1c5a28')
poster('p_tea',160,226,'#d8f0c0','#88c860',[(80,28,'春摘み新茶','boku',34,'#1c5a24',1.5,WH),(80,208,'香り、ひらく。','klee',17,'#0c3a14',1.2,WH)],tea)
def icep(im,d):[lump(im,80,96+k*30-30,38-k*4,30,['#f8a0b8','#fff4d8','#9a6038'][k],0,.05,k,.5,.75,.06) for k in(2,1,0)];d.polygon([(46*Q,160*Q),(114*Q,160*Q),(80*Q,212*Q)],fill=hx('#d8a050'))
poster('p_ice',160,226,'#58c0f0','#c8f0fc',[(80,24,'ひんやり、','reg',26,WH,1.6,'#1c6aa8'),(80,50,'アイスフェア','dela',23,'#fff040',2,'#1c6aa8')],icep)
def coup(im,d):E(d,80,124,56,56,'#ffe030');T(d,80,112,'20','dela',56,RED);T(d,80,152,'%OFF','dela',22,RED)
poster('p_off',160,226,'#e83020','#b81410',[(80,28,'まとめて','maru',26,WH,0,WH),(80,54,'2本でおトク','maru',19,WH,0,WH),(80,204,'対象のお茶・水','maru',17,WH,0,WH)],coup)
def pt(im,d):R(d,24,82,136,152,'#1a8a3a',8);T(d,80,116,'MINATO CARD','dela',14,WH);R(d,34,94,54,108,'#f0c860',2)
poster('p_card',160,226,'#fff8e0','#f8d870',[(80,34,'ポイント','dela',32,'#1a7a34',0,WH),(80,64,'毎日2倍','dela',24,RED,0,WH),(80,186,'アプリでも貯まる','maru',16,INK,0,WH)],pt)
def job(im,d):E(d,80,120,40,40,'#f8d0a8');d.pieslice((36*Q,72*Q,124*Q,140*Q),180,360,fill=hx('#1a8a3a'));E(d,66,122,4,5,INK);E(d,94,122,4,5,INK);d.arc((66*Q,122*Q,94*Q,144*Q),20,160,fill=hx('#a83020'),width=3*Q)
poster('p_job',160,226,'#fff','#e8f4e8',[(80,30,'スタッフ募集','dela',24,'#1a7a34',0,WH),(80,56,'朝・昼・夜','maru',16,INK,0,WH),(80,186,'時給 1,120円〜','dela',18,RED,0,WH),(80,208,'お気軽にお声がけください','maru',11,INK,0,WH)],job)
im,d=new(90,90,'#1c4a98');E(d,30,24,8,8,WH);R(d,22,34,38,72,WH,4);E(d,62,24,8,8,'#ff9aa8');d.polygon([(62*Q,32*Q),(76*Q,72*Q),(48*Q,72*Q)],fill=hx('#ff9aa8'));put('wc',im)
im,d=new(150,40,'#fff');R(d,0,0,150,40,'#c8241c',4);T(d,75,20,'タバコ・酒は20歳から','maru',13,WH);put('p20',im)
im,d=new(64,26,'#1c1c1c');T(d,32,13,'防犯カメラ','maru',10,'#f8e020');put('cam',im)
im,d=new(200,26,'#101820');T(d,100,13,'12:45','dela',18,'#50f0a0');put('dclk',im)
# supermarket
for n,t,s,a in(('g_veg','青果','やさい・くだもの','#3a8a2a'),('g_fish','鮮魚','港直送','#1c6aa8'),('g_meat','精肉','国産牛・豚・鶏','#a8241c'),('g_deli','惣菜','できたて','#c8701c'),('g_dairy','乳製品・卵','牛乳・ヨーグルト','#4a8ab8'),('g_bread','ベーカリー','焼きたて','#8a5a24'),('g_drink','飲料・酒','ドリンク','#2a7a9a'),('g_froz','冷凍食品','アイス','#2a5ab0')):
    im,d=new(300,86,a,mix(a,(0,0,0),.18));T(d,18,40,t,'dela',40,WH,'lm');T(d,286,68,s,'maru',16,mix(a,WH,.85),'rm');R(d,0,80,300,86,mix(a,WH,.4));put(n,im)
for i,(no,L) in enumerate([('1',('お菓子','カップ麺')),('2',('調味料','缶詰・乾物')),('3',('お茶・飲料','お酒')),('4',('日用品','洗剤・紙'))]):
    im,d=new(170,96,'#ffffff');R(d,0,0,48,96,'#e65100');T(d,24,48,no,'dela',46,WH);[T(d,108,30+j*36,t,'maru',21,INK) for j,t in enumerate(L)];put(f'ais{i}',im)
for i,(t,p) in enumerate([('バナナ','158'),('トマト','98'),('りんご','128'),('キャベツ','178'),('みかん','298'),('レタス','148'),('にんじん','88'),('なす','198'),('きゅうり','48'),('特売','99'),('本日限り','198'),('お買得','298')]):
    im,d=new(96,64,'#fffbe0' if i<9 else '#ffe020');R(d,0,0,96,20,RED if i>8 else '#2a8a34');T(d,48,10,t,'maru',14,WH);T(d,50,42,p,'dela',34,RED);T(d,86,54,'円','maru',11,RED);put(f'pop{i}',im)
im,d=new(420,80,'#0c7a4c','#0a6a42');E(d,58,38,22,22,'#ff9a2c');T(d,240,36,'食品館しおみ','maru',40,WH);R(d,0,74,420,80,'#bfe6c8');put('mylogo',im)
im,d=new(120,60,'#1c2c3c');T(d,60,30,'レジ','dela',30,WH);put('reji',im);[(lambda k:(lambda im,d:(T(d,40,40,str(k),'dela',54,'#fff'),put(f'no{k}',im)))(*new(80,80,'#e65100')))(k) for k in range(1,6)]
poster('q_tama',160,226,'#fff8d0','#ffd848',[(80,30,'本日の特売','dela',28,RED,0,WH),(80,190,'たまご 10個','maru',22,INK,0,WH),(80,212,'198円','dela',22,RED,0,WH)],lambda im,d:[lump(im,46+j%3*34,88+j//3*42,16,20,'#e8b888',0,.03,j,.4,.7,.02) for j in range(6)])
poster('q_veg',160,226,'#c8e8a0','#58a838',[(80,30,'旬の野菜','boku',38,'#1c4a14',1.5,WH),(80,208,'産地直送','dela',22,WH,1.5,'#1c4a14')],lambda im,d:[lump(im,36+j%4*30,86+j//4*36,20,17,['#e83020','#5aa02c','#e8842c','#6a2a7a','#f8d030','#78b840'][j%6],j,.05,j,.4,.55,.08) for j in range(12)])
poster('q_fish',160,226,'#1c5a98','#0c2c58',[(80,30,'港直送','boku',42,WH,0,WH),(80,206,'朝どれ鮮魚','dela',22,'#a8e0f8',0,WH)],lambda im,d:[lump(im,80,92+j*36,60,14,['#a8bcc8','#e8705c','#90a8b8'][j],.06,.05,j,.7,.4,.03) for j in range(3)])
poster('q_point',160,226,'#e65100','#b83800',[(80,40,'ポイント','dela',34,WH,0,WH),(80,112,'5倍','dela',74,'#ffe030',2,'#7a2000'),(80,180,'毎週水曜日','maru',24,WH,0,WH)])
pack('a')

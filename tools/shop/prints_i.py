# カラオケひばり: signs, posters, menus, screens (every name and shop made up)
from pl import *
SC[0]=2.0
WH='#ffffff';INK='#1d1f26';PK='#ff4f9a';PK2='#d81b60';CY='#39d0e8';YE='#ffd84a';NV='#141830';GO='#c9a45c'
r=random.Random(11)
def glow(im,x,y,rx,ry,c,k=.8):
    a=np.asarray(im).astype(float);Y,X=np.mgrid[0:im.height,0:im.width];g=np.exp(-(((X/Q-x)/rx)**2+((Y/Q-y)/ry)**2))[...,None]*k;return Image.fromarray(np.uint8(np.clip(a*(1-g)+np.array(hx(c))*g,0,255)))
def dash(im):return im,ImageDraw.Draw(im)
def mic(d,x,y,s,a,c1='#d8dce4',c2='#2a2d38'):
    dx,dy=math.sin(a),-math.cos(a);px,py=-dy,dx
    P=lambda u,v:((x+dx*u*s+px*v*s)*Q,(y+dy*u*s+py*v*s)*Q)
    d.polygon([P(-1.6,-.17),P(-1.6,.17),P(0,.3),P(0,-.3)],fill=hx(c2));E(d,x+dx*.42*s,y+dy*.42*s,.46*s,.46*s,c1)
    for i in range(-3,4):d.line([P(.42+i*.12,-.42*math.sqrt(max(0,1-(i/4)**2))),P(.42+i*.12,.42*math.sqrt(max(0,1-(i/4)**2)))],fill=hx('#8a90a0'),width=2)
def star(d,x,y,s,c,n=5,k=.45,a0=0):d.polygon([((x+math.sin(a0+i*pi/n)*s*(1 if i%2==0 else k))*Q,(y-math.cos(a0+i*pi/n)*s*(1 if i%2==0 else k))*Q) for i in range(2*n)],fill=hx(c))
pi=math.pi
# wall paper: thin gold lines on night blue
im,d=new(150,150,'#161a34')
for i in range(-1,6):
    for j in range(-1,6):
        x=i*30+(15 if j%2 else 0);y=j*30
        d.line([(x*Q,y*Q),((x+15)*Q,(y+15)*Q),(x*Q,(y+30)*Q),((x-15)*Q,(y+15)*Q),(x*Q,y*Q)],fill=hx('#5d5236'),width=2);d.line([((x-7)*Q,(y+15)*Q),((x+7)*Q,(y+15)*Q)],fill=hx('#46406a'),width=2)
put('wp',noise(im,2,1,1))
im,d=new(150,150,'#3a1630')
for i in range(6):
    for j in range(6):E(d,i*30+(15 if j%2 else 0),j*30-0,11,11,None,'#5e2a4c',1);E(d,i*30+(15 if j%2 else 0),j*30,3,3,'#6d3458')
put('wp2',noise(im,2,2,1))
# the shop's name
im,d=new(420,92,'#1a0a18');im=glow(im,210,46,190,40,'#a81a5a',.5);d=ImageDraw.Draw(im)
T(d,222,48,'カラオケひばり','dela',46,WH,o=2.2,oc=PK2);mic(d,34,54,20,.5,'#ffe3ef','#ff4f9a');put('logo',im)
for i in range(1,9):
    im,d=new(74,74,'#191b22');E(d,37,37,32,32,None,GO,2.4);T(d,37,37,str(i),'dela',38,'#f4ead2');put('no%d'%i,im)
def poster(n,w,h,c0,c1,f):
    im,d=new(w,h,c0,c1,.5);im=f(im,d) or im;put(n,noise(im,2.5,len(n)+w,1))
def f0(im,d):
    im=glow(im,85,92,70,60,'#ffd6ec',.8);d=ImageDraw.Draw(im)
    for i in range(16):a=i*pi/8;d.polygon([(85*Q,92*Q),((85+math.cos(a)*190)*Q,(92+math.sin(a)*190)*Q),((85+math.cos(a+.13)*190)*Q,(92+math.sin(a+.13)*190)*Q)],fill=mix('#ff7ab8','#ffd6ec',.35))
    mic(d,78,112,30,.45);T(d,85,24,'90点で','dela',24,WH,o=2,oc=PK2);T(d,85,50,'ドリンク無料!','dela',19,YE,o=2,oc=PK2);R(d,0,196,170,240,PK2);T(d,85,209,'採点チャレンジ 実施中','maru',12.5,WH);T(d,85,226,'お一人さま 1日1回まで','maru',9,'#ffd6ec');return im
poster('p0',170,240,'#ff5fa8','#c81a6a',f0)
def f1(im,d):
    R(d,0,150,170,240,'#0c1a30')
    for i in range(26):x=r.uniform(0,170);w=r.uniform(8,20);h=r.uniform(20,80);R(d,x,152-h,x+w,152,mix('#0c1a30','#2c4a78',r.uniform(0,.5)));[R(d,x+2+a*4,152-h+4+b*6,x+4+a*4,152-h+7+b*6,'#ffe09a') for a in range(int(w/5)) for b in range(int(h/7)) if r.random()<.45]
    im=glow(im,118,44,17,17,'#fff6d8',1);d=ImageDraw.Draw(im)
    for i in range(12):R(d,118-r.uniform(4,18),158+i*5,118+r.uniform(4,18),159.4+i*5,'#d8c890')
    T(d,12,30,'終電','fude',42,WH,'lm');T(d,12,74,'ワルツ','fude',42,WH,'lm');T(d,12,104,'港のホーム','maru',12,'#e8ecf8','lm');R(d,10,216,82,232,PK2,3);T(d,46,224,'新曲 配信中','maru',10.5,WH);return im
poster('p1',170,240,'#22386a','#8a6a98',f1)
def f2(im,d):
    for i in range(9):d.polygon([(0,(i*34-40)*Q),(170*Q,(i*34-90)*Q),(170*Q,(i*34-76)*Q),(0,(i*34-26)*Q)],fill=mix('#ffcf1c','#ff9a1a',.55))
    V(d,132,20,205,'のれんをくぐれば','dela',22,'#8a1410',2,'#fff4c8');lump(im,62,150,34,40,'#c8281c',0,.04,1,.4,.55,.0);d=ImageDraw.Draw(im);R(d,46,106,78,114,INK);R(d,46,186,78,194,INK);T(d,62,150,'酒','boku',34,WH);T(d,58,44,'大将と','boku',24,INK);T(d,58,72,'ひばりーず','boku',17,INK);return im
poster('p2',170,240,'#ffcf1c','#ffb81c',f2)
def f3(im,d):
    for i in range(60):x,y=r.uniform(0,170),r.uniform(0,240);star(d,x,y,r.uniform(1,3.6),r.choice([CY,PK,WH,YE]),4,.3)
    im=glow(im,85,130,60,40,'#5a2ad0',.6);d=ImageDraw.Draw(im);fitT(d,85,60,'ワンオペ','dela',38,CY,150,o=2,oc='#0a2a4a');fitT(d,85,104,'・ナイト','dela',38,PK,150,o=2,oc='#4a0a2a')
    for x in(40,130):mic(d,x,176,17,-.5 if x>85 else .5)
    T(d,85,152,'レジ締めーず','dela',15,WH);R(d,18,214,152,230,None,8,CY,1.3);T(d,85,222,'盛り上がり 第1位','maru',10.5,WH);return im
poster('p3',170,240,'#150b34','#2a0f4a',f3)
# prices
im,d=new(330,230,'#fbfaf6');R(d,0,0,330,40,PK2);T(d,165,20,'ご利用料金','dela',21,WH)
for j,(a,b,c) in enumerate((('','30分','フリータイム'),('平日 昼','¥180','¥880'),('平日 夜','¥380','¥1,580'),('金土・祝前','¥480','¥1,980'),('深夜パック','—','¥1,680'))):
    y=58+j*29;R(d,10,y-13,320,y+13,'#f6e3ec' if j%2 else '#ffffff');T(d,20,y,a,'maru',13,INK,'lm');T(d,178,y,b,'maru' if j==0 else 'dela',12 if j==0 else 15,INK if j==0 else PK2);T(d,268,y,c,'maru' if j==0 else 'dela',12 if j==0 else 15,INK if j==0 else PK2)
T(d,165,201,'お一人さま 1ドリンク制 / 学生は学生証で 2割引','maru',10.5,'#5a5c66');T(d,165,217,'営業 11:00 – 翌5:00','maru',10.5,'#5a5c66');put('price',noise(im,1.5,3))
# drinks and food
def cup(d,x,y,c,h=40,w=22,foam=None,ice=1):
    d.polygon([((x-w/2)*Q,y*Q),((x+w/2)*Q,y*Q),((x+w*.4)*Q,(y+h)*Q),((x-w*.4)*Q,(y+h)*Q)],fill=hx(mix(c,'#ffffff',.08)));R(d,x-w*.33,y+4,x-w*.2,y+h-5,mix(c,WH,.5));[R(d,x-6+q*7,y+3+q*3,x+1+q*7,y+9+q*3,mix(c,WH,.45),1.5) for q in range(2)] if ice else 0;foam and R(d,x-w/2,y-5,x+w/2,y+4,foam,3)
im,d=new(250,330,'#17130f');T(d,125,24,'DRINK & FOOD','dela',21,YE)
for i,(n,c,p,fo) in enumerate((('メロンソーダ','#3ccf5a','380',None),('コーラ','#3a1a10','380',None),('生ビール','#f0a81c','550','#fffaf0'),('ハイボール','#e8c060','480',None),('ウーロン茶','#8a4a18','350',None),('レモンサワー','#eef0b0','480',None))):
    x=44+(i%3)*80;y=48+(i//3)*92;cup(d,x,y+8,c,42,26,fo);T(d,x,y+62,n,'maru',11,WH);T(d,x,y+76,'¥'+p,'dela',12,YE)
def plate(im,x,y,f):
    d=ImageDraw.Draw(im);E(d,x,y,33,14,'#e8e4da');E(d,x,y-1,27,10.5,'#cfcabd');f(im,x,y)
def fries(im,x,y):
    d=ImageDraw.Draw(im)
    for i in range(26):a=r.uniform(-1.1,1.1);x0=x+r.uniform(-17,17);y0=y+r.uniform(-6,5);d.line([(x0*Q,y0*Q),((x0+math.sin(a)*15)*Q,(y0-abs(math.cos(a))*13)*Q)],fill=mix('#f2c040','#d8921c',r.random()),width=int(3.4*Q))
def kar(im,x,y):[lump(im,x+a,y+b-4,8.5,7.5,'#b8661c',a,.2,int(a+30),.3,.5,.2) for a,b in((-15,0),(0,3),(14,0),(-7,-7),(8,-7))]
def piz(im,x,y):
    lump(im,x,y-2,28,11,'#d89a44',0,.1,3,.2,.6,.03);lump(im,x,y-3,24,8.6,'#e8b83c',0,.2,4,.2,.7,.05);[lump(im,x+math.cos(k*1.3)*15,y-3+math.sin(k*1.3)*5,4.4,2,'#b8301c',0,.1,k,.2,.7,.05) for k in range(6)]
for i,(n,p,f) in enumerate((('山盛りポテト','480',fries),('から揚げ','580',kar),('ピザ','780',piz))):x=44+i*80;plate(im,x,262,f);d=ImageDraw.Draw(im);T(d,x,288,n,'maru',11,WH);T(d,x,303,'¥'+p,'dela',12,YE)
T(d,125,320,'ご注文は 室内の受話器で','maru',10,'#b8ac98');put('menu',im)
# what the remote shows
im,d=new(210,140,'#f2f4fa');R(d,0,0,210,22,'#2a3a8a');T(d,8,11,'曲をさがす','maru',12,WH,'lm');T(d,202,11,'7号室','maru',10,WH,'rm')
for i,(t,c) in enumerate((('曲名','#ff6a9a'),('歌手名','#4a9aff'),('ランキング','#ffb02a'),('履歴','#3ac08a'),('採点','#9a6aff'),('キー ±','#5a6a80'))):x=8+(i%3)*66;y=30+(i//3)*48;R(d,x,y,x+60,y+42,c,6);T(d,x+30,y+21,t,'maru',13,WH)
R(d,8,126-0,202,136,'#dfe4f0',4);put('remo',im)
# amplifier face
im,d=new(250,70,'#15161a');R(d,3,3,247,67,'#1d1f25',3)
for i in range(6):x=26+i*25;E(d,x,46,9,9,'#2c2f38','#4a4e5a',1);d.line([(x*Q,46*Q),((x+math.sin(i*1.1-1.4)*8)*Q,(46-math.cos(i*1.1-1.4)*8)*Q)],fill=hx('#e8eaf0'),width=4);T(d,x,27,('MIC1','MIC2','ECHO','BASS','TREB','MUSIC')[i],'maru',5.6,'#a8acb8')
R(d,176,14,238,40,'#04140c');T(d,207,27,'-07-','dela',15,'#48ffa0');[E(d,182+i*10,52,2.4,2.4,['#48ff80','#48ff80','#48ff80','#ffd040','#ff4040','#30343c'][i]) for i in range(6)];T(d,14,13,'HIBARI PRO SOUND','maru',7,'#a8acb8','lm');put('amp',im)
# neighbours' doors: blurred lights and people behind frosted glass
for i,(a,b) in enumerate((('#ff5aa0','#5a2ad0'),('#38b8ff','#2a2a90'),('#ffb040','#c8305a'),('#6affc0','#1a5a9a'))):
    im,d=new(56,150,a,b,.4);im=glow(im,28,34,24,22,WH,.5);d=ImageDraw.Draw(im)
    if i!=3:
        for q in range(2):x=16+q*24+r.uniform(-4,4);E(d,x,74+q*8,8,9.5,mix(b,'#000000',.55));R(d,x-13,84+q*8,x+13,160,mix(b,'#000000',.55),8)
    im=im.filter(ImageFilter.GaussianBlur(9));put('win%d'%i,im)
def sg(n,w,h,bg,rows,b=None):
    im,d=new(w,h,bg);b and R(d,3,3,w-3,h-3,None,4,b,1.8);[fitT(d,w/2,h*y,t,f,s,c,w-12) for y,t,s,c,f in rows];put(n,noise(im,1.5,len(n)+w,1))
sg('recep',150,40,'#191b22',((.36,'受 付',19,'#f4ead2','dela'),(.78,'RECEPTION',8,GO,'maru')))
sg('toi',120,36,'#191b22',((.5,'お手洗い →',15,'#f4ead2','maru'),))
sg('nosm',84,110,'#fbfbf8',((.80,'全室 禁煙',14,'#b02a2a','dela'),(.93,'喫煙所は店外です',7.5,INK,'maru')),'#b02a2a')
im,d=new(84,110,'#fbfbf8');R(d,3,3,81,107,None,4,'#b02a2a',1.8);R(d,20,38,58,45,INK);R(d,58,38,64,45,'#e8782a');E(d,42,41,25,25,None,'#c8281c',5);d.line([(25*Q,24*Q),(59*Q,58*Q)],fill=hx('#c8281c'),width=5*Q);T(d,42,82,'全室 禁煙','dela',13,'#b02a2a');T(d,42,97,'喫煙所は店外です','maru',7.5,INK);put('nosm',im)
sg('dbar',240,40,PK2,((.5,'ソフトドリンクバー',22,WH,'dela'),))
sg('house',130,180,'#fbfaf6',((.10,'お願い',17,PK2,'dela'),(.26,'マイクは やさしく 置いてね',9.5,INK,'maru'),(.38,'飲食物の持ち込みは ご遠慮ください',9.5,INK,'maru'),(.50,'ソファーの上で 跳ねないで',9.5,INK,'maru'),(.62,'終了10分前に お電話します',9.5,INK,'maru'),(.80,'困ったときは 受話器で 9 番',11,PK2,'maru')),PK2)
sg('book',150,210,'#7a1440',((.2,'歌 本',34,'#ffe3ef','boku'),(.44,'2026 冬',14,'#ffe3ef','maru'),(.86,'カラオケひばり',13,'#ffe3ef','maru')),GO)
sg('call',90,34,'#fbfbf8',((.5,'フロント 9',13,INK,'maru'),))
sg('push',70,30,'#d8dce0',((.5,'PULL',15,INK,'dela'),))
sg('open',190,60,'#15101c',((.36,'OPEN 11:00 – 5:00',15,CY,'dela'),(.74,'空室あり  1名さま歓迎',12,PK,'dela')))
for i,(t,c) in enumerate((('メロンソーダ','#2fae4c'),('コーラ','#a81c1c'),('ジンジャー','#d89a2a'),('オレンジ','#f07a1c'),('ウーロン茶','#6a3a1c'),('緑茶','#4a8a3a'),('白ぶどう','#b8c860'),('お水','#4a9ad0'))):sg('d%d'%i,46,40,c,((.5,t,10,WH,'maru'),))
# today's ranking of the shop
im,d=new(200,260,'#12142a');T(d,100,24,'本日の店内ランキング','dela',15,YE)
for i,(n,s) in enumerate((('ひばりの父','98.214'),('港のカナリア','96.870'),('匿名きぼう','95.332'),('二次会部長','93.905'),('音程迷子','91.476'),('のど自慢予選','90.118'))):y=54+i*31;R(d,10,y-13,190,y+13,'#1e2244' if i%2 else '#262b56',4);T(d,24,y,str(i+1),'dela',15,[YE,'#d8dce8','#d8935a'][i] if i<3 else '#8a90b8');T(d,42,y,n,'maru',12,WH,'lm');T(d,184,y,s,'dela',13,CY,'rm')
T(d,100,246,'採点は 各部屋のリモコンから','maru',9.5,'#8a90b8');put('rank',im)
sg('tamb',60,60,'#e8c070',((.5,'♪',34,'#8a3a1c','maru'),))
pack('i',2048)

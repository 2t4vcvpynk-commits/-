# しおかぜの家: a day centre and home by the avenue. Its residents' pictures (painted here stroke by stroke), timetables, notices, labels. Every name is invented
_s=open('prints_p.py').read();exec(_s[:_s.index("    wing(1);wing(-1)")]+_s[_s.index("    wing(1);wing(-1)"):].split('\n')[0]+'\n')
from PIL import ImageOps
SC[0]=1.42;ART={}
def paint(im,seed=0,sizes=((26,900),(14,3200),(8,5200)),jit=16,ang=None,paper=(247,243,232),edge=1):
    """a sketch gone over with a brush: strokes take their colour from the sketch and follow its outlines"""
    r=np.random.default_rng(seed);W,H=im.size;a=np.asarray(im.filter(ImageFilter.GaussianBlur(3))).astype(float);g=np.asarray(im.convert('L').filter(ImageFilter.GaussianBlur(7))).astype(float);gy,gx=np.gradient(g);A=np.arctan2(gx,-gy);S=np.hypot(gx,gy)
    o=Image.new('RGB',(W,H),paper);d=ImageDraw.Draw(o);sc=W/780
    for sz,n in sizes:
        for _ in range(int(n)):
            x,y=r.uniform(0,W),r.uniform(0,H);i,j=min(H-1,int(y)),min(W-1,int(x));t=A[i,j] if S[i,j]>.35 else (ang(x/W,y/H) if ang else r.uniform(-.5,.5));t+=r.normal()*.22;L=sz*sc*r.uniform(1.2,3.0);w=sz*sc*r.uniform(.5,1.)
            c=np.clip(a[i,j]+r.normal()*jit*.7+r.normal(size=3)*jit*.5,0,255);dx,dy=math.cos(t)*L/2,math.sin(t)*L/2;d.line((x-dx,y-dy,x+dx,y+dy),fill=tuple(int(v) for v in c),width=max(1,int(w)))
            for s in(-1,1):d.ellipse((x+s*dx-w/2,y+s*dy-w/2,x+s*dx+w/2,y+s*dy+w/2),fill=tuple(int(v) for v in c))
            if sz<20:
                for q in(-.28,.12):
                    c2=np.clip(c+(-16 if q<0 else 14),0,255);nx,ny=-math.sin(t)*w*q,math.cos(t)*w*q;d.line((x-dx+nx,y-dy+ny,x+dx+nx,y+dy+ny),fill=tuple(int(v) for v in c2),width=max(1,int(w*.12)))
    if edge:   # paper left bare round the rim, unevenly
        m=Image.new('L',(W,H),0);q=ImageDraw.Draw(m);p=[]
        for k in range(120):
            t=k/120*4;e=(10+7*r.random())*sc
            p.append((e+(W-2*e)*(t%1),e) if t<1 else (W-e,e+(H-2*e)*(t%1)) if t<2 else (W-e-(W-2*e)*(t%1),H-e) if t<3 else (e,H-e-(H-2*e)*(t%1)))
        q.polygon(p,fill=255);o=Image.composite(o,Image.new('RGB',(W,H),paper),m)
    return noise(o,3,seed)
def art(k,w,h,f,**kw):
    im,d=new(w,h,'#ffffff');f(im,d);im=paint(im,k+3,**kw);ART[k]=im;put(f'w{k}',im)
def grad(im,cs,y0=0,y1=1):
    W,H=im.size;a=np.asarray(im).astype(float).copy();i0,i1=int(H*y0),int(H*y1);t=np.linspace(0,1,i1-i0);C=np.array([hx(c) for c in cs],float);q=np.stack([np.interp(t,np.linspace(0,1,len(cs)),C[:,k]) for k in range(3)],1);a[i0:i1]=q[:,None];im.paste(Image.fromarray(np.uint8(a)))
rr=random.Random(12)
def boat(d,x,y,s,c,c2='#fff4e0'):poly(d,[(x-s*30,y-s*8),(x+s*32,y-s*12),(x+s*22,y+s*8),(x-s*22,y+s*8)],c);R(d,x-s*10,y-s*24,x+s*8,y-s*8,c2);R(d,x-s*1,y-s*50,x+s*2,y-s*20,'#5a4030');R(d,x-s*6,y-s*20,x+s*2,y-s*14,'#4a7ab0')
def a0(im,d):   # the harbour in the evening
    grad(im,['#5a5aa8','#e8708a','#ffb060','#ffe08a'],0,.56);grad(im,['#ffc070','#4a80b0','#1a4a80'],.56,1);E(d,178,96,20,20,'#fff2b0')
    for i in range(16):y=112+i*5;w=26-i*.6+rr.uniform(-8,8);R(d,178-w,y,178+w,y+2,'#ffe8a0')
    boat(d,80,138,1.1,'#c83a30');boat(d,204,150,.85,'#2a6a5a');poly(d,[(0,107),(0,90),(30,84),(58,96),(70,107)],'#4a4a80')
def a1(im,d):   # the train on its arches
    grad(im,['#7ac0f0','#d8f0ff'],0,.8);[E(d,x,y,rx,ry,'#ffffff') for x,y,rx,ry in((50,30,26,10),(70,26,20,12),(200,44,30,9))];R(d,0,96,260,112,'#b8a898')
    for i in range(5):R(d,i*56-6,108,i*56+10,170,'#b8a898');E(d,i*56+30,140,20,26,'#5a4a50')
    R(d,0,146,260,195,'#8ab05a');R(d,14,58,246,96,'#e84030',8);R(d,14,78,246,84,'#fff2d0');[R(d,24+i*28,64,44+i*28,76,'#3a5a90',2) for i in range(8)];[E(d,34+i*24,97,6,6,'#2a2a30') for i in range(9)]
def a2(im,d):   # a cat, very round
    grad(im,['#ffd45a','#ffbe3a']);E(d,130,134,84,58,'#5a5a66');E(d,130,82,50,44,'#5a5a66');poly(d,[(86,62),(88,22),(116,44)],'#5a5a66');poly(d,[(174,62),(172,22),(144,44)],'#5a5a66');E(d,130,142,44,40,'#f2eee6');E(d,130,98,22,15,'#f2eee6')
    for s in(-1,1):E(d,130+s*21,78,12,13,'#b8e05a');E(d,130+s*21,79,5,11,'#1a1a1e')
    poly(d,[(125,92),(135,92),(130,99)],'#e8788a')
def a3(im,d):   # sunflowers
    grad(im,['#9adcf4','#e8f8f0']);[R(d,x-3,y,x+3,195,'#3a8a3a') for x,y in((60,80),(130,56),(200,90))]
    for x,y,r in((60,76,34),(130,58,44),(202,88,32)):
        for i in range(14):a=i*.449;E(d,x+math.cos(a)*r*.74,y+math.sin(a)*r*.74,r*.28,r*.28,'#ffc01a' if i%2 else '#ffda3a')
        E(d,x,y,r*.5,r*.5,'#7a4a1e')
    [E(d,x,y,18,8,'#4aa04a') for x,y in((44,136),(150,130),(186,146),(112,150))]
def a4(im,d):   # rings in squares, day after day
    cs=['#e8402a','#ffb01a','#2a8ad0','#3aa86a','#8a4ab8','#ff7aa0','#20404a','#fff0c8']
    for i in range(6):
        for j in range(4):
            x=i*44;y=j*49;k=(i*5+j*3)%8;R(d,x,y,x+44,y+49,cs[k]);[E(d,x+22,y+24.5,20-q*6,20-q*6,cs[(k+2+q*3+i*j)%8]) for q in range(3)]
def a5(im,d):   # the lighthouse and gulls
    grad(im,['#2a7ac8','#8ad0f0'],0,.62);grad(im,['#1a6aa0','#0e4a78'],.62,1);poly(d,[(120,195),(140,130),(260,118),(260,195)],'#6a8a4a');poly(d,[(170,130),(178,40),(202,40),(210,130)],'#f8f4ea');[poly(d,[(171.8+i*1.6,112-i*26),(208.2-i*1.6,112-i*26),(207-i*1.6,100-i*26),(173+i*1.6,100-i*26)],'#d83a30') for i in range(3)];R(d,180,22,200,40,'#ffe88a');R(d,176,16,204,23,'#d83a30')
    for x,y,s in((40,40,1.2),(80,66,.9),(116,34,.8)):[d.arc(((x+q*11*s-11*s)*Q,(y-6*s)*Q,(x+q*11*s+11*s)*Q,(y+12*s)*Q),190,350,fill=hx('#ffffff'),width=int(5*Q)) for q in(-1,1)]
def a6(im,d):   # fish going home
    grad(im,['#48c0c8','#1a5a90','#10306a'])
    for i in range(17):
        x=20+(i*61)%236;y=20+(i*37)%160;s=.7+(i*7%5)*.16;c=['#ff8a3a','#ffd84a','#ff5a6a','#f4f8f0','#7ae0b0'][i%5];E(d,x,y,17*s,9*s,c);poly(d,[(x-14*s,y),(x-27*s,y-9*s),(x-27*s,y+9*s)],c);E(d,x+9*s,y-2*s,2.4*s,2.4*s,'#101828')
def a7(im,d):   # our town with a big moon
    grad(im,['#141a4a','#3a3a7a','#8a5a8a']);E(d,196,46,30,30,'#fff0b0')
    for i in range(11):
        h=[70,96,54,110,82,60,120,74,92,58,84][i];x=i*24-3;R(d,x,195-h,x+22,195,['#2a2f5a','#383a6a','#241f48'][i%3]);[R(d,x+4+q*9,195-h+8+j*14,x+9+q*9,195-h+15+j*14,'#ffd45a') for q in range(2) for j in range(int(h/14)-1) if (i*7+q*3+j*5)%3]
    [E(d,(i*53)%250,(i*29)%80,1.8,1.8,'#ffffff') for i in range(16)]
def a8(im,d):   # somebody laughing
    grad(im,['#ff9ab0','#ffc8a0']);R(d,72,140,188,195,'#3a9a8a',26);E(d,130,88,52,58,'#f4c8a0');poly(d,[(76,88),(80,34),(130,18),(180,34),(184,88),(168,56),(92,56)],'#4a2a1e');[d.arc(((130+s*22-12)*Q,70*Q,(130+s*22+12)*Q,92*Q),190,350,fill=hx('#2a1a16'),width=5*Q) for s in(-1,1)];d.chord((106*Q,88*Q,154*Q,130*Q),0,180,fill=hx('#c83a40'));[E(d,130+s*36,104,10,8,'#ff9a8a') for s in(-1,1)]
def a9(im,d):   # hills like a striped blanket
    grad(im,['#ffe8a0','#ff9a6a'],0,.5);E(d,60,44,22,22,'#ff5a3a')
    for i,c in enumerate(('#7a5ab0','#4a8ad0','#3ab0a0','#7ac050','#f0c83a','#f08a3a','#d84a5a')):poly(d,[(0,70+i*20)]+[(x,70+i*20+14*math.sin(x*.026+i*1.3)) for x in range(0,270,10)]+[(260,195),(0,195)],c)
def a10(im,d):   # the izakaya under the tracks
    grad(im,['#1e2450','#4a3a60']);R(d,20,40,240,170,'#6a4028');R(d,20,40,240,58,'#3a2016');R(d,34,72,226,96,'#1e2f6a');T(d,130,84,'呑兵衛','boku',24,'#f4e8c8');R(d,0,168,260,195,'#4a4450');R(d,96,96,164,168,'#ffcf7a');[R(d,96+i*17-1,96,96+i*17+1,168,'#6a4028') for i in range(5)]
    for x in(48,78,182,212):E(d,x,122,14,18,'#e8301e');E(d,x,120,7,10,'#ff9a5a')
def a11(im,d):   # rain, umbrellas from above
    grad(im,['#6a88a8','#8aa8c0'])
    for x,y,r,c in((50,50,32,'#e84a4a'),(128,40,26,'#ffd04a'),(206,62,34,'#3a8ad8'),(86,128,34,'#f28ab0'),(170,136,38,'#4ab07a'),(238,150,24,'#f0f0ea')):
        E(d,x,y,r,r,c);[d.line((x*Q,y*Q,(x+math.cos(i*.785)*r)*Q,(y+math.sin(i*.785)*r)*Q),fill=hx(mix(c,(20,20,40),.35)),width=2*Q) for i in range(8)];E(d,x,y,3,3,'#2a2a30')
wv=lambda x,y:.25*math.sin(x*7+y*3);[art(k,260,195,f,**kw) for k,(f,kw) in enumerate([(a0,dict(ang=wv)),(a1,{}),(a2,{}),(a3,{}),(a4,dict(sizes=((18,900),(9,5200),(6,5200)))),(a5,{}),(a6,dict(ang=wv)),(a7,dict(sizes=((18,1200),(9,5200),(5,6200)))),(a8,{}),(a9,dict(ang=wv)),(a10,dict(sizes=((18,1200),(9,5200),(5,7000)))),(a11,{})])]
# hands in paint, leaves pressed, writing with the brush
im,d=new(150,200,'#f8f4e8');[(E(d,x,y,17,19,c),[E(d,x+math.cos(a)*27,y+math.sin(a)*29,5.2,11 if abs(a+1.57)<.7 else 8,c) for a in(-2.75,-2.1,-1.65,-1.2,-.55)]) for x,y,c in((42,60,'#e8503a'),(108,52,'#2f8ad0'),(48,150,'#f0b02a'),(106,142,'#3aa870'))];put('hands',noise(im,7,4,2))
for i,(t,n) in enumerate((('海','ゴロウ'),('大漁','タカシ'),('ありがとう','サチ'),('春よ来い','トメ'))):
    im,d=new(84,200,'#f6f2e6');V(d,36,12,160,t,'boku',74 if len(t)<3 else 44 if len(t)<5 else 32,'#141210');V(d,72,140,186,n,'fude',13,'#1a1614');R(d,60,184,76,197,'#c8301e');put(f'sho{i}',noise(im,4,i))
# the day, written on the white board
im,d=new(400,250,'#fbfcfb');R(d,0,0,400,30,'#2f8a8a');T(d,200,15,'きょうの しおかぜ','maru',19,WH)
for i,(h,t,c) in enumerate((('9:30','あさの会・ラジオ体操','#e8705a'),('10:00','焼き菓子づくり / 紙袋づくり','#e8a03a'),('12:00','お昼ごはん(肉じゃが)','#4aa86a'),('13:30','絵の時間・さんぽ','#3a8ad0'),('15:00','お茶','#8a5ab8'),('15:30','そうじ・おわりの会','#d85a8a'))):y=50+i*27;E(d,20,y,7,7,c);T(d,36,y,h,'enc',19,INK,'lm');T(d,94,y,t,'pen',18,'#24324a','lm')
T(d,16,222,'とうばん  お茶: ヨウヘイ  花: トメ  そうじ: ケイ・サチ','pen',14,'#c8402a','lm');E(d,362,196,20,20,'#ffd24a');[E(d,362+s*7,192,2,2.6,INK) for s in(-1,1)];d.arc((352*Q,190*Q,372*Q,206*Q),20,160,fill=hx(INK),width=2*Q);put('board',im)
im,d=new(240,170,'#fffdf4');R(d,0,0,240,30,'#ffb84a');T(d,120,15,'今週のこんだて','maru',17,'#4a2a10')
for i,(a,b) in enumerate((('月','カレーライス・サラダ'),('火','さばのみそ煮'),('水','肉じゃが'),('木','焼きうどん'),('金','からあげ(人気)'))):T(d,16,48+i*24,a,'maru',16,'#d8603a','lm');T(d,44,48+i*24,b,'klee',15,INK,'lm')
put('menuw',im)
im,d=new(200,230,'#ffffff');R(d,0,0,200,60,'#3aa0b8');T(d,100,30,'今月の よてい','maru',22,WH)
[T(d,14+i*28.6,76,c,'zb',12,'#d8402a' if i==0 else '#2a6ac0' if i==6 else INK) for i,c in enumerate('日月火水木金土')];[(T(d,14+((i+2)%7)*28.6,98+((i+2)//7)*26,str(i+1),'en',14,INK),(i%6==2 and E(d,24+((i+2)%7)*28.6,106+((i+2)//7)*26,4,4,['#ff8a5a','#5ac08a','#ffc83a'][i%3]))) for i in range(31)];put('calw',im)
# the house's own sign, its little shop, notices
im,d=new(440,110,'#e9d9b8');im=noise(im,5,3);d=ImageDraw.Draw(im);T(d,240,46,'しおかぜの家','klee',50,'#24506a');T(d,240,90,'くらす  はたらく  あつまる','maru',17,'#5a7a80');[d.arc(((18+i*4)*Q,(24+i*18)*Q,(82+i*4)*Q,(64+i*18)*Q),200,340,fill=hx(c),width=6*Q) for i,c in enumerate(('#3aa0b8','#5ac0b8','#8ad0c0'))];put('name',im)
im,d=new(260,80,'#fff2dc');T(d,130,28,'しおかぜ焼き菓子','klee',26,'#7a4420');T(d,130,60,'ひとつずつ 手で焼いています','maru',14,'#a8703a');put('shopb',im)
im,d=new(120,80,'#fffaf0');T(d,60,26,'しおクッキー','maru',16,'#6a3a1a');T(d,60,56,'¥250','enc',26,'#d8502a');put('pcard',im)
im,d=new(100,130,'#f2e0c0');R(d,0,0,100,130,None,0,'#c89a60',3);T(d,50,34,'しお','klee',24,'#24506a');T(d,50,60,'クッキー','klee',17,'#24506a');[d.arc(((20+i*2)*Q,(74+i*10)*Q,(76+i*2)*Q,(98+i*10)*Q),200,340,fill=hx('#3aa0b8'),width=3*Q) for i in range(3)];put('bagl',im)
im,d=new(260,96,'#e8f6f2');T(d,130,30,'くつのままで どうぞ','maru',22,'#2a6a6a');T(d,130,66,'見学 いつでも 歓迎です','maru',16,'#4a8a88');put('shoes',im)
im,d=new(180,240,'#fff8e4');T(d,90,30,'みんなの やくそく','maru',18,'#d85a3a');[T(d,12,66+i*32,t,'klee',13,INK,'lm') for i,t in enumerate(('・あいさつは 小さくてもいい','・休みたいときは 休む','・こまったら だれかに言う','・人の絵を ほめる','・お茶は 3時'))];put('rule',im)
im,d=new(180,250,'#1f6a8a','#3ab0b0');T(d,90,34,'しおかぜ展','klee',30,WH);im.paste(ART[0].resize((150*Q,112*Q)),(15*Q,60*Q));T(d,90,196,'みんなの絵と焼き菓子','maru',14,WH);T(d,90,222,'駅前広場にて','maru',15,'#fff0b0');put('poster',im)
im,d=new(180,120,'#ffffff');T(d,90,24,'2階  居室','zb',18,INK);T(d,90,54,'くらしている人の部屋です','maru',12.5,INK);T(d,90,78,'ノックをしてから','maru',12.5,INK);T(d,90,102,'Residents only','en',13,'#6a7a80');put('up',im)
im,d=new(240,150,'#f4efe2');T(d,120,24,'みなと線 時刻表(ハル調べ)','pen',16,'#1a4a9a')
[T(d,14,46+j*16,f'{9+j}','enc',13,'#c8302a','lm') or T(d,40,46+j*16,'  '.join(f'{(k*10+j*3)%60:02d}' for k in range(6)),'en',12,INK,'lm') for j in range(6)];T(d,120,142,'3両 = 前から2両目が すいています','pen',11,'#1a4a9a');put('tt',im)
for i,(c,t) in enumerate((('#c84a3a','港の植物'),('#2a5a8a','電車のすべて'),('#e8b84a','やさしい煮もの'),('#3a7a5a','詰将棋 二百番'),('#8a4a7a','風の名前'),('#d8d2c0','日本の灯台'),('#4a4a52','海の図鑑'),('#e87a5a','編みもの入門'))):im,d=new(24,120,c);V(d,12,10,94,t,'zb',13,WH if i!=5 else INK);R(d,0,102,24,106,WH);put(f'bk{i}',im)
im,d=new(300,120,'#f8e8c0');T(d,150,24,'お茶の時間','klee',22,'#6a4a2a');[E(d,40+i*44,74,16,20,c) for i,c in enumerate(('#e8a0a0','#a0c8e8','#c8e0a0','#f0d080','#d0b0e0','#f0b890'))];[T(d,40+i*44,74,n,'maru',11,INK) for i,n in enumerate(('ハル','ミオ','ゴロウ','ケイ','サチ','ヨウヘイ'))];put('cups',im)
im,d=new(256,256,'#d8b070')
for i in range(10):d.line(((13+i*25.5)*Q,13*Q,(13+i*25.5)*Q,243*Q),fill=hx('#3a2412'),width=2*Q);d.line((13*Q,(13+i*25.5)*Q,243*Q,(13+i*25.5)*Q),fill=hx('#3a2412'),width=2*Q)
SGK={0:'香桂銀金王金銀桂香',1:' 飛     角 ',2:'歩歩歩歩歩歩歩歩歩'}
for r in range(9):
    for c in range(9):
        t=SGK.get(r) or SGK.get(8-r);s=t[c if r>4 else 8-c] if t else ' '
        if s==' ' or (r*7+c*5)%11==3:continue
        rr_=r+(1 if r==2 and c in(2,6) else -1 if r==6 and c in(3,6) else 0);x=25.7+c*25.5;y=25.7+rr_*25.5;f=1 if r>4 else -1;poly(d,[(x-8,y+10*f),(x+8,y+10*f),(x+6.5,y-6*f),(x,y-10*f),(x-6.5,y-6*f)],'#f0d8a0');T(d,x,y+1*f,s,'fude',13,'#1a100a')
put('shogi',im)
im,d=new(300,200,'#1a2430');grad(im,['#5ab0e8','#c8ecff'],0,.55);grad(im,['#3a8ab8','#1a5a88'],.55,1);boat(d,180,120,1.2,'#d8d8d0');R(d,0,170,300,200,'#101a28');T(d,14,185,'旅の港  きょうは 灯台のある町','zb',14,WH,'lm');put('tv',im)
im,d=new(160,60,'#ffffff');T(d,80,20,'紙袋  1日 40枚','maru',17,INK);T(d,80,44,'タカシさんは 60枚','maru',13,'#c8502a');put('bagn',im)
im,d=new(140,100,'#fdf6ff');T(d,70,30,'じゃんけん','maru',20,'#7a3a9a');T(d,70,62,'サチ 24連勝中','maru',16,'#d8402a');T(d,70,86,'挑戦者もとむ','maru',12,INK);put('jk',im)
im,d=new(256,128,'#ffffff');R(d,0,0,256,128,'#2a2e33');[R(d,8+(i%9)*27,10+(i//9)*28,30+(i%9)*27,32+(i//9)*28,'#f0f0ea',3) for i in range(27)];put('piano0',im)
pack('r')
A=Image.new('RGB',(4*400,3*300));[A.paste(ART[i].resize((400,300),Image.LANCZOS),((i%4)*400,(i//4)*300)) for i in range(12)];A.save('tx/skz_art.png');A.save('/home/user/-/public/onope/shop/skz_art.webp',quality=78,method=6)

# the car park under the police station and the store room in the back alley: signs, stencils, boards (all made up)
from pl import *
SC[0]=1.3
RED='#b02a2a';INK='#24262a';WH='#ffffff';BL='#22508a';YE='#f2c62c';GR='#1f7a48'
r=random.Random(8)
def sg(n,w,h,bg,rows,b=None):   # rows: (y fraction, text, size, colour, font)
    im,d=new(w,h,bg);b and R(d,4,4,w-4,h-4,None,6,b,2.2);[fitT(d,w/2,h*y,t,f,s,c,w-18) for y,t,s,c,f in rows];put(n,noise(im,2,len(n)+w,1))
sg('exit',170,64,GR,((.5,'出口  EXIT',30,WH,'dela'),))
sg('off',200,70,'#f4f3ee',((.36,'警察関係車両専用',21,INK,'dela'),(.74,'一般の方は駐車できません',12,RED,'maru')),'#8a8c90')
sg('fwd',120,120,'#f4f3ee',((.28,'前向き',30,BL,'dela'),(.58,'駐車',34,BL,'dela'),(.86,'ご協力ください',12,INK,'maru')),BL)
sg('slow',120,120,YE,((.34,'徐行',42,INK,'dela'),(.76,'SLOW',24,INK,'dela')),INK)
sg('hgt',420,60,YE,((.5,'制限高 2.3m   頭上注意',34,INK,'dela'),))
sg('keep',150,150,'#f4f3ee',((.18,'整理整頓',28,GR,'dela'),(.5,'使ったら',17,INK,'maru'),(.66,'元の場所へ',17,INK,'maru'),(.88,'第三倉庫',12,'#70747a','maru')),GR)
sg('take',150,110,'#fbf7ea',((.30,'備品の',22,RED,'dela'),(.64,'無断持出 禁止',22,RED,'dela')),RED)
sg('safe',240,84,GR,((.34,'安全第一',30,WH,'dela'),(.74,'足もとを確かめて 一歩ずつ',14,WH,'maru')))
sg('fire',110,150,'#b3231f',((.22,'消火栓',28,WH,'dela'),(.55,'FIRE',20,WH,'dela'),(.70,'HYDRANT',15,WH,'dela'),(.9,'前に物を置かない',10,WH,'maru')))
sg('rm3',190,44,'#f4f3ee',((.5,'関係者以外 立入禁止',19,INK,'dela'),),'#8a8c90')
sg('you',110,36,'#1a1b1d',((.5,'あなた',20,'#e8e8e4','reg'),))
for i in range(6):sg('nm%d'%i,110,36,'#1a1b1d',((.5,('一号','二号','三号','四号','五号','六号')[i],18,'#a8aaa8','reg'),))
for i,c in enumerate('AB'):   # letters of the columns, stencilled
    im,d=new(100,130,'#d8d7d0');T(d,50,44,c+str(i+1),'dela',54,BL);T(d,50,100,'B1F','dela',24,BL);put('col%d'%i,noise(im,3,i,2))
# floor paint: white on concrete grey, worn
def worn(n,w,h,f,bg='#8b8a86',c='#e2e1da',k=1):
    im,d=new(w,h,bg);f(d,c);a=np.asarray(im.convert('RGB')).astype('f4');rs=np.random.RandomState(len(n)+w);q=rs.rand(max(2,im.height//6),max(2,im.width//6)).astype('f4');q=np.asarray(Image.fromarray(np.uint8(q*255)).resize(im.size,Image.BICUBIC))/255.;fi=rs.rand(im.height,im.width);m=np.clip((q*.7+fi*.45-.70)*5,0,1)[...,None]*.75;b=np.array(tuple(int(bg[i:i+2],16) for i in(1,3,5)),'f4');put(n,Image.fromarray(np.uint8(np.clip(a*(1-m)+b*m,0,255))))
worn('arr',90,230,lambda d,c:(d.polygon([(45*Q,6*Q),(82*Q,92*Q),(8*Q,92*Q)],fill=hx(c)),R(d,34,88,56,226,c)))
worn('n1',80,110,lambda d,c:T(d,40,55,'1','dela',88,c));worn('n2',80,110,lambda d,c:T(d,40,55,'2','dela',88,c));worn('stop',150,300,lambda d,c:[T(d,75,52+i*98,t,'dela',92,c) for i,t in enumerate('止まれ')])
# the notice board of the car park
im,d=new(330,205,'#7f7868');im=noise(im,5,3,3);d=ImageDraw.Draw(im)
def sheet(x,y,w,h,bg,t,c,s,k=5):
    R(d,x+1.4,y+1.8,x+w+1.4,y+h+1.8,'#5c5648');R(d,x,y,x+w,y+h,bg);fitT(d,x+w/2,y+h*.16,t,'dela',s,c,w-10);[R(d,x+8,y+h*.34+i*h*.11,x+8+r.uniform(.55,.95)*(w-16),y+h*.34+i*h*.11+2.2,'#8a8c90') for i in range(k)];[E(d,q,y+4,2.4,2.4,p) for q,p in((x+5,'#c03028'),(x+w-5,'#2860b0'))]
sheet(12,12,96,132,'#8fd2da','不審物を見たら 110番','#b02a2a',17,6);E(d,60,122,26,14,'#f2d830');T(d,60,122,'通報','dela',15,RED)
sheet(120,14,88,84,'#f6f4ec','車両点検表',INK,14,5);sheet(220,10,96,68,'#fbf3c8','駐車場 清掃当番',INK,13,4);sheet(122,110,84,80,'#f6f4ec','運転前の アルコール確認',RED,13,4);sheet(222,92,92,100,'#e8eef6','交通安全運動',BL,15,5);sheet(16,156,88,40,'#f6f4ec','鍵は 3階 事務室へ',INK,12,1);put('nb',im)
im,d=new(150,90,'#0c1622');[(R(d,8,10+i*13,8+r.uniform(30,120),13+i*13,'#3f86c8')) for i in range(6)];put('scr',im)
im,d=new(210,150,'#e6dfca')   # an old map of the port town pinned to the wall
for i in range(9):y=10+i*16;d.line([(6*Q,y*Q),(204*Q,(y+r.uniform(-8,8))*Q)],fill=hx('#b0a586'),width=3)
for i in range(11):x=10+i*19;d.line([(x*Q,6*Q),((x+r.uniform(-8,8))*Q,144*Q)],fill=hx('#b0a586'),width=3)
d.line([(6*Q,60*Q),(90*Q,74*Q),(204*Q,58*Q)],fill=hx('#8a5a4a'),width=8);R(d,150,90,204,144,'#a8c4cc');[(E(d,x,y,5,5,None,RED,1.6)) for x,y in((62,50),(98,80),(138,40))];d.line([(62*Q,50*Q),(98*Q,80*Q),(138*Q,40*Q)],fill=hx(RED),width=2);put('map',noise(im,4,9,2))
pack('h',1024)
